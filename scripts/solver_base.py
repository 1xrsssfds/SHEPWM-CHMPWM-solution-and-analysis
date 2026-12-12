# -*- coding: utf-8 -*-
"""求解器公共基础：配置、表读取、统一问题对象、分支/评估/溯源。

SHEPWM 与 CHMPWM 两个求解器（she_solver.py / chm_solver.py）共用本模块。
方程残差、牛顿迭代、分支延拓由 core.py / pwm_lib.py 提供；本模块负责
把「配置 + 初值 + 目标 + 溯源」组织为可复用的求解框架。
"""
from __future__ import annotations

import csv
import os
import time
from dataclasses import dataclass, field
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np
import pandas as pd

from core import DEG, HALF, chm_res_jac, newton_batch, she_res_jac
from explore_data import segment_edges, segment_states
from pwm_lib import _bounds, family_elim, trace_branch

ROOT = Path(__file__).resolve().parent
DATA_DIR = Path(r"D:/output")
COV_TOL = 0.02          # 度：逐行覆盖判据
M_LO, M_HI = 0.0, 1.279  # 调制比范围


# ------------------------------------------------------------------ 配置对象
@dataclass
class Objective:
    """目标函数：SHE 消谐集 / CHM 的 (q, nmax, 谐波集)。含机器配置与可读说明。"""
    kind: str                       # 'she' | 'chm'
    elim: list = field(default_factory=list)
    q: float = 2.0
    nmax: int = 801
    harmonic_set: str = "non3"
    formula: str = ""
    source: str = ""

    def describe(self) -> str:
        return self.formula


@dataclass(frozen=True)
class InitConfig:
    """初值策略：可由 GUI / 命令行显式指定，也可按脉冲数生成。"""
    method: str                     # 'she' | 'chm'
    topo: str = "L2"                # 'L2' | 'L3'
    sync_k_max: int = 30            # 解析同步种子 K 上界
    analytic_cap: int = 14          # 解析种子保留数
    table_ms: tuple = (0.6, 0.35, 0.95, 0.15, 0.8)   # 表种子 m 点
    use_analytic: bool = True
    use_table: bool = True
    active_set: bool = False        # CHM 边界钳位分段
    max_seg_seed: int = 4
    step: float = 0.002             # m 延拓步长

    def label(self) -> str:
        parts = []
        if self.use_analytic:
            parts.append(f"analytic_sync(K<={self.sync_k_max},cap {self.analytic_cap})")
        if self.use_table:
            parts.append(f"table_ms{tuple(self.table_ms)}")
        if self.active_set:
            parts.append(f"activeset({self.max_seg_seed}/seg)")
        return "+".join(parts) if parts else "none"


def init_config_for(N: int, method: str, topo: str) -> InitConfig:
    """按脉冲数 N 生成默认初值策略（规则化、可复现）。"""
    kmax = 3 * N + 5
    if method.lower().startswith("she"):
        return InitConfig(method, topo, sync_k_max=kmax, analytic_cap=16,
                          active_set=False, max_seg_seed=1)
    if topo == "L3":
        return InitConfig(method, topo, sync_k_max=kmax, analytic_cap=10,
                          active_set=True, max_seg_seed=8)
    return InitConfig(method, topo, sync_k_max=kmax, analytic_cap=14,
                      active_set=True, max_seg_seed=4)


def build_objective(name: str, method: str, N: int, cfg: dict | None = None) -> Objective:
    """构造目标函数。cfg 来自 objective_config.csv 逐表辨识，缺省用族约定。"""
    cfg = cfg or {}
    if method.lower().startswith("she"):
        es = (cfg.get("elimination_set") or "").split()
        elim = [int(x) for x in es if x.strip().lstrip("-").isdigit()]
        if not elim:
            elim = list(family_elim(N))
        if cfg.get("elimination_detected"):
            det = [int(x) for x in str(cfg["elimination_detected"]).split()
                   if x.strip().lstrip("-").isdigit()]
            if det:
                elim = det
        elim = elim[: max(N - 1, 0)]
        return Objective(kind="she", elim=elim,
                         formula="SHE: b1=m, b_n=0 for n in {" + ",".join(map(str, elim)) + "}",
                         source=f"objective_config.csv[{name}]")
    q = float(cfg.get("q_exponent") or 2.0)
    nmax = int(float(cfg.get("nmax") or 801))
    hs = cfg.get("harmonic_set") or "non3"
    return Objective(
        kind="chm", q=q, nmax=nmax, harmonic_set=hs,
        formula=(f"CHM: min J=Sum_(n>={5 if hs != 'all' else 2}, n not div 3) "
                 f"(b_n/n^{q:.3f})^2 s.t. b1=m, nmax={nmax}"),
        source=f"objective_config.csv[{name}]")


# ------------------------------------------------------------------ 问题对象
@dataclass
class Branch:
    """一条解分支 + 溯源信息。"""
    path: list                 # [(m, x), ...]
    nf: int                    # 自由角数
    v0: float
    d: np.ndarray
    bnd_val: np.ndarray        # 钳位角（度）
    ne: int                    # 有效角数
    lo_m: float
    hi_m: float
    seed_strategy: str
    seed_param: str
    seed_m: float


class PWMProblem:
    """统一约束问题：SHE/CHM/降维共用同一残差接口 (x,m)->(F,J)。

    两个方法求解器都构造本对象，只是 Objective.kind 与残差不同。
    """

    def __init__(self, name, topo, method, N, states, v0, d,
                 objective: Objective, nf=None, bnd_val=None):
        self.name, self.topo, self.method = name, topo, method
        self.N = N
        self.states = list(states)
        self.v0 = float(v0)
        self.d = np.asarray(d, float)
        self.nf = int(nf if nf is not None else N)
        self.bnd_val = np.asarray([] if bnd_val is None else bnd_val, float)
        self.obj = objective
        self.kind = "chm" if objective.kind == "chm" else "she"
        lo, hi = _bounds(self.kind, self.nf)
        if self.kind == "chm":
            self.lo = np.r_[np.full(self.nf, 1e-9), -1e6]
            self.hi = np.r_[np.full(self.nf, HALF - 1e-9), 1e6]
        else:
            self.lo, self.hi = 1e-9, HALF - 1e-9

    def residual(self, x, m):
        if self.kind == "chm":
            return chm_res_jac(x[:, :self.nf], x[:, self.nf], m,
                               self.v0, self.d, self.obj.nmax, q=self.obj.q)
        elim = np.asarray(self.obj.elim[: max(self.nf - 1, 0)], float)
        return she_res_jac(x, m, self.v0, self.d, elim)

    def polish(self, ang_rad: np.ndarray, m: float, tol=1e-10):
        ang = np.sort(np.clip(np.asarray(ang_rad, float), 1e-9, HALF - 1e-9))
        if len(ang) != self.nf:
            return None
        x0 = np.r_[ang, 0.0][None, :] if self.kind == "chm" else ang[None, :]
        sol, _, ok = newton_batch(lambda x: self.residual(x, m), x0,
                                  tol=tol, max_iter=60, lo=self.lo, hi=self.hi)
        return sol[0] if ok[0] else None

    def seed_from_sync(self, K: int, m: float):
        """解析同步种子：m=0 端 90/K 规则网格 / 零宽成对结构。"""
        grid = np.linspace(HALF / K, HALF, K)
        if K >= self.nf:
            idx = np.linspace(0, K - 1, self.nf).round().astype(int)
            a = grid[np.clip(idx, 0, K - 1)]
        else:
            a = np.sort(np.resize(grid, self.nf))
        a = np.sort(np.clip(a, 1e-9, HALF - 1e-9))
        return self.polish(a, m)


def analytic_seeds(prob: PWMProblem, cfg: InitConfig, m=0.65):
    seen, out = [], []
    for K in range(1, cfg.sync_k_max + 1):
        x = prob.seed_from_sync(K, m)
        if x is None:
            continue
        ang = np.sort(x[:prob.nf])
        if np.any(ang <= 1e-7) or np.any(ang >= HALF - 1e-7):
            continue
        if any(len(s) == len(ang) and np.max(np.abs(ang - s)) < 1e-3 for s in seen):
            continue
        seen.append(ang)
        out.append((m, x, f"analytic_sync:K={K}", f"m={m:.2f}"))
        if len(out) >= cfg.analytic_cap:
            break
    return out


# ------------------------------------------------------------------ 表读取
def read_table(name: str):
    df = pd.read_csv(DATA_DIR / (name + ".csv"), encoding="utf-8-sig")
    ac = [c for c in df.columns if c.startswith("a")]
    sc = [c for c in df.columns if c.startswith("s")]
    A = df[ac].to_numpy(float)
    S = df[sc].to_numpy(int)
    mv = df["m"].to_numpy(float)
    method = "She" if "She" in name else "Chm"
    return df, ac, sc, A, S, mv, method


def read_objective_config():
    cfg = {}
    p = ROOT / "objective_config.csv"
    if p.exists():
        for r in csv.DictReader(p.open(encoding="utf-8-sig")):
            cfg[r["file"]] = r
    return cfg


def table_seed(prob: PWMProblem, A, S, mv, name, row):
    """表种子：单行仅一次性指定目标分支（不是逐行精修角度）。"""
    e = segment_edges(A[row])
    ang = np.deg2rad(e[1:-1])
    if len(ang) != prob.nf:
        return None
    vals = segment_states(A[row], S[row], e) - 1.0
    p = PWMProblem(name, prob.topo, prob.method, prob.N, list(S[row]),
                   float(vals[0]), np.diff(vals), prob.obj,
                   nf=prob.nf, bnd_val=prob.bnd_val)
    x = p.polish(ang, mv[row])
    if x is None:
        return None
    return (float(mv[row]), x, p, f"table_row:row={row}", f"m={mv[row]:.4f}")


def raw_bundle(name, obj_cfg, cfg=None):
    """读取表 + 构造目标/初值配置 + 名义问题。两个求解器的公共入口。"""
    df, ac, sc, A, S, mv, method = read_table(name)
    N = len(ac)
    topo = "L2" if name.startswith("L2") else "L3"
    kind = "she" if method.lower().startswith("she") else "chm"
    cfg = cfg or init_config_for(N, kind, topo)
    obj = build_objective(name, method, N, (obj_cfg or {}).get(name, {}))
    v0, d = pattern_states(S[0])
    prob = PWMProblem(name, topo, method, N, list(S[0]), v0, d, obj)
    return dict(name=name, N=N, topo=topo, method=method, cfg=cfg, obj=obj,
                mv=mv, A=A, S=S, prob=prob, branches=[])


def pattern_states(states):
    from core import pattern_from_states
    return pattern_from_states(list(states))


# ------------------------------------------------------------------ 评估与溯源
def row_err(pa_deg: np.ndarray, ta_deg: np.ndarray) -> float:
    """角度匹配误差，触界等价（<1°/0°、>89°/90° 视为同）。"""
    if len(pa_deg) != len(ta_deg):
        return float("inf")
    pa, ta = np.sort(pa_deg), np.sort(ta_deg)
    de = np.abs(pa - ta)
    bndm = ((ta < 1.0) & (pa < 1.0)) | ((ta > 89.0) & (pa > 89.0))
    de = de.copy()
    de[bndm] = 0.0
    return float(de.max())


def evaluate(bundle):
    """所有分支对全部表行逐一评估，取每行最小误差分支。"""
    mv, A, branches = bundle["mv"], bundle["A"], bundle["branches"]
    tabdeg = [segment_edges(A[i])[1:-1] for i in range(len(mv))]
    errs = np.full(len(mv), np.inf)
    best_b = np.full(len(mv), -1, int)
    sol = {}
    cache = []
    for b in branches:
        pm = np.array([p[0] for p in b.path])
        pa = np.rad2deg(np.array([p[1][:b.nf] for p in b.path]))
        cache.append((pm, pa))
    for i, m in enumerate(mv):
        ta = tabdeg[i]
        for bi, (b, (pm, pa)) in enumerate(zip(branches, cache)):
            if m < b.lo_m - 1e-6 or m > b.hi_m + 1e-6:
                continue
            if m < pm.min() - 1e-6 or m > pm.max() + 1e-6:
                continue
            af = pa[0] if len(pm) == 1 else np.array(
                [np.interp(m, pm, pa[:, j]) for j in range(b.nf)])
            full = np.r_[af, b.bnd_val]
            er = row_err(full, ta)
            if er < errs[i]:
                errs[i], best_b[i] = er, bi
                sol[float(m)] = np.deg2rad(np.sort(full))
    return sol, errs, best_b, tabdeg


def provenance_rows(bundle, errs, best_b, tabdeg):
    """逐行溯源：每个解用了什么初值、什么目标函数。"""
    mv, branches, obj = bundle["mv"], bundle["branches"], bundle["obj"]
    rows = []
    for i, m in enumerate(mv):
        b = branches[best_b[i]] if best_b[i] >= 0 else None
        rows.append(dict(
            file=bundle["name"], m=float(m), row=i,
            covered=int(errs[i] < COV_TOL),
            err_deg=round(float(errs[i]), 6) if np.isfinite(errs[i]) else "inf",
            N=bundle["N"], topo=bundle["topo"], method=bundle["method"],
            effective_angles=len(tabdeg[i]),
            objective_kind=obj.kind, objective=obj.describe(), objective_source=obj.source,
            q=obj.q if obj.kind == "chm" else "",
            nmax=obj.nmax if obj.kind == "chm" else "",
            harmonic_set=obj.harmonic_set if obj.kind == "chm" else "",
            elimination_set=",".join(map(str, obj.elim)) if obj.kind == "she" else "",
            seed_strategy=b.seed_strategy if b else "",
            seed_param=b.seed_param if b else "",
            seed_m=round(float(b.seed_m), 5) if b else "",
            active_angles=len(b.bnd_val) if b else 0,
            branch_lo_m=round(float(b.lo_m), 5) if b else "",
            branch_hi_m=round(float(b.hi_m), 5) if b else "",
            init_config=bundle["cfg"].label(),
        ))
    return rows


def finalize(bundle, sol, errs, best_b, tabdeg, t0):
    """统一收尾：溯源 + 汇总 + 保存。供两个求解器调用。"""
    prov = provenance_rows(bundle, errs, best_b, tabdeg)
    cov = float(np.mean(errs < COV_TOL))
    summary = dict(file=bundle["name"], N=bundle["N"], method=bundle["method"],
                   objective=bundle["obj"].describe(), init_config=bundle["cfg"].label(),
                   n_branches=len(bundle["branches"]), coverage=round(cov, 4),
                   covered_rows=int(np.sum(errs < COV_TOL)), rows=len(errs),
                   secs=round(time.time() - t0, 1))
    return summary, prov


def save_solution(name, sol, errs, prov, out_dir: Path):
    out_dir.mkdir(exist_ok=True, parents=True)
    ms = np.array(sorted(sol))
    lens = set(len(sol[m]) for m in ms)
    if len(lens) <= 1:
        aa = np.array([np.sort(sol[m]) / DEG for m in ms]) if ms.size else np.zeros((0, 0))
        np.savez_compressed(out_dir / f"{name}.npz", m=ms, angles_deg=aa)
    else:
        kw = {"m": ms}
        for L in sorted(lens):
            mm = np.array([m for m in ms if len(sol[m]) == L])
            aa = np.array([np.sort(sol[m]) / DEG for m in mm])
            kw[f"angles_deg_N{L}"] = aa
            kw[f"m_N{L}"] = mm
        np.savez_compressed(out_dir / f"{name}.npz", **kw)
    np.save(out_dir / f"{name}_err.npy", errs)
    pd.DataFrame(prov).to_csv(out_dir / f"{name}_provenance.csv", index=False,
                              encoding="utf-8-sig")

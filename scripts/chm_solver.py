# -*- coding: utf-8 -*-
"""CHMPWM 专用正向求解器。

方程（KKT，N+1 维）：  b1 = m,  ∂J/∂α_j = λ ∂b1/∂α_j
目标 J = Σ_(n≥5,3∤n) (b_n/n^q)^2，q≈2（电流谐波），nmax≈801。
初值：解析同步种子 + 表种子 + active-set 分段（钳位角固定、自由角降维 KKT）。
"""
from __future__ import annotations

import argparse
import json
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np
import pandas as pd

import solver_base as sb
from explore_data import segment_edges, segment_states
from pwm_lib import trace_branch

OUT = sb.ROOT / "out" / "chm"
_OBJ_CFG = None


def _active_segments(bundle):
    """按有效角数 Ne 的连续变化切段（数学不连续 = 脉冲合并/新生），
    段内主动集识别：钳位角固定，自由角降维 KKT 追踪。"""
    name, prob, C = bundle["name"], bundle["prob"], bundle["cfg"]
    A, S, mv = bundle["A"], bundle["S"], bundle["mv"]
    branches = bundle["branches"]
    ne = np.array([len(segment_edges(A[i])) - 2 for i in range(len(mv))])
    chg = np.where(np.diff(ne) != 0)[0] + 1
    bounds = [0] + list(chg) + [len(mv)]
    for si in range(len(bounds) - 1):
        s0, s1 = bounds[si], bounds[si + 1]
        n_seed = max(1, min(C.max_seg_seed, (s1 - s0) // 80))
        fracs = np.linspace(0.1, 0.9, n_seed) if n_seed > 1 else [0.5]
        for frac in fracs:
            i = s0 + int((s1 - 1 - s0) * frac)
            e = segment_edges(A[i])
            deg = e[1:-1]
            ang = np.deg2rad(deg)
            vals = segment_states(A[i], S[i], e) - 1.0
            bnd = (deg < 1.0) | (deg > 89.0)
            free = ~bnd
            nf = int(free.sum())
            if nf < 2:
                continue
            e2 = np.unique(np.round(np.r_[0.0, deg[free], 90.0], 12))
            vals2 = segment_states(A[i], S[i], e2) - 1.0
            rp = sb.PWMProblem(name, prob.topo, prob.method, prob.N, prob.states,
                               float(vals2[0]), np.diff(vals2), prob.obj,
                               nf=nf, bnd_val=np.sort(deg[bnd]))
            x = rp.polish(ang[free], mv[i])
            if x is None:
                continue
            path = trace_branch(mv[i], x, rp.residual, "chm", nf,
                                m_lo=mv[s0], m_hi=mv[s1 - 1], step=C.step)
            if len(path) < 2:
                continue
            branches.append(sb.Branch(path, nf, rp.v0, rp.d, rp.bnd_val, int(ne[i]),
                                      mv[s0], mv[s1 - 1],
                                      f"activeset:seg={si}/Ne={int(ne[i])}",
                                      f"row={i},nf={nf},frac={frac:.2f}", mv[i]))


def solve_table(name, cfg=None):
    t0 = time.time()
    obj_cfg = _OBJ_CFG if _OBJ_CFG is not None else sb.read_objective_config()
    bundle = sb.raw_bundle(name, obj_cfg, cfg=cfg)
    prob, C = bundle["prob"], bundle["cfg"]
    A, S, mv = bundle["A"], bundle["S"], bundle["mv"]
    branches = bundle["branches"]

    if C.use_analytic:
        for m0, x, ss, sp in sb.analytic_seeds(prob, C):
            path = trace_branch(m0, x, prob.residual, "chm", prob.nf,
                                m_lo=sb.M_LO, m_hi=sb.M_HI, step=C.step)
            if len(path) >= 10:
                branches.append(sb.Branch(path, prob.nf, prob.v0, prob.d, prob.bnd_val,
                                          prob.nf, path[0][0], path[-1][0], ss, sp, m0))
    if C.use_table:
        seen = []
        for ms in C.table_ms:
            row = int(np.argmin(np.abs(mv - ms)))
            sd = sb.table_seed(prob, A, S, mv, name, row)
            if sd is None:
                continue
            m0, x, tp, ss, sp = sd
            key = np.sort(x[:tp.nf])
            if any(len(k) == len(key) and np.max(np.abs(key - k)) < 1e-4 for k in seen):
                continue
            seen.append(key)
            path = trace_branch(m0, x, tp.residual, "chm", tp.nf,
                                m_lo=sb.M_LO, m_hi=sb.M_HI, step=C.step)
            if len(path) >= 10:
                branches.append(sb.Branch(path, tp.nf, tp.v0, tp.d, tp.bnd_val,
                                          tp.nf, path[0][0], path[-1][0], ss, sp, m0))
    if C.active_set:
        _active_segments(bundle)

    sol, errs, best_b, tabdeg = sb.evaluate(bundle)
    summary, prov = sb.finalize(bundle, sol, errs, best_b, tabdeg, t0)
    return summary, sol, errs, prov, bundle


def run(name, cfg=None, save=True):
    s, sol, errs, prov, bundle = solve_table(name, cfg=cfg)
    if save:
        sb.save_solution(name, sol, errs, prov, OUT)
    return s


def solve_free(topo, N, states, q=2.0, nmax=801, m_list=None, init=None,
               sync_k_max=None):
    """纯正向求解：给定拓扑/角数/电平模式/q/nmax 算角度，不读表。返回 {m: angles_rad}。"""
    m_list = np.asarray(m_list if m_list is not None else np.arange(0.02, 1.201, 0.02), float)
    obj = sb.Objective(kind="chm", q=q, nmax=nmax,
                       formula=f"CHM: min J=Sum (b_n/n^{q:.3f})^2 s.t. b1=m, nmax={nmax}",
                       source="user input")
    C = init or sb.init_config_for(N, "chm", topo)
    if sync_k_max is not None:
        from dataclasses import replace
        C = replace(C, sync_k_max=sync_k_max, use_table=False)
    v0, d = sb.pattern_states(states)
    prob = sb.PWMProblem("free", topo, "Chm", N, states, v0, d, obj)
    out = {}
    for m0, x, ss, sp in sb.analytic_seeds(prob, C, m=0.65):
        path = trace_branch(m0, x, prob.residual, "chm", prob.nf,
                            m_lo=sb.M_LO, m_hi=sb.M_HI, step=C.step)
        pm = np.array([p[0] for p in path])
        pa = np.array([p[1][:prob.nf] for p in path])
        for m in m_list:
            if m in out or m < pm.min() or m > pm.max():
                continue
            out[float(m)] = np.array([np.interp(m, pm, pa[:, j]) for j in range(prob.nf)])
    return out


def _wrap(name):
    try:
        return run(name, save=True)
    except Exception as e:
        return {"file": name, "error": f"{type(e).__name__}: {e}"}


def main():
    global _OBJ_CFG
    ap = argparse.ArgumentParser(description="CHMPWM 正向求解器")
    ap.add_argument("--all", action="store_true", help="全部 CHM 表")
    ap.add_argument("--file", nargs="*", default=[])
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()

    _OBJ_CFG = sb.read_objective_config()
    met = pd.read_csv(sb.ROOT / "metrics_per_file.csv", encoding="utf-8-sig")
    if args.all:
        names = sorted(met.loc[met["file"].str.contains("Chm"), "file"].tolist())
    elif args.file:
        names = sorted(args.file)
    else:
        ap.error("需要 --all 或 --file")
    print(f"[CHMPWM] {len(names)} 表, workers={args.workers}", flush=True)

    results = []
    batch = max(1, args.workers * 2)
    if args.workers > 1 and len(names) > 1:
        for bi in range(0, len(names), batch):
            chunk = names[bi:bi + batch]
            with ProcessPoolExecutor(max_workers=args.workers) as ex:
                futs = {ex.submit(_wrap, n): n for n in chunk}
                for fu in as_completed(futs):
                    r = fu.result()
                    results.append(r)
                    print(json.dumps(r, ensure_ascii=False), flush=True)
    else:
        for n in names:
            r = _wrap(n)
            results.append(r)
            print(json.dumps(r, ensure_ascii=False), flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(results).to_csv(OUT / "solve_summary.csv", index=False, encoding="utf-8-sig")
    cov = [r["coverage"] for r in results if "coverage" in r]
    print(f"[完成] {len(results)} 表, 平均={np.mean(cov) if cov else 0:.4f}, "
          f"≥95%={sum(c >= 0.95 for c in cov)}", flush=True)


if __name__ == "__main__":
    main()

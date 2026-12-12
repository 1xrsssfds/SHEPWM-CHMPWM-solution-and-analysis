# -*- coding: utf-8 -*-
"""SHEPWM 专用正向求解器。

方程（N 个角 / N 个方程）：  b1 = m,  b_e = 0  (e 属于消谐集)
初值：解析同步种子（90/K 网格）+ 表种子（指定目标分支）；牛顿精修 → m 延拓。
消谐集可由目标配置覆盖（4 张例外表：消 7 次 / 无消谐 / 连带消去 5×奇次）。
"""
from __future__ import annotations

import argparse
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np
import pandas as pd

import solver_base as sb
from pwm_lib import trace_branch

OUT = sb.ROOT / "out" / "she"
_OBJ_CFG = None


def solve_table(name, cfg=None):
    """求解单张 SHE 表，返回 (summary, sol, errs, prov, bundle)。"""
    t0 = __import__("time").time()
    obj_cfg = _OBJ_CFG if _OBJ_CFG is not None else sb.read_objective_config()
    bundle = sb.raw_bundle(name, obj_cfg, cfg=cfg)
    prob, C = bundle["prob"], bundle["cfg"]
    A, S, mv = bundle["A"], bundle["S"], bundle["mv"]

    branches = bundle["branches"]
    # 路径 A：解析同步种子（纯方程驱动）
    if C.use_analytic:
        for m0, x, ss, sp in sb.analytic_seeds(prob, C):
            path = trace_branch(m0, x, prob.residual, "she", prob.nf,
                                m_lo=sb.M_LO, m_hi=sb.M_HI, step=C.step)
            if len(path) >= 10:
                branches.append(sb.Branch(path, prob.nf, prob.v0, prob.d, prob.bnd_val,
                                          prob.nf, path[0][0], path[-1][0], ss, sp, m0))
    # 路径 B：表种子（指定目标分支）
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
            path = trace_branch(m0, x, tp.residual, "she", tp.nf,
                                m_lo=sb.M_LO, m_hi=sb.M_HI, step=C.step)
            if len(path) >= 10:
                branches.append(sb.Branch(path, tp.nf, tp.v0, tp.d, tp.bnd_val,
                                          tp.nf, path[0][0], path[-1][0], ss, sp, m0))

    sol, errs, best_b, tabdeg = sb.evaluate(bundle)
    summary, prov = sb.finalize(bundle, sol, errs, best_b, tabdeg, t0)
    return summary, sol, errs, prov, bundle


def run(name, cfg=None, save=True):
    s, sol, errs, prov, bundle = solve_table(name, cfg=cfg)
    if save:
        sb.save_solution(name, sol, errs, prov, OUT)
    return s


# ------------------------------------------------------------------ 自由求解（无表）
def solve_free(topo, N, states, elim=None, m_list=None, init=None,
               sync_k_max=None, table_ms=None):
    """纯正向求解：给定拓扑/角数/电平模式/消谐集算出角度，不读任何表。

    init: InitConfig 或 None（自动生成）。
    m_list: 目标调制比数组；None 时用 0.02..1.20。
    返回 {m: angles_rad}。
    """
    m_list = np.asarray(m_list if m_list is not None else np.arange(0.02, 1.201, 0.02), float)
    obj = sb.Objective(kind="she", elim=list(elim) if elim else list(sb.family_elim(N)),
                       formula="SHE: b1=m, b_n=0 for n in {" +
                               ",".join(map(str, elim or sb.family_elim(N))) + "}",
                       source="user input")
    C = init or sb.init_config_for(N, "she", topo)
    if sync_k_max is not None:
        from dataclasses import replace
        C = replace(C, sync_k_max=sync_k_max)
    if table_ms is not None:
        from dataclasses import replace
        C = replace(C, use_table=False)
    v0, d = sb.pattern_states(states)
    prob = sb.PWMProblem("free", topo, "She", N, states, v0, d, obj)
    out = {}
    seeds = sb.analytic_seeds(prob, C, m=0.65)
    # SHE 高 N 的解析同步种子常不收敛；补充多起点牛顿枚举（纯方程驱动）。
    # 在多个 m 点枚举并去重，提高窄吸引域分支的捕获率。
    if len(seeds) < 3:
        from pwm_lib import enumerate_roots
        seen = [np.sort(s[1][:prob.nf]) for s in seeds]
        for em in (0.35, 0.65, 0.95):
            for seed in (0, 1, 2):
                roots = enumerate_roots(em, prob.residual, "she", prob.nf,
                                        n_starts=800, seed=seed)
                for r in roots:
                    key = np.sort(r[:prob.nf])
                    if any(len(k) == len(key) and np.max(np.abs(key - k)) < 1e-3
                           for k in seen):
                        continue
                    seen.append(key)
                    seeds.append((em, r, "multistart_lhs", f"m={em:.2f},seed={seed}"))
                if len(seeds) >= C.analytic_cap:
                    break
            if len(seeds) >= C.analytic_cap:
                break
    # 种子精修后沿 m 延拓，逐个 m 插值取解
    for m0, x, ss, sp in seeds:
        path = trace_branch(m0, x, prob.residual, "she", prob.nf,
                            m_lo=sb.M_LO, m_hi=sb.M_HI, step=C.step)
        pm = np.array([p[0] for p in path])
        pa = np.array([p[1][:prob.nf] for p in path])
        for m in m_list:
            if m in out or m < pm.min() or m > pm.max():
                continue
            out[float(m)] = np.array([np.interp(m, pm, pa[:, j]) for j in range(prob.nf)])
    return out


# ------------------------------------------------------------------ 并行批量
def _wrap(name):
    try:
        return run(name, save=True)
    except Exception as e:
        return {"file": name, "error": f"{type(e).__name__}: {e}"}


def main():
    global _OBJ_CFG
    ap = argparse.ArgumentParser(description="SHEPWM 正向求解器")
    ap.add_argument("--all", action="store_true", help="全部 SHE 表")
    ap.add_argument("--file", nargs="*", default=[])
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()

    _OBJ_CFG = sb.read_objective_config()
    met = pd.read_csv(sb.ROOT / "metrics_per_file.csv", encoding="utf-8-sig")
    if args.all:
        names = sorted(met.loc[met["file"].str.contains("She"), "file"].tolist())
    elif args.file:
        names = sorted(args.file)
    else:
        ap.error("需要 --all 或 --file")
    print(f"[SHEPWM] {len(names)} 表, workers={args.workers}", flush=True)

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

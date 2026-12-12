# -*- coding: utf-8 -*-
"""开关角解集的枚举、连续延拓与表格读写。

两类问题的统一接口
    SHEPWM : F(α;m) = [b1-m, b_e1, ..., b_e(N-1)]        （N 个方程、N 个未知量）
    CHMPWM : KKT 系统 [b1-m ; ∂J/∂α_j - λ∂b1/∂α_j]        （N+1 个方程）

电平模式
    两电平 L2：电平在 {0,2} 间交替，两种起始（s0=2 或 s0=0）
    三电平 L3：电平在 {1,2} 间交替（表格中只出现该形式）
"""
from __future__ import annotations

import numpy as np

from core import (DEG, HALF, chm_res_jac, newton_batch, pattern_from_states,
                  she_res_jac)

N3_ALL = [n for n in range(5, 400, 2) if n % 3]        # 非三倍次奇次谐波表


def family_elim(N):
    """SHEPWM 标准消谐集：最低的 N-1 个非三倍次奇次谐波 (5,7,11,...)。"""
    return tuple(N3_ALL[: max(N - 1, 0)])


def make_pattern(topo, start, N):
    """构造 N+1 个电平（交替）。topo='L2' → {start, 2-start}；'L3' → {1,2}。"""
    if topo == "L3":
        a, b = 1, 2
    else:
        a, b = (2, 0) if start == 2 else (0, 2)
    return [a if i % 2 == 0 else b for i in range(N + 1)]


def residual_factory(method, N, states, elim=None, nmax=201):
    v0, d = pattern_from_states(states)
    if str(method).upper().startswith("SHE"):
        e = np.array(elim if elim is not None else family_elim(N))
        return (lambda x, m: she_res_jac(x, m, v0, d, e)), "she"
    return (lambda x, m: chm_res_jac(x[:, :N], x[:, N], m, v0, d, nmax)), "chm"


def _bounds(kind, N):
    if kind == "chm":
        return np.r_[np.full(N, 1e-6), -1e4], np.r_[np.full(N, HALF - 1e-6), 1e4]
    return 1e-6, HALF - 1e-6


def cluster(sol, N, tol=2e-5):
    """按角度（度）聚类去重，tol 单位：度。"""
    if len(sol) == 0:
        return sol
    ang = np.round(np.sort(sol[:, :N], axis=1) / DEG / tol).astype(np.int64)
    _, idx = np.unique(ang, axis=0, return_index=True)
    return sol[np.sort(idx)]


def enumerate_roots(m, rj, kind, N, n_starts=1200, seed=0, tol=1e-10):
    """多起点（拉丁超立方）牛顿，枚举 m 处的全部非退化解。"""
    rng = np.random.default_rng(seed)
    u = np.empty((n_starts, N))
    for j in range(N):
        u[:, j] = (rng.permutation(n_starts) + rng.random(n_starts)) / n_starts
    x0a = np.sort(u * 90.0, axis=1) * DEG
    lo, hi = _bounds(kind, N)
    if kind == "chm":
        x0 = np.concatenate([x0a, np.zeros((n_starts, 1))], axis=1)
    else:
        x0 = x0a
    sol, nf, ok = newton_batch(lambda x: rj(x, m), x0, tol=tol, max_iter=60, lo=lo, hi=hi)
    sol = sol[ok]
    if len(sol) == 0:
        return sol
    ang = np.sort(sol[:, :N], axis=1)
    keep = np.all(ang > 2e-6, axis=1) & np.all(ang < HALF - 2e-6, axis=1)
    if N > 1:
        keep &= np.all(np.diff(ang, axis=1) > 2e-6, axis=1)
    return cluster(sol[keep], N)


def trace_branch(m0, x0, rj, kind, N, m_lo=0.0, m_hi=1.30, step=0.002, tol=1e-10):
    """从 (m0,x0) 沿 m 双向延拓，返回 [(m, x), ...]（按 m 升序）。"""
    lo, hi = _bounds(kind, N)
    path = [(float(m0), np.asarray(x0, float).copy())]
    for direction in (1.0, -1.0):
        m = float(m0)
        x = np.asarray(x0, float).copy()
        while True:
            m_new = m + direction * step
            if m_new < m_lo - 1e-12 or m_new > m_hi + 1e-12:
                break
            sol, nf, ok = newton_batch(lambda z: rj(z, m_new),
                                       x[None, :], tol=tol, max_iter=30, lo=lo, hi=hi)
            if not ok[0]:
                # 半步再试一次
                m_new2 = m + direction * step * 0.5
                sol, nf, ok = newton_batch(lambda z: rj(z, m_new2),
                                           x[None, :], tol=tol, max_iter=30, lo=lo, hi=hi)
                if not ok[0]:
                    break
                m_new = m_new2
            x = sol[0]
            m = m_new
            path.append((m, x.copy()))
    path.sort(key=lambda p: p[0])
    return path


def refine_at(path, m_list, rj, kind, N, tol=1e-11):
    """把路径上的解精确拉到目标 m 网格点（就近取初值，牛顿收两次）。"""
    lo, hi = _bounds(kind, N)
    pm = np.array([p[0] for p in path])
    out = {}
    for m in np.asarray(m_list, float):
        k = int(np.argmin(np.abs(pm - m)))
        sol, nf, ok = newton_batch(lambda z: rj(z, m), path[k][1][None, :],
                                   tol=tol, max_iter=40, lo=lo, hi=hi)
        if ok[0]:
            out[float(m)] = sol[0]
    return out


def solve_family(topo, method, N, n_starts=600, nmax=201, m_lo=0.03, m_hi=1.279,
                 coarse=None, grid=None, verbose=True):
    """一个族的完整求解：多起点枚举 → 逐种子延拓 → 轨迹去重 → 细网格精化。

    返回 [{"start":电平模式, "states":[...], "m":ndarray, "angles":ndarray}, ...]
    """
    from core import DEG as _D
    coarse = coarse or list(np.linspace(m_lo + 0.07, min(m_hi, 1.2), 8))
    grid = np.asarray(grid if grid is not None else np.round(np.arange(m_lo, m_hi + 5e-4, 0.001), 6))
    starts = [2, 0] if topo == "L2" else [1]
    out = []
    for st in starts:
        states = make_pattern(topo, st, N)
        rj, kind = residual_factory(method, N, states, nmax=nmax)
        seeds = []
        for m in coarse:
            for s in enumerate_roots(m, rj, kind, N, n_starts=n_starts, seed=int(m * 977) + st):
                seeds.append((float(m), s))
        if verbose:
            print(f"  起始电平 {states[0]}: 枚举得到 {len(seeds)} 个解点", flush=True)
        paths = []
        for m, s in seeds:
            p = trace_branch(m, s, rj, kind, N, m_lo=max(m_lo, 0.02), m_hi=m_hi, step=0.002)
            if len(p) > 5:
                paths.append(p)
        kept = []
        ref_ms = np.array([0.20, 0.35, 0.50, 0.65, 0.80, 0.95, 1.10, 1.20])
        sigs = []
        for p in sorted(paths, key=lambda q: -len(q)):
            ms_p = np.array([q[0] for q in p])
            use = ref_ms[(ref_ms >= ms_p[0]) & (ref_ms <= ms_p[-1])]
            if len(use) == 0:
                use = np.array([ms_p[len(ms_p) // 2]])
            got = refine_at(p, use, rj, kind, N)
            sig = [np.sort(got[m][:N]) for m in use if m in got]
            if len(sig) < max(1, len(use) // 2):
                continue
            dup = False
            for old in sigs:
                common = min(len(sig), len(old))
                if common >= 2 and all(np.max(np.abs(sig[i] - old[i])) < 1e-6
                                       for i in range(common)):
                    dup = True
                    break
            if not dup:
                sigs.append(sig)
                kept.append(p)
        if verbose:
            print(f"  起始电平 {states[0]}: 去重后 {len(kept)} 条分支", flush=True)
        for k, p in enumerate(kept):
            g = grid[(grid >= p[0][0] - 1e-9) & (grid <= p[-1][0] + 1e-9)]
            sols = refine_at(p, g, rj, kind, N)
            if len(sols) < 5:
                continue
            ms = np.array(sorted(sols))
            A = np.array([np.sort(sols[m][:N]) / _D for m in ms])
            out.append({"start": st, "states": states, "m": ms, "angles": A})
    return out

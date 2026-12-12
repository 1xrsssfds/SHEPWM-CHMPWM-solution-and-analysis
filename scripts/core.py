# -*- coding: utf-8 -*-
"""SHEPWM / CHMPWM 开关角求解核心库。

数学模型（与 D:/output 表格约定一致，已用 341 个文件反推验证）
--------------------------------------------------------------
* 单相桥臂电平 s ∈ {0,1,2}，以直流中点为参量 v = s-1 ∈ {-1,0,1}；
* 四分之一波偶对称 u(π-θ)=u(θ)，半波奇对称 u(π+θ)=-u(π-θ)；
* CSV 的 a1..aN 为 [0,90°] 内开关角，s0..sN 为各区间电平；
* 相电压 v_a = (2 s_a - s_b - s_c)/3 · Vdc/2，线电压 v_ab = (s_a - s_b)·Vdc/2；
* 三相对称 ⇒ 相电压的非三倍次谐波与桥臂谐波相同，三倍次在相/线电压中为零。

谐波解析式（四分之一波对称 ⇒ 只含奇次正弦项）
    b_n = (4/π)/n · [ v0 + Σ_{i=1..N} d_i cos(n α_i) ],   d_i = v_i - v_{i-1}
调制比（与表格一致）
    m = b_1 = 相电压基波峰值 / (Vdc/2)；六步方波极限 4/π ≈ 1.27324

开关角交叉（表格中 a_i > a_{i+1} 确实出现）时，物理波形等价于
「角度排序、电平次序不变」；由于 d_i 在相邻电平间严格交替，b_n 对角度
是置换对称的，因此内部一律先排序。
"""
from __future__ import annotations

import numpy as np

PI = np.pi
DEG = PI / 180.0
HALF = PI / 2.0
FOUR_OVER_PI = 4.0 / PI


# ---------------------------------------------------------------- 波形与谐波
def pattern_from_states(states):
    """返回 (v0, d)。v = state-1，d_i = v_i - v_{i-1}（i=1..N）。"""
    v = np.asarray(states, dtype=float) - 1.0
    return float(v[0]), np.diff(v)


def harmonics(angles_rad, v0, d, orders):
    """批量计算 b_n。angles_rad: (B,N)；orders: (M,)；返回 (B,M)。"""
    angles_rad = np.sort(np.atleast_2d(np.asarray(angles_rad, float)), axis=1)
    orders = np.asarray(orders, dtype=float)
    C = np.cos(angles_rad[:, None, :] * orders[None, :, None])   # B,M,N
    s = v0 + np.einsum("bmn,n->bm", C, d)
    return s * (FOUR_OVER_PI / orders[None, :])


def harmonics_one(angles_rad, v0, d, orders):
    return harmonics(np.asarray(angles_rad, float)[None, :], v0, d, orders)[0]


def chm_weight(orders):
    """CHM 权重：1/n²，n≥5 且非 3 的倍数（三倍次不出现在相/线电压）。"""
    orders = np.asarray(orders, dtype=int)
    w = np.zeros(len(orders))
    ok = (orders % 3 != 0) & (orders >= 5)
    w[ok] = 1.0 / orders[ok] ** 2
    return w


def chm_orders(nmax):
    return np.array([n for n in range(5, int(nmax) + 1, 2) if n % 3], dtype=int)


# ---------------------------------------------------------------- 残差与雅可比
def she_res_jac(angles, m, v0, d, elim):
    """SHEPWM：F = [b1-m, b_e...]；angles: (B,N) (弧度)。"""
    angles = np.sort(angles, axis=1)
    orders = np.r_[1, np.asarray(elim, dtype=float)].astype(float)
    C = np.cos(angles[:, None, :] * orders[None, :, None])
    b = (FOUR_OVER_PI / orders[None, :]) * (v0 + np.einsum("bmn,n->bm", C, d))
    F = b.copy()
    F[:, 0] -= m
    S = np.sin(angles[:, None, :] * orders[None, :, None])
    Jac = -(FOUR_OVER_PI) * d[None, None, :] * S      # B,M,N
    return F, Jac                                      # B,Neq,Nvar


def chm_res_jac(angles, lam, m, v0, d, nmax, q=2):
    """CHMPWM 的 KKT 系统：未知量 x=[α(N), λ]。

    F = [ b1 - m,
          -(8/π)·S_j + λ·(4/π)·sin(a_j) ]  (j=1..N)，S_j = Σ_n (b_n/n^q)·sin(n a_j)

    q=2 对应目标 J=Σ(b_n/n)²（电流 THD / CHM）；q=0 为电压 THD；
    q>2 为更强的高次抑制（转矩脉动类指标）。默认 q=2 与表格一致。
    """
    angles = np.sort(angles, axis=1)
    B, N = angles.shape
    orders = chm_orders(nmax)
    w = 1.0 / orders.astype(float) ** q

    SA = np.sin(angles[:, None, :] * orders[None, :, None])         # B,M,N
    b = (FOUR_OVER_PI / orders[None, :]) * (
        v0 + np.einsum("bmn,n->bm", np.cos(angles[:, None, :] * orders[None, :, None]), d))
    Sj = np.einsum("bm,bmn->bn", b * w[None, :], SA)
    Tj = np.einsum("bm,bmn->bn", b * w[None, :] * orders[None, :],
                  np.cos(angles[:, None, :] * orders[None, :, None]))

    b1 = FOUR_OVER_PI * (v0 + np.einsum("bn,n->b", np.cos(angles), d))
    F1 = b1 - m
    F2 = -(8.0 / PI) * Sj + lam[:, None] * (4.0 / PI) * np.sin(angles)
    F = np.concatenate([F1[:, None], F2], axis=1)

    G = np.einsum("bmn,bmk,m->bnk", SA, SA, w)
    Jac = np.zeros((B, N + 1, N + 1))
    Jac[:, 1:, :N] = (32.0 / PI**2) * G * d[None, None, :]
    diag2 = -(8.0 / PI) * Tj + lam[:, None] * (4.0 / PI) * np.cos(angles)
    Jac[:, 1:, :N] += diag2[:, :, None] * np.eye(N)[None, :, :]
    Jac[:, 1:, N] = (4.0 / PI) * np.sin(angles)
    Jac[:, 0, :N] = -(FOUR_OVER_PI) * d[None, :] * np.sin(angles)
    return F, Jac


# ---------------------------------------------------------------- 牛顿迭代
def newton_batch(res_jac, x0, tol=1e-12, max_iter=80, lo=1e-7, hi=HALF - 1e-7):
    """批量阻尼牛顿（带回溯线搜索）。返回 (x, 残差范数, 是否收敛)。

    lo/hi 可为标量或与 x 同形状的数组（例如 KKT 系统中的 λ 分量不设界）。
    """
    x = np.array(x0, dtype=float, copy=True)
    lo = np.broadcast_to(np.asarray(lo, float), (x.shape[1],))
    hi = np.broadcast_to(np.asarray(hi, float), (x.shape[1],))
    F, J = res_jac(x)
    nf = np.linalg.norm(F, axis=1)
    K = x.shape[1]
    for _ in range(max_iter):
        active = nf > tol
        if not np.any(active):
            break
        idx = np.where(active)[0]
        dx = np.empty((len(idx), K))
        for t, i in enumerate(idx):
            try:
                dx[t] = np.linalg.solve(J[i], -F[i])
            except np.linalg.LinAlgError:
                dx[t] = np.linalg.lstsq(J[i], -F[i], rcond=None)[0]
        step = np.ones(len(idx))
        x_new = np.clip(x[idx] + dx, lo, hi)
        Fn, Jn = res_jac(x_new)
        nn = np.linalg.norm(Fn, axis=1)
        for _ls in range(8):
            bad = nn > nf[idx] * (1.0 - 1e-4 * step)
            if not np.any(bad):
                break
            step[bad] *= 0.5
            if np.all(step[bad] < 1e-4):
                break
            xn = np.clip(x[idx][bad] + step[bad, None] * dx[bad], lo, hi)
            fb, jb = res_jac(xn)
            x_new[bad] = xn
            Fn[bad] = fb
            Jn[bad] = jb
            nn[bad] = np.linalg.norm(fb, axis=1)
        x[idx], F[idx], J[idx], nf[idx] = x_new, Fn, Jn, nn
    return x, nf, nf < tol


# ---------------------------------------------------------------- 波形复原
def leg_states_on_grid(theta, angles_deg, states):
    """四分之一波偶对称 + 半波奇对称展开单桥臂状态（整周期）。"""
    th = np.mod(np.asarray(theta, float), 2 * PI)
    q = np.select([th <= HALF, th <= PI, th <= 1.5 * PI],
                  [th, PI - th, th - PI], default=2 * PI - th)
    q = np.clip(q, 0.0, HALF)
    idx = np.searchsorted(np.sort(np.deg2rad(np.asarray(angles_deg, float))), q, side="right")
    idx = np.clip(idx, 0, len(states) - 1)
    qs = np.asarray(states)[idx]
    return np.where(th >= PI, 2 - qs, qs).astype(int)


def reconstruct(theta, angles_deg, states):
    """三相桥臂 → 相电压/线电压（以 Vdc/2 归一化）。"""
    st = np.array([leg_states_on_grid(theta + off, angles_deg, states)
                   for off in (0.0, -2 * PI / 3, 2 * PI / 3)])
    v = st.astype(float) - 1.0
    va = (2 * v[0] - v[1] - v[2]) / 3.0
    vab = v[0] - v[1]
    return dict(states=st, va=va, vab=vab)


def wave_fourier(y, up_to=61):
    """等间距整周期采样的谐波峰值（n=1..up_to）。"""
    N = len(y)
    th = np.arange(N) * (2 * PI / N)
    ns = np.arange(1, up_to + 1)
    c = (y[None, :] @ np.exp(-1j * np.outer(ns, th)).T) / N
    return ns, 2 * np.abs(c[0])


def thd_of(y, nmax=61):
    ns, amp = wave_fourier(y, nmax)
    return float(np.sqrt(np.sum(amp[1:] ** 2)) / amp[0]) if amp[0] > 1e-12 else float("nan")

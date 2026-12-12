# -*- coding: utf-8 -*-
"""逆向分析 D:/output 中的开关角表：确认调制比定义、SHE 消谐集、CHM 目标函数。

约定（与 main.py 一致）：
  * CSV 列 a1..aN 为 0..90° 内的开关时刻，s0..sN 为各区间桥臂电平（0/1/2）。
  * 桥臂电平相对直流中点：v = state - 1 ∈ {-1,0,+1}。
  * 四分之一波偶对称 + 半波奇对称扩展（0<->2，1 不变）。
  * 相电压 v_a = (2 s_a - s_b - s_c)/3 * Vdc/2；线电压 v_ab = (s_a - s_b) * Vdc/2。
"""
from __future__ import annotations

import csv
import re
from pathlib import Path

import numpy as np

OUT = Path("D:/output")
DEG = np.pi / 180.0


def load(path: Path):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        rd = csv.DictReader(f)
        cols = rd.fieldnames
        acols = sorted([c for c in cols if re.fullmatch(r"a\d+", c)], key=lambda c: int(c[1:]))
        scols = sorted([c for c in cols if re.fullmatch(r"s\d+", c)], key=lambda c: int(c[1:]))
        m = np.array([], float)
        A, S = [], []
        ms = []
        for row in rd:
            ms.append(float(row["m"]))
            A.append([float(row[c]) for c in acols])
            S.append([int(round(float(row[c]))) for c in scols])
    return np.array(ms), np.array(A), np.array(S, dtype=int)


def segment_edges(angles_deg: np.ndarray) -> np.ndarray:
    a = np.sort(np.clip(angles_deg, 0.0, 90.0))
    e = np.r_[0.0, a, 90.0]
    # 去掉重复边界（退化为零宽脉冲的开关角）
    e = np.unique(np.round(e, 12))
    return e


def segment_states(angles_deg: np.ndarray, states: np.ndarray, edges: np.ndarray) -> np.ndarray:
    """按 searchsorted(right) 语义取各区间电平，支持开关角交叉（未排序）。"""
    mids = 0.5 * (edges[:-1] + edges[1:])
    idx = np.searchsorted(np.asarray(angles_deg) * DEG, mids * DEG, side="right")
    idx = np.clip(idx, 0, len(states) - 1)
    return states[idx]


def leg_harmonics(angles_deg, states, orders, centered=True):
    """返回桥臂（=相电压非三倍次）正弦分量 b_n，(4/pi) 归一化。"""
    edges = segment_edges(angles_deg)
    vals = segment_states(angles_deg, states, edges).astype(float)
    if centered:
        vals = vals - 1.0
    th = edges * DEG
    out = np.zeros(len(orders))
    for k, n in enumerate(orders):
        # ∫ sin(nθ) dθ = (cos(nθ1) - cos(nθ2))/n
        seg = (np.cos(n * th[:-1]) - np.cos(n * th[1:])) / n
        out[k] = 4.0 / np.pi * float(np.dot(vals, seg))
    return out


def chm_grad(angles_deg, states, orders, weights):
    """CHM 目标函数对每个开关角的偏导（去掉公共因子）。"""
    b = leg_harmonics(angles_deg, states, orders)
    vals = np.r_[states - 1].astype(float)
    g = np.zeros(len(angles_deg))
    for j, a in enumerate(angles_deg):
        d = vals[j] - vals[j + 1]  # v_{j-1} - v_j
        g[j] = d * float(np.sum(b * weights * np.sin(orders * a * DEG)))
    return g, b


def main():
    files = sorted(OUT.glob("L*She*.csv")) + sorted(OUT.glob("L*Chm*.csv"))
    print(f"共 {len(files)} 个文件")
    # 1) 校验 m 是否等于 b1（相电压峰值 / (Vdc/2)）
    print("\n[1] m 与基波 b1 的关系")
    for name in ["L2She3Default", "L2She11Default", "L3She1Default", "L3She11Default",
                 "L2Chm11Default", "L3Chm21Default"]:
        m, A, S = load(OUT / f"{name}.csv")
        err = []
        for i in range(0, len(m), max(1, len(m) // 8)):
            b1 = leg_harmonics(A[i], S[i], [1])[0]
            err.append((m[i], b1, b1 - m[i]))
        print(f"  {name}: " + "  ".join(f"m={e[0]:.3f}->b1={e[1]:.6f}(d={e[2]:+.1e})" for e in err[:6]))

    # 2) SHE 文件：哪些谐波为零
    print("\n[2] SHE 文件谐波残差（取中间调制比行）")
    orders = np.arange(3, 40, 2)
    for name in ["L2She3Default", "L2She5Default", "L2She7Default", "L2She11Default",
                 "L2She21Default", "L3She3Default", "L3She11Default", "L3She21Default"]:
        m, A, S = load(OUT / f"{name}.csv")
        i = len(m) // 2
        b = leg_harmonics(A[i], S[i], orders)
        txt = " ".join(f"{n}:{v:+.4f}" for n, v in zip(orders, b) if n % 3)
        print(f"  {name} m={m[i]:.3f} N={A.shape[1]}\n     {txt}")

    # 3) CHM 文件：检验梯度条件
    print("\n[3] CHM 梯度残差（不同目标函数假设）")
    for name in ["L2Chm5Default", "L2Chm11Default", "L3Chm11Default", "L3Chm21Default"]:
        m, A, S = load(OUT / f"{name}.csv")
        i = len(m) // 2
        res = {}
        for label, nset, w in [
            ("非三倍次 5..61 w=1/n^2", [n for n in range(5, 62, 2) if n % 3], None),
            ("非三倍次 5..61 w=1/n", [n for n in range(5, 62, 2) if n % 3], "inv"),
            ("全奇次 5..61 w=1/n^2", [n for n in range(5, 62, 2)], None),
            ("非三倍次 5..121 w=1/n^2", [n for n in range(5, 122, 2) if n % 3], None),
        ]:
            ns = np.array(nset)
            ww = 1.0 / ns**2 if w is None else 1.0 / ns
            g, b = chm_grad(A[i], S[i], ns, ww)
            res[label] = np.max(np.abs(g)) / max(1e-12, np.max(np.abs(b)))
        print(f"  {name} m={m[i]:.3f} N={A.shape[1]}: " +
              "  ".join(f"{k}={v:.2e}" for k, v in res.items()))


if __name__ == "__main__":
    main()

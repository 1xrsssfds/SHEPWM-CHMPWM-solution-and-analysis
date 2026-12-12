# -*- coding: utf-8 -*-
"""逐表分段与磁链轨迹分析（SHEPWM / CHMPWM）。

分析对象：D:/solutions_all/index.csv 中的全部解分支（含复现与表外）。
每条分支只在其真实有解的 m 区间内分析，不延拓、不插值。

分段判据（数学不连续）：相邻 m 行之间
  1) 任一开关角跳变 > JUMP_DEG；或
  2) 有效角数 Ne 改变；或
  3) 电平状态序列 s0..sN 改变。
连续变化的多段记录在同一张表、同一个汇总文件内，不拆分文件。

磁链轨迹：Clarke 变换得到 αβ 相电压，周期积分并消去积分常数（轨迹
几何中心）后得到磁链 locus。指标经正弦圆（roundness=1）与六步六边形
（roundness=cos30°≈0.866）标定。

输出（根目录 D:/solutions_all/，数据按子目录归类）：
  index.csv                   唯一索引（入口）
  solutions/{stem}.csv        每条解分支的开关角数据
  tables/{family}.md          按族汇总：族内对照表 + 每表结论与图片绝对路径引用
  figs_all/{stem}.png         逐表图（全部表）：每个开关角 alpha-m 轨迹 + 对应电平 + 磁链轨迹
  figs_vvvf/{stem}.png        同上，仅 VVVF 复现表
  analysis/analysis_segments.csv       逐表逐段明细（长表）
  analysis/analysis_flux.csv           逐表逐 m 采样点的磁链与谐波指标
  analysis/analysis_summary.csv        逐表汇总
  analysis/analysis_stats.json         全解集统计
  verification/verify_report.csv      逐解方程残差验证
  verification/completeness_audit.csv 完备性审计（--audit 时生成）

用法：
  python solution_analysis.py [--workers N] [--figures] [--audit]
"""
from __future__ import annotations

import argparse
import json
import os
import re
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

_NCPU = os.cpu_count() or 4
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np
import pandas as pd

from core import (DEG, FOUR_OVER_PI, PI, chm_orders, harmonics,
                  pattern_from_states, leg_states_on_grid,
                  she_res_jac, chm_res_jac, newton_batch)
from pwm_lib import (family_elim, enumerate_roots, trace_branch,
                     residual_factory, _bounds, make_pattern)

ROOT = Path(__file__).resolve().parent
OUT = Path(r"D:/solutions_all")
SOL = OUT / "solutions"
TABLES = OUT / "tables"
FIGS_ALL = OUT / "figs_all"        # 全部开关角表（VVVF 复现 + 表外拓展）
FIGS_VVVF = OUT / "figs_vvvf"      # 仅 VVVF 复现表
ANALYSIS = OUT / "analysis"        # 逐表分析数据（分段/磁链/汇总/统计）
VERIFY = OUT / "verification"      # 验证与完备性（残差/汇总/审计）

ORDERS_SHOW = (5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 35, 37, 41, 43, 47, 49)
NMAX = 801
JUMP_DEG = 3.0            # 角度阶跃判据（度）
BND_TOL = 1.0             # 触界容差（度）
MAX_FLUX_POINTS = 40      # 每表磁链采样点上限
FLUX_SAMPLES = 1440       # 每点磁链积分采样数（0.25°）


# ------------------------------------------------------------------ 工具
def _parse_obj(obj: str):
    s = str(obj)
    m_el = re.search(r"elim\s*=\s*\[(.*?)\]", s)
    if m_el:
        return dict(kind="she", elim=[int(x) for x in re.findall(r"\d+", m_el.group(1))])
    m_q = re.search(r"q=([0-9.]+)", s)
    m_n = re.search(r"nmax=(\d+)", s)
    return dict(kind="chm", q=float(m_q.group(1)) if m_q else 2.0,
                nmax=int(m_n.group(1)) if m_n else 801)


def _effective(angles_deg: np.ndarray, tol=BND_TOL):
    a = np.sort(np.asarray(angles_deg, float))
    inner = (a > tol) & (a < 90.0 - tol)
    if not np.any(inner):
        return 0
    b = a[inner]
    gaps = np.diff(np.r_[0.0, b, 90.0])
    return int(np.sum(gaps > tol))


def _harmonic_metrics(a_deg, states, m, kind, obj):
    v0, d = pattern_from_states(states)
    a = np.sort(np.asarray(a_deg, float)) * DEG
    orders = chm_orders(NMAX)
    b_all = harmonics(a[None, :], v0, d, orders)[0]
    b1 = FOUR_OVER_PI * (v0 + np.dot(np.cos(a), d))
    b_show = harmonics(a[None, :], v0, d, np.array(ORDERS_SHOW, float))[0]
    ratios = b_show / b1 if abs(b1) > 1e-9 else np.zeros_like(b_show)
    thd = float(np.sqrt(np.sum(b_all ** 2)) / abs(b1)) if abs(b1) > 1e-9 else float("nan")
    wthd = float(np.sqrt(np.sum((b_all / orders) ** 2)) / abs(b1)) if abs(b1) > 1e-9 else float("nan")
    out = dict(b1=float(b1), b1_err=float(abs(b1 - m)), thd=thd, wthd=wthd)
    for n, r in zip(ORDERS_SHOW, ratios):
        out[f"h{n}"] = float(r)
    if kind == "she":
        el = np.asarray(obj.get("elim") or family_elim(len(a)), float)
        F, _ = she_res_jac(a[None, :], m, v0, d, el)
        out["eq_res"] = float(np.linalg.norm(F))
        out["elim"] = ";".join(str(int(x)) for x in el)
    else:
        q, nmax = obj.get("q", 2.0), obj.get("nmax", NMAX)
        out["j_q"] = float(np.sum((b_all / orders.astype(float) ** q) ** 2))
        F0, _ = chm_res_jac(a[None, :], np.array([0.0]), m, v0, d, nmax, q=q)
        g = F0[0, 1:]
        h = (4.0 / PI) * np.sin(a)
        denom = float(np.dot(h, h))
        lam = -float(np.dot(g, h)) / denom if denom > 1e-12 else 0.0
        F, _ = chm_res_jac(a[None, :], np.array([lam]), m, v0, d, nmax, q=q)
        out["eq_res"] = float(np.linalg.norm(F))
        out["lambda"] = lam
        out["elim"] = ""
    out["ne"] = _effective(a / DEG)
    return out


def _flux_metrics(a_deg, states, n_sample=FLUX_SAMPLES):
    """磁链轨迹指标：圆度、纹波、面积、六扇区驻留、零矢量占比。

    Clarke: α=(2va-vb-vc)/3, β=(vb-vc)/√3；ψ=∫(α,β)dt 并消去积分常数。
    """
    th = np.linspace(0.0, 2 * PI, n_sample, endpoint=False)
    st = np.array([leg_states_on_grid(th + off, a_deg, states)
                   for off in (0.0, -2 * PI / 3, 2 * PI / 3)])
    v = st.astype(float) - 1.0
    va = (2 * v[0] - v[1] - v[2]) / 3.0
    vb = (2 * v[1] - v[2] - v[0]) / 3.0
    vc = (2 * v[2] - v[0] - v[1]) / 3.0
    alpha = (2 * va - vb - vc) / 3.0
    beta = (vb - vc) / np.sqrt(3.0)
    dt = th[1] - th[0]
    psa = np.cumsum(alpha) * dt / (2 * PI)
    psb = np.cumsum(beta) * dt / (2 * PI)
    psa -= psa.mean()
    psb -= psb.mean()
    r = np.hypot(psa, psb)
    rmean = float(r.mean())
    roundness = float(r.min() / r.max()) if r.max() > 1e-12 else float("nan")
    ripple = float((r.max() - r.min()) / rmean) if rmean > 1e-12 else float("nan")
    area = float(0.5 * np.abs(np.sum(psa * np.roll(psb, -1) - psb * np.roll(psa, -1))))
    sector = (np.floor(np.mod(np.arctan2(beta, alpha), 2 * PI) / (PI / 3.0)).astype(int)) % 6
    dwell = [float(np.mean(sector == k)) for k in range(6)]
    zero = float(np.mean(np.hypot(alpha, beta) < 1e-9))
    return dict(flux_rmean=rmean, flux_roundness=roundness, flux_ripple=ripple,
                flux_area=area, flux_sector_imb=float(max(dwell) - min(dwell)),
                zero_pct=zero, sector_min=min(dwell), sector_max=max(dwell))


def _flux_locus(a_deg, states, n_sample=FLUX_SAMPLES):
    """返回一周期磁链轨迹点 (psa, psb)，用于绘制磁链 locus。算法与 _flux_metrics 一致。"""
    th = np.linspace(0.0, 2 * PI, n_sample, endpoint=False)
    st = np.array([leg_states_on_grid(th + off, a_deg, states)
                   for off in (0.0, -2 * PI / 3, 2 * PI / 3)])
    v = st.astype(float) - 1.0
    va = (2 * v[0] - v[1] - v[2]) / 3.0
    vb = (2 * v[1] - v[2] - v[0]) / 3.0
    vc = (2 * v[2] - v[0] - v[1]) / 3.0
    alpha = (2 * va - vb - vc) / 3.0
    beta = (vb - vc) / np.sqrt(3.0)
    dt = th[1] - th[0]
    psa = np.cumsum(alpha) * dt / (2 * PI)
    psb = np.cumsum(beta) * dt / (2 * PI)
    psa = psa - psa.mean()
    psb = psb - psb.mean()
    return psa, psb


def _segments(mv, A, S):
    """按数学不连续切分 m 轴，返回 (分段列表, 各行的段号)。"""
    if len(mv) < 2:
        if len(mv) == 1:
            return [dict(m_lo=float(mv[0]), m_hi=float(mv[0]), rows=1,
                         a_lo=float(np.min(A)), a_hi=float(np.max(A)),
                         ne=int(_effective(A[0])), reason="single",
                         jump_max=0.0)], np.array([0])
        return [], np.array([], int)
    jumps = np.max(np.abs(np.diff(A, axis=0)), axis=1)
    ne = np.array([_effective(a) for a in A])
    st = np.array(["".join(map(str, s)) for s in S])
    cut_mask = (jumps > JUMP_DEG) | (np.diff(ne) != 0) | (st[1:] != st[:-1])
    cuts = np.where(cut_mask)[0] + 1
    bounds = np.r_[0, cuts, len(mv)]
    segs, seg_id = [], np.zeros(len(mv), int)
    for si, (lo, hi) in enumerate(zip(bounds[:-1], bounds[1:])):
        if hi - lo < 1:
            continue
        seg_id[lo:hi] = si
        aa = A[lo:hi]
        jj = jumps[lo:hi - 1] if hi - lo > 1 else np.array([0.0])
        if lo == 0:
            reason = "start"
        elif cut_mask[lo - 1]:
            reason = []
            if jumps[lo - 1] > JUMP_DEG:
                reason.append("angle_jump")
            if ne[lo] != ne[lo - 1]:
                reason.append("Ne_change")
            if st[lo] != st[lo - 1]:
                reason.append("state_change")
            reason = "+".join(reason)
        else:
            reason = "start"
        segs.append(dict(m_lo=float(mv[lo]), m_hi=float(mv[hi - 1]), rows=int(hi - lo),
                         a_lo=float(np.min(aa)), a_hi=float(np.max(aa)),
                         ne=int(ne[lo]), reason=reason,
                         jump_max=float(jj.max()) if len(jj) else 0.0))
    return segs, seg_id


def _flux_sampling(mv, seg_id):
    """在每条分支的有解 m 区间内均匀取采样点（含端点、段边界）。"""
    n = len(mv)
    if n == 0:
        return []
    if n <= MAX_FLUX_POINTS:
        return list(range(n))
    idx = set(np.linspace(0, n - 1, MAX_FLUX_POINTS).astype(int).tolist())
    for s in np.unique(seg_id):
        w = np.where(seg_id == s)[0]
        if len(w):
            idx.add(int(w[0])); idx.add(int(w[-1]))
    return sorted(idx)


# ------------------------------------------------------------------ 单表分析
def analyze_file(row):
    fname = row["file"]
    kind = "she" if row["method"] == "She" else "chm"
    obj = _parse_obj(row["objective"])
    d = pd.read_csv(SOL / fname, encoding="utf-8-sig")
    ac = [c for c in d if re.fullmatch(r"a\d+", c)]
    sc = [c for c in d if re.fullmatch(r"s\d+", c)]
    A = d[ac].to_numpy(float)
    S = d[sc].to_numpy(int)
    mv = d["m"].to_numpy(float)
    N = len(ac)
    states = S[0]
    segs, seg_id = _segments(mv, A, S)

    # 分段明细（长表）
    seg_rows = []
    for si, sg in enumerate(segs):
        seg_rows.append(dict(file=fname, family=row["family"], is_vvvf=row["is_vvvf"],
                             segment=si, N=N, **sg))

    # 磁链与谐波采样
    flux_rows = []
    for i in _flux_sampling(mv, seg_id):
        met = _harmonic_metrics(A[i], states, float(mv[i]), kind, obj)
        fm = _flux_metrics(A[i], states)
        flux_rows.append(dict(file=fname, family=row["family"],
                              is_vvvf=row["is_vvvf"], m=round(float(mv[i]), 4),
                              segment=int(seg_id[i]), m_lo=float(mv[0]), m_hi=float(mv[-1]),
                              thd=met["thd"], wthd=met["wthd"], eq_res=met["eq_res"],
                              ne=met["ne"], **fm))

    fd = pd.DataFrame(flux_rows)
    summary = dict(
        file=fname, vvvf_name=row.get("vvvf_name", ""), family=row["family"],
        topology=row["topology"], method=row["method"], N=N,
        is_vvvf=row["is_vvvf"], source=row["source"],
        reproduced_tables=row["reproduced_tables"],
        m_lo=float(mv.min()), m_hi=float(mv.max()), n_rows=len(mv),
        elim=(fd.get("elim", pd.Series(dtype=str)).iloc[0] if "elim" in fd else
              (";".join(map(str, obj.get("elim") or family_elim(N))) if kind == "she" else "")),
        q=obj.get("q", ""), nmax=obj.get("nmax", ""),
        n_segments=len(segs),
        n_jump_seg=sum(1 for s in segs if s["reason"] != "start"),
        jump_max=max([s["jump_max"] for s in segs], default=0.0),
        roundness_min=float(fd.flux_roundness.min()) if len(fd) else float("nan"),
        roundness_max=float(fd.flux_roundness.max()) if len(fd) else float("nan"),
        ripple_min=float(fd.flux_ripple.min()) if len(fd) else float("nan"),
        ripple_max=float(fd.flux_ripple.max()) if len(fd) else float("nan"),
        thd_min=float(fd.thd.min()) if len(fd) else float("nan"),
        thd_max=float(fd.thd.max()) if len(fd) else float("nan"),
        wthd_min=float(fd.wthd.min()) if len(fd) else float("nan"),
        wthd_max=float(fd.wthd.max()) if len(fd) else float("nan"),
        eq_res_max=float(fd.eq_res.max()) if len(fd) else float("nan"),
        start_level=int(states[0]), states="".join(map(str, states)),
    )
    return dict(segments=seg_rows, flux=flux_rows, summary=summary)


# ------------------------------------------------------------------ 族级汇总文件
def _alt_key(fname):
    """Default 排首位，其余按 Alt 序号升序。"""
    s = str(fname).rsplit(".", 1)[0]
    if s.endswith("Default"):
        return (0, 0, s)
    m = re.search(r"Alt(\d+)", s)
    return (1, int(m.group(1)) if m else 0, s)


def _fmt(x, p=4):
    try:
        return f"{float(x):.{p}f}"
    except (TypeError, ValueError):
        return str(x)


def _table_section(row, seg_df, flux_df, sum_row):
    """生成单张表的精简 Markdown 段：关键参数 + 分段摘要 + 开关角分布结论 + 磁链分 m 区间表。

    分段明细与逐点数据不写入 md，分别存于 analysis/ 下对应 CSV，
    通过 file 列与 index.csv 关联。md 仅承载结论与区间级汇总。
    """
    fam = row["family"]
    kind = "SHEPWM" if row["method"] == "She" else "CHMPWM"
    L = []
    L.append(f"### {row['file']}\n")
    vv = row["vvvf_name"] if str(row["is_vvvf"]) == "yes" else "表外解"
    stem = str(row["file"]).rsplit(".", 1)[0]
    # 图片：上部每行一个开关角，底部按段绘制磁链轨迹；两张图库按复现/全部区分
    L.append(f"![{stem} 开关角与磁链轨迹](../figs_all/{stem}.png)")
    if str(row["is_vvvf"]) == "yes":
        L.append(f"\n（同图另存于 [`figs_vvvf/{stem}.png`](../figs_vvvf/{stem}.png)）")
    L.append("")
    L.append(f"- {kind}｜{row['topology']}｜N={int(row['N'])}｜K={int(row['K_pulses'])}｜"
             f"s₀={int(row['start_level'])}｜{vv}。")
    if kind == "SHEPWM":
        elim = sum_row.get("elim", "") or ";".join(map(str, family_elim(int(row["N"]))))
        L.append(f"- 方程：b₁=m，消去 {{{elim}}}。")
    else:
        L.append(f"- 目标：CHM J_q，q={sum_row['q']}，n≤{sum_row['nmax']}。")
    L.append(f"- 有解域 m∈[{_fmt(sum_row['m_lo'],3)}, {_fmt(sum_row['m_hi'],3)}]"
             f"（{int(sum_row['n_rows'])} 点）；来源 {row['source']}。")

    # 分段摘要（数据明细在 analysis_segments.csv）
    if len(seg_df):
        longest = seg_df.sort_values("rows", ascending=False).iloc[0]
        reasons = seg_df[seg_df.reason != "start"].reason.value_counts()
        rtxt = "、".join(f"{k}×{v}" for k, v in reasons.items()) if len(reasons) else "无"
        L.append(f"- 分段：{int(sum_row['n_segments'])} 段（不连续成因 {rtxt}），"
                 f"最大相邻角跃变 {_fmt(sum_row['jump_max'],2)}°。"
                 f"主段 m∈[{_fmt(longest['m_lo'],3)}, {_fmt(longest['m_hi'],3)}]，"
                 f"Ne={int(longest['ne'])}，α∈[{_fmt(longest['a_lo'],2)}°, {_fmt(longest['a_hi'],2)}°]。"
                 f"段内角度连续演化，跃变发生于段边界。")

    # 磁链轨迹变化（按 m 分箱）；低 m 退化如实呈现
    if len(flux_df):
        nb = min(3, max(1, len(flux_df) // 4))
        bins = [b for b in np.array_split(flux_df.sort_values("m"), nb) if len(b)]
        L.append("\n磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；"
                 "六步极限约 0.866；ripple=(rmax−rmin)/r̄）：\n")
        L.append("| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |")
        L.append("|---|---:|---:|---:|---:|")
        for b in bins:
            L.append(f"| [{_fmt(b.m.min(),3)}, {_fmt(b.m.max(),3)}] | "
                     f"{_fmt(b.flux_roundness.mean(),3)} | {_fmt(b.flux_ripple.mean(),3)} | "
                     f"{_fmt(b.zero_pct.mean(),3)} | {_fmt(b.wthd.mean(),4)} |")
        r0 = bins[0].flux_roundness.mean(); r1 = bins[-1].flux_roundness.mean()
        trend = "升高" if r1 > r0 + 0.01 else ("降低" if r0 > r1 + 0.01 else "基本不变")
        L.append(f"\n结论：m 由 {_fmt(bins[0].m.min(),3)} 增至 {_fmt(bins[-1].m.max(),3)} 时，"
                 f"圆度由 {_fmt(r0,3)} {trend}至 {_fmt(r1,3)}，纹波由 "
                 f"{_fmt(bins[0].flux_ripple.mean(),3)} 变为 {_fmt(bins[-1].flux_ripple.mean(),3)}。"
                 f"低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。")
    L.append("")
    return "\n".join(L)


def write_family_md(fam, rows, seg_all, flux_all, sum_all):
    TABLES.mkdir(parents=True, exist_ok=True)
    L = [f"# {fam} 开关角策略逐表分析\n"]
    r0 = rows[0]
    kind = "SHEPWM" if r0["method"] == "She" else "CHMPWM"
    L.append(f"族 `{fam}`（电平 {r0['topology']}，{kind}，角数 N={int(r0['N'])}，"
             f"脉冲数 K={int(r0['K_pulses'])}）共 {len(rows)} 条分支："
             f"复现 {sum(1 for r in rows if str(r['is_vvvf'])=='yes')} 条，"
             f"表外 {sum(1 for r in rows if str(r['is_vvvf'])=='no')} 条。\n")
    L.append("族的定义为相同电平、相同方法（SHE/CHM）与相同开关角数。"
             "每条分支仅在其真实有解 m 区间内分析，不外延拓；不连续处按段记录。"
             "分段明细见 `../analysis/analysis_segments.csv`，逐点磁链与谐波指标见 "
             "`../analysis/analysis_flux.csv`，均以 `file` 列关联 `../index.csv`。\n")

    # 族内对照表：客观列出各开关角表（各 Default/Alt）的关键量，差异自然呈现
    L.append("## 族内开关角表对照\n")
    L.append("下表按文件名顺序列出本族各分支的关键量。同名族内不同后缀对应方程的"
             "不同解分支，其角度初值、有解区间与分段结构由此表客观呈现。\n")
    L.append("| 开关角表 | 类别 | s₀ | 有解 m 区间 | 点数 | 段数 | Ne 范围 | 圆度中位 | WTHD 中位 |")
    L.append("|---|---|---:|---|---:|---:|---|---:|---:|")
    for row in sorted(rows, key=lambda r: _alt_key(r["file"])):
        f = row["file"]
        sr = sum_all[sum_all.file == f].iloc[0]
        fd = flux_all[flux_all.file == f]
        ne_lo = int(fd["ne"].min()) if len(fd) else 0
        ne_hi = int(fd["ne"].max()) if len(fd) else 0
        cls = "VVVF" if str(row["is_vvvf"]) == "yes" else "拓展"
        L.append(f"| `{f}` | {cls} | {int(row['start_level'])} | "
                 f"[{_fmt(sr['m_lo'],3)}, {_fmt(sr['m_hi'],3)}] | {int(sr['n_rows'])} | "
                 f"{int(sr['n_segments'])} | {ne_lo}–{ne_hi} | "
                 f"{_fmt(fd.flux_roundness.median(),3) if len(fd) else '—'} | "
                 f"{_fmt(fd.wthd.median(),4) if len(fd) else '—'} |")
    L.append("")
    L.append("---\n")
    for row in sorted(rows, key=lambda r: _alt_key(r["file"])):
        f = row["file"]
        sd = seg_all[seg_all.file == f]
        fd = flux_all[flux_all.file == f]
        sr = sum_all[sum_all.file == f].iloc[0]
        L.append(_table_section(row, sd, fd, sr))
        L.append("---\n")
    p = TABLES / f"{fam}.md"
    p.write_text("\n".join(L), encoding="utf-8")
    return p


# ------------------------------------------------------------------ 完备性审计
AUDIT_LEVELS = (200, 800, 2000)
AUDIT_ANCHORS = (0.20, 0.65, 1.10)
AUDIT_TOL_DEG = 2e-3


def _unique_append(roots, acc, N, tol_deg=AUDIT_TOL_DEG):
    added = 0
    for r in roots:
        a = np.sort(np.asarray(r[:N], float))
        if any(np.max(np.abs(a - np.sort(e[:N]))) < tol_deg * DEG for e in acc):
            continue
        acc.append(np.asarray(r, float).copy())
        added += 1
    return added


def _known_roots(rows, mtar, N):
    out = []
    for r in rows:
        d = pd.read_csv(SOL / r["file"], encoding="utf-8-sig")
        ac = [c for c in d if re.fullmatch(r"a\d+", c)]
        mv = d["m"].to_numpy(float); A = d[ac].to_numpy(float)
        if mtar < mv.min() - 1e-9 or mtar > mv.max() + 1e-9:
            continue
        out.append(np.sort(np.array([np.interp(mtar, mv, A[:, j]) for j in range(N)])))
    return out


def audit_family(task):
    family, method, topo, N, rows = task
    obj = _parse_obj(rows[0]["objective"])
    elim = obj.get("elim")
    starts = sorted({int(r["start_level"]) for r in rows})
    m_lo = min(float(r["m_lo"]) for r in rows)
    m_hi = max(float(r["m_hi"]) for r in rows)
    out = []
    for st in starts:
        states = make_pattern(topo, st, N)
        v0, d = pattern_from_states(states)
        q = obj.get("q", 2.0); nmax = obj.get("nmax", 801)
        if method == "She":
            el = np.asarray(elim if elim else family_elim(N), float)
            rj_lo = lambda x, m: she_res_jac(x, m, v0, d, el)
            rj_full = rj_lo; kind = "she"
        else:
            nmax_lo = min(nmax, 201)
            rj_lo = lambda x, m: chm_res_jac(x[:, :N], x[:, N], m, v0, d, nmax_lo, q=q)
            rj_full = lambda x, m: chm_res_jac(x[:, :N], x[:, N], m, v0, d, nmax, q=q)
            kind = "chm"
        lo, hi = _bounds(kind, N)
        for mtar in AUDIT_ANCHORS:
            if mtar < m_lo - 1e-9 or mtar > m_hi + 1e-9:
                continue
            acc = []; curve = []
            for li, nb in enumerate(AUDIT_LEVELS):
                roots = enumerate_roots(mtar, rj_lo, kind, N, n_starts=nb,
                                        seed=1009 * N + li * 131 + int(mtar * 1000) + int(states[0]))
                _unique_append(roots, acc, N); curve.append(len(acc))
            if acc:
                x0 = np.asarray(acc, float)
                xf, nf, ok = newton_batch(lambda z: rj_full(z, mtar), x0,
                                          tol=1e-10, max_iter=30, lo=lo, hi=hi)
                acc = [x for x, k in zip(xf, ok) if k]
            known = _known_roots(rows, mtar, N)
            covered, uncovered = 0, []
            for r in acc:
                a = np.sort(np.asarray(r[:N], float)) / DEG
                if any(np.max(np.abs(a - k)) < 0.02 for k in known):
                    covered += 1
                else:
                    uncovered.append(np.asarray(r, float).copy())
            traced = [len(trace_branch(mtar, r, rj_full, kind, N, 0.02, 1.279, 0.01))
                      for r in uncovered]
            out.append(dict(family=family, method=method, topology=topo, N=N,
                            start_level=int(st), m=mtar,
                            roots_level1=curve[0], roots_level2=curve[1], roots_final=curve[2],
                            saturated=int(curve[2] == curve[1]),
                            covered=covered, uncovered=len(uncovered),
                            uncovered_with_branch=sum(1 for n in traced if n >= 5),
                            max_trace_points=max(traced) if traced else 0,
                            n_known_at_m=len(known)))
    return out


def run_audit(workers):
    print(f"完备性审计：独立多起点根发现，预算 {AUDIT_LEVELS}，锚点 {AUDIT_ANCHORS}", flush=True)
    t0 = time.time()
    idx = pd.read_csv(OUT / "index.csv", encoding="utf-8-sig")
    tasks = []
    for family, grp in idx.groupby("family"):
        r = grp.iloc[0]
        tasks.append((family, r["method"], r["topology"], int(r["N"]), grp.to_dict("records")))
    rows = []
    with ProcessPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(audit_family, t): t[0] for t in tasks}
        for fu in as_completed(futs):
            try:
                rows += fu.result()
            except Exception as e:
                print(f"  FAIL {futs[fu]}: {type(e).__name__}: {e}", flush=True)
    df = pd.DataFrame(rows)
    VERIFY.mkdir(parents=True, exist_ok=True)
    df.to_csv(VERIFY / "completeness_audit.csv", index=False, encoding="utf-8-sig")
    summary = dict(anchors=len(df), roots_found=int(df.roots_final.sum()),
                   roots_covered=int(df.covered.sum()), roots_uncovered=int(df.uncovered.sum()),
                   uncovered_with_branch=int(df.uncovered_with_branch.sum()),
                   saturated_anchors=int(df.saturated.sum()),
                   coverage_fraction=float(df.covered.sum() / max(df.roots_final.sum(), 1)),
                   families=int(df.family.nunique()))
    (VERIFY / "completeness_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=1), flush=True)
    print(f"审计完成，用时 {time.time()-t0:.1f}s", flush=True)


# ------------------------------------------------------------------ 逐表图
MAX_FLUX_PANELS = 8          # 底部一行最多展示的磁链子图数（段数过多时等距抽样）


def plot_table(task):
    """单张开关角表一张图：上部每行一个开关角 alpha_i-m 轨迹，底部一行按段绘制磁链轨迹。

    保存到 figs_all/（全部表）；复现表另存 figs_vvvf/。同一张表的所有角与所有段在同一图内。
    """
    import matplotlib
    matplotlib.use("Agg")
    matplotlib.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
    matplotlib.rcParams["axes.unicode_minus"] = False
    import matplotlib.pyplot as plt
    from matplotlib.gridspec import GridSpec

    row, seg_rows = task
    fname = row["file"]
    stem = Path(fname).stem
    d = pd.read_csv(SOL / fname, encoding="utf-8-sig")
    ac = [c for c in d if re.fullmatch(r"a\d+", c)]
    sc = [c for c in d if re.fullmatch(r"s\d+", c)]
    A = d[ac].to_numpy(float)
    S = d[sc].to_numpy(int)
    mv = d["m"].to_numpy(float)
    N = len(ac)
    segs, seg_id = _segments(mv, A, S)
    ns = len(segs)

    # 底部磁链子图：段数过多时等距抽样（保留首末段）
    if ns == 0:
        return 0
    if ns <= MAX_FLUX_PANELS:
        pick = list(range(ns))
    else:
        pick = sorted(set(np.linspace(0, ns - 1, MAX_FLUX_PANELS - 2).astype(int).tolist())
                      | {0, ns - 1})
    panels = []
    for si in pick:
        sg = segs[si]
        w = np.where(seg_id == si)[0]
        i = int(w[len(w) // 2]) if len(w) else 0
        psa, psb = _flux_locus(A[i], S[i])
        panels.append((float(sg["m_lo"]), float(sg["m_hi"]), psa, psb))

    ncols = max(len(panels), 3)
    # 每个开关角占 2 行：角度行(1.0) + 该角电平行(0.55)；末行为磁链轨迹
    heights = []
    for _ in range(N):
        heights += [1.0, 0.55]
    heights += [2.4]
    fig = plt.figure(figsize=(2.3 * ncols + 3.0, 1.15 * N + 2.8))
    gs = GridSpec(2 * N + 1, ncols, figure=fig, height_ratios=heights,
                  hspace=0.30, wspace=0.30)
    is_novel = str(row["is_vvvf"]) == "no"
    main_color = "#c53030" if is_novel else "#1f4e79"
    cut_m = [segs[k]["m_hi"] for k in range(1, ns)]

    # 每个开关角两行：角度行 alpha_j(m)；紧随其下的电平行（该角两侧电平随 m 的阶梯变化）
    for j in range(N):
        ra = fig.add_subplot(gs[2 * j, :])
        ra.plot(mv, A[:, j], lw=0.9, color=main_color)
        for cm in cut_m:
            ra.axvline(cm, color="#2b6cb0", lw=0.6, ls=":", alpha=0.55)
        ra.set_ylabel(rf"$\alpha_{{{j + 1}}}$", fontsize=8)
        ra.grid(alpha=0.20)
        ra.tick_params(labelsize=7)
        ra.set_xticklabels([])

        rel = fig.add_subplot(gs[2 * j + 1, :], sharex=ra)
        # 开关角 alpha_{j+1} 是区间 [alpha_j, alpha_{j+1}) 与 [alpha_{j+1}, alpha_{j+2}) 的分界；
        # 其两侧电平分别为 s_j 与 s_{j+1}（j=0 时为 s_0→s_1，依此类推）。
        rel.step(mv, S[:, j], where="post", lw=0.9, color="#8c564b",
                label=rf"$s_{{{j}}}$" if j == 0 else None)
        rel.step(mv, S[:, j + 1], where="post", lw=0.9, color="#2b7a3d",
                label=rf"$s_{{{j + 1}}}$" if j == 0 else None)
        rel.set_ylim(-0.15, 2.15)
        rel.set_yticks([0, 1, 2])
        rel.tick_params(labelsize=6)
        rel.grid(alpha=0.15)
        rel.set_yticklabels([])
        if j == 0:
            rel.set_ylabel("s", fontsize=7)
            rel.legend(loc="upper right", fontsize=6, frameon=False, ncol=2, handlelength=1.0)
        if j == N - 1:
            rel.set_xlabel("m", fontsize=8)

    # 末行：按段从左到右绘制磁链轨迹，标题标注 m 区间
    for k, (m0, m1, psa, psb) in enumerate(panels):
        ax = fig.add_subplot(gs[2 * N, k])
        ax.plot(psa, psb, lw=0.9, color="#2b7a3d")
        ax.axhline(0.0, color="0.6", lw=0.4, alpha=0.5)
        ax.axvline(0.0, color="0.6", lw=0.4, alpha=0.5)
        ax.set_aspect("equal", adjustable="datalim")
        ax.set_title(f"m∈[{m0:.3f},{m1:.3f}]", fontsize=7)
        ax.tick_params(labelsize=6)
        ax.grid(alpha=0.15)
    for k in range(len(panels), ncols):
        fig.add_subplot(gs[2 * N, k]).axis("off")

    tag = "VVVF 复现" if not is_novel else "表外解"
    extra = f"（展示 {len(panels)}/{ns} 段）" if len(panels) < ns else ""
    fig.suptitle(f"{stem}｜{row['topology']}｜开关角数 N={N}｜分段数 {ns}｜{tag}{extra}"
                 "\n（每个开关角 α–m 下方为对应电平随 m 的变化；末行为磁链轨迹）", fontsize=10)
    folders = [FIGS_ALL] + ([FIGS_VVVF] if not is_novel else [])
    for folder in folders:
        folder.mkdir(parents=True, exist_ok=True)
        fig.savefig(folder / f"{stem}.png", dpi=110, bbox_inches="tight")
    plt.close(fig)
    return len(folders)


def run_plots(workers, idx, seg_all):
    print(f"逐表绘图：{len(idx)} 张（ figs_all 全部；figs_vvvf 仅复现 ），{workers} 进程", flush=True)
    t0 = time.time()
    seg_map = {k: g.to_dict("records") for k, g in seg_all.groupby("file")}
    tasks = [(r, seg_map.get(r["file"], [])) for r in idx.to_dict("records")]
    n = 0
    with ProcessPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(plot_table, t): t[0]["file"] for t in tasks}
        for fu in as_completed(futs):
            try:
                n += fu.result()
            except Exception as e:
                print(f"  FAIL plot {futs[fu]}: {type(e).__name__}: {e}", flush=True)
    print(f"绘图完成：{n} 个文件写入，用时 {time.time() - t0:.1f}s", flush=True)


# ------------------------------------------------------------------ 主流程
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=_NCPU)
    ap.add_argument("--figures", action="store_true", help="逐表绘图：figs_all 全部、figs_vvvf 仅复现")
    ap.add_argument("--audit", action="store_true", help="运行枚举完备性审计")
    args = ap.parse_args()
    if args.audit:
        run_audit(args.workers)
        return

    t0 = time.time()
    idx = pd.read_csv(OUT / "index.csv", encoding="utf-8-sig")
    rows = idx.to_dict("records")
    print(f"逐表分析 {len(rows)} 条解（复现 {int((idx.is_vvvf=='yes').sum())}，"
          f"表外 {int((idx.is_vvvf=='no').sum())}），{args.workers} 进程", flush=True)

    segments, flux, summaries = [], [], []
    with ProcessPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(analyze_file, r): r["file"] for r in rows}
        for fu in as_completed(futs):
            try:
                res = fu.result()
            except Exception as e:
                print(f"  FAIL {futs[fu]}: {type(e).__name__}: {e}", flush=True)
                continue
            segments += res["segments"]
            flux += res["flux"]
            summaries.append(res["summary"])

    seg_all = pd.DataFrame(segments)
    flux_all = pd.DataFrame(flux)
    sum_all = pd.DataFrame(summaries)
    ANALYSIS.mkdir(parents=True, exist_ok=True)
    seg_all.to_csv(ANALYSIS / "analysis_segments.csv", index=False, encoding="utf-8-sig")
    flux_all.to_csv(ANALYSIS / "analysis_flux.csv", index=False, encoding="utf-8-sig")
    sum_all.to_csv(ANALYSIS / "analysis_summary.csv", index=False, encoding="utf-8-sig")

    for fam, grp in idx.groupby("family"):
        write_family_md(fam, grp.to_dict("records"), seg_all, flux_all, sum_all)
    print(f"生成族级汇总文件 {idx.family.nunique()} 个", flush=True)
    if args.figures:
        run_plots(args.workers, idx, seg_all)

    stats = dict(
        n_tables=len(sum_all), n_families=int(sum_all.family.nunique()),
        n_segments_total=int(sum_all.n_segments.sum()),
        n_tables_discontinuous=int((sum_all.n_jump_seg > 0).sum()),
        roundness_range=[float(sum_all.roundness_min.min()), float(sum_all.roundness_max.max())],
        ripple_median=float(flux_all.flux_ripple.median()),
        eq_res_max=float(sum_all.eq_res_max.max()),
    )
    (ANALYSIS / "analysis_stats.json").write_text(
        json.dumps(stats, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(stats, ensure_ascii=False, indent=1), flush=True)
    print(f"完成，用时 {time.time()-t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()

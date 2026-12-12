# -*- coding: utf-8 -*-
"""生成交互式开关角表浏览页（离线自包含 HTML）。

读取 D:/solutions_all 下的索引、分析汇总、分段与验证数据，合并为单页数据，
输出 explorer.html。页面功能：
  1) 按类别（VVVF 复现 / 表外解）、拓扑、方法、族、角数筛选与文件名搜索；
  2) 指标表格可排序，WTHD–圆度散点对比；
  3) 点击任一表显示其逐表静态图与完整指标；
  4) 调制比联动分析：拖动 m 光标，实时重算并显示该 m 处的开关角游标、
     磁链轨迹、各阶次谐波与 WTHD 随 m 的变化曲线。

联动计算的口径与 D:/SHEPWM_CHMPWM/main.py 及 solution_analysis.py 一致：
  谐波 b_n=(4/π)/n·[v0+Σ d_i cos(n α_i)]，v0=s0-1、d_i=v_i-v_{i-1}；
  阶次集为奇次非 3 倍（chm_orders），WTHD=√Σ(b_n/n)²/|b1|；
  磁链由事件边沿分段常数电压经 Clarke 变换后按段积分得到。

开关角数据采用自适应降采样（每表不超过 SAMPLE_CAP 点）：保留跳变两侧、
曲率关键点和均匀采样点，其余 m 由浏览器端线性插值恢复；角度仍以 ×100
整数编码，m 以 ×1e4 整数编码，显著降低 HTML 体积而保持曲线形态。
派生指标在浏览器端实时计算。
族 md 图片使用可配置前缀的绝对路径引用 figs_all/、figs_vvvf/；
默认前缀为 D:/solutions_all，可用 --img-base 指定 GitHub raw URL 前缀。
原有 tables/*.md 文档内容不删除，仅替换图片引用。

用法：
  python visualize.py [--out D:/solutions_all] [--img-base D:/solutions_all]
"""
from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path

import numpy as np

DEFAULT_OUT = Path(r"D:/solutions_all")
SAMPLE_CAP = 160     # 每表最多保留的采样点数
JUMP_DEG = 0.15      # 超过该相邻变化视为分支跳变，保留两侧且不跨段插值
CURV_DEG = 0.03      # 二阶差分超过该值保留为曲率关键点


def _num(x, as_int=False):
    """把 CSV 字符串转成可 JSON 序列化的标量，缺失返回 None。"""
    if x is None:
        return None
    if isinstance(x, str):
        x = x.strip()
        if not x:
            return None
    try:
        v = float(x)
    except (TypeError, ValueError):
        return x if isinstance(x, str) else str(x)
    if not np.isfinite(v):
        return None
    return int(round(v)) if as_int else v


def _read_csv(path: Path):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def adaptive_indices(A: np.ndarray, S: np.ndarray, mv: np.ndarray):
    """自适应保留采样点索引，并标记不可插值的分支跳变左端点。

    保留：首尾、均匀骨架、二阶差分超阈值的曲率关键点、电平变化与角度跳变
    两侧点。角度跳变处左端点标记 hard=1，前端在该微小区间内取最近邻而不插值。
    """
    n = len(mv)
    if n == 0:
        return [], set()
    forced = {0, n - 1}
    jumps = []
    for k in range(1, n):
        if np.max(np.abs(A[k] - A[k - 1])) > JUMP_DEG:
            jumps.append(k)
            forced.update((k - 1, k))
    for k in range(1, n - 1):
        if np.max(np.abs(A[k + 1] - 2 * A[k] + A[k - 1])) > CURV_DEG:
            forced.add(k)
        if not np.array_equal(S[k], S[k - 1]):
            forced.update((k - 1, k))
    if n > SAMPLE_CAP:
        uniform = set(int(i) for i in np.unique(
            np.linspace(0, n - 1, SAMPLE_CAP).round().astype(int)))
        forced |= uniform
    keep = sorted(forced)
    return keep, set(k - 1 for k in jumps)


def load_records(out: Path, max_pts: int):
    idx = _read_csv(out / "index.csv")
    summ_rows = _read_csv(out / "analysis" / "analysis_summary.csv")
    seg_rows = _read_csv(out / "analysis" / "analysis_segments.csv")
    ver_rows = _read_csv(out / "verification" / "verify_report.csv")

    summ = {r["file"]: r for r in summ_rows}
    ver = {r["file"]: r for r in ver_rows}
    ne = {}
    for r in seg_rows:
        f, v = r["file"], _num(r.get("ne"))
        if v is None:
            continue
        lo, hi = ne.get(f, (v, v))
        ne[f] = (min(lo, v), max(hi, v))

    sol = out / "solutions"
    recs, series = [], {}
    for row in idx:
        f = str(row["file"])
        d = dict(row)
        for k, v in summ.get(f, {}).items():
            d.setdefault(k, v)
        d["ne_min"], d["ne_max"] = ne.get(f, (None, None))
        for k in ("max_res", "mean_res", "passed"):
            d[k] = ver.get(f, {}).get(k)

        stem = f.rsplit(".", 1)[0]
        recs.append({
            "file": f,
            "stem": stem,
            "display": str(row.get("display") or f).rsplit(".", 1)[0],
            "disp_kind": str(row.get("disp_kind") or ""),
            "vvvf_name": row.get("vvvf_name") or None,
            "family": str(d.get("family", "")),
            "topology": str(d.get("topology", "")),
            "method": str(d.get("method", "")),
            "N": _num(d.get("N"), True),
            "K": _num(d.get("K_pulses"), True),
            "s0": _num(d.get("start_level"), True),
            "is_vvvf": str(d.get("is_vvvf", "")),
            "source": d.get("source") or None,
            "reproduced": d.get("reproduced_tables") or None,
            "m_lo": _num(d.get("m_lo")),
            "m_hi": _num(d.get("m_hi")),
            "n_points": _num(d.get("n_points") if d.get("n_points") not in (None, "")
                             else d.get("n_rows"), True),
            "n_seg": _num(d.get("n_segments"), True),
            "n_jump": _num(d.get("n_jump_seg"), True),
            "jump_max": _num(d.get("jump_max")),
            "ne_min": _num(d["ne_min"], True),
            "ne_max": _num(d["ne_max"], True),
            "round_min": _num(d.get("roundness_min")),
            "round_max": _num(d.get("roundness_max")),
            "ripple_min": _num(d.get("ripple_min")),
            "ripple_max": _num(d.get("ripple_max")),
            "thd_min": _num(d.get("thd_min")),
            "thd_max": _num(d.get("thd_max")),
            "wthd_min": _num(d.get("wthd_min")),
            "wthd_max": _num(d.get("wthd_max")),
            "eq_res": _num(d.get("eq_res_max")),
            "max_res": _num(d.get("max_res")),
            "passed": _num(d.get("passed"), True),
            "elim": d.get("elim") or None,
            "q": _num(d.get("q")),
        })

        p = sol / f
        if not p.exists():
            series[f] = []
            continue
        rows = _read_csv(p)
        fields = list(rows[0].keys()) if rows else []
        ac = sorted([c for c in fields if re.fullmatch(r"a\d+", c)],
                    key=lambda c: int(c[1:]))
        sc = sorted([c for c in fields if re.fullmatch(r"s\d+", c)],
                    key=lambda c: int(c[1:]))
        n = len(rows)
        mv = np.array([float(r["m"]) for r in rows], float)
        A = np.array([[float(r[c]) for c in ac] for r in rows], float).reshape(n, len(ac))
        if sc:
            S = np.array([[int(float(r[c])) for c in sc] for r in rows], int)
        else:
            S = np.tile([0, 2], (n, 1))[:, :len(ac) + 1]
        keep, hard = adaptive_indices(A, S, mv)
        arr = []
        for i in keep:
            e = [int(round(mv[i] * 10000)),
                 [int(round(float(x) * 100)) for x in A[i]],
                 "".join(str(int(x)) for x in S[i])]
            if i in hard:
                e.append(1)
            arr.append(e)
        series[f] = arr

    return recs, series


HTML = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>开关角表交互浏览 · VVVF 复现与表外解</title>
<style>
  :root{
    --bg:#f5f7fa; --card:#fff; --ink:#1a202c; --sub:#4a5568; --line:#e2e8f0;
    --vvvf:#c53030; --novel:#2b6cb0; --accent:#2c7a7b;
  }
  *{box-sizing:border-box}
  body{margin:0;background:var(--bg);color:var(--ink);
       font-family:"Microsoft YaHei","Segoe UI",Arial,sans-serif;font-size:13px}
  header{background:linear-gradient(120deg,#1a365d,#2c7a7b);color:#fff;padding:18px 24px}
  header h1{margin:0;font-size:19px;font-weight:600}
  header p{margin:6px 0 0;font-size:12px;opacity:.85}
  .wrap{padding:18px 24px;max-width:1680px;margin:0 auto}
  .card{background:var(--card);border:1px solid var(--line);border-radius:8px;
        padding:14px 16px;margin-bottom:16px;box-shadow:0 1px 3px rgba(0,0,0,.04)}
  .stats{display:flex;gap:14px;flex-wrap:wrap}
  .stat{flex:1;min-width:130px;background:var(--card);border:1px solid var(--line);
        border-radius:8px;padding:12px 16px}
  .stat b{display:block;font-size:22px;margin-top:4px}
  .stat span{color:var(--sub);font-size:12px}
  .filters{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
  .filters label{font-size:12px;color:var(--sub)}
  select,input{padding:6px 9px;border:1px solid var(--line);border-radius:6px;
               font-size:13px;background:#fff;color:var(--ink)}
  input[type=text]{min-width:210px}
  button{padding:6px 12px;border:1px solid var(--line);border-radius:6px;
         background:#fff;cursor:pointer;font-size:13px}
  button:hover{border-color:var(--accent);color:var(--accent)}
  .grid{display:grid;grid-template-columns:minmax(0,1fr) 720px;gap:16px;align-items:start}
  @media(max-width:1250px){.grid{grid-template-columns:1fr}}
  table{border-collapse:collapse;width:100%;font-size:12px}
  th,td{padding:6px 8px;border-bottom:1px solid var(--line);text-align:right;white-space:nowrap}
  th{position:sticky;top:0;background:#edf2f7;cursor:pointer;user-select:none;z-index:1}
  th.l,td.l{text-align:left}
  tbody tr{cursor:pointer}
  tbody tr:hover{background:#f0f7fa}
  tbody tr.sel{background:#e6f2f5}
  .tag{padding:1px 7px;border-radius:10px;font-size:11px;color:#fff}
  .tag.v{background:var(--vvvf)} .tag.n{background:var(--novel)} .tag.e{background:#b7791f}
  .tblbox{max-height:520px;overflow:auto;border:1px solid var(--line);border-radius:6px}
  #detail h3{margin:0 0 8px;font-size:14px}
  #detail img{width:100%;border:1px solid var(--line);border-radius:6px;display:block}
  .kv{display:grid;grid-template-columns:auto 1fr;gap:3px 12px;margin-top:10px;font-size:12px}
  .kv span:nth-child(odd){color:var(--sub)}
  .hint{color:var(--sub);font-size:12px;line-height:1.7}
  canvas{border:1px solid var(--line);border-radius:6px;background:#fff;display:block}
  .legend{font-size:12px;color:var(--sub);margin-top:6px}
  .dot{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:4px}
  .slider-row{display:flex;gap:10px;align-items:center;margin:10px 0 4px;flex-wrap:wrap}
  .slider-row input[type=range]{flex:1;min-width:220px;accent-color:var(--accent)}
  .slider-row input[type=number]{width:86px}
  .slider-row button{padding:4px 11px;font-size:15px;line-height:1}
  .slider-row b{color:var(--accent);min-width:96px;text-align:right}
  .pgrid4{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}
  @media(max-width:1000px){.pgrid4{grid-template-columns:1fr}}
  .detail-img{width:100%;height:auto;display:block;cursor:zoom-in;border:1px solid var(--line);border-radius:6px}
  #lightbox{display:none;position:fixed;inset:0;z-index:99;background:rgba(10,16,28,.88);
            align-items:center;justify-content:center;padding:24px;cursor:zoom-out}
  #lightbox img{max-width:100%;max-height:100%;background:#fff;border-radius:4px;box-shadow:0 8px 40px rgba(0,0,0,.5)}
  #tip{display:none;position:fixed;z-index:100;pointer-events:none;background:#1a202c;color:#fff;
       padding:6px 9px;border-radius:5px;font-size:11px;white-space:pre;line-height:1.5}
  .ptitle{font-size:12px;font-weight:600;margin:2px 0 6px;color:var(--ink)}
  #dynname{color:var(--accent)}
</style>
</head>
<body>
<header>
  <h1>开关角表交互浏览</h1>
  <p>数据源：VVVF 复现解与表外拓展解 · 指标来自 analysis/ 与 verification/ · 图片来自 figs_all/ · 谐波/磁链/WTHD 按 main.py 口径实时重算 · 离线可用</p>
  <p style="font-size:11px;opacity:.7">绘制口径：三相事件边沿合并 + 半波反相；磁链 ψα/ψβ 等比例；线电压 Vab 横轴 +30°（与 main.py 一致） · 构建标记 __BUILD__</p>
</header>
<div class="wrap">
  <div class="stats" id="stats"></div>

  <div class="card">
    <div class="filters">
      <label>类别 <select id="f-kind"><option value="all">全部</option>
        <option value="vvvf">仅 VVVF 复现</option><option value="novel">仅表外解</option></select></label>
      <label>电平 <select id="f-topo"><option value="all">全部</option>
        <option value="L2">L2</option><option value="L3">L3</option></select></label>
      <label>方法 <select id="f-method"><option value="all">全部</option>
        <option value="She">SHEPWM</option><option value="Chm">CHMPWM</option></select></label>
      <label>族 <select id="f-family"><option value="">全部</option></select></label>
      <label>角数 <select id="f-n"><option value="">全部</option></select></label>
      <label>文件名 <input type="text" id="q" placeholder="搜索开关角表名"></label>
      <button id="reset">重置</button>
      <span id="count" style="color:var(--sub);margin-left:auto"></span>
    </div>
  </div>

  <div class="card">
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px">
      <b>WTHD – 圆度散点对比</b>
      <span style="color:var(--sub);font-size:12px">横轴：圆度中位（→1 趋圆）　纵轴：WTHD 中位（越低越好）·点击散点定位到表</span>
    </div>
    <canvas id="scatter" width="1500" height="420" style="width:100%;height:420px"></canvas>
  </div>

  <div class="grid">
    <div class="card" style="padding:0">
      <div class="tblbox">
        <table id="tbl">
          <thead><tr>
            <th class="l" data-k="display">开关角表</th>
            <th class="l" data-k="is_vvvf">类别</th>
            <th class="l" data-k="family">族</th>
            <th data-k="N">N</th>
            <th data-k="m_lo">m 起</th>
            <th data-k="m_hi">m 止</th>
            <th data-k="n_points">点数</th>
            <th data-k="n_seg">段数</th>
            <th data-k="ne_max">Ne</th>
            <th data-k="round_med">圆度</th>
            <th data-k="wthd_med">WTHD</th>
            <th data-k="thd_med">THD</th>
            <th data-k="max_res">残差</th>
          </tr></thead>
          <tbody id="tbody"></tbody>
        </table>
      </div>
    </div>
    <div class="card" id="detail">
      <h3>开关角表详情</h3>
      <div class="hint">在左表点击任一行，查看该表的角度–电平–磁链图与完整指标。</div>
    </div>
  </div>

  <div class="card" id="dynpanel">
    <h3 style="margin:0 0 4px">调制比联动分析 — <span id="dynname">（未选择开关角表）</span></h3>
    <div class="hint" id="dynhint">选择一张开关角表后，拖动调制比滑块观察开关角、磁链与谐波随 m 的变化；拖动时刻滑块（0–360°）在线电压波形上定位游标，并在磁链轨迹上高亮对应点（横轴 +30° 显示偏移，磁链取 θ−30° 物理角）。谐波与磁链按 main.py 口径实时计算。</div>
    <div class="slider-row" id="slrow" style="display:none">
      <button id="mprev" title="减小调制比">◀</button>
      <input type="range" id="mslider" min="0" max="1.273" step="0.001" value="0">
      <button id="mnext" title="增大调制比">▶</button>
      <label style="font-size:12px;color:var(--sub)">输入 m</label>
      <input type="number" id="minput" step="0.001" min="0" max="1.273" value="0">
      <b id="mval">m = —</b>
    </div>
    <div class="slider-row" id="trow" style="display:none">
      <button id="tprev" title="时刻 −5°">◀</button>
      <input type="range" id="tslider" min="0" max="360" step="0.5" value="0">
      <button id="tnext" title="时刻 +5°">▶</button>
      <label style="font-size:12px;color:var(--sub)">输入 θ°</label>
      <input type="number" id="tinput" step="0.5" min="0" max="360" value="0">
      <b id="tval">θ = 0.0°</b>
    </div>
    <div class="pgrid4" id="pgrid" style="display:none">
      <div><div class="ptitle">① 开关角 α–m（竖线为当前 m）</div>
        <canvas id="cAng" width="520" height="340" style="width:100%;height:340px"></canvas></div>
      <div><div class="ptitle">② 当前 m 磁链轨迹 ψα–ψβ</div>
        <canvas id="cFlux" width="520" height="340" style="width:100%;height:340px"></canvas></div>
      <div><div class="ptitle">③ 线电压波形</div>
        <canvas id="cVab" width="520" height="340" style="width:100%;height:340px"></canvas></div>
      <div><div class="ptitle">④ 各阶次谐波 |bₙ/b₁| %</div>
        <canvas id="cHarm" width="520" height="340" style="width:100%;height:340px"></canvas></div>
      <div><div class="ptitle">⑤ WTHD 随 m 变化（高亮当前点）</div>
        <canvas id="cWthd" width="520" height="340" style="width:100%;height:340px"></canvas></div>
    </div>
  </div>
</div>

<script>
const PAYLOAD = __DATA__;
const DATA = PAYLOAD.records, SERIES = PAYLOAD.series;
// 解码紧凑整数：m=整数/1e4，角度=整数/100（自适应采样点，区间内线性插值）
for(const f in SERIES){ for(const s of SERIES[f]){ s[0]=s[0]/1e4; for(let i=0;i<s[1].length;i++) s[1][i]/=100; } }
DATA.forEach(r=>{
  r.round_med = (r.round_min!=null && r.round_max!=null) ? (r.round_min+r.round_max)/2 : r.round_min;
  r.wthd_med  = (r.wthd_min!=null && r.wthd_max!=null) ? (r.wthd_min+r.wthd_max)/2 : r.wthd_min;
  r.thd_med   = (r.thd_min!=null && r.thd_max!=null) ? (r.thd_min+r.thd_max)/2 : r.thd_min;
});
const $ = id=>document.getElementById(id);
// 逐表静态图点击放大
document.addEventListener('click',e=>{
  const img=e.target.closest('img.detail-img');
  if(img){ $('lightboxImg').src=img.src; $('lightbox').style.display='flex'; }
  else if(e.target===$('lightbox')){ $('lightbox').style.display='none'; }
});
document.addEventListener('keydown',e=>{ if(e.key==='Escape') $('lightbox').style.display='none'; });
const fmt=(v,p=3)=> (v==null? '—' : Number(v).toFixed(p));
const PI=Math.PI, F4=4/PI, DEG=PI/180;

// 自然数排序：Default 优先，其余按 Alt 数字升序；族名按数字自然序
function natKey(s){
  s=String(s).replace(/\.csv$/i,'');
  const topo=s.startsWith('L2')?2:(s.startsWith('L3')?3:9);
  const mech=/She(\d+)/.test(s)?1:(/Chm(\d+)/.test(s)?0:2);
  const n=(s.match(/(?:She|Chm)(\d+)/)||[])[1];
  const def=/Default/.test(s);
  const alt=(s.match(/Alt(\d+)/)||[])[1];
  // 小数点后缀：官方表(无后缀)在前，其衍生 Alt1.1/Alt1.2 紧随其后
  const sub=(s.match(/\.(\d+)$/)||[])[1];
  return [topo,mech,n?parseInt(n,10):0,def?0:1,alt?parseInt(alt,10):0,sub?parseInt(sub,10):0,s];
}
function natCmp(a,b){
  const x=natKey(a),y=natKey(b);
  for(let i=0;i<x.length;i++){
    const xv=x[i],yv=y[i];
    if(xv===yv) continue;
    if(typeof xv==='number'&&typeof yv==='number') return xv<yv?-1:1;
    return String(xv).localeCompare(String(yv));
  }
  return 0;
}
const fams=[...new Set(DATA.map(r=>r.family))].sort(natCmp);
const ns=[...new Set(DATA.map(r=>r.N))].sort((a,b)=>a-b);
fams.forEach(f=>$('f-family').insertAdjacentHTML('beforeend',`<option>${f}</option>`));
ns.forEach(n=>$('f-n').insertAdjacentHTML('beforeend',`<option>${n}</option>`));

let sortKey='display', sortAsc=true, current=[], sel=null;

function filtered(){
  const kind=$('f-kind').value, topo=$('f-topo').value, meth=$('f-method').value,
        fam=$('f-family').value, n=$('f-n').value, q=$('q').value.trim().toLowerCase();
  return DATA.filter(r=>{
    if(kind==='vvvf' && r.is_vvvf!=='yes') return false;
    if(kind==='novel'&& r.is_vvvf!=='no')  return false;
    if(topo!=='all' && r.topology!==topo) return false;
    if(meth!=='all' && r.method!==meth)   return false;
    if(fam && r.family!==fam) return false;
    if(n && String(r.N)!==n) return false;
    if(q && !r.file.toLowerCase().includes(q)) return false;
    return true;
  });
}
function getVal(r,k){ return k==='is_vvvf'? r.is_vvvf : r[k]; }
function render(){
  current=filtered();
  current.sort((a,b)=>{
    let va=getVal(a,sortKey), vb=getVal(b,sortKey);
    if(va==null) va=-Infinity; if(vb==null) vb=-Infinity;
    if(typeof va==='string'){
      const c=(sortKey==='file'||sortKey==='display'||sortKey==='family')?natCmp(va,vb):va.localeCompare(vb);
      return sortAsc?c:-c;
    }
    return sortAsc? va-vb : vb-va;
  });
  const nv=DATA.filter(r=>r.is_vvvf==='yes').length;
  $('stats').innerHTML=[
    ['解表总数',DATA.length],['VVVF 复现',nv],['表外解',DATA.length-nv],['当前筛选',current.length]
  ].map(([k,v])=>`<div class="stat"><span>${k}</span><b>${v}</b></div>`).join('');
  $('count').textContent=`显示 ${current.length} / ${DATA.length} 张表`;
  $('tbody').innerHTML=current.map(r=>{
    const tag=r.disp_kind==='official' ? '<span class="tag v">VVVF</span>'
             : r.disp_kind==='vvvf-extra' ? '<span class="tag e">复现分支</span>'
             : '<span class="tag n">衍生</span>';
    const cls=(sel&&sel.file===r.file)?' class="sel"':'';
    const dtitle=(r.display!==r.file)?` title="数据文件：${r.file}"`:'';
    return `<tr${cls} data-file="${r.file}">
      <td class="l"${dtitle}>${r.display}</td><td class="l">${tag}</td><td class="l">${r.family}</td>
      <td>${r.N}</td><td>${fmt(r.m_lo)}</td><td>${fmt(r.m_hi)}</td>
      <td>${r.n_points??'—'}</td><td>${r.n_seg??'—'}</td><td>${r.ne_max??'—'}</td>
      <td>${fmt(r.round_med)}</td><td>${fmt(r.wthd_med,4)}</td>
      <td>${fmt(r.thd_med,3)}</td>
      <td>${r.max_res==null?'—':r.max_res.toExponential(1)}</td></tr>`;
  }).join('');
  [...$('tbody').rows].forEach(tr=>tr.onclick=()=>select(tr.dataset.file));
  document.querySelectorAll('th').forEach(th=>{
    th.textContent=th.textContent.replace(/[ ▲▼]/g,'')+(sortKey===th.dataset.k?(sortAsc?' ▲':' ▼'):'');
  });
  drawScatter();
}

function select(file){
  sel=DATA.find(r=>r.file===file);
  [...$('tbody').rows].forEach(tr=>tr.classList.toggle('sel',tr.dataset.file===file));
  const r=sel;
  const cat=r.is_vvvf==='yes' ? `VVVF 复现（${r.vvf_name||'—'}）` : '表外解';
  const eq = r.method==='She' ? `SHEPWM：b₁=m，消去 {${r.elim||'—'}}`
            : `CHMPWM：最小化 J_q，q=${fmt(r.q,3)}，n≤801`;
  const kv=[
    ['族 / 拓扑',`${r.family} / ${r.topology}`],['角数 N / 脉冲 K',`${r.N} / ${r.K??'—'}`],
    ['起始电平 s₀',r.s0??'—'],['类别',cat],['复现官方表',r.reproduced||'—'],
    ['初值来源',r.source||'—'],
    ['有解 m 区间',`[${fmt(r.m_lo)}, ${fmt(r.m_hi)}]（${r.n_points??'—'} 点）`],
    ['分段',`${r.n_seg??'—'} 段，不连续 ${r.n_jump??'—'}，最大跃变 ${fmt(r.jump_max,2)}°`],
    ['有效角数 Ne',`${r.ne_min??'—'} – ${r.ne_max??'—'}`],
    ['圆度',`${fmt(r.round_min)} – ${fmt(r.round_max)}`],
    ['纹波',`${fmt(r.ripple_min)} – ${fmt(r.ripple_max)}`],
    ['THD',`${fmt(r.thd_min)} – ${fmt(r.thd_max)}`],
    ['WTHD',`${fmt(r.wthd_min,4)} – ${fmt(r.wthd_max,4)}`],
    ['方程残差',r.max_res==null?'—':r.max_res.toExponential(2)],['方程',eq],
  ].map(([k,v])=>`<span>${k}</span><span>${v}</span>`).join('');
  $('detail').innerHTML=`<h3>${r.display}${r.display!==r.file?` <small style="font-size:12px;color:var(--sub);font-weight:400">（数据文件 ${r.file}）</small>`:''}</h3>
    <img class="detail-img" src="figs_all/${r.stem}.png" alt="${r.stem}">
    <div class="kv">${kv}</div>
    <div class="hint" style="margin-top:10px">图：上部每个开关角 α–m 及其两侧电平随 m 的变化；末行按段绘制磁链轨迹并标注 m 区间。</div>`;

  // 联动面板
  const S=SERIES[r.file]||[];
  $('dynname').textContent=r.display;
  if(S.length){
    $('slrow').style.display='flex'; $('pgrid').style.display='grid';
    const mLo=S[0][0], mHi=S[S.length-1][0];
    // 调制比滑条按 0.001 步长直接取值（不再是采样点索引）
    let railLo=Math.ceil(mLo*1000-1e-9)/1000, railHi=Math.floor(mHi*1000+1e-9)/1000;
    if(railHi<railLo){ railLo=mLo; railHi=mHi; }
    $('mslider').min=railLo; $('mslider').max=railHi; $('mslider').step=0.001;
    $('mslider').value=Math.min(railHi,Math.max(railLo,Math.round((mLo+mHi)*500)/1000));
    $('minput').min=mLo; $('minput').max=mHi; $('minput').step=0.001;
    const applyM=(m)=>{
      m=Math.max(mLo,Math.min(mHi,Number(m)||mLo));
      $('mslider').value=m; $('minput').value=m.toFixed(3);
      drawDyn(sel,S,nearestIndex(S,m),m);
    };
    $('mslider').oninput=()=>applyM(+$('mslider').value);
    $('minput').onchange=()=>applyM(parseFloat($('minput').value));
    $('mprev').onclick=()=>applyM(+$('mslider').value-0.001);
    $('mnext').onclick=()=>applyM(+$('mslider').value+0.001);
    // 时刻滑条：控制线电压游标与磁链高亮点
    $('trow').style.display='flex';
    const applyTime=(td)=>{
      td=Math.max(0,Math.min(360,Number(td)||0));
      $('tslider').value=td; $('tinput').value=td.toFixed(1);
      $('tval').textContent=`θ = ${td.toFixed(1)}°`;
      const mm=parseFloat($('minput').value);
      drawDyn(sel,S,nearestIndex(S,mm),mm);
    };
    $('tslider').oninput=()=>applyTime(+$('tslider').value);
    $('tinput').onchange=()=>applyTime(parseFloat($('tinput').value));
    $('tprev').onclick=()=>applyTime(+$('tslider').value-5);
    $('tnext').onclick=()=>applyTime(+$('tslider').value+5);
    applyM(+$('mslider').value);
  }else{
    $('slrow').style.display='none'; $('trow').style.display='none'; $('pgrid').style.display='none';
    $('mval').textContent='m = —';
  }
}
function nearestIndex(S,m){
  let best=0,bd=1e18;
  for(let i=0;i<S.length;i++){const d=Math.abs(S[i][0]-m);if(d<bd){bd=d;best=i;}}
  return best;
}
// 在自适应采样点之间线性插值恢复开关角；跳变区间取最近邻，避免跨分支误插值
function sampleAt(S,m){
  let lo=0,hi=S.length-1;
  if(m<=S[0][0]) return {ang:S[0][1],states:S[0][2]};
  if(m>=S[hi][0]) return {ang:S[hi][1],states:S[hi][2]};
  while(hi-lo>1){ const mid=(lo+hi)>>1; if(S[mid][0]<=m) lo=mid; else hi=mid; }
  const a=S[lo],b=S[hi],t=(m-a[0])/Math.max(b[0]-a[0],1e-12);
  const states=(m<=(a[0]+b[0])/2)?a[2]:b[2];
  if(a[3]===1) return {ang:(m<=(a[0]+b[0])/2)?a[1]:b[1],states};
  return {ang:a[1].map((v,j)=>v+(b[1][j]-v)*t),states};
}

// ---------------- main.py / solution_analysis.py 口径的实时计算 ----------------
function pattern(states){
  const v=states.map(s=>s-1);
  const v0=v[0], d=[];
  for(let i=1;i<v.length;i++) d.push(v[i]-v[i-1]);
  return {v0,d};
}
function bCoeff(anglesDeg, v0, d, n){
  let s=v0;
  for(let i=0;i<d.length;i++) s+=d[i]*Math.cos(n*anglesDeg[i]*DEG);
  return F4/n*s;
}
function b1Coeff(anglesDeg, v0, d){
  let s=v0;
  for(let i=0;i<d.length;i++) s+=d[i]*Math.cos(anglesDeg[i]*DEG);
  return F4*s;
}
function chmOrders(nmax){
  const out=[];
  for(let n=5;n<=nmax;n+=2) if(n%3!==0) out.push(n);
  return out;
}
const ORDERS=chmOrders(801);
const HSHOW=[5,7,11,13,17,19,23,25,29,31,35,37,41,43,47,49];
function wthdOf(anglesDeg, states){
  const {v0,d}=pattern(states);
  const b1=b1Coeff(anglesDeg,v0,d);
  if(Math.abs(b1)<1e-9) return NaN;
  let acc=0;
  for(const n of ORDERS){ const b=bCoeff(anglesDeg,v0,d,n); acc+=(b/n)**2; }
  return Math.sqrt(acc)/Math.abs(b1);
}
function stateAt(theta, anglesRad, states){
  const T=2*PI, H=PI/2;
  let t=((theta%T)+T)%T, q;
  if(t<=H) q=t; else if(t<=PI) q=PI-t; else if(t<=1.5*PI) q=t-PI; else q=T-t;
  q=Math.max(0,Math.min(H,q));
  let idx=0;
  for(let i=0;i<anglesRad.length;i++) if(anglesRad[i]<=q+1e-12) idx=i+1;
  const qs=(idx<states.length)?states[idx]:states[states.length-1];
  return t>=PI ? 2-qs : qs;
}
// 与 main.py make_event_edges + reconstruct 一致：在三相偏移 ±120° 上合并事件边沿
function eventEdges(anglesRad){
  const T=2*PI, base=[0,PI/2,PI,1.5*PI,T];
  for(const x of anglesRad) base.push(x, PI-x, PI+x, T-x);
  const all=[0,T];
  const src=base.filter(e=>Math.abs(e-T)>1e-12); // 排除周期终点 2π，保留全部事件边沿
  for(const off of [0,-T/3,T/3])
    for(const e of src) all.push((((e-off)%T)+T)%T);
  const sorted=all.map(e=>Math.round(e*1e12)/1e12).sort((p,q)=>p-q);
  const u=[]; for(const e of sorted){ if(!u.length||Math.abs(e-u[u.length-1])>1e-9) u.push(e); }
  if(u[0]>1e-11) u.unshift(0);
  u[u.length-1]=T;
  return u;
}
function fluxLocus(anglesDeg, states){
  const a=anglesDeg.map(x=>x*DEG), u=eventEdges(a), st=states.map(Number);
  const off=[0,-2*PI/3,2*PI/3];
  let psa=0,psb=0,meanA=0,meanB=0;
  const pts=[[0,0]];
  for(let k=0;k<u.length-1;k++){
    const l=u[k], rr=u[k+1], mid=(l+rr)/2, dt=rr-l;
    const sa=stateAt(mid+off[0],a,st)-1, sb=stateAt(mid+off[1],a,st)-1, sc=stateAt(mid+off[2],a,st)-1;
    const va=(2*sa-sb-sc)/6, vb=(sb-sc)/(2*Math.sqrt(3));
    const da=va*dt, db=vb*dt;
    pts.push([psa+da,psb+db]);
    meanA+=(psa+da/2)*dt; meanB+=(psb+db/2)*dt;
    psa+=da; psb+=db;
  }
  meanA/=2*PI; meanB/=2*PI;
  return {edges:u, pts:pts.map(p=>[p[0]-meanA,p[1]-meanB])};
}
// A-B 线电压分段波形 vab=va_center-vb_center，横轴做 +30° 显示偏移（与 main.py 一致）
function lineVoltage(anglesDeg, states){
  const T=2*PI, SH=PI/6;
  const a=anglesDeg.map(x=>x*DEG), u=eventEdges(a);
  const st=states.map(Number), off=[0,-T/3,T/3];
  const vals=[];
  for(let k=0;k<u.length-1;k++){
    const mid=(u[k]+u[k+1])/2;
    const sa=stateAt(mid+off[0],a,st), sb=stateAt(mid+off[1],a,st);
    vals.push((sa-1)-(sb-1)); // Vdc/2=1 归一化；共模相减抵消
  }
  // 完全按 main.py shift_periodic_stairs_for_display()：边沿 +30°，按区间中点回采原值
  const shifted=u.slice(0,-1).map(e=>(((e+SH)%T)+T)%T);
  shifted.push(0,T);
  const se=shifted.map(e=>Math.round(e*1e12)/1e12).sort((p,q)=>p-q);
  const eu=[]; for(const e of se){if(!eu.length||Math.abs(e-eu[eu.length-1])>1e-9)eu.push(e);}
  eu[0]=0; eu[eu.length-1]=T;
  const vv=[];
  for(let k=0;k<eu.length-1;k++){
    const mid=(eu[k]+eu[k+1])/2;
    const orig=((((mid-SH)%T)+T)%T);
    let idx=0; for(let i=0;i<u.length-1;i++) if(u[i]<=orig+1e-12) idx=i;
    vv.push(vals[idx]);
  }
  return {edges:eu, vals:vv};
}

// ---------------- 联动绘图 ----------------
function axis(ctx,W,H,pad){
  ctx.clearRect(0,0,W,H);
  ctx.strokeStyle='#e2e8f0';ctx.lineWidth=1;
  ctx.strokeRect(pad.l,pad.t,W-pad.l-pad.r,H-pad.t-pad.b);
}
function drawDyn(r,S,k,mIn){
  const m=(mIn==null)?S[k][0]:mIn;
  const smp=sampleAt(S,m), ang=smp.ang, states=smp.states.split('').map(Number);
  $('mval').textContent=`m = ${Number(m).toFixed(3)}`;
  const {v0,d}=pattern(states);
  const b1=b1Coeff(ang,v0,d);

  // ① 开关角 α–m + 游标
  {
    const cv=$('cAng'),ctx=cv.getContext('2d'),W=cv.width,H=cv.height,pad={l:34,r:10,t:10,b:26};
    axis(ctx,W,H,pad);
    const ms=S.map(s=>s[0]), amax=90;
    const X=v=>pad.l+(v-S[0][0])/Math.max(S[S.length-1][0]-S[0][0],1e-6)*(W-pad.l-pad.r);
    const Y=v=>H-pad.b-v/amax*(H-pad.t-pad.b);
    const N=Math.max(...S.map(s=>s[1].length));
    ctx.lineWidth=1;
    for(let j=0;j<N;j++){
      ctx.beginPath();ctx.strokeStyle='rgba(43,108,176,.55)';
      S.forEach((s,i)=>{ const a=s[1][j]; if(a==null)return; i?ctx.lineTo(X(s[0]),Y(a)):ctx.moveTo(X(s[0]),Y(a)); });
      ctx.stroke();
    }
    ctx.strokeStyle='#c53030';ctx.lineWidth=1.5;ctx.beginPath();ctx.moveTo(X(m),pad.t);ctx.lineTo(X(m),H-pad.b);ctx.stroke();
    ang.forEach(a=>{ctx.beginPath();ctx.fillStyle='#c53030';ctx.arc(X(m),Y(a),2.6,0,7);ctx.fill();});
    ctx.fillStyle='#718096';ctx.font='10px Arial';ctx.textAlign='center';
    ctx.fillText(S[0][0].toFixed(2),pad.l,H-pad.b+14);ctx.fillText(S[S.length-1][0].toFixed(2),W-pad.r,H-pad.b+14);
    ctx.textAlign='right';ctx.fillText('90°',pad.l-4,pad.t+10);ctx.fillText('0°',pad.l-4,H-pad.b);
  }
  // ② 磁链轨迹
  {
    const cv=$('cFlux'),ctx=cv.getContext('2d'),W=cv.width,H=cv.height,pad={l:24,r:14,t:14,b:24};
    axis(ctx,W,H,pad);
    const fl=fluxLocus(ang,states), p=fl.pts, u=fl.edges;
    let mx=0; for(const q of p) mx=Math.max(mx,Math.abs(q[0]),Math.abs(q[1])); mx=mx||1;
    // 等比例坐标：取画布内切正方形，ψα/ψβ 使用同一尺度，轨迹不被压扁
    const side=Math.min(W-pad.l-pad.r,H-pad.t-pad.b);
    const cx=(pad.l+W-pad.r)/2, cy=(pad.t+H-pad.b)/2;
    const bx=cx-side/2, by=cy-side/2;
    const sc=side/2/mx*0.94;
    ctx.strokeStyle='#cbd5e0';ctx.lineWidth=.8;ctx.strokeRect(bx,by,side,side);
    ctx.strokeStyle='#90a4ae';ctx.lineWidth=.6;
    ctx.beginPath();ctx.moveTo(bx,cy);ctx.lineTo(bx+side,cy);ctx.moveTo(cx,by);ctx.lineTo(cx,by+side);ctx.stroke();
    ctx.beginPath();ctx.strokeStyle='#2b7a3d';ctx.lineWidth=1.4;
    p.forEach((q,i)=>{const x=cx+q[0]*sc,y=cy-q[1]*sc;i?ctx.lineTo(x,y):ctx.moveTo(x,y);});ctx.stroke();
    let rmin=1e9,rmax=0;for(const q of p){const rr=Math.hypot(q[0],q[1]);rmin=Math.min(rmin,rr);rmax=Math.max(rmax,rr);}
    ctx.fillStyle='#4a5568';ctx.font='10px Arial';ctx.textAlign='left';
    ctx.fillText(`圆度 rmin/rmax = ${(rmin/(rmax||1)).toFixed(3)}`,pad.l+2,H-6);
    // 时刻标记：滑条为波形横轴显示角 θ_d，磁链对应物理角 θ_d−30°
    const td=+($('tslider')?$('tslider').value:0), T=2*PI;
    const th=((td*DEG-PI/6)%T+T)%T;
    let jj=0; for(let i=0;i<u.length-1;i++) if(u[i]<=th+1e-12) jj=i;
    const fr=(th-u[jj])/Math.max(u[jj+1]-u[jj],1e-12);
    const hx=p[jj][0]+fr*(p[jj+1][0]-p[jj][0]), hy=p[jj][1]+fr*(p[jj+1][1]-p[jj][1]);
    const sx=cx+hx*sc, sy=cy-hy*sc;
    ctx.strokeStyle='rgba(221,107,32,.6)';ctx.lineWidth=.7;ctx.setLineDash([3,3]);
    ctx.beginPath();ctx.moveTo(bx,sy);ctx.lineTo(bx+side,sy);ctx.moveTo(sx,by);ctx.lineTo(sx,by+side);ctx.stroke();ctx.setLineDash([]);
    ctx.beginPath();ctx.fillStyle='#dd6b20';ctx.arc(sx,sy,4.5,0,7);ctx.fill();
    ctx.fillStyle='#dd6b20';ctx.font='10px Arial';ctx.textAlign='left';
    ctx.fillText(`θ_d=${td.toFixed(1)}°`,Math.min(sx+7,bx+side-52),Math.max(by+11,sy-7));
  }
  // ③ 线电压波形（横轴 +30° 显示偏移）
  {
    const cv=$('cVab'),ctx=cv.getContext('2d'),W=cv.width,H=cv.height,pad={l:46,r:10,t:10,b:30};
    axis(ctx,W,H,pad);
    const lw=lineVoltage(ang,states);
    const levels=[...new Set(lw.vals)].sort((a,b)=>b-a);
    const vmax=Math.max(1e-6,...lw.vals.map(Math.abs))*1.12;
    const X=v=>(v/(2*PI))*(W-pad.l-pad.r)+pad.l;
    const Y=v=>H-pad.b-(v+vmax)/(2*vmax)*(H-pad.t-pad.b);
    ctx.font='10px Arial';
    levels.forEach(v=>{
      ctx.strokeStyle=v===0?'#90a4ae':'#e2e8f0';ctx.lineWidth=v===0?0.8:0.6;
      ctx.setLineDash(v===0?[]:[3,3]);
      ctx.beginPath();ctx.moveTo(pad.l,Y(v));ctx.lineTo(W-pad.r,Y(v));ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle='#718096';ctx.textAlign='right';ctx.fillText(v.toFixed(0),pad.l-5,Y(v)+3);
    });
    ctx.beginPath();ctx.strokeStyle='#6b46c1';ctx.lineWidth=1.6;
    for(let i=0;i<lw.vals.length;i++){
      const x0=X(lw.edges[i]),x1=X(lw.edges[i+1]),y=Y(lw.vals[i]);
      if(i===0) ctx.moveTo(x0,y);
      else { ctx.lineTo(x0,Y(lw.vals[i-1])); ctx.lineTo(x0,y); } // 边界处垂直跳变
      ctx.lineTo(x1,y);
    }
    ctx.stroke();
    ctx.fillStyle='#718096';ctx.font='10px Arial';ctx.textAlign='center';
    [0,90,180,270,360].forEach(deg=>ctx.fillText(deg+'°',X(deg*DEG),H-pad.b+15));
    ctx.textAlign='left';ctx.fillStyle='#6b46c1';ctx.fillText('Vab（横轴 +30°）',pad.l+2,pad.t+11);
    // 时刻游标：滑条直接对应波形横轴角度
    const td=+($('tslider')?$('tslider').value:0), tdR=td*DEG;
    const xv=X(tdR);
    let qi=0; for(let i=0;i<lw.vals.length;i++) if(lw.edges[i]<=tdR+1e-12) qi=i;
    qi=Math.min(qi,lw.vals.length-1);
    const qv=lw.vals[qi], yv=Y(qv);
    ctx.strokeStyle='#dd6b20';ctx.lineWidth=1;ctx.setLineDash([4,3]);
    ctx.beginPath();ctx.moveTo(xv,pad.t);ctx.lineTo(xv,H-pad.b);ctx.stroke();ctx.setLineDash([]);
    ctx.beginPath();ctx.fillStyle='#dd6b20';ctx.arc(xv,yv,4.5,0,7);ctx.fill();
    ctx.fillStyle='#dd6b20';ctx.font='10px Arial';
    ctx.textAlign=(xv>W-pad.r-70)?'right':'left';
    ctx.fillText(`θ=${td.toFixed(1)}° Vab=${qv.toFixed(0)}`,xv+((xv>W-pad.r-70)?-6:6),pad.t+11);
  }
  // ④ 谐波柱状
  {
    const cv=$('cHarm'),ctx=cv.getContext('2d'),W=cv.width,H=cv.height,pad={l:34,r:10,t:10,b:40};
    axis(ctx,W,H,pad);
    const ratios=HSHOW.map(n=>Math.abs((Math.abs(b1)>1e-9?bCoeff(ang,v0,d,n)/b1:0))*100);
    const ymax=Math.max(0.5,...ratios)*1.1;
    const bw=(W-pad.l-pad.r)/HSHOW.length;
    ratios.forEach((v,i)=>{
      const h=v/ymax*(H-pad.t-pad.b);
      ctx.fillStyle='#2b6cb0';ctx.fillRect(pad.l+i*bw+1,H-pad.b-h,bw-2,h);
    });
    ctx.fillStyle='#718096';ctx.font='8px Arial';ctx.textAlign='center';
    HSHOW.forEach((n,i)=>ctx.fillText(String(n),pad.l+i*bw+bw/2,H-pad.b+12));
    ctx.textAlign='right';ctx.fillText(ymax.toFixed(0)+'%',pad.l-3,pad.t+9);ctx.fillText('0',pad.l-3,H-pad.b);
    ctx.textAlign='left';ctx.fillText('阶次 n（奇次非3倍）',pad.l+2,H-4);
  }
  // ④ WTHD 随 m
  {
    const cv=$('cWthd'),ctx=cv.getContext('2d'),W=cv.width,H=cv.height,pad={l:44,r:10,t:10,b:26};
    axis(ctx,W,H,pad);
    const ws=S.map(s=>wthdOf(s[1],s[2].split('').map(Number))).filter(v=>isFinite(v));
    if(ws.length){
      const mn=Math.min(...ws),mx=Math.max(...ws),span=(mx-mn)||1;
      const X=v=>pad.l+(v-S[0][0])/Math.max(S[S.length-1][0]-S[0][0],1e-6)*(W-pad.l-pad.r);
      const Y=v=>H-pad.b-(v-mn)/span*(H-pad.t-pad.b);
      ctx.beginPath();ctx.strokeStyle='#2c7a7b';ctx.lineWidth=1.4;
      S.forEach((s,i)=>{const v=wthdOf(s[1],s[2].split('').map(Number));if(!isFinite(v))return;i?ctx.lineTo(X(s[0]),Y(v)):ctx.moveTo(X(s[0]),Y(v));});ctx.stroke();
      const cur=wthdOf(ang,states);
      if(isFinite(cur)){ctx.beginPath();ctx.fillStyle='#c53030';ctx.arc(X(m),Y(cur),4,0,7);ctx.fill();}
      ctx.fillStyle='#718096';ctx.font='10px Arial';ctx.textAlign='right';
      ctx.fillText(mx.toFixed(3),pad.l-4,pad.t+10);ctx.fillText(mn.toFixed(3),pad.l-4,H-pad.b);
      ctx.textAlign='left';ctx.fillText(S[0][0].toFixed(2),pad.l,H-pad.b+14);
      ctx.textAlign='right';ctx.fillText(S[S.length-1][0].toFixed(2),W-pad.r,H-pad.b+14);
      ctx.textAlign='left';ctx.fillStyle='#c53030';ctx.fillText(`当前 ${isFinite(cur)?cur.toFixed(4):'—'}`,pad.l+4,pad.t+12);
    }
  }
}

function drawScatter(){
  const cv=$('scatter'),ctx=cv.getContext('2d');
  const W=cv.width,H=cv.height,pad={l:60,r:20,t:16,b:40};
  ctx.clearRect(0,0,W,H);
  const pts=current.filter(r=>r.round_med!=null&&r.wthd_med!=null);
  if(!pts.length)return;
  let xmin=Math.min(...pts.map(r=>r.round_med)),xmax=Math.max(...pts.map(r=>r.round_med));
  let ymin=Math.min(...pts.map(r=>r.wthd_med)),ymax=Math.max(...pts.map(r=>r.wthd_med));
  if(xmax-xmin<1e-6){xmin-=0.01;xmax+=0.01;} if(ymax-ymin<1e-6){ymin-=0.001;ymax+=0.001;}
  const X=v=>pad.l+(v-xmin)/(xmax-xmin)*(W-pad.l-pad.r);
  const Y=v=>H-pad.b-(v-ymin)/(ymax-ymin)*(H-pad.t-pad.b);
  ctx.strokeStyle='#e2e8f0';ctx.lineWidth=1;
  for(let i=0;i<=5;i++){
    let yy=pad.t+i*(H-pad.t-pad.b)/5,vv=ymax-i*(ymax-ymin)/5;
    ctx.beginPath();ctx.moveTo(pad.l,yy);ctx.lineTo(W-pad.r,yy);ctx.stroke();
    ctx.fillStyle='#718096';ctx.font='11px Arial';ctx.textAlign='right';ctx.fillText(vv.toFixed(3),pad.l-6,yy+4);
  }
  for(let i=0;i<=5;i++){
    let xx=pad.l+i*(W-pad.l-pad.r)/5,vv=xmin+i*(xmax-xmin)/5;
    ctx.fillStyle='#718096';ctx.textAlign='center';ctx.fillText(vv.toFixed(3),xx,H-pad.b+16);
  }
  const coords=[];
  pts.forEach(r=>{
    const x=X(r.round_med),y=Y(r.wthd_med),isSel=sel&&sel.file===r.file;
    ctx.beginPath();ctx.arc(x,y,isSel?5.6:3.6,0,7);
    ctx.fillStyle=r.is_vvvf==='yes'?'rgba(197,48,48,.78)':'rgba(43,108,176,.62)';ctx.fill();
    if(isSel){ctx.strokeStyle='#1a202c';ctx.lineWidth=1.6;ctx.stroke();}
    coords.push({x,y,file:r.file,rec:r});
  });
  ctx.fillStyle='#718096';ctx.font='11px Arial';ctx.textAlign='center';
  ctx.fillText('圆度中位 rmin/rmax（→1 趋圆）',pad.l+(W-pad.l-pad.r)/2,H-4);
  ctx.save();ctx.translate(14,pad.t+(H-pad.t-pad.b)/2);ctx.rotate(-Math.PI/2);
  ctx.fillText('WTHD 中位',0,0);ctx.restore();
  const locate=e=>{
    const rc=cv.getBoundingClientRect();
    const mx=(e.clientX-rc.left)*(W/rc.width),my=(e.clientY-rc.top)*(H/rc.height);
    let best=null,bd=1e9;
    coords.forEach(c=>{const dd=(c.x-mx)**2+(c.y-my)**2;if(dd<bd){bd=dd;best=c;}});
    return {best,bd};
  };
  cv.onmousemove=e=>{
    const {best,bd}=locate(e),tip=$('tip');
    if(best&&bd<400){
      const r=best.rec;
      const cat=r.disp_kind==='official'?'VVVF':(r.disp_kind==='vvvf-extra'?'复现分支':'衍生');
      tip.textContent=`${r.display}\n族 ${r.family} · ${cat}\n圆度 ${fmt(r.round_med,4)} · WTHD ${fmt(r.wthd_med,4)}`;
      tip.style.display='block';
      tip.style.left=(e.clientX+14)+'px';tip.style.top=(e.clientY+14)+'px';
      cv.style.cursor='pointer';
    }else{tip.style.display='none';cv.style.cursor='default';}
  };
  cv.onmouseleave=()=>{$('tip').style.display='none';};
  cv.onclick=e=>{
    const {best,bd}=locate(e);
    if(best&&bd<400)select(best.file);
  };
}

['f-kind','f-topo','f-method','f-family','f-n','q'].forEach(id=>$(id).addEventListener('input',render));
$('reset').onclick=()=>{
  $('f-kind').value='all';$('f-topo').value='all';$('f-method').value='all';
  $('f-family').value='';$('f-n').value='';$('q').value='';sel=null;render();
};
document.querySelectorAll('th').forEach(th=>th.onclick=()=>{
  const k=th.dataset.k;
  if(sortKey===k)sortAsc=!sortAsc;else{sortKey=k;sortAsc=true;}
  render();
});
render();
</script>
<div id="lightbox" title="点击关闭"><img id="lightboxImg" alt="放大图"></div>
<div id="tip"></div>
</body>
</html>
"""


def link_images_in_family_md(out: Path, img_base: str):
    """把族 md 中的 base64 / 相对路径图片改为可配置前缀的绝对路径引用。

    img_base 默认为交付目录绝对路径 D:/solutions_all；若上传到 GitHub，可传入
    https://raw.githubusercontent.com/<用户>/<仓库>/<分支> 作为 raw 前缀。
    """
    base = img_base.rstrip("/\\").replace("\\", "/")
    tables = out / "tables"
    stems = sorted({str(r["file"]).rsplit(".", 1)[0] for r in _read_csv(out / "index.csv")},
                   key=len, reverse=True)

    def stem_of(alt: str, fallback: str = ""):
        m = re.match(r"\s*([A-Za-z0-9]+)", alt)
        if m:
            for s in stems:
                if m.group(1).startswith(s):
                    return s
            return m.group(1)
        return fallback

    changed_files = 0
    changed_imgs = 0
    for md in tables.glob("*.md"):
        txt = md.read_text(encoding="utf-8")

        def repl_embedded(m):
            nonlocal changed_imgs
            alt = m.group(1)
            stem = stem_of(alt)
            changed_imgs += 1
            return f"![{alt}]({base}/figs_all/{stem}.png)"

        def repl_relative(m):
            nonlocal changed_imgs
            alt, folder, stem = m.group(1), m.group(2), m.group(3)
            changed_imgs += 1
            return f"![{alt}]({base}/figs_{folder}/{stem}.png)"

        new = re.sub(r"!\[([^\]]*)\]\(data:image/jpeg;base64,[^)]*\)", repl_embedded, txt)
        new = re.sub(r"!\[([^\]]*)\]\(\.\./figs_(all|vvvf)/([A-Za-z0-9]+)\.png\)",
                     repl_relative, new)
        new = re.sub(r"!\[([^\]]*)\]\((?:[A-Za-z]:)?[\\/][^)]*?/figs_(all|vvvf)/([A-Za-z0-9]+)\.png\)",
                     repl_relative, new)
        new = re.sub(r"\[`(figs_vvvf/([A-Za-z0-9]+)\.png)`\]\((?:[A-Za-z]:)?[\\/][^)]*\)",
                     lambda m: f"[`{m.group(1)}`]({base}/{m.group(1)})", new)
        new = re.sub(r"`(figs_vvvf/([A-Za-z0-9]+)\.png)`（同源副本）",
                     lambda m: f"[`{m.group(1)}`]({base}/{m.group(1)})", new)
        if new != txt:
            md.write_text(new, encoding="utf-8")
            changed_files += 1
    return changed_files, changed_imgs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--img-base", default=str(DEFAULT_OUT),
                    help="族md图片绝对路径前缀；GitHub raw 链接可传 "
                         "https://raw.githubusercontent.com/<用户>/<仓库>/<分支>")
    ap.add_argument("--no-link", action="store_true", help="不改写族md图片引用")
    ap.add_argument("--no-embed", action="store_true", help="兼容旧参数，等同 --no-link")
    args = ap.parse_args()
    out = args.out.resolve()

    recs, series = load_records(out, SAMPLE_CAP)
    payload = {"records": recs, "series": series}
    from datetime import datetime
    build = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    html = HTML.replace("__DATA__", json.dumps(payload, ensure_ascii=False,
                                                separators=(",", ":")))
    html = html.replace("__BUILD__", f"构建于 {build}")
    dst = out / "explorer.html"
    dst.write_text(html, encoding="utf-8")
    size_mb = dst.stat().st_size / 1024 / 1024
    total_pts = sum(len(v) for v in series.values())
    print(f"生成 {dst}（{len(recs)} 条记录，{total_pts} 个采样点，{size_mb:.2f} MB）")

    if not (args.no_link or args.no_embed):
        nf, ni = link_images_in_family_md(out, args.img_base)
        print(f"族md图片绝对路径引用：{nf} 个文件，{ni} 处图片，前缀 {args.img_base}")


if __name__ == "__main__":
    main()

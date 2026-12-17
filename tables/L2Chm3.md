# L2Chm3 开关角策略逐表分析

族 `L2Chm3`（电平 L2，CHMPWM，角数 N=1，脉冲数 K=3）共 6 条分支：复现 4 条，表外 2 条。

族的定义为相同电平、相同方法（SHE/CHM）与相同开关角数。每条分支仅在其真实有解 m 区间内分析，不外延拓；不连续处按段记录。分段明细见 `../analysis/analysis_segments.csv`，逐点磁链与谐波指标见 `../analysis/analysis_flux.csv`，均以 `file` 列关联 `../index.csv`。

## 族内开关角表对照

下表按文件名顺序列出本族各分支的关键量。同名族内不同后缀对应方程的不同解分支，其角度初值、有解区间与分段结构由此表客观呈现。

| 开关角表 | 类别 | s₀ | 有解 m 区间 | 点数 | 段数 | Ne 范围 | 圆度中位 | WTHD 中位 |
|---|---|---:|---|---:|---:|---|---:|---:|
| `L2Chm3Default.csv` | VVVF | 2 | [0.023, 1.272] | 1250 | 2 | 0–2 | 0.866 | 0.1366 |
| `L2Chm3Alt1.csv` | VVVF | 0 | [0.022, 1.273] | 1252 | 2 | 0–2 | 0.578 | 0.2231 |
| `L2Chm3Alt2.csv` | VVVF | 2 | [0.022, 1.273] | 1252 | 2 | 0–2 | 0.866 | 0.1366 |
| `L2Chm3Alt1.1.csv` | 复现分支 | 0 | [0.023, 1.272] | 1250 | 1 | 2–2 | 0.578 | 0.2254 |
| `L2Chm3Default.1.csv` | 衍生 | 2 | [0.020, 1.272] | 1253 | 2 | 0–2 | 0.866 | 0.1368 |
| `L2Chm3Alt1.2.csv` | 衍生 | 0 | [0.020, 1.272] | 1253 | 1 | 2–2 | 0.578 | 0.2257 |

---

### L2Chm3Default.csv

![L2Chm3Default 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm3Default.png)

（同图另存于 [`figs_vvvf/L2Chm3Default.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm3Default.png)）

- CHMPWM｜L2｜N=1｜K=3｜s₀=2｜L2Chm3Default。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.023, 1.272]（1250 点）；来源 enhanced:LHS。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.03°。主段 m∈[0.023, 1.228]，Ne=2，α∈[60.60°, 88.98°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.023, 0.439] | 0.867 | 0.152 | 0.807 | 0.2475 |
| [0.471, 0.887] | 0.866 | 0.150 | 0.450 | 0.1373 |
| [0.919, 1.272] | 0.866 | 0.148 | 0.120 | 0.0574 |

结论：m 由 0.023 增至 1.272 时，圆度由 0.867 基本不变至 0.866，纹波由 0.152 变为 0.148。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm3Alt1.csv

![L2Chm3Alt1 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm3Alt1.png)

（同图另存于 [`figs_vvvf/L2Chm3Alt1.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm3Alt1.png)）

- CHMPWM｜L2｜N=1｜K=3｜s₀=0｜L2Chm3Alt1。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.022, 1.273]（1252 点）；来源 global:multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.62°。主段 m∈[0.022, 1.272]，Ne=2，α∈[1.79°, 59.43°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.439] | 0.580 | 0.441 | 0.790 | 0.2809 |
| [0.471, 0.888] | 0.577 | 0.500 | 0.325 | 0.2188 |
| [0.920, 1.273] | 0.747 | 0.296 | 0.002 | 0.0955 |

结论：m 由 0.022 增至 1.273 时，圆度由 0.580 升高至 0.747，纹波由 0.441 变为 0.296。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm3Alt2.csv

![L2Chm3Alt2 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm3Alt2.png)

（同图另存于 [`figs_vvvf/L2Chm3Alt2.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm3Alt2.png)）

- CHMPWM｜L2｜N=1｜K=3｜s₀=2｜L2Chm3Alt2。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.022, 1.273]（1252 点）；来源 global:multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.03°。主段 m∈[0.022, 1.228]，Ne=2，α∈[60.57°, 88.98°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.439] | 0.867 | 0.152 | 0.807 | 0.2477 |
| [0.471, 0.888] | 0.866 | 0.150 | 0.450 | 0.1373 |
| [0.920, 1.273] | 0.866 | 0.148 | 0.118 | 0.0573 |

结论：m 由 0.022 增至 1.273 时，圆度由 0.867 基本不变至 0.866，纹波由 0.152 变为 0.148。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm3Alt1.1.csv（数据文件 L2Chm3Alt3.csv）

![L2Chm3Alt3 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm3Alt3.png)

（同图另存于 [`figs_vvvf/L2Chm3Alt3.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm3Alt3.png)）

- CHMPWM｜L2｜N=1｜K=3｜s₀=0｜L2Chm3Alt3。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.023, 1.272]（1250 点）；来源 enhanced:LHS。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.62°。主段 m∈[0.023, 1.272]，Ne=2，α∈[1.79°, 59.40°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.023, 0.439] | 0.580 | 0.441 | 0.789 | 0.2808 |
| [0.471, 0.855] | 0.577 | 0.498 | 0.345 | 0.2217 |
| [0.887, 1.272] | 0.723 | 0.329 | 0.006 | 0.1063 |

结论：m 由 0.023 增至 1.272 时，圆度由 0.580 升高至 0.723，纹波由 0.441 变为 0.329。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm3Default.1.csv（数据文件 L2Chm3Alt4.csv）

![L2Chm3Alt4 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm3Alt4.png)

- CHMPWM｜L2｜N=1｜K=3｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 1.272]（1253 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.03°。主段 m∈[0.020, 1.228]，Ne=2，α∈[60.52°, 88.98°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.437] | 0.867 | 0.152 | 0.808 | 0.2482 |
| [0.469, 0.886] | 0.866 | 0.150 | 0.450 | 0.1376 |
| [0.918, 1.272] | 0.866 | 0.148 | 0.120 | 0.0574 |

结论：m 由 0.020 增至 1.272 时，圆度由 0.867 基本不变至 0.866，纹波由 0.152 变为 0.148。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm3Alt1.2.csv（数据文件 L2Chm3Alt5.csv）

![L2Chm3Alt5 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm3Alt5.png)

- CHMPWM｜L2｜N=1｜K=3｜s₀=0｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 1.272]（1253 点）；来源 augment:independent-multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.62°。主段 m∈[0.020, 1.272]，Ne=2，α∈[1.79°, 59.48°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.437] | 0.580 | 0.441 | 0.793 | 0.2812 |
| [0.469, 0.854] | 0.577 | 0.497 | 0.346 | 0.2219 |
| [0.886, 1.272] | 0.723 | 0.328 | 0.007 | 0.1064 |

结论：m 由 0.020 增至 1.272 时，圆度由 0.580 升高至 0.723，纹波由 0.441 变为 0.328。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---
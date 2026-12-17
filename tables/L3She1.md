# L3She1 开关角策略逐表分析

族 `L3She1`（电平 L3，SHEPWM，角数 N=1，脉冲数 K=1）共 3 条分支：复现 2 条，表外 1 条。

族的定义为相同电平、相同方法（SHE/CHM）与相同开关角数。每条分支仅在其真实有解 m 区间内分析，不外延拓；不连续处按段记录。分段明细见 `../analysis/analysis_segments.csv`，逐点磁链与谐波指标见 `../analysis/analysis_flux.csv`，均以 `file` 列关联 `../index.csv`。

## 族内开关角表对照

下表按文件名顺序列出本族各分支的关键量。同名族内不同后缀对应方程的不同解分支，其角度初值、有解区间与分段结构由此表客观呈现。

| 开关角表 | 类别 | s₀ | 有解 m 区间 | 点数 | 段数 | Ne 范围 | 圆度中位 | WTHD 中位 |
|---|---|---:|---|---:|---:|---|---:|---:|
| `L3She1Default.csv` | VVVF | 1 | [0.022, 1.273] | 1252 | 2 | 0–2 | 0.869 | 0.0510 |
| `L3She1Default.1.csv` | 复现分支 | 1 | [0.023, 1.272] | 1250 | 1 | 2–2 | 0.871 | 0.0508 |
| `L3She1Default.2.csv` | 衍生 | 1 | [0.020, 1.272] | 1253 | 2 | 0–2 | 0.869 | 0.0548 |

---

### L3She1Default.csv

![L3She1Default 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3She1Default.png)

（同图另存于 [`figs_vvvf/L3She1Default.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3She1Default.png)）

- SHEPWM｜L3｜N=1｜K=1｜s₀=1｜L3She1Default。
- 方程：b₁=m，消去 {}。
- 有解域 m∈[0.022, 1.273]（1252 点）；来源 global:multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 1.42°。主段 m∈[0.023, 1.273]，Ne=2，α∈[1.11°, 88.96°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.406] | 0.866 | 0.137 | 0.696 | 0.2243 |
| [0.439, 0.856] | 0.899 | 0.108 | 0.085 | 0.0612 |
| [0.888, 1.273] | 0.914 | 0.091 | 0.000 | 0.0412 |

结论：m 由 0.022 增至 1.273 时，圆度由 0.866 升高至 0.914，纹波由 0.137 变为 0.091。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3She1Default.1.csv（数据文件 L3She1Alt1.csv）

![L3She1Alt1 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3She1Alt1.png)

（同图另存于 [`figs_vvvf/L3She1Alt1.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3She1Alt1.png)）

- SHEPWM｜L3｜N=1｜K=1｜s₀=1｜L3She1Alt1。
- 方程：b₁=m，消去 {}。
- 有解域 m∈[0.023, 1.272]（1250 点）；来源 enhanced:LHS。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.87°。主段 m∈[0.023, 1.272]，Ne=2，α∈[2.53°, 88.96°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.023, 0.439] | 0.866 | 0.138 | 0.650 | 0.2111 |
| [0.471, 0.855] | 0.902 | 0.105 | 0.067 | 0.0565 |
| [0.887, 1.272] | 0.915 | 0.090 | 0.000 | 0.0411 |

结论：m 由 0.023 增至 1.272 时，圆度由 0.866 升高至 0.915，纹波由 0.138 变为 0.090。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3She1Default.2.csv（数据文件 L3She1Alt2.csv）

![L3She1Alt2 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3She1Alt2.png)

- SHEPWM｜L3｜N=1｜K=1｜s₀=1｜表外解。
- 方程：b₁=m，消去 {}。
- 有解域 m∈[0.020, 1.272]（1253 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.87°。主段 m∈[0.023, 1.272]，Ne=2，α∈[2.53°, 88.96°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.373] | 0.867 | 0.137 | 0.740 | 0.2367 |
| [0.405, 0.822] | 0.892 | 0.115 | 0.114 | 0.0683 |
| [0.854, 1.272] | 0.918 | 0.087 | 0.000 | 0.0412 |

结论：m 由 0.020 增至 1.272 时，圆度由 0.867 升高至 0.918，纹波由 0.137 变为 0.087。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---
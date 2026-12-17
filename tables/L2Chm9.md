# L2Chm9 开关角策略逐表分析

族 `L2Chm9`（电平 L2，CHMPWM，角数 N=4，脉冲数 K=9）共 31 条分支：复现 9 条，表外 22 条。

族的定义为相同电平、相同方法（SHE/CHM）与相同开关角数。每条分支仅在其真实有解 m 区间内分析，不外延拓；不连续处按段记录。分段明细见 `../analysis/analysis_segments.csv`，逐点磁链与谐波指标见 `../analysis/analysis_flux.csv`，均以 `file` 列关联 `../index.csv`。

## 族内开关角表对照

下表按文件名顺序列出本族各分支的关键量。同名族内不同后缀对应方程的不同解分支，其角度初值、有解区间与分段结构由此表客观呈现。

| 开关角表 | 类别 | s₀ | 有解 m 区间 | 点数 | 段数 | Ne 范围 | 圆度中位 | WTHD 中位 |
|---|---|---:|---|---:|---:|---|---:|---:|
| `L2Chm9Alt1.csv` | VVVF | 0 | [0.290, 1.226] | 936 | 2 | 4–5 | 0.932 | 0.1024 |
| `L2Chm9Alt2.csv` | VVVF | 2 | [0.787, 1.267] | 481 | 1 | 5–5 | 0.917 | 0.0440 |
| `L2Chm9Alt3.csv` | VVVF | 2 | [0.232, 1.227] | 996 | 4 | 3–5 | 0.934 | 0.0601 |
| `L2Chm9Alt4.csv` | VVVF | 2 | [0.022, 1.225] | 1204 | 4 | 3–5 | 0.903 | 0.0805 |
| `L2Chm9Alt5.csv` | VVVF | 2 | [0.022, 0.920] | 899 | 1 | 5–5 | 0.867 | 0.0681 |
| `L2Chm9Alt6.csv` | VVVF | 0 | [0.022, 1.234] | 1213 | 5 | 3–5 | 0.909 | 0.0559 |
| `L2Chm9Alt7.csv` | VVVF | 0 | [0.023, 1.187] | 1165 | 2 | 4–5 | 0.874 | 0.0564 |
| `L2Chm9Alt8.csv` | VVVF | 2 | [0.022, 1.243] | 1222 | 5 | 3–5 | 0.866 | 0.0539 |
| `L2Chm9Alt6.1.csv` | 衍生 | 0 | [0.022, 1.165] | 1144 | 3 | 4–5 | 0.811 | 0.1002 |
| `L2Chm9Alt4.1.csv` | 衍生 | 2 | [0.022, 1.038] | 1017 | 3 | 3–5 | 0.622 | 0.1524 |
| `L2Chm9Alt3.1.csv` | 衍生 | 2 | [0.495, 1.222] | 728 | 3 | 4–5 | 0.891 | 0.0568 |
| `L2Chm9Alt2.1.csv` | 衍生 | 2 | [0.787, 1.223] | 437 | 2 | 4–5 | 0.867 | 0.0505 |
| `L2Chm9Alt5.1.csv` | 复现分支 | 2 | [0.916, 1.223] | 308 | 2 | 4–5 | 0.898 | 0.0326 |
| `L2Chm9Alt7.1.csv` | 衍生 | 0 | [0.862, 1.163] | 302 | 3 | 4–5 | 0.881 | 0.0586 |
| `L2Chm9Alt4.2.csv` | 衍生 | 2 | [0.973, 1.220] | 248 | 2 | 4–5 | 0.875 | 0.0413 |
| `L2Chm9Alt4.3.csv` | 衍生 | 2 | [0.973, 1.038] | 66 | 1 | 5–5 | 0.827 | 0.0635 |
| `L2Chm9Alt4.4.csv` | 衍生 | 2 | [0.020, 1.038] | 1019 | 4 | 2–5 | 0.615 | 0.1578 |
| `L2Chm9Alt8.1.csv` | 衍生 | 2 | [0.020, 1.269] | 1250 | 6 | 2–5 | 0.866 | 0.0523 |
| `L2Chm9Alt4.5.csv` | 衍生 | 2 | [0.020, 1.224] | 1205 | 4 | 3–5 | 0.903 | 0.0807 |
| `L2Chm9Alt5.2.csv` | 衍生 | 2 | [0.020, 0.921] | 902 | 1 | 5–5 | 0.867 | 0.0681 |
| `L2Chm9Alt3.2.csv` | 衍生 | 2 | [0.023, 1.230] | 1208 | 6 | 2–5 | 0.933 | 0.0794 |
| `L2Chm9Alt3.3.csv` | 衍生 | 2 | [0.494, 1.223] | 730 | 3 | 4–5 | 0.891 | 0.0568 |
| `L2Chm9Alt2.2.csv` | 衍生 | 2 | [0.785, 1.272] | 488 | 4 | 2–5 | 0.915 | 0.0429 |
| `L2Chm9Alt2.3.csv` | 衍生 | 2 | [0.785, 1.224] | 440 | 2 | 4–5 | 0.865 | 0.0505 |
| `L2Chm9Alt5.3.csv` | 衍生 | 2 | [0.917, 1.223] | 307 | 2 | 4–5 | 0.898 | 0.0326 |
| `L2Chm9Alt4.6.csv` | 衍生 | 2 | [0.973, 1.220] | 248 | 2 | 4–5 | 0.875 | 0.0413 |
| `L2Chm9Alt7.2.csv` | 衍生 | 0 | [0.020, 1.188] | 1169 | 2 | 4–5 | 0.876 | 0.0565 |
| `L2Chm9Alt6.2.csv` | 衍生 | 0 | [0.020, 1.166] | 1147 | 4 | 2–5 | 0.808 | 0.1058 |
| `L2Chm9Alt6.3.csv` | 衍生 | 0 | [0.020, 1.241] | 1222 | 6 | 2–5 | 0.909 | 0.0545 |
| `L2Chm9Alt1.1.csv` | 衍生 | 0 | [0.020, 1.226] | 1207 | 5 | 2–5 | 0.932 | 0.1587 |
| `L2Chm9Alt7.3.csv` | 衍生 | 0 | [0.862, 1.163] | 302 | 3 | 4–5 | 0.881 | 0.0586 |

---

### L2Chm9Alt1.csv

![L2Chm9Alt1 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt1.png)

（同图另存于 [`figs_vvvf/L2Chm9Alt1.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm9Alt1.png)）

- CHMPWM｜L2｜N=4｜K=9｜s₀=0｜L2Chm9Alt1。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.290, 1.226]（936 点）；来源 global:table。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.05°。主段 m∈[0.290, 1.180]，Ne=5，α∈[1.04°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.290, 0.602] | 0.932 | 0.071 | 0.626 | 0.1885 |
| [0.626, 0.938] | 0.928 | 0.075 | 0.351 | 0.1026 |
| [0.962, 1.226] | 0.942 | 0.060 | 0.091 | 0.0284 |

结论：m 由 0.290 增至 1.226 时，圆度由 0.932 基本不变至 0.942，纹波由 0.071 变为 0.060。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt2.csv

![L2Chm9Alt2 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt2.png)

（同图另存于 [`figs_vvvf/L2Chm9Alt2.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm9Alt2.png)）

- CHMPWM｜L2｜N=4｜K=9｜s₀=2｜L2Chm9Alt2。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.787, 1.267]（481 点）；来源 global:multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.56°。主段 m∈[0.787, 1.267]，Ne=5，α∈[1.39°, 41.29°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.787, 0.947] | 0.897 | 0.108 | 0.217 | 0.0807 |
| [0.959, 1.107] | 0.920 | 0.083 | 0.137 | 0.0429 |
| [1.119, 1.267] | 0.936 | 0.066 | 0.020 | 0.0211 |

结论：m 由 0.787 增至 1.267 时，圆度由 0.897 升高至 0.936，纹波由 0.108 变为 0.066。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt3.csv

![L2Chm9Alt3 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt3.png)

（同图另存于 [`figs_vvvf/L2Chm9Alt3.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm9Alt3.png)）

- CHMPWM｜L2｜N=4｜K=9｜s₀=2｜L2Chm9Alt3。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.232, 1.227]（996 点）；来源 global:table。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.16°。主段 m∈[0.254, 1.187]，Ne=5，α∈[1.02°, 87.22°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.232, 0.563] | 0.932 | 0.071 | 0.692 | 0.1057 |
| [0.589, 0.946] | 0.936 | 0.067 | 0.379 | 0.0586 |
| [0.971, 1.227] | 0.934 | 0.069 | 0.083 | 0.0221 |

结论：m 由 0.232 增至 1.227 时，圆度由 0.932 基本不变至 0.934，纹波由 0.071 变为 0.069。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt4.csv

![L2Chm9Alt4 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt4.png)

（同图另存于 [`figs_vvvf/L2Chm9Alt4.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm9Alt4.png)）

- CHMPWM｜L2｜N=4｜K=9｜s₀=2｜L2Chm9Alt4。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.022, 1.225]（1204 点）；来源 global:multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.05°。主段 m∈[0.090, 1.181]，Ne=5，α∈[1.01°, 58.83°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.361] | 0.877 | 0.135 | 0.864 | 0.1323 |
| [0.392, 0.824] | 0.903 | 0.103 | 0.494 | 0.0789 |
| [0.854, 1.225] | 0.912 | 0.092 | 0.132 | 0.0323 |

结论：m 由 0.022 增至 1.225 时，圆度由 0.877 升高至 0.912，纹波由 0.135 变为 0.092。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt5.csv

![L2Chm9Alt5 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt5.png)

（同图另存于 [`figs_vvvf/L2Chm9Alt5.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm9Alt5.png)）

- CHMPWM｜L2｜N=4｜K=9｜s₀=2｜L2Chm9Alt5。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.022, 0.920]（899 点）；来源 global:multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.05°。主段 m∈[0.022, 0.920]，Ne=5，α∈[20.13°, 79.84°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.321] | 0.867 | 0.144 | 0.858 | 0.0887 |
| [0.344, 0.620] | 0.867 | 0.146 | 0.596 | 0.0675 |
| [0.643, 0.920] | 0.867 | 0.145 | 0.336 | 0.0506 |

结论：m 由 0.022 增至 0.920 时，圆度由 0.867 基本不变至 0.867，纹波由 0.144 变为 0.145。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt6.csv

![L2Chm9Alt6 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt6.png)

（同图另存于 [`figs_vvvf/L2Chm9Alt6.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm9Alt6.png)）

- CHMPWM｜L2｜N=4｜K=9｜s₀=0｜L2Chm9Alt6。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.022, 1.234]（1213 点）；来源 global:multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.21°。主段 m∈[0.162, 1.110]，Ne=5，α∈[1.00°, 88.99°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.363] | 0.907 | 0.099 | 0.861 | 0.0913 |
| [0.394, 0.861] | 0.913 | 0.091 | 0.494 | 0.0561 |
| [0.892, 1.234] | 0.906 | 0.098 | 0.126 | 0.0276 |

结论：m 由 0.022 增至 1.234 时，圆度由 0.907 基本不变至 0.906，纹波由 0.099 变为 0.098。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt7.csv

![L2Chm9Alt7 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt7.png)

（同图另存于 [`figs_vvvf/L2Chm9Alt7.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm9Alt7.png)）

- CHMPWM｜L2｜N=4｜K=9｜s₀=0｜L2Chm9Alt7。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.023, 1.187]（1165 点）；来源 global:multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.02°。主段 m∈[0.023, 1.119]，Ne=5，α∈[9.72°, 88.16°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.023, 0.411] | 0.855 | 0.153 | 0.823 | 0.0854 |
| [0.440, 0.828] | 0.870 | 0.136 | 0.480 | 0.0565 |
| [0.858, 1.187] | 0.897 | 0.108 | 0.162 | 0.0324 |

结论：m 由 0.023 增至 1.187 时，圆度由 0.855 升高至 0.897，纹波由 0.153 变为 0.108。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt8.csv

![L2Chm9Alt8 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt8.png)

（同图另存于 [`figs_vvvf/L2Chm9Alt8.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm9Alt8.png)）

- CHMPWM｜L2｜N=4｜K=9｜s₀=2｜L2Chm9Alt8。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.022, 1.243]（1222 点）；来源 global:multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.15°。主段 m∈[0.184, 1.182]，Ne=5，α∈[61.41°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.366] | 0.866 | 0.148 | 0.858 | 0.0738 |
| [0.397, 0.867] | 0.866 | 0.148 | 0.501 | 0.0543 |
| [0.898, 1.243] | 0.866 | 0.147 | 0.133 | 0.0445 |

结论：m 由 0.022 增至 1.243 时，圆度由 0.866 基本不变至 0.866，纹波由 0.148 变为 0.147。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt6.1.csv（数据文件 L2Chm9Alt9.csv）

![L2Chm9Alt9 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt9.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=0｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.022, 1.165]（1144 点）；来源 global:multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.07°。主段 m∈[0.030, 1.087]，Ne=5，α∈[1.02°, 87.39°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.373] | 0.707 | 0.354 | 0.715 | 0.2196 |
| [0.403, 0.813] | 0.811 | 0.206 | 0.326 | 0.0994 |
| [0.842, 1.165] | 0.874 | 0.134 | 0.117 | 0.0411 |

结论：m 由 0.022 增至 1.165 时，圆度由 0.707 升高至 0.874，纹波由 0.354 变为 0.134。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt4.1.csv（数据文件 L2Chm9Alt10.csv）

![L2Chm9Alt10 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt10.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.022, 1.038]（1017 点）；来源 global:multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.11°。主段 m∈[0.033, 1.038]，Ne=5，α∈[1.48°, 60.18°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.282] | 0.450 | 0.805 | 0.782 | 0.2549 |
| [0.308, 0.673] | 0.630 | 0.449 | 0.330 | 0.1510 |
| [0.699, 1.038] | 0.785 | 0.241 | 0.096 | 0.0846 |

结论：m 由 0.022 增至 1.038 时，圆度由 0.450 升高至 0.785，纹波由 0.805 变为 0.241。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt3.1.csv（数据文件 L2Chm9Alt11.csv）

![L2Chm9Alt11 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt11.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.495, 1.222]（728 点）；来源 global:multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.05°。主段 m∈[0.734, 1.179]，Ne=5，α∈[10.81°, 82.06°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.495, 0.734] | 0.879 | 0.133 | 0.482 | 0.0817 |
| [0.737, 0.998] | 0.891 | 0.118 | 0.231 | 0.0559 |
| [1.016, 1.222] | 0.906 | 0.099 | 0.014 | 0.0296 |

结论：m 由 0.495 增至 1.222 时，圆度由 0.879 升高至 0.906，纹波由 0.133 变为 0.099。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt2.1.csv（数据文件 L2Chm9Alt12.csv）

![L2Chm9Alt12 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt12.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.787, 1.223]（437 点）；来源 global:multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.10°。主段 m∈[0.787, 1.186]，Ne=5，α∈[8.79°, 41.40°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.787, 0.932] | 0.856 | 0.156 | 0.129 | 0.0833 |
| [0.943, 1.088] | 0.863 | 0.146 | 0.011 | 0.0506 |
| [1.100, 1.223] | 0.916 | 0.088 | 0.000 | 0.0257 |

结论：m 由 0.787 增至 1.223 时，圆度由 0.856 升高至 0.916，纹波由 0.156 变为 0.088。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt5.1.csv（数据文件 L2Chm9Alt13.csv）

![L2Chm9Alt13 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt13.png)

（同图另存于 [`figs_vvvf/L2Chm9Alt13.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm9Alt13.png)）

- CHMPWM｜L2｜N=4｜K=9｜s₀=2｜L2Chm9Alt13。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.916, 1.223]（308 点）；来源 global:multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.28°。主段 m∈[0.916, 1.177]，Ne=5，α∈[11.20°, 75.85°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.916, 1.018] | 0.880 | 0.130 | 0.178 | 0.0410 |
| [1.026, 1.128] | 0.898 | 0.109 | 0.105 | 0.0325 |
| [1.136, 1.223] | 0.918 | 0.085 | 0.032 | 0.0240 |

结论：m 由 0.916 增至 1.223 时，圆度由 0.880 升高至 0.918，纹波由 0.130 变为 0.085。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt7.1.csv（数据文件 L2Chm9Alt14.csv）

![L2Chm9Alt14 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt14.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=0｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.862, 1.163]（302 点）；来源 global:multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.15°。主段 m∈[0.888, 1.115]，Ne=5，α∈[8.73°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.862, 0.954] | 0.776 | 0.247 | 0.000 | 0.0867 |
| [0.962, 1.062] | 0.878 | 0.128 | 0.000 | 0.0577 |
| [1.070, 1.163] | 0.900 | 0.105 | 0.000 | 0.0337 |

结论：m 由 0.862 增至 1.163 时，圆度由 0.776 升高至 0.900，纹波由 0.247 变为 0.105。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt4.2.csv（数据文件 L2Chm9Alt15.csv）

![L2Chm9Alt15 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt15.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.973, 1.220]（248 点）；来源 global:multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.23°。主段 m∈[0.973, 1.173]，Ne=5，α∈[9.85°, 59.05°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.973, 1.055] | 0.833 | 0.183 | 0.000 | 0.0601 |
| [1.061, 1.144] | 0.877 | 0.131 | 0.000 | 0.0414 |
| [1.150, 1.220] | 0.912 | 0.092 | 0.000 | 0.0265 |

结论：m 由 0.973 增至 1.220 时，圆度由 0.833 升高至 0.912，纹波由 0.183 变为 0.092。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt4.3.csv（数据文件 L2Chm9Alt16.csv）

![L2Chm9Alt16 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt16.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.973, 1.038]（66 点）；来源 global:multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.28°。主段 m∈[0.973, 1.038]，Ne=5，α∈[17.98°, 55.22°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.973, 0.994] | 0.818 | 0.201 | 0.000 | 0.0669 |
| [0.996, 1.016] | 0.827 | 0.191 | 0.000 | 0.0634 |
| [1.018, 1.038] | 0.837 | 0.180 | 0.009 | 0.0602 |

结论：m 由 0.973 增至 1.038 时，圆度由 0.818 升高至 0.837，纹波由 0.201 变为 0.180。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt4.4.csv（数据文件 L2Chm9Alt17.csv）

![L2Chm9Alt17 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt17.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 1.038]（1019 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.11°。主段 m∈[0.033, 1.038]，Ne=5，α∈[1.48°, 60.18°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.254] | 0.442 | 0.820 | 0.822 | 0.2644 |
| [0.281, 0.646] | 0.617 | 0.469 | 0.355 | 0.1566 |
| [0.672, 1.038] | 0.780 | 0.248 | 0.102 | 0.0868 |

结论：m 由 0.020 增至 1.038 时，圆度由 0.442 升高至 0.780，纹波由 0.820 变为 0.248。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt8.1.csv（数据文件 L2Chm9Alt18.csv）

![L2Chm9Alt18 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt18.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 1.269]（1250 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.38°。主段 m∈[0.184, 1.182]，Ne=5，α∈[61.41°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.404] | 0.866 | 0.148 | 0.848 | 0.0731 |
| [0.436, 0.948] | 0.866 | 0.148 | 0.452 | 0.0524 |
| [0.980, 1.269] | 0.866 | 0.147 | 0.090 | 0.0446 |

结论：m 由 0.020 增至 1.269 时，圆度由 0.866 基本不变至 0.866，纹波由 0.148 变为 0.147。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt4.5.csv（数据文件 L2Chm9Alt19.csv）

![L2Chm9Alt19 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt19.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 1.224]（1205 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.05°。主段 m∈[0.090, 1.181]，Ne=5，α∈[1.01°, 58.83°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.359] | 0.877 | 0.135 | 0.864 | 0.1325 |
| [0.390, 0.822] | 0.903 | 0.103 | 0.496 | 0.0791 |
| [0.853, 1.224] | 0.912 | 0.092 | 0.132 | 0.0323 |

结论：m 由 0.020 增至 1.224 时，圆度由 0.877 升高至 0.912，纹波由 0.135 变为 0.092。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt5.2.csv（数据文件 L2Chm9Alt20.csv）

![L2Chm9Alt20 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt20.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 0.921]（902 点）；来源 augment:independent-multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.06°。主段 m∈[0.020, 0.921]，Ne=5，α∈[20.12°, 79.85°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.320] | 0.867 | 0.144 | 0.859 | 0.0888 |
| [0.343, 0.620] | 0.867 | 0.145 | 0.596 | 0.0675 |
| [0.643, 0.921] | 0.867 | 0.145 | 0.336 | 0.0506 |

结论：m 由 0.020 增至 0.921 时，圆度由 0.867 基本不变至 0.867，纹波由 0.144 变为 0.145。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt3.2.csv（数据文件 L2Chm9Alt21.csv）

![L2Chm9Alt21 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt21.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.023, 1.230]（1208 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.18°。主段 m∈[0.254, 1.187]，Ne=5，α∈[1.02°, 87.22°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.023, 0.332] | 0.919 | 0.085 | 0.862 | 0.1312 |
| [0.363, 0.858] | 0.935 | 0.067 | 0.505 | 0.0776 |
| [0.889, 1.230] | 0.934 | 0.069 | 0.108 | 0.0251 |

结论：m 由 0.023 增至 1.230 时，圆度由 0.919 升高至 0.934，纹波由 0.085 变为 0.069。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt3.3.csv（数据文件 L2Chm9Alt22.csv）

![L2Chm9Alt22 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt22.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.494, 1.223]（730 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.05°。主段 m∈[0.734, 1.179]，Ne=5，α∈[10.81°, 82.06°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.494, 0.734] | 0.879 | 0.133 | 0.482 | 0.0818 |
| [0.737, 0.998] | 0.891 | 0.118 | 0.231 | 0.0558 |
| [1.017, 1.223] | 0.906 | 0.099 | 0.014 | 0.0295 |

结论：m 由 0.494 增至 1.223 时，圆度由 0.879 升高至 0.906，纹波由 0.133 变为 0.099。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt2.2.csv（数据文件 L2Chm9Alt23.csv）

![L2Chm9Alt23 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt23.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.785, 1.272]（488 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.82°。主段 m∈[0.785, 1.268]，Ne=5，α∈[1.26°, 41.37°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.785, 0.959] | 0.898 | 0.108 | 0.215 | 0.0795 |
| [0.972, 1.147] | 0.923 | 0.080 | 0.118 | 0.0375 |
| [1.159, 1.272] | 0.923 | 0.081 | 0.004 | 0.0274 |

结论：m 由 0.785 增至 1.272 时，圆度由 0.898 升高至 0.923，纹波由 0.108 变为 0.081。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt2.3.csv（数据文件 L2Chm9Alt24.csv）

![L2Chm9Alt24 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt24.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.785, 1.224]（440 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.17°。主段 m∈[0.785, 1.186]，Ne=5，α∈[8.60°, 41.41°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.785, 0.931] | 0.856 | 0.157 | 0.130 | 0.0836 |
| [0.942, 1.088] | 0.863 | 0.146 | 0.011 | 0.0507 |
| [1.100, 1.224] | 0.916 | 0.088 | 0.000 | 0.0256 |

结论：m 由 0.785 增至 1.224 时，圆度由 0.856 升高至 0.916，纹波由 0.157 变为 0.088。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt5.3.csv（数据文件 L2Chm9Alt25.csv）

![L2Chm9Alt25 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt25.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.917, 1.223]（307 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.18°。主段 m∈[0.917, 1.177]，Ne=5，α∈[11.20°, 75.85°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.917, 1.019] | 0.880 | 0.129 | 0.178 | 0.0409 |
| [1.026, 1.128] | 0.898 | 0.108 | 0.105 | 0.0325 |
| [1.136, 1.223] | 0.918 | 0.085 | 0.032 | 0.0240 |

结论：m 由 0.917 增至 1.223 时，圆度由 0.880 升高至 0.918，纹波由 0.129 变为 0.085。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt4.6.csv（数据文件 L2Chm9Alt26.csv）

![L2Chm9Alt26 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt26.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.973, 1.220]（248 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.23°。主段 m∈[0.973, 1.173]，Ne=5，α∈[9.85°, 59.05°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.973, 1.055] | 0.833 | 0.183 | 0.000 | 0.0601 |
| [1.061, 1.144] | 0.877 | 0.131 | 0.000 | 0.0414 |
| [1.150, 1.220] | 0.912 | 0.092 | 0.000 | 0.0265 |

结论：m 由 0.973 增至 1.220 时，圆度由 0.833 升高至 0.912，纹波由 0.183 变为 0.092。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt7.2.csv（数据文件 L2Chm9Alt27.csv）

![L2Chm9Alt27 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt27.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=0｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 1.188]（1169 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.02°。主段 m∈[0.020, 1.119]，Ne=5，α∈[9.72°, 88.16°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.409] | 0.857 | 0.151 | 0.824 | 0.0856 |
| [0.439, 0.828] | 0.871 | 0.136 | 0.482 | 0.0566 |
| [0.858, 1.188] | 0.897 | 0.109 | 0.161 | 0.0324 |

结论：m 由 0.020 增至 1.188 时，圆度由 0.857 升高至 0.897，纹波由 0.151 变为 0.109。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt6.2.csv（数据文件 L2Chm9Alt28.csv）

![L2Chm9Alt28 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt28.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=0｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 1.166]（1147 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.07°。主段 m∈[0.030, 1.087]，Ne=5，α∈[1.02°, 87.39°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.343] | 0.679 | 0.409 | 0.761 | 0.2339 |
| [0.372, 0.784] | 0.807 | 0.211 | 0.345 | 0.1050 |
| [0.813, 1.166] | 0.871 | 0.137 | 0.124 | 0.0426 |

结论：m 由 0.020 增至 1.166 时，圆度由 0.679 升高至 0.871，纹波由 0.409 变为 0.137。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt6.3.csv（数据文件 L2Chm9Alt29.csv）

![L2Chm9Alt29 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt29.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=0｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 1.241]（1222 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.25°。主段 m∈[0.162, 1.110]，Ne=5，α∈[1.00°, 88.99°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.395] | 0.907 | 0.099 | 0.851 | 0.0904 |
| [0.427, 0.896] | 0.911 | 0.093 | 0.468 | 0.0535 |
| [0.927, 1.241] | 0.907 | 0.098 | 0.102 | 0.0272 |

结论：m 由 0.020 增至 1.241 时，圆度由 0.907 基本不变至 0.907，纹波由 0.099 变为 0.098。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt1.1.csv（数据文件 L2Chm9Alt30.csv）

![L2Chm9Alt30 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt30.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=0｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 1.226]（1207 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.07°。主段 m∈[0.285, 1.180]，Ne=5，α∈[1.02°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.298] | 0.924 | 0.082 | 0.844 | 0.2590 |
| [0.329, 0.793] | 0.931 | 0.072 | 0.533 | 0.1589 |
| [0.824, 1.226] | 0.937 | 0.064 | 0.139 | 0.0422 |

结论：m 由 0.020 增至 1.226 时，圆度由 0.924 升高至 0.937，纹波由 0.082 变为 0.064。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm9Alt7.3.csv（数据文件 L2Chm9Alt31.csv）

![L2Chm9Alt31 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm9Alt31.png)

- CHMPWM｜L2｜N=4｜K=9｜s₀=0｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.862, 1.163]（302 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.15°。主段 m∈[0.888, 1.115]，Ne=5，α∈[8.73°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.862, 0.954] | 0.776 | 0.247 | 0.000 | 0.0867 |
| [0.962, 1.062] | 0.878 | 0.128 | 0.000 | 0.0577 |
| [1.070, 1.163] | 0.900 | 0.105 | 0.000 | 0.0337 |

结论：m 由 0.862 增至 1.163 时，圆度由 0.776 升高至 0.900，纹波由 0.247 变为 0.105。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---
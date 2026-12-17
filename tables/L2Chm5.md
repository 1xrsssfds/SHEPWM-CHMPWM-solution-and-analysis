# L2Chm5 开关角策略逐表分析

族 `L2Chm5`（电平 L2，CHMPWM，角数 N=2，脉冲数 K=5）共 10 条分支：复现 3 条，表外 7 条。

族的定义为相同电平、相同方法（SHE/CHM）与相同开关角数。每条分支仅在其真实有解 m 区间内分析，不外延拓；不连续处按段记录。分段明细见 `../analysis/analysis_segments.csv`，逐点磁链与谐波指标见 `../analysis/analysis_flux.csv`，均以 `file` 列关联 `../index.csv`。

## 族内开关角表对照

下表按文件名顺序列出本族各分支的关键量。同名族内不同后缀对应方程的不同解分支，其角度初值、有解区间与分段结构由此表客观呈现。

| 开关角表 | 类别 | s₀ | 有解 m 区间 | 点数 | 段数 | Ne 范围 | 圆度中位 | WTHD 中位 |
|---|---|---:|---|---:|---:|---|---:|---:|
| `L2Chm5Alt1.csv` | VVVF | 2 | [0.022, 1.271] | 1250 | 2 | 2–3 | 0.866 | 0.1514 |
| `L2Chm5Alt2.csv` | VVVF | 0 | [0.063, 1.243] | 1181 | 3 | 2–3 | 0.892 | 0.1363 |
| `L2Chm5Alt3.csv` | VVVF | 2 | [0.022, 1.270] | 1249 | 4 | 0–3 | 0.866 | 0.0782 |
| `L2Chm5Alt3.1.csv` | 衍生 | 2 | [0.022, 1.273] | 1252 | 2 | 2–3 | 0.542 | 0.2951 |
| `L2Chm5Alt2.1.csv` | 衍生 | 0 | [0.022, 0.931] | 910 | 2 | 2–3 | 0.388 | 0.4432 |
| `L2Chm5Alt1.1.csv` | 衍生 | 2 | [0.020, 1.272] | 1253 | 2 | 2–3 | 0.866 | 0.1516 |
| `L2Chm5Alt3.2.csv` | 衍生 | 2 | [0.020, 1.272] | 1253 | 2 | 2–3 | 0.542 | 0.2958 |
| `L2Chm5Alt3.3.csv` | 衍生 | 2 | [0.020, 1.272] | 1253 | 4 | 0–3 | 0.866 | 0.0766 |
| `L2Chm5Alt2.2.csv` | 衍生 | 0 | [0.020, 1.242] | 1223 | 3 | 2–3 | 0.892 | 0.1418 |
| `L2Chm5Alt2.3.csv` | 衍生 | 0 | [0.020, 0.932] | 913 | 2 | 2–3 | 0.388 | 0.4438 |

---

### L2Chm5Alt1.csv

![L2Chm5Alt1 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm5Alt1.png)

（同图另存于 [`figs_vvvf/L2Chm5Alt1.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm5Alt1.png)）

- CHMPWM｜L2｜N=2｜K=5｜s₀=2｜L2Chm5Alt1。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.022, 1.271]（1250 点）；来源 global:multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.59°。主段 m∈[0.036, 1.271]，Ne=3，α∈[1.01°, 59.07°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.374] | 0.848 | 0.179 | 0.849 | 0.2623 |
| [0.406, 0.822] | 0.866 | 0.150 | 0.496 | 0.1519 |
| [0.854, 1.271] | 0.879 | 0.131 | 0.115 | 0.0582 |

结论：m 由 0.022 增至 1.271 时，圆度由 0.848 升高至 0.879，纹波由 0.179 变为 0.131。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm5Alt2.csv

![L2Chm5Alt2 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm5Alt2.png)

（同图另存于 [`figs_vvvf/L2Chm5Alt2.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm5Alt2.png)）

- CHMPWM｜L2｜N=2｜K=5｜s₀=0｜L2Chm5Alt2。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.063, 1.243]（1181 点）；来源 global:multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.03°。主段 m∈[0.136, 1.197]，Ne=3，α∈[1.01°, 88.98°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.063, 0.426] | 0.901 | 0.107 | 0.808 | 0.2465 |
| [0.456, 0.879] | 0.883 | 0.124 | 0.447 | 0.1330 |
| [0.910, 1.243] | 0.896 | 0.109 | 0.113 | 0.0409 |

结论：m 由 0.063 增至 1.243 时，圆度由 0.901 基本不变至 0.896，纹波由 0.107 变为 0.109。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm5Alt3.csv

![L2Chm5Alt3 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm5Alt3.png)

（同图另存于 [`figs_vvvf/L2Chm5Alt3.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm5Alt3.png)）

- CHMPWM｜L2｜N=2｜K=5｜s₀=2｜L2Chm5Alt3。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.022, 1.270]（1249 点）；来源 global:multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.24°。主段 m∈[0.090, 1.229]，Ne=3，α∈[61.17°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.406] | 0.866 | 0.149 | 0.842 | 0.1290 |
| [0.438, 0.886] | 0.866 | 0.148 | 0.474 | 0.0788 |
| [0.918, 1.270] | 0.866 | 0.147 | 0.113 | 0.0476 |

结论：m 由 0.022 增至 1.270 时，圆度由 0.866 基本不变至 0.866，纹波由 0.149 变为 0.147。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm5Alt3.1.csv（数据文件 L2Chm5Alt4.csv）

![L2Chm5Alt4 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm5Alt4.png)

- CHMPWM｜L2｜N=2｜K=5｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.022, 1.273]（1252 点）；来源 global:multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.03°。主段 m∈[0.022, 1.239]，Ne=3，α∈[36.23°, 71.62°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.439] | 0.267 | 1.178 | 0.000 | 2.1922 |
| [0.471, 0.888] | 0.529 | 0.672 | 0.000 | 0.2992 |
| [0.920, 1.273] | 0.784 | 0.253 | 0.000 | 0.0946 |

结论：m 由 0.022 增至 1.273 时，圆度由 0.267 升高至 0.784，纹波由 1.178 变为 0.253。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm5Alt2.1.csv（数据文件 L2Chm5Alt5.csv）

![L2Chm5Alt5 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm5Alt5.png)

- CHMPWM｜L2｜N=2｜K=5｜s₀=0｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.022, 0.931]（910 点）；来源 global:multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.02°。主段 m∈[0.022, 0.887]，Ne=3，α∈[30.03°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.325] | 0.265 | 1.159 | 0.000 | 2.5978 |
| [0.348, 0.651] | 0.301 | 1.066 | 0.000 | 0.4628 |
| [0.674, 0.931] | 0.520 | 0.648 | 0.000 | 0.2176 |

结论：m 由 0.022 增至 0.931 时，圆度由 0.265 升高至 0.520，纹波由 1.159 变为 0.648。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm5Alt1.1.csv（数据文件 L2Chm5Alt6.csv）

![L2Chm5Alt6 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm5Alt6.png)

- CHMPWM｜L2｜N=2｜K=5｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 1.272]（1253 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.73°。主段 m∈[0.036, 1.272]，Ne=3，α∈[1.01°, 59.07°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.373] | 0.846 | 0.182 | 0.849 | 0.2627 |
| [0.405, 0.822] | 0.866 | 0.150 | 0.496 | 0.1521 |
| [0.854, 1.272] | 0.879 | 0.132 | 0.114 | 0.0582 |

结论：m 由 0.020 增至 1.272 时，圆度由 0.846 升高至 0.879，纹波由 0.182 变为 0.132。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm5Alt3.2.csv（数据文件 L2Chm5Alt7.csv）

![L2Chm5Alt7 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm5Alt7.png)

- CHMPWM｜L2｜N=2｜K=5｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 1.272]（1253 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.03°。主段 m∈[0.020, 1.239]，Ne=3，α∈[36.21°, 71.66°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.437] | 0.269 | 1.173 | 0.000 | 2.3015 |
| [0.469, 0.886] | 0.528 | 0.674 | 0.000 | 0.3004 |
| [0.918, 1.272] | 0.783 | 0.254 | 0.000 | 0.0950 |

结论：m 由 0.020 增至 1.272 时，圆度由 0.269 升高至 0.783，纹波由 1.173 变为 0.254。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm5Alt3.3.csv（数据文件 L2Chm5Alt8.csv）

![L2Chm5Alt8 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm5Alt8.png)

- CHMPWM｜L2｜N=2｜K=5｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 1.272]（1253 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.26°。主段 m∈[0.090, 1.229]，Ne=3，α∈[61.17°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.437] | 0.866 | 0.149 | 0.831 | 0.1275 |
| [0.469, 0.918] | 0.866 | 0.148 | 0.449 | 0.0758 |
| [0.950, 1.272] | 0.866 | 0.147 | 0.096 | 0.0470 |

结论：m 由 0.020 增至 1.272 时，圆度由 0.866 基本不变至 0.866，纹波由 0.149 变为 0.147。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm5Alt2.2.csv（数据文件 L2Chm5Alt9.csv）

![L2Chm5Alt9 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm5Alt9.png)

- CHMPWM｜L2｜N=2｜K=5｜s₀=0｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 1.242]（1223 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.03°。主段 m∈[0.136, 1.197]，Ne=3，α∈[1.01°, 88.98°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.396] | 0.899 | 0.110 | 0.833 | 0.2552 |
| [0.427, 0.866] | 0.883 | 0.123 | 0.464 | 0.1383 |
| [0.897, 1.242] | 0.896 | 0.109 | 0.116 | 0.0420 |

结论：m 由 0.020 增至 1.242 时，圆度由 0.899 基本不变至 0.896，纹波由 0.110 变为 0.109。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm5Alt2.3.csv（数据文件 L2Chm5Alt10.csv）

![L2Chm5Alt10 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm5Alt10.png)

- CHMPWM｜L2｜N=2｜K=5｜s₀=0｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 0.932]（913 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.02°。主段 m∈[0.020, 0.887]，Ne=3，α∈[30.03°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.324] | 0.271 | 1.150 | 0.000 | 2.7184 |
| [0.347, 0.651] | 0.301 | 1.066 | 0.000 | 0.4635 |
| [0.674, 0.932] | 0.520 | 0.647 | 0.000 | 0.2174 |

结论：m 由 0.020 增至 0.932 时，圆度由 0.271 升高至 0.520，纹波由 1.150 变为 0.647。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---
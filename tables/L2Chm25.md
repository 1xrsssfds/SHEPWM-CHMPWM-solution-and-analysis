# L2Chm25 开关角策略逐表分析

族 `L2Chm25`（电平 L2，CHMPWM，角数 N=12，脉冲数 K=25）共 38 条分支：复现 19 条，表外 19 条。

族的定义为相同电平、相同方法（SHE/CHM）与相同开关角数。每条分支仅在其真实有解 m 区间内分析，不外延拓；不连续处按段记录。分段明细见 `../analysis/analysis_segments.csv`，逐点磁链与谐波指标见 `../analysis/analysis_flux.csv`，均以 `file` 列关联 `../index.csv`。

## 族内开关角表对照

下表按文件名顺序列出本族各分支的关键量。同名族内不同后缀对应方程的不同解分支，其角度初值、有解区间与分段结构由此表客观呈现。

| 开关角表 | 类别 | s₀ | 有解 m 区间 | 点数 | 段数 | Ne 范围 | 圆度中位 | WTHD 中位 |
|---|---|---:|---|---:|---:|---|---:|---:|
| `L2Chm25Alt2.csv` | VVVF | 0 | [0.646, 1.046] | 397 | 10 | 4–13 | 0.957 | 0.0979 |
| `L2Chm25Alt3.csv` | VVVF | 2 | [1.088, 1.212] | 125 | 4 | 10–13 | 0.975 | 0.0081 |
| `L2Chm25Alt4.csv` | VVVF | 0 | [0.838, 1.210] | 373 | 7 | 10–13 | 0.969 | 0.0205 |
| `L2Chm25Alt5.csv` | VVVF | 0 | [0.623, 1.193] | 571 | 11 | 7–13 | 0.956 | 0.0254 |
| `L2Chm25Alt6.csv` | VVVF | 2 | [0.739, 1.178] | 440 | 4 | 11–13 | 0.968 | 0.0158 |
| `L2Chm25Alt7.csv` | VVVF | 2 | [0.416, 1.161] | 746 | 6 | 10–13 | 0.958 | 0.0180 |
| `L2Chm25Alt8.csv` | VVVF | 0 | [0.833, 1.165] | 333 | 4 | 10–13 | 0.968 | 0.0118 |
| `L2Chm25Alt9.csv` | VVVF | 0 | [0.021, 1.158] | 1137 | 11 | 7–13 | 0.958 | 0.0238 |
| `L2Chm25Alt10.csv` | VVVF | 2 | [0.023, 1.153] | 1128 | 11 | 7–13 | 0.947 | 0.0222 |
| `L2Chm25Alt12.csv` | VVVF | 2 | [0.021, 1.147] | 1126 | 10 | 8–13 | 0.950 | 0.0222 |
| `L2Chm25Alt14.csv` | VVVF | 0 | [0.023, 1.068] | 1043 | 8 | 9–13 | 0.938 | 0.0213 |
| `L2Chm25Alt15.csv` | VVVF | 0 | [0.020, 1.136] | 1117 | 6 | 9–13 | 0.939 | 0.0188 |
| `L2Chm25Alt16.csv` | VVVF | 2 | [0.021, 1.117] | 1093 | 9 | 8–13 | 0.930 | 0.0201 |
| `L2Chm25Alt17.csv` | VVVF | 2 | [0.022, 1.079] | 1055 | 8 | 9–13 | 0.920 | 0.0227 |
| `L2Chm25Alt18.csv` | VVVF | 2 | [0.020, 1.129] | 1102 | 6 | 9–13 | 0.932 | 0.0204 |
| `L2Chm25Alt19.csv` | VVVF | 0 | [0.021, 1.098] | 1076 | 12 | 6–13 | 0.903 | 0.0253 |
| `L2Chm25Alt20.csv` | VVVF | 2 | [0.022, 1.053] | 991 | 13 | 7–13 | 0.866 | 0.0428 |
| `L2Chm25Alt6.1.csv` | 衍生 | 2 | [0.400, 1.154] | 755 | 5 | 11–13 | 0.934 | 0.0283 |
| `L2Chm25Alt3.1.csv` | 衍生 | 2 | [0.651, 1.186] | 521 | 29 | 12–13 | 0.955 | 0.0327 |
| `L2Chm25Alt15.1.csv` | 衍生 | 0 | [0.022, 0.470] | 449 | 1 | 13–13 | 0.511 | 0.1970 |
| `L2Chm25Alt2.1.csv` | 衍生 | 0 | [0.973, 1.213] | 212 | 3 | 11–13 | 0.971 | 0.0206 |
| `L2Chm25Alt6.2.csv` | 复现分支 | 2 | [0.951, 1.162] | 212 | 2 | 12–13 | 0.970 | 0.0106 |
| `L2Chm25Alt2.2.csv` | 衍生 | 2 | [1.025, 1.197] | 173 | 6 | 11–13 | 0.974 | 0.0109 |
| `L2Chm25Alt4.1.csv` | 复现分支 | 0 | [1.094, 1.194] | 101 | 3 | 11–13 | 0.975 | 0.0076 |
| `L2Chm25Alt18.1.csv` | 衍生 | 2 | [0.020, 0.338] | 319 | 11 | 3–13 | 0.713 | 0.1091 |
| `L2Chm25Alt7.1.csv` | 衍生 | 2 | [0.020, 0.582] | 563 | 8 | 5–13 | 0.845 | 0.0706 |
| `L2Chm25Alt18.2.csv` | 衍生 | 2 | [0.020, 1.016] | 997 | 10 | 5–13 | 0.936 | 0.0440 |
| `L2Chm25Alt7.2.csv` | 衍生 | 2 | [0.020, 0.645] | 626 | 10 | 3–13 | 0.779 | 0.1259 |
| `L2Chm25Alt6.3.csv` | 衍生 | 2 | [0.479, 1.163] | 685 | 4 | 10–13 | 0.949 | 0.0184 |
| `L2Chm25Alt12.1.csv` | 衍生 | 2 | [0.020, 1.148] | 1129 | 12 | 6–13 | 0.936 | 0.0302 |
| `L2Chm25Alt15.2.csv` | 衍生 | 0 | [0.020, 0.473] | 454 | 1 | 13–13 | 0.511 | 0.1966 |
| `L2Chm25Alt15.3.csv` | 衍生 | 0 | [0.020, 0.473] | 454 | 1 | 13–13 | 0.612 | 0.2008 |
| `L2Chm25Alt15.4.csv` | 衍生 | 0 | [0.020, 1.154] | 1135 | 5 | 9–13 | 0.886 | 0.0508 |
| `L2Chm25Alt15.5.csv` | 衍生 | 0 | [0.020, 0.773] | 754 | 7 | 5–11 | 0.873 | 0.0626 |
| `L2Chm25Alt8.1.csv` | 衍生 | 0 | [0.041, 1.125] | 1085 | 10 | 6–13 | 0.937 | 0.0629 |
| `L2Chm25Alt9.1.csv` | 衍生 | 0 | [0.055, 0.368] | 314 | 7 | 6–13 | 0.821 | 0.0751 |
| `L2Chm25Alt15.6.csv` | 衍生 | 0 | [0.058, 1.067] | 1010 | 7 | 8–12 | 0.920 | 0.0296 |
| `L2Chm25Alt15.7.csv` | 衍生 | 0 | [0.020, 1.155] | 1136 | 9 | 9–13 | 0.942 | 0.0220 |

---

### L2Chm25Alt2.csv

![L2Chm25Alt2 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt2.png)

（同图另存于 [`figs_vvvf/L2Chm25Alt2.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm25Alt2.png)）

- CHMPWM｜L2｜N=12｜K=25｜s₀=0｜L2Chm25Alt2。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.646, 1.046]（397 点）；来源 global:table-rescue。
- 分段：10 段（不连续成因 Ne_change×9），最大相邻角跃变 0.06°。主段 m∈[0.923, 1.046]，Ne=13，α∈[1.41°, 86.08°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.646, 0.740] | 0.954 | 0.048 | 0.424 | 0.1247 |
| [0.750, 0.872] | 0.955 | 0.046 | 0.330 | 0.0956 |
| [0.882, 1.046] | 0.962 | 0.039 | 0.198 | 0.0568 |

结论：m 由 0.646 增至 1.046 时，圆度由 0.954 基本不变至 0.962，纹波由 0.048 变为 0.039。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt3.csv

![L2Chm25Alt3 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt3.png)

（同图另存于 [`figs_vvvf/L2Chm25Alt3.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm25Alt3.png)）

- CHMPWM｜L2｜N=12｜K=25｜s₀=2｜L2Chm25Alt3。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[1.088, 1.212]（125 点）；来源 global:table-rescue。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.14°。主段 m∈[1.088, 1.172]，Ne=13，α∈[1.72°, 86.35°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.088, 1.132] | 0.974 | 0.027 | 0.088 | 0.0130 |
| [1.135, 1.177] | 0.976 | 0.025 | 0.047 | 0.0071 |
| [1.180, 1.212] | 0.975 | 0.025 | 0.011 | 0.0071 |

结论：m 由 1.088 增至 1.212 时，圆度由 0.974 基本不变至 0.975，纹波由 0.027 变为 0.025。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt4.csv

![L2Chm25Alt4 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt4.png)

（同图另存于 [`figs_vvvf/L2Chm25Alt4.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm25Alt4.png)）

- CHMPWM｜L2｜N=12｜K=25｜s₀=0｜L2Chm25Alt4。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.838, 1.210]（373 点）；来源 global:table-rescue。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.20°。主段 m∈[0.922, 1.095]，Ne=13，α∈[1.28°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.838, 0.933] | 0.961 | 0.040 | 0.283 | 0.0331 |
| [0.942, 1.095] | 0.969 | 0.032 | 0.169 | 0.0204 |
| [1.096, 1.210] | 0.974 | 0.026 | 0.048 | 0.0081 |

结论：m 由 0.838 增至 1.210 时，圆度由 0.961 升高至 0.974，纹波由 0.040 变为 0.026。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt5.csv

![L2Chm25Alt5 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt5.png)

（同图另存于 [`figs_vvvf/L2Chm25Alt5.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm25Alt5.png)）

- CHMPWM｜L2｜N=12｜K=25｜s₀=0｜L2Chm25Alt5。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.623, 1.193]（571 点）；来源 global:table-rescue。
- 分段：11 段（不连续成因 Ne_change×10），最大相邻角跃变 0.12°。主段 m∈[0.623, 0.790]，Ne=7，α∈[0.65°, 86.46°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.623, 0.842] | 0.949 | 0.052 | 0.381 | 0.0386 |
| [0.850, 1.017] | 0.957 | 0.044 | 0.240 | 0.0247 |
| [1.032, 1.193] | 0.972 | 0.029 | 0.071 | 0.0090 |

结论：m 由 0.623 增至 1.193 时，圆度由 0.949 升高至 0.972，纹波由 0.052 变为 0.029。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt6.csv

![L2Chm25Alt6 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt6.png)

（同图另存于 [`figs_vvvf/L2Chm25Alt6.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm25Alt6.png)）

- CHMPWM｜L2｜N=12｜K=25｜s₀=2｜L2Chm25Alt6。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.739, 1.178]（440 点）；来源 global:table-rescue。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.04°。主段 m∈[0.756, 1.114]，Ne=13，α∈[1.09°, 86.34°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.739, 0.885] | 0.964 | 0.036 | 0.336 | 0.0257 |
| [0.896, 1.054] | 0.968 | 0.032 | 0.198 | 0.0155 |
| [1.065, 1.178] | 0.971 | 0.029 | 0.073 | 0.0078 |

结论：m 由 0.739 增至 1.178 时，圆度由 0.964 基本不变至 0.971，纹波由 0.036 变为 0.029。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt7.csv

![L2Chm25Alt7 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt7.png)

（同图另存于 [`figs_vvvf/L2Chm25Alt7.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm25Alt7.png)）

- CHMPWM｜L2｜N=12｜K=25｜s₀=2｜L2Chm25Alt7。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.416, 1.161]（746 点）；来源 global:table。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.02°。主段 m∈[0.625, 1.064]，Ne=13，α∈[1.11°, 87.83°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.416, 0.645] | 0.954 | 0.047 | 0.548 | 0.0278 |
| [0.664, 0.950] | 0.959 | 0.042 | 0.334 | 0.0178 |
| [0.969, 1.161] | 0.965 | 0.035 | 0.113 | 0.0093 |

结论：m 由 0.416 增至 1.161 时，圆度由 0.954 升高至 0.965，纹波由 0.047 变为 0.035。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt8.csv

![L2Chm25Alt8 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt8.png)

（同图另存于 [`figs_vvvf/L2Chm25Alt8.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm25Alt8.png)）

- CHMPWM｜L2｜N=12｜K=25｜s₀=0｜L2Chm25Alt8。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.833, 1.165]（333 点）；来源 global:table。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.02°。主段 m∈[0.833, 1.011]，Ne=13，α∈[1.36°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.833, 0.952] | 0.964 | 0.037 | 0.266 | 0.0173 |
| [0.960, 1.071] | 0.969 | 0.032 | 0.165 | 0.0117 |
| [1.079, 1.165] | 0.970 | 0.031 | 0.077 | 0.0079 |

结论：m 由 0.833 增至 1.165 时，圆度由 0.964 基本不变至 0.970，纹波由 0.037 变为 0.031。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt9.csv

![L2Chm25Alt9 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt9.png)

（同图另存于 [`figs_vvvf/L2Chm25Alt9.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm25Alt9.png)）

- CHMPWM｜L2｜N=12｜K=25｜s₀=0｜L2Chm25Alt9。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.021, 1.158]（1137 点）；来源 global:table。
- 分段：11 段（不连续成因 Ne_change×10），最大相邻角跃变 0.21°。主段 m∈[0.537, 0.949]，Ne=13，α∈[1.31°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.021, 0.400] | 0.935 | 0.068 | 0.832 | 0.0362 |
| [0.419, 0.837] | 0.958 | 0.043 | 0.505 | 0.0225 |
| [0.866, 1.158] | 0.960 | 0.040 | 0.157 | 0.0106 |

结论：m 由 0.021 增至 1.158 时，圆度由 0.935 升高至 0.960，纹波由 0.068 变为 0.040。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt10.csv

![L2Chm25Alt10 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt10.png)

（同图另存于 [`figs_vvvf/L2Chm25Alt10.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm25Alt10.png)）

- CHMPWM｜L2｜N=12｜K=25｜s₀=2｜L2Chm25Alt10。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.023, 1.153]（1128 点）；来源 global:table。
- 分段：11 段（不连续成因 Ne_change×10），最大相邻角跃变 0.02°。主段 m∈[0.472, 0.995]，Ne=13，α∈[5.10°, 88.77°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.023, 0.373] | 0.925 | 0.079 | 0.840 | 0.0323 |
| [0.378, 0.835] | 0.948 | 0.054 | 0.524 | 0.0214 |
| [0.864, 1.153] | 0.955 | 0.046 | 0.154 | 0.0114 |

结论：m 由 0.023 增至 1.153 时，圆度由 0.925 升高至 0.955，纹波由 0.079 变为 0.046。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt12.csv

![L2Chm25Alt12 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt12.png)

（同图另存于 [`figs_vvvf/L2Chm25Alt12.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm25Alt12.png)）

- CHMPWM｜L2｜N=12｜K=25｜s₀=2｜L2Chm25Alt12。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.021, 1.147]（1126 点）；来源 global:table。
- 分段：10 段（不连续成因 Ne_change×9），最大相邻角跃变 0.02°。主段 m∈[0.442, 1.013]，Ne=13，α∈[1.16°, 88.84°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.021, 0.386] | 0.924 | 0.080 | 0.820 | 0.0318 |
| [0.387, 0.829] | 0.950 | 0.052 | 0.523 | 0.0216 |
| [0.858, 1.147] | 0.956 | 0.045 | 0.156 | 0.0117 |

结论：m 由 0.021 增至 1.147 时，圆度由 0.924 升高至 0.956，纹波由 0.080 变为 0.045。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt14.csv

![L2Chm25Alt14 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt14.png)

（同图另存于 [`figs_vvvf/L2Chm25Alt14.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm25Alt14.png)）

- CHMPWM｜L2｜N=12｜K=25｜s₀=0｜L2Chm25Alt14。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.023, 1.068]（1043 点）；来源 global:table。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 0.03°。主段 m∈[0.406, 0.869]，Ne=13，α∈[5.43°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.023, 0.373] | 0.917 | 0.087 | 0.841 | 0.0296 |
| [0.400, 0.774] | 0.938 | 0.064 | 0.537 | 0.0209 |
| [0.800, 1.068] | 0.945 | 0.056 | 0.230 | 0.0142 |

结论：m 由 0.023 增至 1.068 时，圆度由 0.917 升高至 0.945，纹波由 0.087 变为 0.056。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt15.csv

![L2Chm25Alt15 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt15.png)

（同图另存于 [`figs_vvvf/L2Chm25Alt15.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm25Alt15.png)）

- CHMPWM｜L2｜N=12｜K=25｜s₀=0｜L2Chm25Alt15。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.020, 1.136]（1117 点）；来源 global:table。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.01°。主段 m∈[0.202, 0.947]，Ne=13，α∈[5.28°, 88.95°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.420] | 0.908 | 0.100 | 0.821 | 0.0284 |
| [0.449, 0.907] | 0.939 | 0.063 | 0.441 | 0.0187 |
| [0.935, 1.136] | 0.945 | 0.057 | 0.178 | 0.0140 |

结论：m 由 0.020 增至 1.136 时，圆度由 0.908 升高至 0.945，纹波由 0.100 变为 0.057。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt16.csv

![L2Chm25Alt16 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt16.png)

（同图另存于 [`figs_vvvf/L2Chm25Alt16.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm25Alt16.png)）

- CHMPWM｜L2｜N=12｜K=25｜s₀=2｜L2Chm25Alt16。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.021, 1.117]（1093 点）；来源 global:table。
- 分段：9 段（不连续成因 Ne_change×8），最大相邻角跃变 0.01°。主段 m∈[0.497, 0.956]，Ne=13，α∈[7.18°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.021, 0.417] | 0.910 | 0.095 | 0.817 | 0.0272 |
| [0.445, 0.865] | 0.930 | 0.072 | 0.477 | 0.0202 |
| [0.893, 1.117] | 0.933 | 0.069 | 0.171 | 0.0167 |

结论：m 由 0.021 增至 1.117 时，圆度由 0.910 升高至 0.933，纹波由 0.095 变为 0.069。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt17.csv

![L2Chm25Alt17 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt17.png)

（同图另存于 [`figs_vvvf/L2Chm25Alt17.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm25Alt17.png)）

- CHMPWM｜L2｜N=12｜K=25｜s₀=2｜L2Chm25Alt17。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.022, 1.079]（1055 点）；来源 global:table。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 0.01°。主段 m∈[0.406, 0.888]，Ne=13，α∈[8.41°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.376] | 0.906 | 0.099 | 0.827 | 0.0288 |
| [0.403, 0.781] | 0.921 | 0.083 | 0.534 | 0.0225 |
| [0.808, 1.079] | 0.930 | 0.072 | 0.223 | 0.0178 |

结论：m 由 0.022 增至 1.079 时，圆度由 0.906 升高至 0.930，纹波由 0.099 变为 0.072。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt18.csv

![L2Chm25Alt18 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt18.png)

（同图另存于 [`figs_vvvf/L2Chm25Alt18.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm25Alt18.png)）

- CHMPWM｜L2｜N=12｜K=25｜s₀=2｜L2Chm25Alt18。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.020, 1.129]（1102 点）；来源 global:table。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 1.22°。主段 m∈[0.212, 0.969]，Ne=13，α∈[7.08°, 86.19°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.415] | 0.919 | 0.084 | 0.821 | 0.0292 |
| [0.443, 0.895] | 0.931 | 0.071 | 0.444 | 0.0204 |
| [0.926, 1.129] | 0.938 | 0.064 | 0.137 | 0.0159 |

结论：m 由 0.020 增至 1.129 时，圆度由 0.919 升高至 0.938，纹波由 0.084 变为 0.064。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt19.csv

![L2Chm25Alt19 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt19.png)

（同图另存于 [`figs_vvvf/L2Chm25Alt19.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm25Alt19.png)）

- CHMPWM｜L2｜N=12｜K=25｜s₀=0｜L2Chm25Alt19。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.021, 1.098]（1076 点）；来源 global:table-rescue。
- 分段：12 段（不连续成因 Ne_change×11），最大相邻角跃变 0.02°。主段 m∈[0.381, 0.838]，Ne=13，α∈[8.89°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.021, 0.381] | 0.892 | 0.114 | 0.821 | 0.0308 |
| [0.408, 0.877] | 0.902 | 0.103 | 0.464 | 0.0256 |
| [0.895, 1.098] | 0.905 | 0.100 | 0.193 | 0.0238 |

结论：m 由 0.021 增至 1.098 时，圆度由 0.892 升高至 0.905，纹波由 0.114 变为 0.100。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt20.csv

![L2Chm25Alt20 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt20.png)

（同图另存于 [`figs_vvvf/L2Chm25Alt20.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm25Alt20.png)）

- CHMPWM｜L2｜N=12｜K=25｜s₀=2｜L2Chm25Alt20。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.022, 1.053]（991 点）；来源 global:table-rescue。
- 分段：13 段（不连续成因 Ne_change×12），最大相邻角跃变 0.06°。主段 m∈[0.576, 1.002]，Ne=13，α∈[62.93°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.342] | 0.866 | 0.148 | 0.814 | 0.0448 |
| [0.367, 0.824] | 0.866 | 0.148 | 0.534 | 0.0428 |
| [0.849, 1.053] | 0.866 | 0.148 | 0.222 | 0.0425 |

结论：m 由 0.022 增至 1.053 时，圆度由 0.866 基本不变至 0.866，纹波由 0.148 变为 0.148。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt6.1.csv（数据文件 L2Chm25Alt21.csv）

![L2Chm25Alt21 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt21.png)

- CHMPWM｜L2｜N=12｜K=25｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.400, 1.154]（755 点）；来源 global:multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 2.47°。主段 m∈[0.702, 1.045]，Ne=13，α∈[4.66°, 78.89°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.400, 0.670] | 0.925 | 0.079 | 0.463 | 0.0406 |
| [0.690, 0.941] | 0.933 | 0.069 | 0.167 | 0.0276 |
| [0.960, 1.154] | 0.950 | 0.052 | 0.009 | 0.0150 |

结论：m 由 0.400 增至 1.154 时，圆度由 0.925 升高至 0.950，纹波由 0.079 变为 0.052。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt3.1.csv（数据文件 L2Chm25Alt22.csv）

![L2Chm25Alt22 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt22.png)

- CHMPWM｜L2｜N=12｜K=25｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.651, 1.186]（521 点）；来源 global:table。
- 分段：29 段（不连续成因 Ne_change×28），最大相邻角跃变 1.23°。主段 m∈[0.903, 1.136]，Ne=13，α∈[1.70°, 51.35°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.651, 0.790] | 0.947 | 0.054 | 0.357 | 0.0393 |
| [0.795, 0.896] | 0.956 | 0.045 | 0.270 | 0.0308 |
| [0.897, 1.186] | 0.966 | 0.034 | 0.137 | 0.0158 |

结论：m 由 0.651 增至 1.186 时，圆度由 0.947 升高至 0.966，纹波由 0.054 变为 0.034。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt15.1.csv（数据文件 L2Chm25Alt23.csv）

![L2Chm25Alt23 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt23.png)

- CHMPWM｜L2｜N=12｜K=25｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.022, 0.470]（449 点）；来源 global:multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.02°。主段 m∈[0.022, 0.470]，Ne=13，α∈[7.25°, 88.61°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.171] | 0.134 | 1.650 | 0.000 | 0.7315 |
| [0.182, 0.320] | 0.515 | 0.642 | 0.000 | 0.1983 |
| [0.332, 0.470] | 0.688 | 0.364 | 0.000 | 0.1175 |

结论：m 由 0.022 增至 0.470 时，圆度由 0.134 升高至 0.688，纹波由 1.650 变为 0.364。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt2.1.csv（数据文件 L2Chm25Alt24.csv）

![L2Chm25Alt24 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt24.png)

- CHMPWM｜L2｜N=12｜K=25｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.973, 1.213]（212 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.39°。主段 m∈[0.973, 1.104]，Ne=13，α∈[1.51°, 87.50°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.973, 1.076] | 0.963 | 0.038 | 0.154 | 0.0426 |
| [1.082, 1.148] | 0.970 | 0.030 | 0.076 | 0.0192 |
| [1.153, 1.213] | 0.977 | 0.023 | 0.023 | 0.0074 |

结论：m 由 0.973 增至 1.213 时，圆度由 0.963 升高至 0.977，纹波由 0.038 变为 0.023。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt6.2.csv（数据文件 L2Chm25Alt25.csv）

![L2Chm25Alt25 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt25.png)

（同图另存于 [`figs_vvvf/L2Chm25Alt25.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm25Alt25.png)）

- CHMPWM｜L2｜N=12｜K=25｜s₀=2｜L2Chm25Alt25。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.951, 1.162]（212 点）；来源 global:table。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.03°。主段 m∈[0.951, 1.114]，Ne=13，α∈[1.57°, 86.34°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.951, 1.021] | 0.968 | 0.032 | 0.187 | 0.0148 |
| [1.026, 1.097] | 0.970 | 0.030 | 0.126 | 0.0106 |
| [1.102, 1.162] | 0.971 | 0.029 | 0.072 | 0.0075 |

结论：m 由 0.951 增至 1.162 时，圆度由 0.968 基本不变至 0.971，纹波由 0.032 变为 0.029。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt2.2.csv（数据文件 L2Chm25Alt26.csv）

![L2Chm25Alt26 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt26.png)

- CHMPWM｜L2｜N=12｜K=25｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[1.025, 1.197]（173 点）；来源 global:table。
- 分段：6 段（不连续成因 Ne_change×4、angle_jump×1），最大相邻角跃变 1.88°。主段 m∈[1.025, 1.170]，Ne=13，α∈[1.91°, 43.35°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.025, 1.091] | 0.970 | 0.030 | 0.105 | 0.0200 |
| [1.095, 1.161] | 0.974 | 0.026 | 0.069 | 0.0108 |
| [1.166, 1.197] | 0.975 | 0.025 | 0.013 | 0.0066 |

结论：m 由 1.025 增至 1.197 时，圆度由 0.970 基本不变至 0.975，纹波由 0.030 变为 0.025。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt4.1.csv（数据文件 L2Chm25Alt27.csv）

![L2Chm25Alt27 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt27.png)

（同图另存于 [`figs_vvvf/L2Chm25Alt27.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm25Alt27.png)）

- CHMPWM｜L2｜N=12｜K=25｜s₀=0｜L2Chm25Alt27。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[1.094, 1.194]（101 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.14°。主段 m∈[1.096, 1.155]，Ne=12，α∈[1.78°, 89.51°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.094, 1.124] | 0.973 | 0.027 | 0.092 | 0.0112 |
| [1.127, 1.158] | 0.975 | 0.025 | 0.059 | 0.0076 |
| [1.160, 1.194] | 0.974 | 0.026 | 0.032 | 0.0060 |

结论：m 由 1.094 增至 1.194 时，圆度由 0.973 基本不变至 0.974，纹波由 0.027 变为 0.026。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt18.1.csv（数据文件 L2Chm25Alt28.csv）

![L2Chm25Alt28 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt28.png)

- CHMPWM｜L2｜N=12｜K=25｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.020, 0.338]（319 点）；来源 augment:independent-multistart。
- 分段：11 段（不连续成因 Ne_change×10），最大相邻角跃变 0.11°。主段 m∈[0.141, 0.338]，Ne=13，α∈[2.30°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.077] | 0.662 | 0.416 | 0.866 | 0.1337 |
| [0.078, 0.191] | 0.703 | 0.351 | 0.697 | 0.1109 |
| [0.199, 0.338] | 0.748 | 0.291 | 0.496 | 0.0854 |

结论：m 由 0.020 增至 0.338 时，圆度由 0.662 升高至 0.748，纹波由 0.416 变为 0.291。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt7.1.csv（数据文件 L2Chm25Alt29.csv）

![L2Chm25Alt29 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt29.png)

- CHMPWM｜L2｜N=12｜K=25｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.020, 0.582]（563 点）；来源 augment:independent-multistart。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 0.04°。主段 m∈[0.128, 0.582]，Ne=13，α∈[12.71°, 80.21°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.120] | 0.804 | 0.218 | 0.863 | 0.0877 |
| [0.121, 0.337] | 0.849 | 0.165 | 0.684 | 0.0700 |
| [0.351, 0.582] | 0.892 | 0.114 | 0.445 | 0.0474 |

结论：m 由 0.020 增至 0.582 时，圆度由 0.804 升高至 0.892，纹波由 0.218 变为 0.114。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt18.2.csv（数据文件 L2Chm25Alt30.csv）

![L2Chm25Alt30 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt30.png)

- CHMPWM｜L2｜N=12｜K=25｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.020, 1.016]（997 点）；来源 augment:independent-multistart。
- 分段：10 段（不连续成因 Ne_change×9），最大相邻角跃变 0.07°。主段 m∈[0.230, 0.723]，Ne=13，α∈[1.00°, 88.89°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.204] | 0.891 | 0.116 | 0.840 | 0.0638 |
| [0.224, 0.607] | 0.933 | 0.070 | 0.561 | 0.0435 |
| [0.632, 1.016] | 0.950 | 0.052 | 0.253 | 0.0220 |

结论：m 由 0.020 增至 1.016 时，圆度由 0.891 升高至 0.950，纹波由 0.116 变为 0.052。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt7.2.csv（数据文件 L2Chm25Alt31.csv）

![L2Chm25Alt31 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt31.png)

- CHMPWM｜L2｜N=12｜K=25｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.020, 0.645]（626 点）；来源 augment:independent-multistart。
- 分段：10 段（不连续成因 Ne_change×9），最大相邻角跃变 0.13°。主段 m∈[0.040, 0.645]，Ne=13，α∈[1.06°, 75.13°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.100] | 0.618 | 0.489 | 0.817 | 0.2510 |
| [0.116, 0.372] | 0.781 | 0.250 | 0.417 | 0.1279 |
| [0.388, 0.645] | 0.865 | 0.144 | 0.217 | 0.0665 |

结论：m 由 0.020 增至 0.645 时，圆度由 0.618 升高至 0.865，纹波由 0.489 变为 0.144。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt6.3.csv（数据文件 L2Chm25Alt32.csv）

![L2Chm25Alt32 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt32.png)

- CHMPWM｜L2｜N=12｜K=25｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.479, 1.163]（685 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.04°。主段 m∈[0.479, 1.071]，Ne=13，α∈[1.79°, 81.61°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.479, 0.742] | 0.939 | 0.063 | 0.450 | 0.0301 |
| [0.759, 1.005] | 0.950 | 0.052 | 0.219 | 0.0181 |
| [1.022, 1.163] | 0.960 | 0.041 | 0.069 | 0.0108 |

结论：m 由 0.479 增至 1.163 时，圆度由 0.939 升高至 0.960，纹波由 0.063 变为 0.041。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt12.1.csv（数据文件 L2Chm25Alt33.csv）

![L2Chm25Alt33 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt33.png)

- CHMPWM｜L2｜N=12｜K=25｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.020, 1.148]（1129 点）；来源 augment:independent-multistart。
- 分段：12 段（不连续成因 Ne_change×11），最大相邻角跃变 0.04°。主段 m∈[0.316, 0.951]，Ne=13，α∈[1.00°, 88.96°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.302] | 0.904 | 0.103 | 0.836 | 0.0440 |
| [0.303, 0.800] | 0.936 | 0.067 | 0.521 | 0.0296 |
| [0.829, 1.148] | 0.951 | 0.050 | 0.147 | 0.0138 |

结论：m 由 0.020 增至 1.148 时，圆度由 0.904 升高至 0.951，纹波由 0.103 变为 0.050。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt15.2.csv（数据文件 L2Chm25Alt34.csv）

![L2Chm25Alt34 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt34.png)

- CHMPWM｜L2｜N=12｜K=25｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.020, 0.473]（454 点）；来源 augment:independent-multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.04°。主段 m∈[0.020, 0.473]，Ne=13，α∈[7.25°, 88.61°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.171] | 0.132 | 1.658 | 0.000 | 0.7614 |
| [0.182, 0.322] | 0.516 | 0.640 | 0.000 | 0.1979 |
| [0.333, 0.473] | 0.689 | 0.363 | 0.000 | 0.1168 |

结论：m 由 0.020 增至 0.473 时，圆度由 0.132 升高至 0.689，纹波由 1.658 变为 0.363。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt15.3.csv（数据文件 L2Chm25Alt35.csv）

![L2Chm25Alt35 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt35.png)

- CHMPWM｜L2｜N=12｜K=25｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.020, 0.473]（454 点）；来源 augment:independent-multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.04°。主段 m∈[0.020, 0.473]，Ne=13，α∈[7.12°, 88.55°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.171] | 0.270 | 1.091 | 0.000 | 0.7856 |
| [0.182, 0.322] | 0.616 | 0.468 | 0.000 | 0.2021 |
| [0.333, 0.473] | 0.731 | 0.305 | 0.000 | 0.1175 |

结论：m 由 0.020 增至 0.473 时，圆度由 0.270 升高至 0.731，纹波由 1.091 变为 0.305。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt15.4.csv（数据文件 L2Chm25Alt36.csv）

![L2Chm25Alt36 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt36.png)

- CHMPWM｜L2｜N=12｜K=25｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.020, 1.154]（1135 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.03°。主段 m∈[0.020, 0.911]，Ne=13，α∈[5.27°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.456] | 0.634 | 0.498 | 0.000 | 0.4223 |
| [0.485, 0.911] | 0.883 | 0.124 | 0.000 | 0.0537 |
| [0.912, 1.154] | 0.927 | 0.076 | 0.000 | 0.0226 |

结论：m 由 0.020 增至 1.154 时，圆度由 0.634 升高至 0.927，纹波由 0.498 变为 0.076。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt15.5.csv（数据文件 L2Chm25Alt37.csv）

![L2Chm25Alt37 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt37.png)

- CHMPWM｜L2｜N=12｜K=25｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.020, 0.773]（754 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.13°。主段 m∈[0.219, 0.773]，Ne=11，α∈[1.00°, 87.28°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.174] | 0.823 | 0.213 | 0.846 | 0.0860 |
| [0.193, 0.464] | 0.873 | 0.138 | 0.596 | 0.0617 |
| [0.483, 0.773] | 0.914 | 0.090 | 0.352 | 0.0385 |

结论：m 由 0.020 增至 0.773 时，圆度由 0.823 升高至 0.914，纹波由 0.213 变为 0.090。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt8.1.csv（数据文件 L2Chm25Alt38.csv）

![L2Chm25Alt38 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt38.png)

- CHMPWM｜L2｜N=12｜K=25｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.041, 1.125]（1085 点）；来源 augment:independent-multistart。
- 分段：10 段（不连续成因 Ne_change×9），最大相邻角跃变 0.03°。主段 m∈[0.239, 0.765]，Ne=13，α∈[1.03°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.041, 0.235] | 0.886 | 0.124 | 0.748 | 0.1137 |
| [0.238, 0.708] | 0.937 | 0.065 | 0.422 | 0.0646 |
| [0.735, 1.125] | 0.952 | 0.050 | 0.136 | 0.0226 |

结论：m 由 0.041 增至 1.125 时，圆度由 0.886 升高至 0.952，纹波由 0.124 变为 0.050。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt9.1.csv（数据文件 L2Chm25Alt39.csv）

![L2Chm25Alt39 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt39.png)

- CHMPWM｜L2｜N=12｜K=25｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.055, 0.368]（314 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.03°。主段 m∈[0.187, 0.366]，Ne=12，α∈[2.08°, 84.25°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.055, 0.127] | 0.782 | 0.244 | 0.855 | 0.0874 |
| [0.135, 0.247] | 0.818 | 0.201 | 0.713 | 0.0748 |
| [0.255, 0.368] | 0.839 | 0.176 | 0.570 | 0.0620 |

结论：m 由 0.055 增至 0.368 时，圆度由 0.782 升高至 0.839，纹波由 0.244 变为 0.176。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt15.6.csv（数据文件 L2Chm25Alt40.csv）

![L2Chm25Alt40 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt40.png)

- CHMPWM｜L2｜N=12｜K=25｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.058, 1.067]（1010 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.01°。主段 m∈[0.190, 0.618]，Ne=11，α∈[8.19°, 89.49°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.058, 0.342] | 0.898 | 0.107 | 0.819 | 0.0439 |
| [0.368, 0.730] | 0.921 | 0.082 | 0.470 | 0.0298 |
| [0.756, 1.067] | 0.940 | 0.062 | 0.160 | 0.0178 |

结论：m 由 0.058 增至 1.067 时，圆度由 0.898 升高至 0.940，纹波由 0.107 变为 0.062。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm25Alt15.7.csv（数据文件 L2Chm25Alt41.csv）

![L2Chm25Alt41 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm25Alt41.png)

- CHMPWM｜L2｜N=12｜K=25｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.997，n≤801。
- 有解域 m∈[0.020, 1.155]（1136 点）；来源 augment:independent-multistart。
- 分段：9 段（不连续成因 Ne_change×8），最大相邻角跃变 0.04°。主段 m∈[0.212, 0.855]，Ne=12，α∈[5.47°, 88.39°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.398] | 0.920 | 0.083 | 0.834 | 0.0366 |
| [0.427, 0.863] | 0.942 | 0.060 | 0.445 | 0.0219 |
| [0.893, 1.155] | 0.955 | 0.046 | 0.143 | 0.0123 |

结论：m 由 0.020 增至 1.155 时，圆度由 0.920 升高至 0.955，纹波由 0.083 变为 0.046。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---
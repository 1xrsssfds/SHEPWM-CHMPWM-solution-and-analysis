# L3Chm21 开关角策略逐表分析

族 `L3Chm21`（电平 L3，CHMPWM，角数 N=11，脉冲数 K=21）共 76 条分支：复现 43 条，表外 33 条。

族的定义为相同电平、相同方法（SHE/CHM）与相同开关角数。每条分支仅在其真实有解 m 区间内分析，不外延拓；不连续处按段记录。分段明细见 `../analysis/analysis_segments.csv`，逐点磁链与谐波指标见 `../analysis/analysis_flux.csv`，均以 `file` 列关联 `../index.csv`。

## 族内开关角表对照

下表按文件名顺序列出本族各分支的关键量。同名族内不同后缀对应方程的不同解分支，其角度初值、有解区间与分段结构由此表客观呈现。

| 开关角表 | 类别 | s₀ | 有解 m 区间 | 点数 | 段数 | Ne 范围 | 圆度中位 | WTHD 中位 |
|---|---|---:|---|---:|---:|---|---:|---:|
| `L3Chm21Default.csv` | VVVF | 1 | [1.099, 1.172] | 74 | 4 | 10–12 | 0.984 | 0.0045 |
| `L3Chm21Alt1.csv` | VVVF | 1 | [0.091, 0.410] | 320 | 6 | 6–11 | 0.944 | 0.0647 |
| `L3Chm21Alt2.csv` | VVVF | 1 | [0.144, 0.594] | 451 | 11 | 9–12 | 0.963 | 0.0307 |
| `L3Chm21Alt3.csv` | VVVF | 1 | [0.753, 1.038] | 280 | 6 | 11–12 | 0.979 | 0.0120 |
| `L3Chm21Alt4.csv` | VVVF | 1 | [0.998, 1.190] | 188 | 12 | 7–12 | 0.979 | 0.0079 |
| `L3Chm21Alt5.csv` | VVVF | 1 | [1.026, 1.173] | 148 | 4 | 10–12 | 0.984 | 0.0053 |
| `L3Chm21Alt6.csv` | VVVF | 1 | [0.022, 0.571] | 550 | 11 | 6–12 | 0.934 | 0.0359 |
| `L3Chm21Alt7.csv` | VVVF | 1 | [0.021, 0.420] | 400 | 7 | 6–12 | 0.933 | 0.0334 |
| `L3Chm21Alt8.csv` | VVVF | 1 | [0.024, 0.634] | 611 | 10 | 6–12 | 0.946 | 0.0279 |
| `L3Chm21Alt9.csv` | VVVF | 1 | [0.735, 1.158] | 423 | 6 | 8–12 | 0.977 | 0.0063 |
| `L3Chm21Alt10.csv` | VVVF | 1 | [0.795, 1.164] | 368 | 7 | 7–12 | 0.973 | 0.0081 |
| `L3Chm21Alt11.csv` | VVVF | 1 | [0.821, 0.911] | 91 | 2 | 11–12 | 0.975 | 0.0069 |
| `L3Chm21Alt12.csv` | VVVF | 1 | [0.665, 0.946] | 282 | 5 | 9–12 | 0.976 | 0.0073 |
| `L3Chm21Alt13.csv` | VVVF | 1 | [0.665, 1.050] | 386 | 3 | 10–12 | 0.979 | 0.0075 |
| `L3Chm21Alt14.csv` | VVVF | 1 | [0.743, 0.969] | 224 | 7 | 11–12 | 0.977 | 0.0085 |
| `L3Chm21Alt15.csv` | VVVF | 1 | [0.736, 1.028] | 290 | 2 | 12–12 | 0.976 | 0.0086 |
| `L3Chm21Alt16.csv` | VVVF | 1 | [0.781, 0.968] | 188 | 1 | 12–12 | 0.977 | 0.0083 |
| `L3Chm21Alt17.csv` | VVVF | 1 | [0.021, 0.666] | 646 | 7 | 6–12 | 0.959 | 0.0287 |
| `L3Chm21Alt18.csv` | VVVF | 1 | [0.321, 0.730] | 410 | 3 | 11–12 | 0.973 | 0.0124 |
| `L3Chm21Alt19.csv` | VVVF | 1 | [0.228, 0.630] | 403 | 7 | 7–12 | 0.965 | 0.0257 |
| `L3Chm21Alt20.csv` | VVVF | 1 | [0.020, 0.590] | 571 | 8 | 6–12 | 0.959 | 0.0266 |
| `L3Chm21Alt21.csv` | VVVF | 1 | [0.020, 0.638] | 618 | 14 | 6–12 | 0.950 | 0.0280 |
| `L3Chm21Alt22.csv` | VVVF | 1 | [0.021, 0.630] | 610 | 8 | 6–12 | 0.947 | 0.0233 |
| `L3Chm21Alt13.1.csv` | 衍生 | 1 | [0.025, 0.538] | 514 | 9 | 6–11 | 0.894 | 0.0407 |
| `L3Chm21Alt15.1.csv` | 衍生 | 1 | [0.717, 1.166] | 450 | 5 | 9–12 | 0.977 | 0.0076 |
| `L3Chm21Alt17.1.csv` | 复现分支 | 1 | [0.736, 1.124] | 389 | 3 | 10–12 | 0.978 | 0.0077 |
| `L3Chm21Alt16.1.csv` | 衍生 | 1 | [0.800, 1.163] | 364 | 5 | 8–12 | 0.973 | 0.0074 |
| `L3Chm21Alt14.1.csv` | 衍生 | 1 | [0.753, 1.097] | 345 | 4 | 11–12 | 0.979 | 0.0083 |
| `L3Chm21Alt6.1.csv` | 衍生 | 1 | [0.167, 0.488] | 319 | 13 | 10–12 | 0.908 | 0.0370 |
| `L3Chm21Alt19.1.csv` | 复现分支 | 1 | [0.592, 0.910] | 319 | 2 | 11–12 | 0.973 | 0.0093 |
| `L3Chm21Alt3.1.csv` | 复现分支 | 1 | [0.861, 1.173] | 309 | 2 | 11–12 | 0.981 | 0.0084 |
| `L3Chm21Alt13.2.csv` | 复现分支 | 1 | [0.868, 1.167] | 300 | 6 | 8–12 | 0.982 | 0.0059 |
| `L3Chm21Alt9.1.csv` | 衍生 | 1 | [0.648, 0.944] | 292 | 9 | 9–12 | 0.973 | 0.0087 |
| `L3Chm21Alt9.2.csv` | 衍生 | 1 | [0.669, 0.957] | 289 | 2 | 11–12 | 0.977 | 0.0080 |
| `L3Chm21Alt10.1.csv` | 衍生 | 1 | [0.681, 0.963] | 282 | 5 | 10–12 | 0.976 | 0.0076 |
| `L3Chm21Alt19.2.csv` | 复现分支 | 1 | [0.633, 0.908] | 276 | 2 | 11–12 | 0.973 | 0.0099 |
| `L3Chm21Alt14.2.csv` | 复现分支 | 1 | [0.911, 1.164] | 254 | 4 | 10–12 | 0.983 | 0.0065 |
| `L3Chm21Alt9.3.csv` | 复现分支 | 1 | [0.914, 1.166] | 253 | 4 | 10–12 | 0.980 | 0.0060 |
| `L3Chm21Alt2.1.csv` | 衍生 | 1 | [0.928, 1.169] | 241 | 6 | 10–12 | 0.984 | 0.0073 |
| `L3Chm21Alt2.2.csv` | 复现分支 | 1 | [0.942, 1.174] | 233 | 2 | 11–12 | 0.983 | 0.0080 |
| `L3Chm21Alt12.1.csv` | 衍生 | 1 | [0.666, 0.884] | 219 | 3 | 10–11 | 0.976 | 0.0079 |
| `L3Chm21Alt12.2.csv` | 衍生 | 1 | [0.666, 0.883] | 218 | 3 | 10–11 | 0.976 | 0.0079 |
| `L3Chm21Alt18.1.csv` | 衍生 | 1 | [0.963, 1.172] | 205 | 11 | 11–12 | 0.980 | 0.0109 |
| `L3Chm21Alt7.1.csv` | 复现分支 | 1 | [0.775, 0.970] | 196 | 10 | 11–12 | 0.972 | 0.0093 |
| `L3Chm21Alt10.2.csv` | 衍生 | 1 | [0.754, 0.950] | 197 | 3 | 10–12 | 0.978 | 0.0072 |
| `L3Chm21Alt3.2.csv` | 衍生 | 1 | [1.022, 1.180] | 159 | 3 | 11–12 | 0.983 | 0.0060 |
| `L3Chm21Alt7.2.csv` | 衍生 | 1 | [0.612, 0.769] | 144 | 4 | 11–12 | 0.971 | 0.0083 |
| `L3Chm21Alt3.3.csv` | 衍生 | 1 | [1.038, 1.174] | 137 | 3 | 11–12 | 0.984 | 0.0060 |
| `L3Chm21Alt3.4.csv` | 复现分支 | 1 | [0.651, 0.785] | 135 | 3 | 10–11 | 0.976 | 0.0101 |
| `L3Chm21Alt18.2.csv` | 复现分支 | 1 | [0.776, 0.896] | 121 | 5 | 11–12 | 0.979 | 0.0125 |
| `L3Chm21Alt2.3.csv` | 衍生 | 1 | [0.612, 0.730] | 119 | 2 | 11–12 | 0.974 | 0.0079 |
| `L3Chm21Alt18.3.csv` | 衍生 | 1 | [1.090, 1.205] | 116 | 5 | 10–12 | 0.987 | 0.0064 |
| `L3Chm21Alt15.2.csv` | 衍生 | 1 | [0.643, 0.756] | 113 | 5 | 10–12 | 0.974 | 0.0074 |
| `L3Chm21Alt1.1.csv` | 复现分支 | 1 | [1.087, 1.199] | 113 | 4 | 10–12 | 0.987 | 0.0069 |
| `L3Chm21Alt6.2.csv` | 复现分支 | 1 | [0.627, 0.738] | 111 | 3 | 10–12 | 0.975 | 0.0072 |
| `L3Chm21Alt2.4.csv` | 衍生 | 1 | [0.674, 0.773] | 95 | 4 | 11–12 | 0.976 | 0.0086 |
| `L3Chm21Alt3.5.csv` | 复现分支 | 1 | [1.086, 1.187] | 102 | 4 | 10–12 | 0.984 | 0.0050 |
| `L3Chm21Alt21.1.csv` | 衍生 | 1 | [0.650, 0.735] | 65 | 5 | 10–12 | 0.972 | 0.0081 |
| `L3Chm21Alt22.1.csv` | 衍生 | 1 | [0.578, 0.660] | 82 | 4 | 10–12 | 0.955 | 0.0122 |
| `L3Chm21Alt1.2.csv` | 衍生 | 1 | [1.122, 1.202] | 81 | 7 | 11–12 | 0.988 | 0.0052 |
| `L3Chm21Alt18.4.csv` | 复现分支 | 1 | [0.544, 0.611] | 68 | 1 | 12–12 | 0.974 | 0.0076 |
| `L3Chm21Alt10.3.csv` | 复现分支 | 1 | [0.684, 0.751] | 68 | 1 | 11–11 | 0.966 | 0.0096 |
| `L3Chm21Default.1.csv` | 衍生 | 1 | [1.119, 1.173] | 49 | 4 | 10–12 | 0.984 | 0.0045 |
| `L3Chm21Alt19.3.csv` | 衍生 | 1 | [0.594, 0.640] | 47 | 1 | 11–11 | 0.971 | 0.0076 |
| `L3Chm21Alt1.3.csv` | 复现分支 | 1 | [1.160, 1.202] | 42 | 2 | 11–12 | 0.988 | 0.0049 |
| `L3Chm21Alt3.6.csv` | 复现分支 | 1 | [1.152, 1.187] | 36 | 2 | 11–12 | 0.987 | 0.0036 |
| `L3Chm21Alt1.4.csv` | 复现分支 | 1 | [1.206, 1.227] | 22 | 3 | 10–12 | 0.988 | 0.0087 |
| `L3Chm21Alt3.7.csv` | 复现分支 | 1 | [0.652, 0.666] | 15 | 1 | 11–11 | 0.976 | 0.0076 |
| `L3Chm21Alt16.2.csv` | 衍生 | 1 | [0.020, 0.752] | 733 | 7 | 6–11 | 0.946 | 0.0281 |
| `L3Chm21Alt11.1.csv` | 衍生 | 1 | [0.020, 0.591] | 572 | 8 | 6–12 | 0.925 | 0.0373 |
| `L3Chm21Alt21.2.csv` | 衍生 | 1 | [0.020, 0.627] | 608 | 8 | 6–12 | 0.948 | 0.0296 |
| `L3Chm21Alt7.3.csv` | 衍生 | 1 | [0.020, 0.978] | 959 | 11 | 6–12 | 0.912 | 0.0403 |
| `L3Chm21Alt16.3.csv` | 衍生 | 1 | [0.754, 0.951] | 198 | 2 | 11–12 | 0.972 | 0.0095 |
| `L3Chm21Alt16.4.csv` | 衍生 | 1 | [0.722, 1.157] | 436 | 4 | 9–12 | 0.947 | 0.0189 |
| `L3Chm21Alt14.3.csv` | 衍生 | 1 | [0.872, 0.971] | 100 | 1 | 10–10 | 0.975 | 0.0131 |
| `L3Chm21Alt17.2.csv` | 衍生 | 1 | [0.020, 1.166] | 1147 | 10 | 6–12 | 0.946 | 0.0202 |

---

### L3Chm21Default.csv

![L3Chm21Default 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Default.png)

（同图另存于 [`figs_vvvf/L3Chm21Default.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Default.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Default。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[1.099, 1.172]（74 点）；来源 global:table。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.09°。主段 m∈[1.139, 1.172]，Ne=10，α∈[8.29°, 87.92°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.099, 1.123] | 0.985 | 0.016 | 0.000 | 0.0052 |
| [1.125, 1.145] | 0.985 | 0.015 | 0.000 | 0.0045 |
| [1.147, 1.172] | 0.984 | 0.016 | 0.000 | 0.0043 |

结论：m 由 1.099 增至 1.172 时，圆度由 0.985 基本不变至 0.984，纹波由 0.016 变为 0.016。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt1.csv

![L3Chm21Alt1 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt1.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt1.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt1.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt1。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.091, 0.410]（320 点）；来源 global:table-rescue。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.82°。主段 m∈[0.178, 0.410]，Ne=11，α∈[4.38°, 87.58°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.091, 0.173] | 0.931 | 0.071 | 0.759 | 0.0765 |
| [0.174, 0.279] | 0.943 | 0.059 | 0.627 | 0.0637 |
| [0.287, 0.410] | 0.954 | 0.047 | 0.415 | 0.0432 |

结论：m 由 0.091 增至 0.410 时，圆度由 0.931 升高至 0.954，纹波由 0.071 变为 0.047。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt2.csv

![L3Chm21Alt2 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt2.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt2.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt2.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt2。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.144, 0.594]（451 点）；来源 global:table。
- 分段：11 段（不连续成因 Ne_change×6、angle_jump×4），最大相邻角跃变 1.58°。主段 m∈[0.247, 0.548]，Ne=12，α∈[3.10°, 87.85°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.144, 0.213] | 0.951 | 0.050 | 0.719 | 0.0449 |
| [0.224, 0.409] | 0.961 | 0.040 | 0.483 | 0.0306 |
| [0.420, 0.594] | 0.967 | 0.034 | 0.152 | 0.0132 |

结论：m 由 0.144 增至 0.594 时，圆度由 0.951 升高至 0.967，纹波由 0.050 变为 0.034。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt3.csv

![L3Chm21Alt3 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt3.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt3.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt3.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt3。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.753, 1.038]（280 点）；来源 global:table-rescue。
- 分段：6 段（不连续成因 Ne_change×2、angle_jump+Ne_change×2、angle_jump×1），最大相邻角跃变 0.20°。主段 m∈[0.790, 0.960]，Ne=12，α∈[3.76°, 88.71°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.753, 0.840] | 0.976 | 0.024 | 0.000 | 0.0122 |
| [0.848, 0.955] | 0.980 | 0.021 | 0.000 | 0.0124 |
| [0.960, 1.038] | 0.981 | 0.019 | 0.000 | 0.0103 |

结论：m 由 0.753 增至 1.038 时，圆度由 0.976 基本不变至 0.981，纹波由 0.024 变为 0.019。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt4.csv

![L3Chm21Alt4 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt4.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt4.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt4.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt4。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.998, 1.190]（188 点）；来源 global:table-rescue。
- 分段：12 段（不连续成因 Ne_change×9、angle_jump+Ne_change×2），最大相邻角跃变 2.26°。主段 m∈[1.012, 1.097]，Ne=9，α∈[2.51°, 87.15°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.998, 1.050] | 0.972 | 0.029 | 0.000 | 0.0109 |
| [1.055, 1.122] | 0.979 | 0.022 | 0.000 | 0.0080 |
| [1.127, 1.190] | 0.986 | 0.014 | 0.000 | 0.0045 |

结论：m 由 0.998 增至 1.190 时，圆度由 0.972 升高至 0.986，纹波由 0.029 变为 0.014。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt5.csv

![L3Chm21Alt5 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt5.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt5.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt5.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt5。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[1.026, 1.173]（148 点）；来源 global:table-rescue。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.15°。主段 m∈[1.026, 1.103]，Ne=11，α∈[1.22°, 87.93°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.026, 1.078] | 0.984 | 0.017 | 0.000 | 0.0065 |
| [1.082, 1.127] | 0.984 | 0.016 | 0.000 | 0.0053 |
| [1.131, 1.173] | 0.984 | 0.016 | 0.000 | 0.0044 |

结论：m 由 1.026 增至 1.173 时，圆度由 0.984 基本不变至 0.984，纹波由 0.017 变为 0.016。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt6.csv

![L3Chm21Alt6 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt6.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt6.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt6.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt6。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.022, 0.571]（550 点）；来源 global:table。
- 分段：11 段（不连续成因 Ne_change×8、angle_jump×2），最大相邻角跃变 1.01°。主段 m∈[0.247, 0.488]，Ne=12，α∈[12.08°, 87.85°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.122] | 0.915 | 0.089 | 0.871 | 0.0477 |
| [0.134, 0.359] | 0.933 | 0.069 | 0.581 | 0.0358 |
| [0.373, 0.571] | 0.943 | 0.059 | 0.218 | 0.0203 |

结论：m 由 0.022 增至 0.571 时，圆度由 0.915 升高至 0.943，纹波由 0.089 变为 0.059。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt7.csv

![L3Chm21Alt7 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt7.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt7.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt7.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt7。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.021, 0.420]（400 点）；来源 global:table。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.03°。主段 m∈[0.161, 0.420]，Ne=12，α∈[17.72°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.021, 0.110] | 0.921 | 0.082 | 0.872 | 0.0379 |
| [0.111, 0.246] | 0.933 | 0.070 | 0.713 | 0.0330 |
| [0.256, 0.420] | 0.938 | 0.065 | 0.443 | 0.0245 |

结论：m 由 0.021 增至 0.420 时，圆度由 0.921 升高至 0.938，纹波由 0.082 变为 0.065。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt8.csv

![L3Chm21Alt8 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt8.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt8.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt8.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt8。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.024, 0.634]（611 点）；来源 global:table。
- 分段：10 段（不连续成因 Ne_change×8、angle_jump+Ne_change×1），最大相邻角跃变 2.82°。主段 m∈[0.171, 0.550]，Ne=12，α∈[13.69°, 88.79°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.024, 0.164] | 0.938 | 0.063 | 0.844 | 0.0394 |
| [0.170, 0.430] | 0.945 | 0.056 | 0.521 | 0.0278 |
| [0.446, 0.634] | 0.957 | 0.044 | 0.115 | 0.0132 |

结论：m 由 0.024 增至 0.634 时，圆度由 0.938 升高至 0.957，纹波由 0.063 变为 0.044。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt9.csv

![L3Chm21Alt9 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt9.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt9.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt9.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt9。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.735, 1.158]（423 点）；来源 global:table。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.59°。主段 m∈[0.798, 1.072]，Ne=12，α∈[12.50°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.735, 0.886] | 0.971 | 0.029 | 0.001 | 0.0087 |
| [0.897, 1.070] | 0.981 | 0.019 | 0.000 | 0.0064 |
| [1.072, 1.158] | 0.978 | 0.023 | 0.000 | 0.0060 |

结论：m 由 0.735 增至 1.158 时，圆度由 0.971 基本不变至 0.978，纹波由 0.029 变为 0.023。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt10.csv

![L3Chm21Alt10 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt10.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt10.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt10.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt10。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.795, 1.164]（368 点）；来源 global:table-rescue。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.41°。主段 m∈[0.795, 0.932]，Ne=11，α∈[19.16°, 89.40°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.795, 0.933] | 0.974 | 0.027 | 0.001 | 0.0076 |
| [0.936, 1.067] | 0.976 | 0.024 | 0.000 | 0.0074 |
| [1.072, 1.164] | 0.970 | 0.031 | 0.000 | 0.0093 |

结论：m 由 0.795 增至 1.164 时，圆度由 0.974 基本不变至 0.970，纹波由 0.027 变为 0.031。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt11.csv

![L3Chm21Alt11 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt11.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt11.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt11.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt11。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.821, 0.911]（91 点）；来源 global:table。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.03°。主段 m∈[0.859, 0.911]，Ne=12，α∈[21.28°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.821, 0.850] | 0.971 | 0.030 | 0.001 | 0.0077 |
| [0.853, 0.878] | 0.976 | 0.024 | 0.000 | 0.0069 |
| [0.880, 0.911] | 0.981 | 0.019 | 0.000 | 0.0067 |

结论：m 由 0.821 增至 0.911 时，圆度由 0.971 升高至 0.981，纹波由 0.030 变为 0.019。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt12.csv

![L3Chm21Alt12 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt12.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt12.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt12.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt12。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.665, 0.946]（282 点）；来源 global:table。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.09°。主段 m∈[0.681, 0.849]，Ne=11，α∈[17.18°, 89.81°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.665, 0.744] | 0.964 | 0.036 | 0.002 | 0.0100 |
| [0.751, 0.850] | 0.976 | 0.025 | 0.000 | 0.0074 |
| [0.852, 0.946] | 0.982 | 0.018 | 0.000 | 0.0068 |

结论：m 由 0.665 增至 0.946 时，圆度由 0.964 升高至 0.982，纹波由 0.036 变为 0.018。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt13.csv

![L3Chm21Alt13 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt13.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt13.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt13.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt13。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.665, 1.050]（386 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 1.50°。主段 m∈[0.837, 1.050]，Ne=12，α∈[2.79°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.665, 0.783] | 0.976 | 0.024 | 0.000 | 0.0076 |
| [0.793, 0.911] | 0.982 | 0.018 | 0.000 | 0.0070 |
| [0.921, 1.050] | 0.978 | 0.022 | 0.000 | 0.0077 |

结论：m 由 0.665 增至 1.050 时，圆度由 0.976 基本不变至 0.978，纹波由 0.024 变为 0.022。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt14.csv

![L3Chm21Alt14 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt14.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt14.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt14.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt14。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.743, 0.969]（224 点）；来源 global:table。
- 分段：7 段（不连续成因 angle_jump+Ne_change×4、Ne_change×2），最大相邻角跃变 0.26°。主段 m∈[0.758, 0.969]，Ne=12，α∈[2.64°, 68.50°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.743, 0.797] | 0.979 | 0.022 | 0.000 | 0.0074 |
| [0.803, 0.883] | 0.979 | 0.021 | 0.000 | 0.0087 |
| [0.888, 0.969] | 0.972 | 0.029 | 0.000 | 0.0114 |

结论：m 由 0.743 增至 0.969 时，圆度由 0.979 基本不变至 0.972，纹波由 0.022 变为 0.029。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt15.csv

![L3Chm21Alt15 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt15.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt15.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt15.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt15。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.736, 1.028]（290 点）；来源 global:table。
- 分段：2 段（不连续成因 angle_jump×1），最大相邻角跃变 0.94°。主段 m∈[0.746, 1.028]，Ne=12，α∈[6.62°, 78.50°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.736, 0.827] | 0.978 | 0.022 | 0.000 | 0.0077 |
| [0.835, 0.931] | 0.976 | 0.024 | 0.000 | 0.0092 |
| [0.939, 1.028] | 0.975 | 0.025 | 0.000 | 0.0085 |

结论：m 由 0.736 增至 1.028 时，圆度由 0.978 基本不变至 0.975，纹波由 0.022 变为 0.025。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt16.csv

![L3Chm21Alt16 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt16.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt16.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt16.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt16。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.781, 0.968]（188 点）；来源 global:table。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.04°。主段 m∈[0.781, 0.968]，Ne=12，α∈[12.42°, 79.86°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.781, 0.843] | 0.976 | 0.024 | 0.000 | 0.0084 |
| [0.848, 0.905] | 0.977 | 0.023 | 0.000 | 0.0083 |
| [0.910, 0.968] | 0.977 | 0.024 | 0.000 | 0.0079 |

结论：m 由 0.781 增至 0.968 时，圆度由 0.976 基本不变至 0.977，纹波由 0.024 变为 0.024。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt17.csv

![L3Chm21Alt17 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt17.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt17.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt17.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt17。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.021, 0.666]（646 点）；来源 global:table。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.09°。主段 m∈[0.151, 0.666]，Ne=12，α∈[2.50°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.021, 0.136] | 0.945 | 0.057 | 0.863 | 0.0403 |
| [0.150, 0.384] | 0.958 | 0.043 | 0.580 | 0.0285 |
| [0.401, 0.666] | 0.966 | 0.035 | 0.135 | 0.0114 |

结论：m 由 0.021 增至 0.666 时，圆度由 0.945 升高至 0.966，纹波由 0.057 变为 0.035。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt18.csv

![L3Chm21Alt18 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt18.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt18.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt18.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt18。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.321, 0.730]（410 点）；来源 global:table-rescue。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.19°。主段 m∈[0.321, 0.704]，Ne=12，α∈[2.31°, 85.68°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.321, 0.467] | 0.961 | 0.040 | 0.344 | 0.0358 |
| [0.478, 0.614] | 0.972 | 0.028 | 0.103 | 0.0125 |
| [0.625, 0.730] | 0.977 | 0.023 | 0.000 | 0.0099 |

结论：m 由 0.321 增至 0.730 时，圆度由 0.961 升高至 0.977，纹波由 0.040 变为 0.023。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt19.csv

![L3Chm21Alt19 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt19.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt19.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt19.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt19。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.228, 0.630]（403 点）；来源 global:table。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.07°。主段 m∈[0.284, 0.571]，Ne=12，α∈[2.62°, 87.72°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.228, 0.300] | 0.961 | 0.040 | 0.583 | 0.0385 |
| [0.310, 0.475] | 0.965 | 0.035 | 0.361 | 0.0251 |
| [0.485, 0.630] | 0.972 | 0.028 | 0.088 | 0.0097 |

结论：m 由 0.228 增至 0.630 时，圆度由 0.961 升高至 0.972，纹波由 0.040 变为 0.028。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt20.csv

![L3Chm21Alt20 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt20.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt20.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt20.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt20。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 0.590]（571 点）；来源 global:table。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 0.02°。主段 m∈[0.164, 0.527]，Ne=12，α∈[3.43°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.151] | 0.940 | 0.062 | 0.857 | 0.0381 |
| [0.163, 0.385] | 0.958 | 0.043 | 0.569 | 0.0265 |
| [0.400, 0.590] | 0.961 | 0.039 | 0.166 | 0.0123 |

结论：m 由 0.020 增至 0.590 时，圆度由 0.940 升高至 0.961，纹波由 0.062 变为 0.039。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt21.csv

![L3Chm21Alt21 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt21.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt21.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt21.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt21。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 0.638]（618 点）；来源 global:table。
- 分段：14 段（不连续成因 Ne_change×7、angle_jump×6），最大相邻角跃变 0.04°。主段 m∈[0.180, 0.586]，Ne=12，α∈[10.53°, 88.99°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.109] | 0.930 | 0.072 | 0.895 | 0.0365 |
| [0.110, 0.353] | 0.947 | 0.054 | 0.651 | 0.0274 |
| [0.369, 0.638] | 0.961 | 0.040 | 0.166 | 0.0126 |

结论：m 由 0.020 增至 0.638 时，圆度由 0.930 升高至 0.961，纹波由 0.072 变为 0.040。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt22.csv

![L3Chm21Alt22 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt22.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt22.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt22.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt22。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.021, 0.630]（610 点）；来源 global:table。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 0.05°。主段 m∈[0.202, 0.566]，Ne=12，α∈[45.17°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.021, 0.177] | 0.939 | 0.063 | 0.822 | 0.0305 |
| [0.192, 0.411] | 0.946 | 0.055 | 0.527 | 0.0229 |
| [0.427, 0.630] | 0.951 | 0.050 | 0.139 | 0.0143 |

结论：m 由 0.021 增至 0.630 时，圆度由 0.939 升高至 0.951，纹波由 0.063 变为 0.050。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt13.1.csv（数据文件 L3Chm21Alt23.csv）

![L3Chm21Alt23 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt23.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.025, 0.538]（514 点）；来源 global:multistart。
- 分段：9 段（不连续成因 Ne_change×6、angle_jump×2），最大相邻角跃变 1.99°。主段 m∈[0.117, 0.427]，Ne=11，α∈[5.43°, 89.60°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.025, 0.103] | 0.880 | 0.129 | 0.873 | 0.0518 |
| [0.116, 0.327] | 0.890 | 0.116 | 0.586 | 0.0406 |
| [0.340, 0.538] | 0.931 | 0.072 | 0.263 | 0.0236 |

结论：m 由 0.025 增至 0.538 时，圆度由 0.880 升高至 0.931，纹波由 0.129 变为 0.072。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt15.1.csv（数据文件 L3Chm21Alt24.csv）

![L3Chm21Alt24 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt24.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.717, 1.166]（450 点）；来源 global:table。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 1.11°。主段 m∈[0.774, 1.098]，Ne=12，α∈[7.79°, 76.11°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.717, 0.878] | 0.977 | 0.023 | 0.000 | 0.0085 |
| [0.889, 1.062] | 0.979 | 0.022 | 0.000 | 0.0075 |
| [1.073, 1.166] | 0.977 | 0.024 | 0.000 | 0.0063 |

结论：m 由 0.717 增至 1.166 时，圆度由 0.977 基本不变至 0.977，纹波由 0.023 变为 0.024。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt17.1.csv（数据文件 L3Chm21Alt25.csv）

![L3Chm21Alt25 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt25.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt25.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt25.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt25。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.736, 1.124]（389 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.08°。主段 m∈[0.736, 1.118]，Ne=12，α∈[2.86°, 84.93°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.736, 0.875] | 0.979 | 0.022 | 0.000 | 0.0079 |
| [0.885, 1.024] | 0.978 | 0.023 | 0.000 | 0.0077 |
| [1.034, 1.124] | 0.977 | 0.023 | 0.000 | 0.0065 |

结论：m 由 0.736 增至 1.124 时，圆度由 0.979 基本不变至 0.977，纹波由 0.022 变为 0.023。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt16.1.csv（数据文件 L3Chm21Alt26.csv）

![L3Chm21Alt26 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt26.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.800, 1.163]（364 点）；来源 global:table。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.55°。主段 m∈[0.800, 1.081]，Ne=12，α∈[12.58°, 81.16°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.800, 0.939] | 0.975 | 0.025 | 0.000 | 0.0082 |
| [0.948, 1.079] | 0.977 | 0.024 | 0.000 | 0.0069 |
| [1.081, 1.163] | 0.972 | 0.029 | 0.000 | 0.0076 |

结论：m 由 0.800 增至 1.163 时，圆度由 0.975 基本不变至 0.972，纹波由 0.025 变为 0.029。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt14.1.csv（数据文件 L3Chm21Alt27.csv）

![L3Chm21Alt27 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt27.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.753, 1.097]（345 点）；来源 global:table。
- 分段：4 段（不连续成因 angle_jump+Ne_change×2、Ne_change×1），最大相邻角跃变 2.08°。主段 m∈[0.785, 1.097]，Ne=12，α∈[3.04°, 71.56°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.753, 0.832] | 0.979 | 0.021 | 0.000 | 0.0078 |
| [0.841, 0.964] | 0.979 | 0.021 | 0.000 | 0.0086 |
| [0.973, 1.097] | 0.977 | 0.024 | 0.000 | 0.0087 |

结论：m 由 0.753 增至 1.097 时，圆度由 0.979 基本不变至 0.977，纹波由 0.021 变为 0.024。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt6.1.csv（数据文件 L3Chm21Alt28.csv）

![L3Chm21Alt28 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt28.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.167, 0.488]（319 点）；来源 global:table。
- 分段：13 段（不连续成因 Ne_change×12），最大相邻角跃变 0.85°。主段 m∈[0.262, 0.354]，Ne=12，α∈[10.26°, 87.12°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.167, 0.262] | 0.899 | 0.105 | 0.596 | 0.0469 |
| [0.264, 0.388] | 0.907 | 0.096 | 0.419 | 0.0374 |
| [0.390, 0.488] | 0.919 | 0.084 | 0.279 | 0.0290 |

结论：m 由 0.167 增至 0.488 时，圆度由 0.899 升高至 0.919，纹波由 0.105 变为 0.084。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt19.1.csv（数据文件 L3Chm21Alt29.csv）

![L3Chm21Alt29 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt29.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt29.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt29.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt29。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.592, 0.910]（319 点）；来源 global:table-rescue。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.10°。主段 m∈[0.646, 0.910]，Ne=12，α∈[2.31°, 82.72°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.592, 0.681] | 0.973 | 0.027 | 0.007 | 0.0073 |
| [0.689, 0.795] | 0.974 | 0.027 | 0.000 | 0.0091 |
| [0.804, 0.910] | 0.974 | 0.027 | 0.000 | 0.0110 |

结论：m 由 0.592 增至 0.910 时，圆度由 0.973 基本不变至 0.974，纹波由 0.027 变为 0.027。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt3.1.csv（数据文件 L3Chm21Alt30.csv）

![L3Chm21Alt30 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt30.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt30.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt30.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt30。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.861, 1.173]（309 点）；来源 global:table。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.57°。主段 m∈[0.861, 1.138]，Ne=12，α∈[4.56°, 84.54°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.861, 0.963] | 0.977 | 0.023 | 0.000 | 0.0106 |
| [0.971, 1.074] | 0.981 | 0.019 | 0.000 | 0.0084 |
| [1.082, 1.173] | 0.983 | 0.017 | 0.000 | 0.0052 |

结论：m 由 0.861 增至 1.173 时，圆度由 0.977 基本不变至 0.983，纹波由 0.023 变为 0.017。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt13.2.csv（数据文件 L3Chm21Alt31.csv）

![L3Chm21Alt31 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt31.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt31.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt31.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt31。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.868, 1.167]（300 点）；来源 global:table。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.47°。主段 m∈[0.928, 1.077]，Ne=12，α∈[13.05°, 88.63°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.868, 0.975] | 0.982 | 0.018 | 0.000 | 0.0070 |
| [0.983, 1.090] | 0.984 | 0.016 | 0.000 | 0.0057 |
| [1.093, 1.167] | 0.979 | 0.021 | 0.000 | 0.0058 |

结论：m 由 0.868 增至 1.167 时，圆度由 0.982 基本不变至 0.979，纹波由 0.018 变为 0.021。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt9.1.csv（数据文件 L3Chm21Alt32.csv）

![L3Chm21Alt32 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt32.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.648, 0.944]（292 点）；来源 global:table。
- 分段：9 段（不连续成因 Ne_change×6、angle_jump+Ne_change×2），最大相邻角跃变 0.32°。主段 m∈[0.689, 0.786]，Ne=10，α∈[14.80°, 89.55°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.648, 0.752] | 0.967 | 0.034 | 0.000 | 0.0094 |
| [0.759, 0.839] | 0.973 | 0.027 | 0.000 | 0.0087 |
| [0.847, 0.944] | 0.980 | 0.020 | 0.000 | 0.0078 |

结论：m 由 0.648 增至 0.944 时，圆度由 0.967 升高至 0.980，纹波由 0.034 变为 0.020。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt9.2.csv（数据文件 L3Chm21Alt33.csv）

![L3Chm21Alt33 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt33.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.669, 0.957]（289 点）；来源 global:table。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.03°。主段 m∈[0.806, 0.957]，Ne=12，α∈[13.03°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.669, 0.765] | 0.974 | 0.026 | 0.000 | 0.0080 |
| [0.772, 0.853] | 0.977 | 0.024 | 0.000 | 0.0082 |
| [0.861, 0.957] | 0.979 | 0.021 | 0.000 | 0.0076 |

结论：m 由 0.669 增至 0.957 时，圆度由 0.974 基本不变至 0.979，纹波由 0.026 变为 0.021。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt10.1.csv（数据文件 L3Chm21Alt34.csv）

![L3Chm21Alt34 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt34.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.681, 0.963]（282 点）；来源 global:table-rescue。
- 分段：5 段（不连续成因 Ne_change×3、angle_jump+Ne_change×1），最大相邻角跃变 0.22°。主段 m∈[0.785, 0.919]，Ne=11，α∈[19.03°, 89.49°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.681, 0.782] | 0.968 | 0.033 | 0.003 | 0.0093 |
| [0.784, 0.876] | 0.976 | 0.024 | 0.000 | 0.0076 |
| [0.883, 0.963] | 0.978 | 0.022 | 0.000 | 0.0070 |

结论：m 由 0.681 增至 0.963 时，圆度由 0.968 升高至 0.978，纹波由 0.033 变为 0.022。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt19.2.csv（数据文件 L3Chm21Alt35.csv）

![L3Chm21Alt35 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt35.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt35.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt35.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt35。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.633, 0.908]（276 点）；来源 global:table。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.10°。主段 m∈[0.646, 0.908]，Ne=12，α∈[2.31°, 82.71°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.633, 0.710] | 0.975 | 0.025 | 0.000 | 0.0072 |
| [0.717, 0.809] | 0.973 | 0.027 | 0.000 | 0.0097 |
| [0.816, 0.908] | 0.974 | 0.027 | 0.000 | 0.0110 |

结论：m 由 0.633 增至 0.908 时，圆度由 0.975 基本不变至 0.974，纹波由 0.025 变为 0.027。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt14.2.csv（数据文件 L3Chm21Alt36.csv）

![L3Chm21Alt36 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt36.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt36.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt36.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt36。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.911, 1.164]（254 点）；来源 global:table。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.04°。主段 m∈[0.981, 1.117]，Ne=12，α∈[11.27°, 56.09°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.911, 0.988] | 0.982 | 0.018 | 0.000 | 0.0084 |
| [0.995, 1.086] | 0.985 | 0.015 | 0.000 | 0.0065 |
| [1.092, 1.164] | 0.982 | 0.018 | 0.000 | 0.0054 |

结论：m 由 0.911 增至 1.164 时，圆度由 0.982 基本不变至 0.982，纹波由 0.018 变为 0.018。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt9.3.csv（数据文件 L3Chm21Alt37.csv）

![L3Chm21Alt37 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt37.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt37.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt37.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt37。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.914, 1.166]（253 点）；来源 global:table。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.04°。主段 m∈[0.984, 1.119]，Ne=12，α∈[11.04°, 88.80°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.914, 0.991] | 0.978 | 0.022 | 0.000 | 0.0075 |
| [0.998, 1.088] | 0.982 | 0.019 | 0.000 | 0.0061 |
| [1.094, 1.166] | 0.979 | 0.021 | 0.000 | 0.0055 |

结论：m 由 0.914 增至 1.166 时，圆度由 0.978 基本不变至 0.979，纹波由 0.022 变为 0.021。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt2.1.csv（数据文件 L3Chm21Alt38.csv）

![L3Chm21Alt38 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt38.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.928, 1.169]（241 点）；来源 global:table。
- 分段：6 段（不连续成因 Ne_change×4、angle_jump+Ne_change×1），最大相邻角跃变 1.09°。主段 m∈[0.997, 1.128]，Ne=12，α∈[10.55°, 54.87°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.928, 0.997] | 0.979 | 0.021 | 0.000 | 0.0096 |
| [1.002, 1.089] | 0.985 | 0.015 | 0.000 | 0.0072 |
| [1.095, 1.169] | 0.984 | 0.016 | 0.000 | 0.0051 |

结论：m 由 0.928 增至 1.169 时，圆度由 0.979 基本不变至 0.984，纹波由 0.021 变为 0.016。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt2.2.csv（数据文件 L3Chm21Alt39.csv）

![L3Chm21Alt39 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt39.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt39.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt39.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt39。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.942, 1.174]（233 点）；来源 global:table。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.07°。主段 m∈[0.942, 1.142]，Ne=12，α∈[5.84°, 71.44°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.942, 1.019] | 0.982 | 0.019 | 0.000 | 0.0108 |
| [1.025, 1.102] | 0.983 | 0.017 | 0.000 | 0.0080 |
| [1.108, 1.174] | 0.985 | 0.016 | 0.000 | 0.0051 |

结论：m 由 0.942 增至 1.174 时，圆度由 0.982 基本不变至 0.985，纹波由 0.019 变为 0.016。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt12.1.csv（数据文件 L3Chm21Alt40.csv）

![L3Chm21Alt40 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt40.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.666, 0.884]（219 点）；来源 global:table-rescue。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.04°。主段 m∈[0.666, 0.789]，Ne=11，α∈[18.51°, 90.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.666, 0.744] | 0.973 | 0.027 | 0.000 | 0.0078 |
| [0.749, 0.808] | 0.976 | 0.024 | 0.000 | 0.0079 |
| [0.811, 0.884] | 0.979 | 0.021 | 0.000 | 0.0080 |

结论：m 由 0.666 增至 0.884 时，圆度由 0.973 基本不变至 0.979，纹波由 0.027 变为 0.021。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt12.2.csv（数据文件 L3Chm21Alt41.csv）

![L3Chm21Alt41 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt41.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.666, 0.883]（218 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.04°。主段 m∈[0.666, 0.789]，Ne=11，α∈[18.51°, 90.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.666, 0.743] | 0.973 | 0.027 | 0.000 | 0.0078 |
| [0.749, 0.808] | 0.976 | 0.024 | 0.000 | 0.0079 |
| [0.810, 0.883] | 0.979 | 0.021 | 0.000 | 0.0080 |

结论：m 由 0.666 增至 0.883 时，圆度由 0.973 基本不变至 0.979，纹波由 0.027 变为 0.021。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt18.1.csv（数据文件 L3Chm21Alt42.csv）

![L3Chm21Alt42 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt42.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.963, 1.172]（205 点）；来源 global:table。
- 分段：11 段（不连续成因 Ne_change×9、angle_jump×1），最大相邻角跃变 0.88°。主段 m∈[1.076, 1.164]，Ne=12，α∈[6.58°, 78.22°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.963, 1.023] | 0.975 | 0.025 | 0.000 | 0.0134 |
| [1.024, 1.088] | 0.980 | 0.020 | 0.000 | 0.0107 |
| [1.093, 1.172] | 0.984 | 0.016 | 0.000 | 0.0058 |

结论：m 由 0.963 增至 1.172 时，圆度由 0.975 基本不变至 0.984，纹波由 0.025 变为 0.016。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt7.1.csv（数据文件 L3Chm21Alt43.csv）

![L3Chm21Alt43 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt43.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt43.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt43.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt43。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.775, 0.970]（196 点）；来源 global:table。
- 分段：10 段（不连续成因 Ne_change×8、angle_jump+Ne_change×1），最大相邻角跃变 2.06°。主段 m∈[0.804, 0.970]，Ne=12，α∈[15.60°, 85.27°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.775, 0.804] | 0.970 | 0.030 | 0.000 | 0.0096 |
| [0.805, 0.885] | 0.973 | 0.028 | 0.000 | 0.0093 |
| [0.890, 0.970] | 0.973 | 0.028 | 0.000 | 0.0086 |

结论：m 由 0.775 增至 0.970 时，圆度由 0.970 基本不变至 0.973，纹波由 0.030 变为 0.028。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt10.2.csv（数据文件 L3Chm21Alt44.csv）

![L3Chm21Alt44 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt44.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.754, 0.950]（197 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.04°。主段 m∈[0.785, 0.919]，Ne=11，α∈[19.03°, 89.49°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.754, 0.814] | 0.972 | 0.028 | 0.000 | 0.0084 |
| [0.819, 0.884] | 0.979 | 0.021 | 0.000 | 0.0073 |
| [0.889, 0.950] | 0.978 | 0.022 | 0.000 | 0.0070 |

结论：m 由 0.754 增至 0.950 时，圆度由 0.972 基本不变至 0.978，纹波由 0.028 变为 0.022。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt3.2.csv（数据文件 L3Chm21Alt45.csv）

![L3Chm21Alt45 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt45.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[1.022, 1.180]（159 点）；来源 global:table-rescue。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.15°。主段 m∈[1.022, 1.107]，Ne=11，α∈[5.14°, 87.10°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.022, 1.078] | 0.981 | 0.019 | 0.000 | 0.0086 |
| [1.082, 1.131] | 0.984 | 0.016 | 0.000 | 0.0061 |
| [1.135, 1.180] | 0.986 | 0.014 | 0.000 | 0.0040 |

结论：m 由 1.022 增至 1.180 时，圆度由 0.981 基本不变至 0.986，纹波由 0.019 变为 0.014。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt7.2.csv（数据文件 L3Chm21Alt46.csv）

![L3Chm21Alt46 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt46.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.612, 0.769]（144 点）；来源 global:table。
- 分段：4 段（不连续成因 angle_jump×2、Ne_change×1），最大相邻角跃变 1.92°。主段 m∈[0.668, 0.769]，Ne=12，α∈[10.78°, 81.94°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.612, 0.666] | 0.968 | 0.033 | 0.019 | 0.0086 |
| [0.667, 0.714] | 0.972 | 0.028 | 0.000 | 0.0078 |
| [0.717, 0.769] | 0.972 | 0.029 | 0.000 | 0.0090 |

结论：m 由 0.612 增至 0.769 时，圆度由 0.968 基本不变至 0.972，纹波由 0.033 变为 0.029。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt3.3.csv（数据文件 L3Chm21Alt47.csv）

![L3Chm21Alt47 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt47.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[1.038, 1.174]（137 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.10°。主段 m∈[1.038, 1.107]，Ne=11，α∈[5.14°, 87.10°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.038, 1.083] | 0.982 | 0.018 | 0.000 | 0.0082 |
| [1.086, 1.128] | 0.984 | 0.016 | 0.000 | 0.0060 |
| [1.132, 1.174] | 0.986 | 0.014 | 0.000 | 0.0041 |

结论：m 由 1.038 增至 1.174 时，圆度由 0.982 基本不变至 0.986，纹波由 0.018 变为 0.014。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt3.4.csv（数据文件 L3Chm21Alt48.csv）

![L3Chm21Alt48 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt48.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt48.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt48.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt48。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.651, 0.785]（135 点）；来源 global:table-rescue。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.03°。主段 m∈[0.651, 0.699]，Ne=11，α∈[2.58°, 90.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.651, 0.695] | 0.976 | 0.025 | 0.000 | 0.0082 |
| [0.699, 0.740] | 0.976 | 0.025 | 0.000 | 0.0101 |
| [0.743, 0.785] | 0.976 | 0.024 | 0.000 | 0.0117 |

结论：m 由 0.651 增至 0.785 时，圆度由 0.976 基本不变至 0.976，纹波由 0.025 变为 0.024。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt18.2.csv（数据文件 L3Chm21Alt49.csv）

![L3Chm21Alt49 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt49.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt49.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt49.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt49。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.776, 0.896]（121 点）；来源 global:table。
- 分段：5 段（不连续成因 Ne_change×3、angle_jump+Ne_change×1），最大相邻角跃变 1.45°。主段 m∈[0.811, 0.896]，Ne=12，α∈[3.85°, 71.57°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.776, 0.809] | 0.977 | 0.023 | 0.000 | 0.0121 |
| [0.810, 0.849] | 0.980 | 0.020 | 0.000 | 0.0125 |
| [0.852, 0.896] | 0.981 | 0.019 | 0.000 | 0.0126 |

结论：m 由 0.776 增至 0.896 时，圆度由 0.977 基本不变至 0.981，纹波由 0.023 变为 0.019。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt2.3.csv（数据文件 L3Chm21Alt50.csv）

![L3Chm21Alt50 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt50.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.612, 0.730]（119 点）；来源 global:table。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.15°。主段 m∈[0.612, 0.694]，Ne=12，α∈[5.58°, 84.10°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.612, 0.651] | 0.974 | 0.026 | 0.001 | 0.0074 |
| [0.654, 0.693] | 0.973 | 0.028 | 0.000 | 0.0080 |
| [0.694, 0.730] | 0.973 | 0.027 | 0.000 | 0.0093 |

结论：m 由 0.612 增至 0.730 时，圆度由 0.974 基本不变至 0.973，纹波由 0.026 变为 0.027。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt18.3.csv（数据文件 L3Chm21Alt51.csv）

![L3Chm21Alt51 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt51.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[1.090, 1.205]（116 点）；来源 global:table。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 2.86°。主段 m∈[1.106, 1.150]，Ne=11，α∈[5.77°, 85.93°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.090, 1.125] | 0.984 | 0.016 | 0.000 | 0.0113 |
| [1.128, 1.166] | 0.988 | 0.012 | 0.000 | 0.0063 |
| [1.169, 1.205] | 0.988 | 0.012 | 0.000 | 0.0045 |

结论：m 由 1.090 增至 1.205 时，圆度由 0.984 基本不变至 0.988，纹波由 0.016 变为 0.012。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt15.2.csv（数据文件 L3Chm21Alt52.csv）

![L3Chm21Alt52 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt52.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.643, 0.756]（113 点）；来源 global:table。
- 分段：5 段（不连续成因 Ne_change×2、angle_jump+Ne_change×2），最大相邻角跃变 2.71°。主段 m∈[0.643, 0.698]，Ne=10，α∈[6.73°, 77.03°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.643, 0.686] | 0.968 | 0.033 | 0.000 | 0.0091 |
| [0.688, 0.717] | 0.975 | 0.025 | 0.000 | 0.0072 |
| [0.720, 0.756] | 0.978 | 0.022 | 0.000 | 0.0073 |

结论：m 由 0.643 增至 0.756 时，圆度由 0.968 基本不变至 0.978，纹波由 0.033 变为 0.022。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt1.1.csv（数据文件 L3Chm21Alt53.csv）

![L3Chm21Alt53 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt53.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt53.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt53.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt53。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[1.087, 1.199]（113 点）；来源 global:table-rescue。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.11°。主段 m∈[1.126, 1.188]，Ne=12，α∈[6.41°, 40.07°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.087, 1.124] | 0.985 | 0.015 | 0.000 | 0.0111 |
| [1.125, 1.161] | 0.987 | 0.013 | 0.000 | 0.0069 |
| [1.164, 1.199] | 0.988 | 0.012 | 0.000 | 0.0043 |

结论：m 由 1.087 增至 1.199 时，圆度由 0.985 基本不变至 0.988，纹波由 0.015 变为 0.012。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt6.2.csv（数据文件 L3Chm21Alt54.csv）

![L3Chm21Alt54 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt54.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt54.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt54.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt54。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.627, 0.738]（111 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.12°。主段 m∈[0.629, 0.688]，Ne=11，α∈[9.41°, 79.85°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.627, 0.664] | 0.969 | 0.032 | 0.002 | 0.0086 |
| [0.667, 0.698] | 0.975 | 0.025 | 0.000 | 0.0069 |
| [0.701, 0.738] | 0.978 | 0.022 | 0.000 | 0.0069 |

结论：m 由 0.627 增至 0.738 时，圆度由 0.969 基本不变至 0.978，纹波由 0.032 变为 0.022。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt2.4.csv（数据文件 L3Chm21Alt55.csv）

![L3Chm21Alt55 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt55.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.674, 0.773]（95 点）；来源 global:table。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.15°。主段 m∈[0.683, 0.754]，Ne=12，α∈[2.31°, 73.61°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.674, 0.705] | 0.978 | 0.023 | 0.000 | 0.0084 |
| [0.707, 0.739] | 0.976 | 0.025 | 0.000 | 0.0087 |
| [0.741, 0.773] | 0.974 | 0.026 | 0.000 | 0.0105 |

结论：m 由 0.674 增至 0.773 时，圆度由 0.978 基本不变至 0.974，纹波由 0.023 变为 0.026。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt3.5.csv（数据文件 L3Chm21Alt56.csv）

![L3Chm21Alt56 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt56.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt56.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt56.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt56。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[1.086, 1.187]（102 点）；来源 global:table-rescue。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.14°。主段 m∈[1.126, 1.161]，Ne=12，α∈[6.42°, 87.87°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.086, 1.119] | 0.979 | 0.021 | 0.000 | 0.0069 |
| [1.122, 1.153] | 0.984 | 0.016 | 0.000 | 0.0049 |
| [1.155, 1.187] | 0.986 | 0.014 | 0.000 | 0.0037 |

结论：m 由 1.086 增至 1.187 时，圆度由 0.979 基本不变至 0.986，纹波由 0.021 变为 0.014。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt21.1.csv（数据文件 L3Chm21Alt57.csv）

![L3Chm21Alt57 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt57.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.650, 0.735]（65 点）；来源 global:table。
- 分段：5 段（不连续成因 Ne_change×3、angle_jump+Ne_change×1），最大相邻角跃变 0.97°。主段 m∈[0.662, 0.682]，Ne=10，α∈[10.38°, 78.17°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.650, 0.673] | 0.971 | 0.029 | 0.008 | 0.0080 |
| [0.674, 0.696] | 0.973 | 0.028 | 0.000 | 0.0080 |
| [0.697, 0.735] | 0.971 | 0.029 | 0.000 | 0.0085 |

结论：m 由 0.650 增至 0.735 时，圆度由 0.971 基本不变至 0.971，纹波由 0.029 变为 0.029。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt22.1.csv（数据文件 L3Chm21Alt58.csv）

![L3Chm21Alt58 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt58.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.578, 0.660]（82 点）；来源 global:table。
- 分段：4 段（不连续成因 Ne_change×2、angle_jump+Ne_change×1），最大相邻角跃变 1.10°。主段 m∈[0.617, 0.660]，Ne=10，α∈[44.48°, 84.98°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.578, 0.605] | 0.953 | 0.048 | 0.083 | 0.0129 |
| [0.606, 0.630] | 0.956 | 0.045 | 0.059 | 0.0122 |
| [0.633, 0.660] | 0.959 | 0.042 | 0.036 | 0.0116 |

结论：m 由 0.578 增至 0.660 时，圆度由 0.953 基本不变至 0.959，纹波由 0.048 变为 0.042。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt1.2.csv（数据文件 L3Chm21Alt59.csv）

![L3Chm21Alt59 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt59.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[1.122, 1.202]（81 点）；来源 global:table。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.12°。主段 m∈[1.126, 1.188]，Ne=12，α∈[6.41°, 40.07°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.122, 1.150] | 0.987 | 0.013 | 0.000 | 0.0076 |
| [1.152, 1.181] | 0.988 | 0.012 | 0.000 | 0.0044 |
| [1.183, 1.202] | 0.988 | 0.013 | 0.000 | 0.0048 |

结论：m 由 1.122 增至 1.202 时，圆度由 0.987 基本不变至 0.988，纹波由 0.013 变为 0.013。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt18.4.csv（数据文件 L3Chm21Alt60.csv）

![L3Chm21Alt60 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt60.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt60.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt60.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt60。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.544, 0.611]（68 点）；来源 global:table。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.11°。主段 m∈[0.544, 0.611]，Ne=12，α∈[2.42°, 85.42°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.544, 0.566] | 0.973 | 0.027 | 0.086 | 0.0103 |
| [0.568, 0.588] | 0.974 | 0.027 | 0.047 | 0.0076 |
| [0.590, 0.611] | 0.975 | 0.026 | 0.017 | 0.0066 |

结论：m 由 0.544 增至 0.611 时，圆度由 0.973 基本不变至 0.975，纹波由 0.027 变为 0.026。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt10.3.csv（数据文件 L3Chm21Alt61.csv）

![L3Chm21Alt61 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt61.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt61.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt61.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt61。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.684, 0.751]（68 点）；来源 global:table。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.66°。主段 m∈[0.684, 0.751]，Ne=11，α∈[16.74°, 89.84°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.684, 0.706] | 0.966 | 0.035 | 0.015 | 0.0098 |
| [0.708, 0.728] | 0.966 | 0.034 | 0.001 | 0.0096 |
| [0.730, 0.751] | 0.968 | 0.033 | 0.000 | 0.0093 |

结论：m 由 0.684 增至 0.751 时，圆度由 0.966 基本不变至 0.968，纹波由 0.035 变为 0.033。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Default.1.csv（数据文件 L3Chm21Alt62.csv）

![L3Chm21Alt62 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt62.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[1.119, 1.173]（49 点）；来源 global:table。
- 分段：4 段（不连续成因 angle_jump+Ne_change×2、Ne_change×1），最大相邻角跃变 0.11°。主段 m∈[1.119, 1.144]，Ne=12，α∈[7.41°, 84.99°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.119, 1.135] | 0.984 | 0.016 | 0.000 | 0.0049 |
| [1.136, 1.151] | 0.985 | 0.016 | 0.000 | 0.0044 |
| [1.152, 1.173] | 0.984 | 0.016 | 0.000 | 0.0043 |

结论：m 由 1.119 增至 1.173 时，圆度由 0.984 基本不变至 0.984，纹波由 0.016 变为 0.016。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt19.3.csv（数据文件 L3Chm21Alt63.csv）

![L3Chm21Alt63 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt63.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.594, 0.640]（47 点）；来源 global:table。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.10°。主段 m∈[0.594, 0.640]，Ne=11，α∈[2.53°, 84.32°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.594, 0.609] | 0.969 | 0.031 | 0.022 | 0.0080 |
| [0.610, 0.624] | 0.972 | 0.028 | 0.013 | 0.0076 |
| [0.625, 0.640] | 0.973 | 0.027 | 0.004 | 0.0073 |

结论：m 由 0.594 增至 0.640 时，圆度由 0.969 基本不变至 0.973，纹波由 0.031 变为 0.027。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt1.3.csv（数据文件 L3Chm21Alt64.csv）

![L3Chm21Alt64 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt64.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt64.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt64.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt64。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[1.160, 1.202]（42 点）；来源 global:table-rescue。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.20°。主段 m∈[1.160, 1.200]，Ne=12，α∈[6.89°, 32.73°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.160, 1.174] | 0.986 | 0.014 | 0.000 | 0.0058 |
| [1.175, 1.189] | 0.987 | 0.013 | 0.000 | 0.0044 |
| [1.190, 1.202] | 0.988 | 0.012 | 0.000 | 0.0051 |

结论：m 由 1.160 增至 1.202 时，圆度由 0.986 基本不变至 0.988，纹波由 0.014 变为 0.012。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt3.6.csv（数据文件 L3Chm21Alt65.csv）

![L3Chm21Alt65 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt65.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt65.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt65.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt65。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[1.152, 1.187]（36 点）；来源 global:table。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 1.37°。主段 m∈[1.162, 1.187]，Ne=11，α∈[7.53°, 88.01°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.152, 1.163] | 0.986 | 0.014 | 0.000 | 0.0037 |
| [1.164, 1.175] | 0.986 | 0.014 | 0.000 | 0.0035 |
| [1.176, 1.187] | 0.986 | 0.014 | 0.000 | 0.0039 |

结论：m 由 1.152 增至 1.187 时，圆度由 0.986 基本不变至 0.986，纹波由 0.014 变为 0.014。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt1.4.csv（数据文件 L3Chm21Alt66.csv）

![L3Chm21Alt66 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt66.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt66.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt66.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt66。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[1.206, 1.227]（22 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.52°。主段 m∈[1.214, 1.224]，Ne=11，α∈[5.45°, 24.16°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.206, 1.213] | 0.988 | 0.012 | 0.000 | 0.0072 |
| [1.214, 1.220] | 0.988 | 0.012 | 0.000 | 0.0089 |
| [1.221, 1.227] | 0.982 | 0.018 | 0.000 | 0.0112 |

结论：m 由 1.206 增至 1.227 时，圆度由 0.988 基本不变至 0.982，纹波由 0.012 变为 0.018。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt3.7.csv（数据文件 L3Chm21Alt67.csv）

![L3Chm21Alt67 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt67.png)

（同图另存于 [`figs_vvvf/L3Chm21Alt67.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm21Alt67.png)）

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜L3Chm21Alt67。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.652, 0.666]（15 点）；来源 global:table。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.03°。主段 m∈[0.652, 0.666]，Ne=11，α∈[2.58°, 89.99°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.652, 0.656] | 0.976 | 0.025 | 0.000 | 0.0074 |
| [0.657, 0.661] | 0.976 | 0.025 | 0.000 | 0.0076 |
| [0.662, 0.666] | 0.974 | 0.026 | 0.000 | 0.0078 |

结论：m 由 0.652 增至 0.666 时，圆度由 0.976 基本不变至 0.974，纹波由 0.025 变为 0.026。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt16.2.csv（数据文件 L3Chm21Alt68.csv）

![L3Chm21Alt68 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt68.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 0.752]（733 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.03°。主段 m∈[0.134, 0.672]，Ne=11，α∈[8.07°, 89.68°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.151] | 0.923 | 0.082 | 0.854 | 0.0425 |
| [0.170, 0.470] | 0.946 | 0.056 | 0.480 | 0.0275 |
| [0.489, 0.752] | 0.963 | 0.038 | 0.047 | 0.0112 |

结论：m 由 0.020 增至 0.752 时，圆度由 0.923 升高至 0.963，纹波由 0.082 变为 0.038。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt11.1.csv（数据文件 L3Chm21Alt69.csv）

![L3Chm21Alt69 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt69.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 0.591]（572 点）；来源 augment:independent-multistart。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 0.03°。主段 m∈[0.306, 0.541]，Ne=12，α∈[29.45°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.181] | 0.909 | 0.095 | 0.849 | 0.0471 |
| [0.182, 0.356] | 0.922 | 0.080 | 0.591 | 0.0374 |
| [0.371, 0.591] | 0.934 | 0.068 | 0.224 | 0.0231 |

结论：m 由 0.020 增至 0.591 时，圆度由 0.909 升高至 0.934，纹波由 0.095 变为 0.068。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt21.2.csv（数据文件 L3Chm21Alt70.csv）

![L3Chm21Alt70 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt70.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 0.627]（608 点）；来源 augment:independent-multistart。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 0.22°。主段 m∈[0.250, 0.558]，Ne=12，α∈[3.92°, 88.33°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.152] | 0.935 | 0.067 | 0.842 | 0.0391 |
| [0.160, 0.393] | 0.947 | 0.054 | 0.546 | 0.0283 |
| [0.409, 0.627] | 0.957 | 0.044 | 0.152 | 0.0140 |

结论：m 由 0.020 增至 0.627 时，圆度由 0.935 升高至 0.957，纹波由 0.067 变为 0.044。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt7.3.csv（数据文件 L3Chm21Alt71.csv）

![L3Chm21Alt71 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt71.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 0.978]（959 点）；来源 augment:independent-multistart。
- 分段：11 段（不连续成因 Ne_change×10），最大相邻角跃变 0.42°。主段 m∈[0.474, 0.917]，Ne=12，α∈[19.47°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.228] | 0.910 | 0.096 | 0.814 | 0.0598 |
| [0.241, 0.609] | 0.901 | 0.105 | 0.264 | 0.0398 |
| [0.634, 0.978] | 0.939 | 0.063 | 0.002 | 0.0194 |

结论：m 由 0.020 增至 0.978 时，圆度由 0.910 升高至 0.939，纹波由 0.096 变为 0.063。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt16.3.csv（数据文件 L3Chm21Alt72.csv）

![L3Chm21Alt72 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt72.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.754, 0.951]（198 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.11°。主段 m∈[0.754, 0.915]，Ne=12，α∈[9.39°, 78.04°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.754, 0.819] | 0.972 | 0.028 | 0.000 | 0.0094 |
| [0.824, 0.890] | 0.972 | 0.028 | 0.000 | 0.0097 |
| [0.895, 0.951] | 0.972 | 0.028 | 0.000 | 0.0094 |

结论：m 由 0.754 增至 0.951 时，圆度由 0.972 基本不变至 0.972，纹波由 0.028 变为 0.028。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt16.4.csv（数据文件 L3Chm21Alt73.csv）

![L3Chm21Alt73 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt73.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.722, 1.157]（436 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.07°。主段 m∈[0.722, 1.093]，Ne=12，α∈[10.80°, 86.05°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.722, 0.889] | 0.941 | 0.061 | 0.146 | 0.0284 |
| [0.900, 1.056] | 0.948 | 0.054 | 0.019 | 0.0186 |
| [1.067, 1.157] | 0.963 | 0.038 | 0.000 | 0.0114 |

结论：m 由 0.722 增至 1.157 时，圆度由 0.941 升高至 0.963，纹波由 0.061 变为 0.038。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt14.3.csv（数据文件 L3Chm21Alt74.csv）

![L3Chm21Alt74 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt74.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.872, 0.971]（100 点）；来源 augment:independent-multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.04°。主段 m∈[0.872, 0.971]，Ne=10，α∈[14.24°, 69.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.872, 0.905] | 0.975 | 0.026 | 0.023 | 0.0139 |
| [0.907, 0.938] | 0.976 | 0.025 | 0.013 | 0.0130 |
| [0.940, 0.971] | 0.976 | 0.024 | 0.005 | 0.0121 |

结论：m 由 0.872 增至 0.971 时，圆度由 0.975 基本不变至 0.976，纹波由 0.026 变为 0.024。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm21Alt17.2.csv（数据文件 L3Chm21Alt75.csv）

![L3Chm21Alt75 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm21Alt75.png)

- CHMPWM｜L3｜N=11｜K=21｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 1.166]（1147 点）；来源 augment:independent-multistart。
- 分段：10 段（不连续成因 Ne_change×9），最大相邻角跃变 0.08°。主段 m∈[0.176, 1.077]，Ne=12，α∈[3.76°, 88.34°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.225] | 0.934 | 0.069 | 0.848 | 0.0518 |
| [0.255, 0.784] | 0.951 | 0.050 | 0.246 | 0.0217 |
| [0.813, 1.166] | 0.966 | 0.035 | 0.000 | 0.0109 |

结论：m 由 0.020 增至 1.166 时，圆度由 0.934 升高至 0.966，纹波由 0.069 变为 0.035。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---
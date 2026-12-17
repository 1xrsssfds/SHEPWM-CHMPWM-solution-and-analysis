# L2Chm23 开关角策略逐表分析

族 `L2Chm23`（电平 L2，CHMPWM，角数 N=11，脉冲数 K=23）共 51 条分支：复现 14 条，表外 37 条。

族的定义为相同电平、相同方法（SHE/CHM）与相同开关角数。每条分支仅在其真实有解 m 区间内分析，不外延拓；不连续处按段记录。分段明细见 `../analysis/analysis_segments.csv`，逐点磁链与谐波指标见 `../analysis/analysis_flux.csv`，均以 `file` 列关联 `../index.csv`。

## 族内开关角表对照

下表按文件名顺序列出本族各分支的关键量。同名族内不同后缀对应方程的不同解分支，其角度初值、有解区间与分段结构由此表客观呈现。

| 开关角表 | 类别 | s₀ | 有解 m 区间 | 点数 | 段数 | Ne 范围 | 圆度中位 | WTHD 中位 |
|---|---|---:|---|---:|---:|---|---:|---:|
| `L2Chm23Alt1.csv` | VVVF | 0 | [1.108, 1.139] | 32 | 1 | 12–12 | 0.971 | 0.0115 |
| `L2Chm23Alt2.csv` | VVVF | 2 | [0.712, 1.214] | 495 | 6 | 9–12 | 0.962 | 0.0596 |
| `L2Chm23Alt3.csv` | VVVF | 0 | [0.809, 1.212] | 404 | 6 | 9–12 | 0.967 | 0.0267 |
| `L2Chm23Alt4.csv` | VVVF | 2 | [0.777, 1.210] | 434 | 6 | 9–12 | 0.966 | 0.0220 |
| `L2Chm23Alt5.csv` | VVVF | 2 | [0.899, 1.189] | 291 | 4 | 10–12 | 0.966 | 0.0143 |
| `L2Chm23Alt6.csv` | VVVF | 0 | [0.961, 1.179] | 219 | 3 | 10–12 | 0.967 | 0.0106 |
| `L2Chm23Alt7.csv` | VVVF | 2 | [0.189, 1.171] | 983 | 9 | 7–12 | 0.962 | 0.0307 |
| `L2Chm23Alt8.csv` | VVVF | 0 | [0.031, 1.159] | 1129 | 9 | 6–12 | 0.954 | 0.0278 |
| `L2Chm23Alt9.csv` | VVVF | 2 | [0.020, 1.153] | 1131 | 10 | 7–12 | 0.945 | 0.0239 |
| `L2Chm23Alt10.csv` | VVVF | 0 | [0.022, 1.142] | 1121 | 9 | 8–12 | 0.934 | 0.0226 |
| `L2Chm23Alt11.csv` | VVVF | 2 | [0.020, 1.126] | 1105 | 8 | 7–12 | 0.930 | 0.0207 |
| `L2Chm23Alt12.csv` | VVVF | 0 | [0.022, 1.050] | 1018 | 11 | 7–12 | 0.905 | 0.0272 |
| `L2Chm23Alt13.csv` | VVVF | 0 | [0.306, 0.919] | 605 | 11 | 11–12 | 0.908 | 0.0248 |
| `L2Chm23Alt14.csv` | VVVF | 2 | [0.025, 0.816] | 769 | 9 | 6–12 | 0.866 | 0.0447 |
| `L2Chm23Alt8.1.csv` | 衍生 | 0 | [0.022, 1.121] | 1072 | 26 | 4–12 | 0.829 | 0.0865 |
| `L2Chm23Alt13.1.csv` | 衍生 | 0 | [0.023, 0.918] | 893 | 5 | 10–12 | 0.908 | 0.0284 |
| `L2Chm23Alt6.1.csv` | 衍生 | 0 | [0.412, 1.121] | 710 | 3 | 10–12 | 0.906 | 0.0410 |
| `L2Chm23Alt1.1.csv` | 衍生 | 0 | [0.578, 1.079] | 502 | 4 | 11–12 | 0.952 | 0.0338 |
| `L2Chm23Alt8.2.csv` | 衍生 | 0 | [0.733, 1.129] | 388 | 6 | 9–12 | 0.936 | 0.0211 |
| `L2Chm23Alt2.1.csv` | 衍生 | 2 | [0.973, 1.214] | 233 | 3 | 10–12 | 0.970 | 0.0214 |
| `L2Chm23Alt1.2.csv` | 衍生 | 0 | [0.927, 1.152] | 226 | 2 | 11–12 | 0.968 | 0.0170 |
| `L2Chm23Alt3.1.csv` | 衍生 | 0 | [1.026, 1.189] | 164 | 2 | 11–12 | 0.972 | 0.0132 |
| `L2Chm23Alt9.1.csv` | 衍生 | 2 | [0.020, 1.020] | 1001 | 9 | 6–12 | 0.874 | 0.0433 |
| `L2Chm23Alt8.3.csv` | 衍生 | 2 | [0.020, 1.146] | 1127 | 11 | 7–12 | 0.894 | 0.0380 |
| `L2Chm23Alt9.2.csv` | 衍生 | 2 | [0.020, 1.127] | 1108 | 5 | 8–12 | 0.828 | 0.0619 |
| `L2Chm23Alt8.4.csv` | 衍生 | 2 | [0.023, 0.392] | 370 | 7 | 4–10 | 0.728 | 0.0994 |
| `L2Chm23Alt9.3.csv` | 衍生 | 2 | [0.290, 1.169] | 879 | 7 | 7–12 | 0.943 | 0.0228 |
| `L2Chm23Alt9.4.csv` | 衍生 | 2 | [0.313, 1.050] | 738 | 3 | 10–11 | 0.919 | 0.0274 |
| `L2Chm23Alt5.1.csv` | 衍生 | 2 | [0.638, 1.140] | 503 | 3 | 10–12 | 0.934 | 0.0307 |
| `L2Chm23Alt8.5.csv` | 衍生 | 0 | [0.020, 1.115] | 1096 | 4 | 9–12 | 0.811 | 0.0691 |
| `L2Chm23Alt1.3.csv` | 衍生 | 0 | [0.020, 0.384] | 365 | 4 | 7–10 | 0.854 | 0.0598 |
| `L2Chm23Alt10.1.csv` | 衍生 | 0 | [0.020, 0.716] | 697 | 9 | 5–12 | 0.907 | 0.0523 |
| `L2Chm23Alt5.2.csv` | 衍生 | 0 | [0.034, 0.216] | 183 | 8 | 4–11 | 0.753 | 0.1199 |
| `L2Chm23Alt8.6.csv` | 衍生 | 0 | [0.020, 0.447] | 428 | 1 | 12–12 | 0.514 | 0.2293 |
| `L2Chm23Alt8.7.csv` | 衍生 | 0 | [0.020, 1.022] | 1003 | 9 | 4–12 | 0.796 | 0.0703 |
| `L2Chm23Alt10.2.csv` | 衍生 | 0 | [0.344, 1.037] | 694 | 3 | 10–12 | 0.911 | 0.0291 |
| `L2Chm23Alt8.8.csv` | 衍生 | 0 | [0.020, 0.447] | 428 | 1 | 12–12 | 0.583 | 0.2311 |
| `L2Chm23Alt1.4.csv` | 衍生 | 0 | [0.020, 1.163] | 1144 | 11 | 4–12 | 0.920 | 0.0522 |
| `L2Chm23Alt8.9.csv` | 衍生 | 0 | [0.176, 1.154] | 979 | 6 | 9–11 | 0.900 | 0.0351 |
| `L2Chm23Alt13.2.csv` | 衍生 | 0 | [0.088, 0.954] | 867 | 5 | 8–12 | 0.905 | 0.0302 |
| `L2Chm23Alt8.10.csv` | 衍生 | 0 | [0.349, 1.151] | 803 | 3 | 10–12 | 0.888 | 0.0401 |
| `L2Chm23Alt1.5.csv` | 衍生 | 0 | [0.473, 1.161] | 689 | 3 | 10–12 | 0.933 | 0.0227 |
| `L2Chm23Alt8.11.csv` | 衍生 | 0 | [0.053, 1.164] | 1112 | 8 | 7–12 | 0.942 | 0.0298 |
| `L2Chm23Alt6.2.csv` | 衍生 | 0 | [0.074, 1.166] | 1093 | 6 | 9–12 | 0.900 | 0.0476 |
| `L2Chm23Alt6.3.csv` | 衍生 | 0 | [0.020, 1.158] | 1139 | 7 | 9–12 | 0.939 | 0.0288 |
| `L2Chm23Alt6.4.csv` | 衍生 | 0 | [0.020, 1.119] | 1100 | 6 | 8–12 | 0.954 | 0.0371 |
| `L2Chm23Alt8.12.csv` | 衍生 | 0 | [0.844, 1.071] | 228 | 2 | 10–11 | 0.936 | 0.0189 |
| `L2Chm23Alt8.13.csv` | 衍生 | 0 | [0.020, 1.157] | 1138 | 8 | 7–12 | 0.943 | 0.0283 |
| `L2Chm23Alt6.5.csv` | 衍生 | 0 | [0.157, 1.140] | 984 | 7 | 8–12 | 0.937 | 0.0369 |
| `L2Chm23Alt6.6.csv` | 衍生 | 0 | [0.856, 1.137] | 282 | 3 | 9–11 | 0.936 | 0.0192 |
| `L2Chm23Alt6.7.csv` | 衍生 | 0 | [0.868, 1.170] | 303 | 3 | 10–11 | 0.956 | 0.0154 |

---

### L2Chm23Alt1.csv

![L2Chm23Alt1 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt1.png)

（同图另存于 [`figs_vvvf/L2Chm23Alt1.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm23Alt1.png)）

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜L2Chm23Alt1。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[1.108, 1.139]（32 点）；来源 global:table。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.06°。主段 m∈[1.108, 1.139]，Ne=12，α∈[2.19°, 39.80°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.108, 1.118] | 0.972 | 0.028 | 0.083 | 0.0129 |
| [1.119, 1.129] | 0.971 | 0.030 | 0.073 | 0.0115 |
| [1.130, 1.139] | 0.972 | 0.029 | 0.065 | 0.0102 |

结论：m 由 1.108 增至 1.139 时，圆度由 0.972 基本不变至 0.972，纹波由 0.028 变为 0.029。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt2.csv

![L2Chm23Alt2 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt2.png)

（同图另存于 [`figs_vvvf/L2Chm23Alt2.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm23Alt2.png)）

- CHMPWM｜L2｜N=11｜K=23｜s₀=2｜L2Chm23Alt2。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.712, 1.214]（495 点）；来源 global:table-rescue。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.11°。主段 m∈[0.798, 1.168]，Ne=12，α∈[1.30°, 88.99°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.712, 0.842] | 0.954 | 0.047 | 0.358 | 0.1047 |
| [0.855, 1.062] | 0.960 | 0.041 | 0.204 | 0.0577 |
| [1.074, 1.214] | 0.972 | 0.028 | 0.045 | 0.0129 |

结论：m 由 0.712 增至 1.214 时，圆度由 0.954 升高至 0.972，纹波由 0.047 变为 0.028。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt3.csv

![L2Chm23Alt3 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt3.png)

（同图另存于 [`figs_vvvf/L2Chm23Alt3.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm23Alt3.png)）

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜L2Chm23Alt3。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.809, 1.212]（404 点）；来源 global:table-rescue。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.15°。主段 m∈[0.892, 1.172]，Ne=12，α∈[1.27°, 86.31°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.809, 0.922] | 0.963 | 0.038 | 0.300 | 0.0460 |
| [0.933, 1.088] | 0.968 | 0.032 | 0.173 | 0.0266 |
| [1.098, 1.212] | 0.974 | 0.026 | 0.042 | 0.0087 |

结论：m 由 0.809 增至 1.212 时，圆度由 0.963 升高至 0.974，纹波由 0.038 变为 0.026。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt4.csv

![L2Chm23Alt4 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt4.png)

（同图另存于 [`figs_vvvf/L2Chm23Alt4.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm23Alt4.png)）

- CHMPWM｜L2｜N=11｜K=23｜s₀=2｜L2Chm23Alt4。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.777, 1.210]（434 点）；来源 global:table-rescue。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.20°。主段 m∈[0.825, 1.095]，Ne=12，α∈[1.23°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.777, 0.910] | 0.958 | 0.043 | 0.322 | 0.0371 |
| [0.921, 1.087] | 0.967 | 0.033 | 0.181 | 0.0219 |
| [1.095, 1.210] | 0.973 | 0.028 | 0.054 | 0.0089 |

结论：m 由 0.777 增至 1.210 时，圆度由 0.958 升高至 0.973，纹波由 0.043 变为 0.028。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt5.csv

![L2Chm23Alt5 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt5.png)

（同图另存于 [`figs_vvvf/L2Chm23Alt5.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm23Alt5.png)）

- CHMPWM｜L2｜N=11｜K=23｜s₀=2｜L2Chm23Alt5。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.899, 1.189]（291 点）；来源 global:table。
- 分段：4 段（不连续成因 Ne_change×2、angle_jump+Ne_change×1），最大相邻角跃变 1.25°。主段 m∈[0.923, 1.104]，Ne=12，α∈[1.37°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.899, 0.995] | 0.959 | 0.042 | 0.218 | 0.0228 |
| [1.003, 1.104] | 0.967 | 0.034 | 0.129 | 0.0140 |
| [1.105, 1.189] | 0.971 | 0.029 | 0.057 | 0.0079 |

结论：m 由 0.899 增至 1.189 时，圆度由 0.959 升高至 0.971，纹波由 0.042 变为 0.029。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt6.csv

![L2Chm23Alt6 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt6.png)

（同图另存于 [`figs_vvvf/L2Chm23Alt6.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm23Alt6.png)）

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜L2Chm23Alt6。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.961, 1.179]（219 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.06°。主段 m∈[0.961, 1.123]，Ne=12，α∈[1.47°, 86.65°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.961, 1.039] | 0.961 | 0.040 | 0.178 | 0.0151 |
| [1.044, 1.117] | 0.968 | 0.033 | 0.112 | 0.0105 |
| [1.123, 1.179] | 0.970 | 0.031 | 0.056 | 0.0075 |

结论：m 由 0.961 增至 1.179 时，圆度由 0.961 基本不变至 0.970，纹波由 0.040 变为 0.031。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt7.csv

![L2Chm23Alt7 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt7.png)

（同图另存于 [`figs_vvvf/L2Chm23Alt7.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm23Alt7.png)）

- CHMPWM｜L2｜N=11｜K=23｜s₀=2｜L2Chm23Alt7。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.189, 1.171]（983 点）；来源 global:table-rescue。
- 分段：9 段（不连续成因 Ne_change×8），最大相邻角跃变 0.03°。主段 m∈[0.558, 1.016]，Ne=12，α∈[1.14°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.189, 0.511] | 0.950 | 0.051 | 0.704 | 0.0434 |
| [0.516, 0.843] | 0.961 | 0.039 | 0.470 | 0.0291 |
| [0.868, 1.171] | 0.966 | 0.035 | 0.148 | 0.0117 |

结论：m 由 0.189 增至 1.171 时，圆度由 0.950 升高至 0.966，纹波由 0.051 变为 0.035。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt8.csv

![L2Chm23Alt8 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt8.png)

（同图另存于 [`figs_vvvf/L2Chm23Alt8.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm23Alt8.png)）

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜L2Chm23Alt8。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.031, 1.159]（1129 点）；来源 global:table-rescue。
- 分段：9 段（不连续成因 Ne_change×8），最大相邻角跃变 0.02°。主段 m∈[0.619, 1.049]，Ne=12，α∈[1.73°, 87.84°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.031, 0.349] | 0.925 | 0.080 | 0.829 | 0.0420 |
| [0.372, 0.754] | 0.954 | 0.047 | 0.547 | 0.0279 |
| [0.783, 1.159] | 0.959 | 0.041 | 0.181 | 0.0125 |

结论：m 由 0.031 增至 1.159 时，圆度由 0.925 升高至 0.959，纹波由 0.080 变为 0.041。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt9.csv

![L2Chm23Alt9 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt9.png)

（同图另存于 [`figs_vvvf/L2Chm23Alt9.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm23Alt9.png)）

- CHMPWM｜L2｜N=11｜K=23｜s₀=2｜L2Chm23Alt9。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.153]（1131 点）；来源 global:table。
- 分段：10 段（不连续成因 Ne_change×9），最大相邻角跃变 0.22°。主段 m∈[0.517, 0.975]，Ne=12，α∈[5.44°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.350] | 0.928 | 0.075 | 0.845 | 0.0368 |
| [0.370, 0.834] | 0.945 | 0.057 | 0.513 | 0.0234 |
| [0.863, 1.153] | 0.954 | 0.047 | 0.155 | 0.0121 |

结论：m 由 0.020 增至 1.153 时，圆度由 0.928 升高至 0.954，纹波由 0.075 变为 0.047。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt10.csv

![L2Chm23Alt10 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt10.png)

（同图另存于 [`figs_vvvf/L2Chm23Alt10.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm23Alt10.png)）

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜L2Chm23Alt10。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.022, 1.142]（1121 点）；来源 global:table。
- 分段：9 段（不连续成因 Ne_change×8），最大相邻角跃变 0.02°。主段 m∈[0.426, 0.960]，Ne=12，α∈[5.29°, 88.86°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.372] | 0.912 | 0.092 | 0.829 | 0.0323 |
| [0.395, 0.826] | 0.934 | 0.068 | 0.516 | 0.0222 |
| [0.854, 1.142] | 0.945 | 0.057 | 0.163 | 0.0139 |

结论：m 由 0.022 增至 1.142 时，圆度由 0.912 升高至 0.945，纹波由 0.092 变为 0.057。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt11.csv

![L2Chm23Alt11 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt11.png)

（同图另存于 [`figs_vvvf/L2Chm23Alt11.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm23Alt11.png)）

- CHMPWM｜L2｜N=11｜K=23｜s₀=2｜L2Chm23Alt11。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.126]（1105 点）；来源 global:table-rescue。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 0.13°。主段 m∈[0.213, 0.883]，Ne=12，α∈[7.21°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.418] | 0.905 | 0.100 | 0.823 | 0.0295 |
| [0.446, 0.883] | 0.930 | 0.073 | 0.452 | 0.0207 |
| [0.884, 1.126] | 0.933 | 0.069 | 0.171 | 0.0170 |

结论：m 由 0.020 增至 1.126 时，圆度由 0.905 升高至 0.933，纹波由 0.100 变为 0.069。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt12.csv

![L2Chm23Alt12 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt12.png)

（同图另存于 [`figs_vvvf/L2Chm23Alt12.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm23Alt12.png)）

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜L2Chm23Alt12。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.022, 1.050]（1018 点）；来源 global:table。
- 分段：11 段（不连续成因 Ne_change×8、angle_jump+Ne_change×2），最大相邻角跃变 0.04°。主段 m∈[0.517, 1.012]，Ne=12，α∈[8.49°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.319] | 0.897 | 0.109 | 0.851 | 0.0331 |
| [0.345, 0.763] | 0.906 | 0.100 | 0.554 | 0.0271 |
| [0.789, 1.050] | 0.905 | 0.100 | 0.219 | 0.0238 |

结论：m 由 0.022 增至 1.050 时，圆度由 0.897 基本不变至 0.905，纹波由 0.109 变为 0.100。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt13.csv

![L2Chm23Alt13 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt13.png)

（同图另存于 [`figs_vvvf/L2Chm23Alt13.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm23Alt13.png)）

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜L2Chm23Alt13。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.306, 0.919]（605 点）；来源 global:table。
- 分段：11 段（不连续成因 angle_jump+Ne_change×10），最大相邻角跃变 1.71°。主段 m∈[0.306, 0.871]，Ne=12，α∈[8.18°, 86.59°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.306, 0.569] | 0.907 | 0.097 | 0.636 | 0.0288 |
| [0.584, 0.852] | 0.909 | 0.095 | 0.396 | 0.0249 |
| [0.867, 0.919] | 0.909 | 0.095 | 0.260 | 0.0234 |

结论：m 由 0.306 增至 0.919 时，圆度由 0.907 基本不变至 0.909，纹波由 0.097 变为 0.095。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt14.csv

![L2Chm23Alt14 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt14.png)

（同图另存于 [`figs_vvvf/L2Chm23Alt14.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm23Alt14.png)）

- CHMPWM｜L2｜N=11｜K=23｜s₀=2｜L2Chm23Alt14。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.025, 0.816]（769 点）；来源 global:table。
- 分段：9 段（不连续成因 Ne_change×8），最大相邻角跃变 0.04°。主段 m∈[0.267, 0.782]，Ne=12，α∈[61.20°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.025, 0.258] | 0.867 | 0.147 | 0.876 | 0.0466 |
| [0.259, 0.500] | 0.866 | 0.148 | 0.726 | 0.0446 |
| [0.520, 0.816] | 0.866 | 0.148 | 0.464 | 0.0428 |

结论：m 由 0.025 增至 0.816 时，圆度由 0.867 基本不变至 0.866，纹波由 0.147 变为 0.148。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt8.1.csv（数据文件 L2Chm23Alt15.csv）

![L2Chm23Alt15 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt15.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.022, 1.121]（1072 点）；来源 global:multistart。
- 分段：26 段（不连续成因 Ne_change×25），最大相邻角跃变 2.29°。主段 m∈[0.147, 1.011]，Ne=12，α∈[8.51°, 88.80°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.099] | 0.736 | 0.301 | 0.870 | 0.1075 |
| [0.103, 0.571] | 0.824 | 0.187 | 0.615 | 0.0808 |
| [0.599, 1.121] | 0.909 | 0.094 | 0.126 | 0.0309 |

结论：m 由 0.022 增至 1.121 时，圆度由 0.736 升高至 0.909，纹波由 0.301 变为 0.094。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt13.1.csv（数据文件 L2Chm23Alt16.csv）

![L2Chm23Alt16 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt16.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.023, 0.918]（893 点）；来源 global:table。
- 分段：5 段（不连续成因 Ne_change×2、angle_jump+Ne_change×2），最大相邻角跃变 2.95°。主段 m∈[0.227, 0.888]，Ne=12，α∈[8.10°, 86.62°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.023, 0.274] | 0.909 | 0.096 | 0.864 | 0.0339 |
| [0.297, 0.640] | 0.909 | 0.096 | 0.608 | 0.0284 |
| [0.663, 0.918] | 0.910 | 0.095 | 0.320 | 0.0240 |

结论：m 由 0.023 增至 0.918 时，圆度由 0.909 基本不变至 0.910，纹波由 0.096 变为 0.095。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt6.1.csv（数据文件 L2Chm23Alt17.csv）

![L2Chm23Alt17 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt17.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.412, 1.121]（710 点）；来源 global:multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.04°。主段 m∈[0.412, 0.995]，Ne=12，α∈[3.65°, 72.39°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.412, 0.666] | 0.882 | 0.126 | 0.194 | 0.0755 |
| [0.684, 0.939] | 0.908 | 0.097 | 0.055 | 0.0405 |
| [0.957, 1.121] | 0.940 | 0.062 | 0.000 | 0.0197 |

结论：m 由 0.412 增至 1.121 时，圆度由 0.882 升高至 0.940，纹波由 0.126 变为 0.062。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt1.1.csv（数据文件 L2Chm23Alt18.csv）

![L2Chm23Alt18 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt18.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.578, 1.079]（502 点）；来源 global:table。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.03°。主段 m∈[0.701, 1.079]，Ne=12，α∈[1.51°, 53.74°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.578, 0.706] | 0.940 | 0.062 | 0.405 | 0.0456 |
| [0.719, 0.899] | 0.952 | 0.049 | 0.312 | 0.0333 |
| [0.912, 1.079] | 0.963 | 0.037 | 0.173 | 0.0188 |

结论：m 由 0.578 增至 1.079 时，圆度由 0.940 升高至 0.963，纹波由 0.062 变为 0.037。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt8.2.csv（数据文件 L2Chm23Alt19.csv）

![L2Chm23Alt19 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt19.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.733, 1.129]（388 点）；来源 global:multistart。
- 分段：6 段（不连续成因 Ne_change×3、angle_jump×2），最大相邻角跃变 0.11°。主段 m∈[0.766, 1.002]，Ne=12，α∈[4.09°, 77.02°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.733, 0.861] | 0.928 | 0.075 | 0.271 | 0.0267 |
| [0.871, 1.009] | 0.934 | 0.068 | 0.153 | 0.0211 |
| [1.019, 1.129] | 0.940 | 0.062 | 0.084 | 0.0167 |

结论：m 由 0.733 增至 1.129 时，圆度由 0.928 升高至 0.940，纹波由 0.075 变为 0.062。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt2.1.csv（数据文件 L2Chm23Alt20.csv）

![L2Chm23Alt20 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt20.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.973, 1.214]（233 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.11°。主段 m∈[0.973, 1.168]，Ne=12，α∈[1.73°, 88.99°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.973, 1.063] | 0.962 | 0.038 | 0.154 | 0.0425 |
| [1.069, 1.148] | 0.970 | 0.030 | 0.080 | 0.0205 |
| [1.154, 1.214] | 0.974 | 0.026 | 0.023 | 0.0078 |

结论：m 由 0.973 增至 1.214 时，圆度由 0.962 升高至 0.974，纹波由 0.038 变为 0.026。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt1.2.csv（数据文件 L2Chm23Alt21.csv）

![L2Chm23Alt21 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt21.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.927, 1.152]（226 点）；来源 global:table。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 1.43°。主段 m∈[0.927, 1.145]，Ne=12，α∈[1.78°, 49.91°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.927, 1.002] | 0.964 | 0.037 | 0.178 | 0.0235 |
| [1.007, 1.082] | 0.968 | 0.032 | 0.129 | 0.0168 |
| [1.088, 1.152] | 0.969 | 0.031 | 0.071 | 0.0103 |

结论：m 由 0.927 增至 1.152 时，圆度由 0.964 基本不变至 0.969，纹波由 0.037 变为 0.031。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt3.1.csv（数据文件 L2Chm23Alt22.csv）

![L2Chm23Alt22 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt22.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[1.026, 1.189]（164 点）；来源 global:table。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.11°。主段 m∈[1.026, 1.172]，Ne=12，α∈[1.61°, 86.31°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.026, 1.080] | 0.970 | 0.030 | 0.138 | 0.0210 |
| [1.084, 1.138] | 0.973 | 0.027 | 0.088 | 0.0129 |
| [1.143, 1.189] | 0.973 | 0.027 | 0.040 | 0.0068 |

结论：m 由 1.026 增至 1.189 时，圆度由 0.970 基本不变至 0.973，纹波由 0.030 变为 0.027。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt9.1.csv（数据文件 L2Chm23Alt23.csv）

![L2Chm23Alt23 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt23.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.020]（1001 点）；来源 augment:independent-multistart。
- 分段：9 段（不连续成因 Ne_change×8），最大相邻角跃变 0.02°。主段 m∈[0.553, 0.834]，Ne=11，α∈[3.39°, 89.52°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.225] | 0.835 | 0.180 | 0.846 | 0.0647 |
| [0.250, 0.609] | 0.882 | 0.126 | 0.519 | 0.0424 |
| [0.635, 1.020] | 0.921 | 0.082 | 0.242 | 0.0250 |

结论：m 由 0.020 增至 1.020 时，圆度由 0.835 升高至 0.921，纹波由 0.180 变为 0.082。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt8.3.csv（数据文件 L2Chm23Alt24.csv）

![L2Chm23Alt24 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt24.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.146]（1127 点）；来源 augment:independent-multistart。
- 分段：11 段（不连续成因 Ne_change×10），最大相邻角跃变 0.03°。主段 m∈[0.336, 0.871]，Ne=12，α∈[11.94°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.335] | 0.869 | 0.143 | 0.812 | 0.0585 |
| [0.336, 0.857] | 0.895 | 0.112 | 0.430 | 0.0384 |
| [0.871, 1.146] | 0.918 | 0.085 | 0.114 | 0.0228 |

结论：m 由 0.020 增至 1.146 时，圆度由 0.869 升高至 0.918，纹波由 0.143 变为 0.085。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt9.2.csv（数据文件 L2Chm23Alt25.csv）

![L2Chm23Alt25 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt25.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.127]（1108 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.02°。主段 m∈[0.020, 0.721]，Ne=12，α∈[8.05°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.445] | 0.437 | 0.897 | 0.000 | 0.4776 |
| [0.474, 0.843] | 0.818 | 0.203 | 0.000 | 0.0673 |
| [0.871, 1.127] | 0.909 | 0.095 | 0.000 | 0.0293 |

结论：m 由 0.020 增至 1.127 时，圆度由 0.437 升高至 0.909，纹波由 0.897 变为 0.095。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt8.4.csv（数据文件 L2Chm23Alt26.csv）

![L2Chm23Alt26 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt26.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.023, 0.392]（370 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.16°。主段 m∈[0.128, 0.392]，Ne=10，α∈[1.32°, 89.83°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.023, 0.098] | 0.695 | 0.357 | 0.896 | 0.1103 |
| [0.108, 0.231] | 0.725 | 0.318 | 0.764 | 0.0988 |
| [0.240, 0.392] | 0.761 | 0.273 | 0.567 | 0.0830 |

结论：m 由 0.023 增至 0.392 时，圆度由 0.695 升高至 0.761，纹波由 0.357 变为 0.273。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt9.3.csv（数据文件 L2Chm23Alt27.csv）

![L2Chm23Alt27 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt27.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.290, 1.169]（879 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.08°。主段 m∈[0.290, 0.830]，Ne=11，α∈[1.39°, 87.89°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.290, 0.650] | 0.930 | 0.074 | 0.604 | 0.0360 |
| [0.672, 0.996] | 0.943 | 0.059 | 0.273 | 0.0226 |
| [0.997, 1.169] | 0.950 | 0.052 | 0.079 | 0.0145 |

结论：m 由 0.290 增至 1.169 时，圆度由 0.930 升高至 0.950，纹波由 0.074 变为 0.052。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt9.4.csv（数据文件 L2Chm23Alt28.csv）

![L2Chm23Alt28 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt28.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.313, 1.050]（738 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.01°。主段 m∈[0.313, 0.819]，Ne=11，α∈[2.21°, 87.83°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.313, 0.577] | 0.889 | 0.118 | 0.577 | 0.0385 |
| [0.596, 0.823] | 0.920 | 0.083 | 0.338 | 0.0272 |
| [0.835, 1.050] | 0.938 | 0.064 | 0.174 | 0.0195 |

结论：m 由 0.313 增至 1.050 时，圆度由 0.889 升高至 0.938，纹波由 0.118 变为 0.064。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt5.1.csv（数据文件 L2Chm23Alt29.csv）

![L2Chm23Alt29 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt29.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.638, 1.140]（503 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.04°。主段 m∈[0.962, 1.140]，Ne=10，α∈[3.50°, 89.84°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.638, 0.799] | 0.903 | 0.104 | 0.209 | 0.0443 |
| [0.805, 0.962] | 0.933 | 0.070 | 0.141 | 0.0304 |
| [0.972, 1.140] | 0.952 | 0.050 | 0.076 | 0.0178 |

结论：m 由 0.638 增至 1.140 时，圆度由 0.903 升高至 0.952，纹波由 0.104 变为 0.050。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt8.5.csv（数据文件 L2Chm23Alt30.csv）

![L2Chm23Alt30 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt30.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.115]（1096 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.02°。主段 m∈[0.020, 0.970]，Ne=12，α∈[6.68°, 85.84°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.413] | 0.396 | 0.960 | 0.000 | 0.5039 |
| [0.441, 0.834] | 0.802 | 0.223 | 0.000 | 0.0726 |
| [0.862, 1.115] | 0.907 | 0.098 | 0.000 | 0.0296 |

结论：m 由 0.020 增至 1.115 时，圆度由 0.396 升高至 0.907，纹波由 0.960 变为 0.098。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt1.3.csv（数据文件 L2Chm23Alt31.csv）

![L2Chm23Alt31 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt31.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 0.384]（365 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.04°。主段 m∈[0.115, 0.384]，Ne=10，α∈[11.90°, 59.34°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.114] | 0.802 | 0.219 | 0.914 | 0.0644 |
| [0.115, 0.244] | 0.854 | 0.156 | 0.814 | 0.0596 |
| [0.253, 0.384] | 0.880 | 0.127 | 0.684 | 0.0528 |

结论：m 由 0.020 增至 0.384 时，圆度由 0.802 升高至 0.880，纹波由 0.219 变为 0.127。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt10.1.csv（数据文件 L2Chm23Alt32.csv）

![L2Chm23Alt32 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt32.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 0.716]（697 点）；来源 augment:independent-multistart。
- 分段：9 段（不连续成因 Ne_change×8），最大相邻角跃变 0.07°。主段 m∈[0.488, 0.716]，Ne=11，α∈[1.92°, 87.86°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.180] | 0.880 | 0.128 | 0.854 | 0.0651 |
| [0.198, 0.430] | 0.905 | 0.099 | 0.657 | 0.0507 |
| [0.448, 0.716] | 0.924 | 0.079 | 0.430 | 0.0348 |

结论：m 由 0.020 增至 0.716 时，圆度由 0.880 升高至 0.924，纹波由 0.128 变为 0.079。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt5.2.csv（数据文件 L2Chm23Alt33.csv）

![L2Chm23Alt33 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt33.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.034, 0.216]（183 点）；来源 augment:independent-multistart。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 0.08°。主段 m∈[0.111, 0.216]，Ne=11，α∈[16.01°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.034, 0.066] | 0.687 | 0.373 | 0.889 | 0.1337 |
| [0.071, 0.136] | 0.747 | 0.288 | 0.786 | 0.1208 |
| [0.141, 0.216] | 0.780 | 0.246 | 0.666 | 0.1060 |

结论：m 由 0.034 增至 0.216 时，圆度由 0.687 升高至 0.780，纹波由 0.373 变为 0.246。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt8.6.csv（数据文件 L2Chm23Alt34.csv）

![L2Chm23Alt34 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt34.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 0.447]（428 点）；来源 augment:independent-multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.05°。主段 m∈[0.020, 0.447]，Ne=12，α∈[6.31°, 86.87°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.162] | 0.150 | 1.486 | 0.000 | 0.8754 |
| [0.173, 0.304] | 0.515 | 0.643 | 0.000 | 0.2307 |
| [0.315, 0.447] | 0.688 | 0.375 | 0.000 | 0.1357 |

结论：m 由 0.020 增至 0.447 时，圆度由 0.150 升高至 0.688，纹波由 1.486 变为 0.375。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt8.7.csv（数据文件 L2Chm23Alt35.csv）

![L2Chm23Alt35 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt35.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.022]（1003 点）；来源 augment:independent-multistart。
- 分段：9 段（不连续成因 Ne_change×8），最大相邻角跃变 0.06°。主段 m∈[0.158, 0.860]，Ne=12，α∈[10.52°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.158] | 0.724 | 0.323 | 0.830 | 0.1042 |
| [0.174, 0.610] | 0.800 | 0.224 | 0.428 | 0.0699 |
| [0.636, 1.022] | 0.890 | 0.116 | 0.131 | 0.0356 |

结论：m 由 0.020 增至 1.022 时，圆度由 0.724 升高至 0.890，纹波由 0.323 变为 0.116。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt10.2.csv（数据文件 L2Chm23Alt36.csv）

![L2Chm23Alt36 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt36.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.344, 1.037]（694 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.04°。主段 m∈[0.344, 0.787]，Ne=12，α∈[2.50°, 88.37°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.344, 0.575] | 0.878 | 0.130 | 0.504 | 0.0412 |
| [0.592, 0.806] | 0.912 | 0.091 | 0.327 | 0.0293 |
| [0.823, 1.037] | 0.935 | 0.067 | 0.191 | 0.0203 |

结论：m 由 0.344 增至 1.037 时，圆度由 0.878 升高至 0.935，纹波由 0.130 变为 0.067。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt8.8.csv（数据文件 L2Chm23Alt37.csv）

![L2Chm23Alt37 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt37.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 0.447]（428 点）；来源 augment:independent-multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.07°。主段 m∈[0.020, 0.447]，Ne=12，α∈[7.36°, 86.01°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.162] | 0.245 | 1.156 | 0.000 | 0.8841 |
| [0.173, 0.304] | 0.590 | 0.521 | 0.000 | 0.2325 |
| [0.315, 0.447] | 0.723 | 0.325 | 0.000 | 0.1360 |

结论：m 由 0.020 增至 0.447 时，圆度由 0.245 升高至 0.723，纹波由 1.156 变为 0.325。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt1.4.csv（数据文件 L2Chm23Alt38.csv）

![L2Chm23Alt38 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt38.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.163]（1144 点）；来源 augment:independent-multistart。
- 分段：11 段（不连续成因 Ne_change×10），最大相邻角跃变 0.05°。主段 m∈[0.132, 0.598]，Ne=11，α∈[1.00°, 61.64°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.195] | 0.842 | 0.176 | 0.882 | 0.0901 |
| [0.225, 0.723] | 0.918 | 0.086 | 0.483 | 0.0531 |
| [0.752, 1.163] | 0.938 | 0.063 | 0.101 | 0.0205 |

结论：m 由 0.020 增至 1.163 时，圆度由 0.842 升高至 0.938，纹波由 0.176 变为 0.063。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt8.9.csv（数据文件 L2Chm23Alt39.csv）

![L2Chm23Alt39 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt39.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.176, 1.154]（979 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.02°。主段 m∈[0.536, 0.974]，Ne=11，α∈[3.77°, 87.32°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.176, 0.527] | 0.875 | 0.133 | 0.638 | 0.0571 |
| [0.535, 0.903] | 0.903 | 0.102 | 0.292 | 0.0345 |
| [0.928, 1.154] | 0.942 | 0.060 | 0.050 | 0.0173 |

结论：m 由 0.176 增至 1.154 时，圆度由 0.875 升高至 0.942，纹波由 0.133 变为 0.060。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt13.2.csv（数据文件 L2Chm23Alt40.csv）

![L2Chm23Alt40 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt40.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.088, 0.954]（867 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.03°。主段 m∈[0.353, 0.737]，Ne=11，α∈[8.56°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.088, 0.332] | 0.904 | 0.102 | 0.833 | 0.0364 |
| [0.352, 0.643] | 0.902 | 0.104 | 0.591 | 0.0301 |
| [0.665, 0.954] | 0.908 | 0.096 | 0.313 | 0.0244 |

结论：m 由 0.088 增至 0.954 时，圆度由 0.904 基本不变至 0.908，纹波由 0.102 变为 0.096。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt8.10.csv（数据文件 L2Chm23Alt41.csv）

![L2Chm23Alt41 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt41.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.349, 1.151]（803 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.05°。主段 m∈[0.349, 0.958]，Ne=12，α∈[4.24°, 64.03°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.349, 0.636] | 0.820 | 0.198 | 0.305 | 0.0645 |
| [0.657, 0.924] | 0.887 | 0.119 | 0.102 | 0.0395 |
| [0.945, 1.151] | 0.926 | 0.077 | 0.005 | 0.0231 |

结论：m 由 0.349 增至 1.151 时，圆度由 0.820 升高至 0.926，纹波由 0.198 变为 0.077。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt1.5.csv（数据文件 L2Chm23Alt42.csv）

![L2Chm23Alt42 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt42.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.473, 1.161]（689 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.04°。主段 m∈[0.473, 1.024]，Ne=12，α∈[5.34°, 57.80°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.473, 0.719] | 0.921 | 0.081 | 0.481 | 0.0331 |
| [0.737, 0.966] | 0.935 | 0.067 | 0.279 | 0.0224 |
| [0.984, 1.161] | 0.951 | 0.050 | 0.115 | 0.0139 |

结论：m 由 0.473 增至 1.161 时，圆度由 0.921 升高至 0.951，纹波由 0.081 变为 0.050。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt8.11.csv（数据文件 L2Chm23Alt43.csv）

![L2Chm23Alt43 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt43.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.053, 1.164]（1112 点）；来源 augment:independent-multistart。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 0.02°。主段 m∈[0.407, 1.042]，Ne=12，α∈[4.27°, 88.50°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.053, 0.337] | 0.909 | 0.097 | 0.820 | 0.0420 |
| [0.366, 0.793] | 0.941 | 0.061 | 0.541 | 0.0290 |
| [0.822, 1.164] | 0.958 | 0.043 | 0.172 | 0.0131 |

结论：m 由 0.053 增至 1.164 时，圆度由 0.909 升高至 0.958，纹波由 0.097 变为 0.043。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt6.2.csv（数据文件 L2Chm23Alt44.csv）

![L2Chm23Alt44 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt44.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.074, 1.166]（1093 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.05°。主段 m∈[0.282, 1.085]，Ne=12，α∈[4.63°, 87.64°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.074, 0.410] | 0.828 | 0.183 | 0.600 | 0.0988 |
| [0.438, 0.886] | 0.902 | 0.102 | 0.197 | 0.0473 |
| [0.914, 1.166] | 0.942 | 0.059 | 0.001 | 0.0177 |

结论：m 由 0.074 增至 1.166 时，圆度由 0.828 升高至 0.942，纹波由 0.183 变为 0.059。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt6.3.csv（数据文件 L2Chm23Alt45.csv）

![L2Chm23Alt45 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt45.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.158]（1139 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.03°。主段 m∈[0.381, 1.041]，Ne=12，α∈[4.89°, 78.71°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.370] | 0.918 | 0.085 | 0.832 | 0.0427 |
| [0.380, 0.807] | 0.938 | 0.063 | 0.524 | 0.0287 |
| [0.837, 1.158] | 0.951 | 0.050 | 0.147 | 0.0140 |

结论：m 由 0.020 增至 1.158 时，圆度由 0.918 升高至 0.951，纹波由 0.085 变为 0.050。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt6.4.csv（数据文件 L2Chm23Alt46.csv）

![L2Chm23Alt46 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt46.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.119]（1100 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.02°。主段 m∈[0.426, 1.091]，Ne=12，α∈[1.00°, 82.90°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.358] | 0.922 | 0.082 | 0.829 | 0.0506 |
| [0.362, 0.724] | 0.954 | 0.047 | 0.571 | 0.0355 |
| [0.752, 1.119] | 0.961 | 0.040 | 0.207 | 0.0157 |

结论：m 由 0.020 增至 1.119 时，圆度由 0.922 升高至 0.961，纹波由 0.082 变为 0.040。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt8.12.csv（数据文件 L2Chm23Alt47.csv）

![L2Chm23Alt47 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt47.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.844, 1.071]（228 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.02°。主段 m∈[0.866, 1.071]，Ne=10，α∈[4.16°, 86.10°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.844, 0.908] | 0.931 | 0.072 | 0.248 | 0.0221 |
| [0.913, 0.989] | 0.936 | 0.066 | 0.188 | 0.0189 |
| [0.995, 1.071] | 0.945 | 0.057 | 0.123 | 0.0158 |

结论：m 由 0.844 增至 1.071 时，圆度由 0.931 升高至 0.945，纹波由 0.072 变为 0.057。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt8.13.csv（数据文件 L2Chm23Alt48.csv）

![L2Chm23Alt48 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt48.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.157]（1138 点）；来源 augment:independent-multistart。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 0.01°。主段 m∈[0.590, 1.019]，Ne=12，α∈[4.24°, 87.86°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.345] | 0.908 | 0.097 | 0.833 | 0.0423 |
| [0.369, 0.748] | 0.938 | 0.063 | 0.550 | 0.0288 |
| [0.778, 1.157] | 0.958 | 0.043 | 0.184 | 0.0131 |

结论：m 由 0.020 增至 1.157 时，圆度由 0.908 升高至 0.958，纹波由 0.097 变为 0.043。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt6.5.csv（数据文件 L2Chm23Alt49.csv）

![L2Chm23Alt49 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt49.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.157, 1.140]（984 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.02°。主段 m∈[0.512, 1.053]，Ne=12，α∈[1.48°, 80.43°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.157, 0.434] | 0.921 | 0.083 | 0.738 | 0.0526 |
| [0.459, 0.812] | 0.938 | 0.064 | 0.449 | 0.0358 |
| [0.837, 1.140] | 0.953 | 0.048 | 0.133 | 0.0162 |

结论：m 由 0.157 增至 1.140 时，圆度由 0.921 升高至 0.953，纹波由 0.083 变为 0.048。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt6.6.csv（数据文件 L2Chm23Alt50.csv）

![L2Chm23Alt50 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt50.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.856, 1.137]（282 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.07°。主段 m∈[0.856, 1.016]，Ne=11，α∈[4.43°, 78.52°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.856, 0.956] | 0.933 | 0.069 | 0.158 | 0.0235 |
| [0.964, 1.043] | 0.936 | 0.066 | 0.097 | 0.0193 |
| [1.050, 1.137] | 0.941 | 0.061 | 0.058 | 0.0161 |

结论：m 由 0.856 增至 1.137 时，圆度由 0.933 基本不变至 0.941，纹波由 0.069 变为 0.061。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm23Alt6.7.csv（数据文件 L2Chm23Alt51.csv）

![L2Chm23Alt51 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm23Alt51.png)

- CHMPWM｜L2｜N=11｜K=23｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.868, 1.170]（303 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.02°。主段 m∈[0.979, 1.098]，Ne=11，α∈[3.44°, 85.43°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.868, 0.976] | 0.952 | 0.049 | 0.212 | 0.0205 |
| [0.978, 1.077] | 0.955 | 0.046 | 0.101 | 0.0152 |
| [1.084, 1.170] | 0.962 | 0.038 | 0.036 | 0.0106 |

结论：m 由 0.868 增至 1.170 时，圆度由 0.952 基本不变至 0.962，纹波由 0.049 变为 0.038。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---
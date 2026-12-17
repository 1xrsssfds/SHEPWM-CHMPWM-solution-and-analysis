# L2She17 开关角策略逐表分析

族 `L2She17`（电平 L2，SHEPWM，角数 N=8，脉冲数 K=17）共 16 条分支：复现 7 条，表外 9 条。

族的定义为相同电平、相同方法（SHE/CHM）与相同开关角数。每条分支仅在其真实有解 m 区间内分析，不外延拓；不连续处按段记录。分段明细见 `../analysis/analysis_segments.csv`，逐点磁链与谐波指标见 `../analysis/analysis_flux.csv`，均以 `file` 列关联 `../index.csv`。

## 族内开关角表对照

下表按文件名顺序列出本族各分支的关键量。同名族内不同后缀对应方程的不同解分支，其角度初值、有解区间与分段结构由此表客观呈现。

| 开关角表 | 类别 | s₀ | 有解 m 区间 | 点数 | 段数 | Ne 范围 | 圆度中位 | WTHD 中位 |
|---|---|---:|---|---:|---:|---|---:|---:|
| `L2She17Default.csv` | VVVF | 0 | [0.022, 1.034] | 1013 | 4 | 7–9 | 0.929 | 0.0380 |
| `L2She17Alt1.csv` | VVVF | 2 | [0.022, 1.160] | 1139 | 5 | 7–9 | 0.933 | 0.0345 |
| `L2She17Alt2.csv` | VVVF | 0 | [0.022, 1.034] | 1013 | 3 | 8–9 | 0.919 | 0.0390 |
| `L2She17Alt3.csv` | VVVF | 0 | [0.022, 1.022] | 1001 | 4 | 7–9 | 0.920 | 0.0421 |
| `L2She17Alt4.csv` | VVVF | 0 | [0.022, 1.022] | 1001 | 6 | 5–9 | 0.878 | 0.0516 |
| `L2She17Alt5.csv` | VVVF | 2 | [0.020, 1.161] | 1142 | 6 | 5–9 | 0.891 | 0.0551 |
| `L2She17Alt6.csv` | VVVF | 2 | [0.020, 1.161] | 1142 | 4 | 7–9 | 0.865 | 0.0498 |
| `L2She17Alt1.1.csv` | 衍生 | 2 | [0.022, 1.160] | 1139 | 4 | 7–9 | 0.932 | 0.0347 |
| `L2She17Alt5.1.csv` | 衍生 | 2 | [0.020, 1.161] | 1142 | 6 | 5–9 | 0.891 | 0.0551 |
| `L2She17Alt1.2.csv` | 衍生 | 2 | [0.020, 1.160] | 1141 | 5 | 7–9 | 0.933 | 0.0345 |
| `L2She17Alt6.1.csv` | 衍生 | 2 | [0.020, 1.161] | 1142 | 4 | 7–9 | 0.865 | 0.0498 |
| `L2She17Alt1.3.csv` | 衍生 | 2 | [0.020, 1.160] | 1141 | 4 | 7–9 | 0.932 | 0.0347 |
| `L2She17Default.1.csv` | 衍生 | 0 | [0.020, 1.035] | 1016 | 4 | 7–9 | 0.929 | 0.0381 |
| `L2She17Alt2.1.csv` | 衍生 | 0 | [0.020, 1.035] | 1016 | 3 | 8–9 | 0.919 | 0.0391 |
| `L2She17Alt3.1.csv` | 衍生 | 0 | [0.020, 1.022] | 1003 | 4 | 7–9 | 0.920 | 0.0421 |
| `L2She17Alt4.1.csv` | 衍生 | 0 | [0.020, 1.022] | 1003 | 6 | 5–9 | 0.880 | 0.0510 |

---

### L2She17Default.csv

![L2She17Default 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She17Default.png)

（同图另存于 [`figs_vvvf/L2She17Default.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She17Default.png)）

- SHEPWM｜L2｜N=8｜K=17｜s₀=0｜L2She17Default。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23}。
- 有解域 m∈[0.022, 1.034]（1013 点）；来源 global:multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.21°。主段 m∈[0.143, 1.019]，Ne=9，α∈[6.31°, 88.35°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.307] | 0.906 | 0.097 | 0.869 | 0.0536 |
| [0.333, 0.696] | 0.927 | 0.075 | 0.575 | 0.0381 |
| [0.722, 1.034] | 0.933 | 0.069 | 0.263 | 0.0228 |

结论：m 由 0.022 增至 1.034 时，圆度由 0.906 升高至 0.933，纹波由 0.097 变为 0.069。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She17Alt1.csv

![L2She17Alt1 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She17Alt1.png)

（同图另存于 [`figs_vvvf/L2She17Alt1.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She17Alt1.png)）

- SHEPWM｜L2｜N=8｜K=17｜s₀=2｜L2She17Alt1。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23}。
- 有解域 m∈[0.022, 1.160]（1139 点）；来源 global:multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 1.09°。主段 m∈[0.288, 1.094]，Ne=9，α∈[7.39°, 84.41°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.342] | 0.912 | 0.094 | 0.844 | 0.0520 |
| [0.372, 0.809] | 0.933 | 0.071 | 0.499 | 0.0348 |
| [0.839, 1.160] | 0.936 | 0.067 | 0.123 | 0.0193 |

结论：m 由 0.022 增至 1.160 时，圆度由 0.912 升高至 0.936，纹波由 0.094 变为 0.067。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She17Alt2.csv

![L2She17Alt2 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She17Alt2.png)

（同图另存于 [`figs_vvvf/L2She17Alt2.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She17Alt2.png)）

- SHEPWM｜L2｜N=8｜K=17｜s₀=0｜L2She17Alt2。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23}。
- 有解域 m∈[0.022, 1.034]（1013 点）；来源 global:multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.22°。主段 m∈[0.175, 1.015]，Ne=9，α∈[1.00°, 88.32°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.333] | 0.901 | 0.103 | 0.850 | 0.0533 |
| [0.359, 0.722] | 0.920 | 0.081 | 0.540 | 0.0386 |
| [0.748, 1.034] | 0.919 | 0.084 | 0.213 | 0.0247 |

结论：m 由 0.022 增至 1.034 时，圆度由 0.901 升高至 0.919，纹波由 0.103 变为 0.084。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She17Alt3.csv

![L2She17Alt3 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She17Alt3.png)

（同图另存于 [`figs_vvvf/L2She17Alt3.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She17Alt3.png)）

- SHEPWM｜L2｜N=8｜K=17｜s₀=0｜L2She17Alt3。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23}。
- 有解域 m∈[0.022, 1.022]（1001 点）；来源 global:multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.19°。主段 m∈[0.474, 1.013]，Ne=9，α∈[6.35°, 88.30°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.355] | 0.895 | 0.110 | 0.845 | 0.0546 |
| [0.380, 0.688] | 0.920 | 0.083 | 0.528 | 0.0408 |
| [0.714, 1.022] | 0.930 | 0.072 | 0.213 | 0.0256 |

结论：m 由 0.022 增至 1.022 时，圆度由 0.895 升高至 0.930，纹波由 0.110 变为 0.072。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She17Alt4.csv

![L2She17Alt4 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She17Alt4.png)

（同图另存于 [`figs_vvvf/L2She17Alt4.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She17Alt4.png)）

- SHEPWM｜L2｜N=8｜K=17｜s₀=0｜L2She17Alt4。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23}。
- 有解域 m∈[0.022, 1.022]（1001 点）；来源 global:multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.20°。主段 m∈[0.349, 1.009]，Ne=9，α∈[2.81°, 88.27°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.278] | 0.716 | 0.302 | 0.853 | 0.0724 |
| [0.304, 0.663] | 0.877 | 0.128 | 0.527 | 0.0505 |
| [0.688, 1.022] | 0.909 | 0.095 | 0.162 | 0.0298 |

结论：m 由 0.022 增至 1.022 时，圆度由 0.716 升高至 0.909，纹波由 0.302 变为 0.095。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She17Alt5.csv

![L2She17Alt5 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She17Alt5.png)

（同图另存于 [`figs_vvvf/L2She17Alt5.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She17Alt5.png)）

- SHEPWM｜L2｜N=8｜K=17｜s₀=2｜L2She17Alt5。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23}。
- 有解域 m∈[0.020, 1.161]（1142 点）；来源 global:table。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 1.48°。主段 m∈[0.108, 1.094]，Ne=9，α∈[1.60°, 59.34°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.283] | 0.739 | 0.338 | 0.814 | 0.0923 |
| [0.312, 0.751] | 0.887 | 0.123 | 0.440 | 0.0544 |
| [0.780, 1.161] | 0.934 | 0.068 | 0.158 | 0.0227 |

结论：m 由 0.020 增至 1.161 时，圆度由 0.739 升高至 0.934，纹波由 0.338 变为 0.068。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She17Alt6.csv

![L2She17Alt6 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She17Alt6.png)

（同图另存于 [`figs_vvvf/L2She17Alt6.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She17Alt6.png)）

- SHEPWM｜L2｜N=8｜K=17｜s₀=2｜L2She17Alt6。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23}。
- 有解域 m∈[0.020, 1.161]（1142 点）；来源 global:table。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 1.56°。主段 m∈[0.127, 1.095]，Ne=9，α∈[7.40°, 71.88°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.341] | 0.794 | 0.221 | 0.815 | 0.0602 |
| [0.371, 0.780] | 0.868 | 0.144 | 0.394 | 0.0489 |
| [0.809, 1.161] | 0.934 | 0.069 | 0.139 | 0.0222 |

结论：m 由 0.020 增至 1.161 时，圆度由 0.794 升高至 0.934，纹波由 0.221 变为 0.069。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She17Alt1.1.csv（数据文件 L2She17Alt7.csv）

![L2She17Alt7 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She17Alt7.png)

- SHEPWM｜L2｜N=8｜K=17｜s₀=2｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23}。
- 有解域 m∈[0.022, 1.160]（1139 点）；来源 global:multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 1.09°。主段 m∈[0.170, 1.094]，Ne=9，α∈[1.00°, 84.39°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.401] | 0.911 | 0.096 | 0.824 | 0.0515 |
| [0.430, 0.839] | 0.930 | 0.073 | 0.449 | 0.0343 |
| [0.868, 1.160] | 0.938 | 0.064 | 0.125 | 0.0185 |

结论：m 由 0.022 增至 1.160 时，圆度由 0.911 升高至 0.938，纹波由 0.096 变为 0.064。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She17Alt5.1.csv（数据文件 L2She17Alt8.csv）

![L2She17Alt8 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She17Alt8.png)

- SHEPWM｜L2｜N=8｜K=17｜s₀=2｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23}。
- 有解域 m∈[0.020, 1.161]（1142 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 1.48°。主段 m∈[0.108, 1.094]，Ne=9，α∈[1.60°, 59.34°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.283] | 0.739 | 0.338 | 0.814 | 0.0923 |
| [0.312, 0.751] | 0.887 | 0.123 | 0.440 | 0.0544 |
| [0.780, 1.161] | 0.934 | 0.068 | 0.158 | 0.0227 |

结论：m 由 0.020 增至 1.161 时，圆度由 0.739 升高至 0.934，纹波由 0.338 变为 0.068。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She17Alt1.2.csv（数据文件 L2She17Alt9.csv）

![L2She17Alt9 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She17Alt9.png)

- SHEPWM｜L2｜N=8｜K=17｜s₀=2｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23}。
- 有解域 m∈[0.020, 1.160]（1141 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 1.09°。主段 m∈[0.288, 1.094]，Ne=9，α∈[7.39°, 84.41°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.341] | 0.912 | 0.094 | 0.844 | 0.0520 |
| [0.370, 0.809] | 0.933 | 0.071 | 0.500 | 0.0349 |
| [0.838, 1.160] | 0.936 | 0.067 | 0.123 | 0.0193 |

结论：m 由 0.020 增至 1.160 时，圆度由 0.912 升高至 0.936，纹波由 0.094 变为 0.067。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She17Alt6.1.csv（数据文件 L2She17Alt10.csv）

![L2She17Alt10 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She17Alt10.png)

- SHEPWM｜L2｜N=8｜K=17｜s₀=2｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23}。
- 有解域 m∈[0.020, 1.161]（1142 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 1.56°。主段 m∈[0.127, 1.095]，Ne=9，α∈[7.40°, 71.88°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.341] | 0.794 | 0.221 | 0.815 | 0.0602 |
| [0.371, 0.780] | 0.868 | 0.144 | 0.394 | 0.0489 |
| [0.809, 1.161] | 0.934 | 0.069 | 0.139 | 0.0222 |

结论：m 由 0.020 增至 1.161 时，圆度由 0.794 升高至 0.934，纹波由 0.221 变为 0.069。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She17Alt1.3.csv（数据文件 L2She17Alt11.csv）

![L2She17Alt11 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She17Alt11.png)

- SHEPWM｜L2｜N=8｜K=17｜s₀=2｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23}。
- 有解域 m∈[0.020, 1.160]（1141 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 1.09°。主段 m∈[0.170, 1.094]，Ne=9，α∈[1.00°, 84.39°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.400] | 0.912 | 0.094 | 0.827 | 0.0516 |
| [0.429, 0.838] | 0.930 | 0.074 | 0.450 | 0.0343 |
| [0.867, 1.160] | 0.938 | 0.064 | 0.125 | 0.0185 |

结论：m 由 0.020 增至 1.160 时，圆度由 0.912 升高至 0.938，纹波由 0.094 变为 0.064。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She17Default.1.csv（数据文件 L2She17Alt12.csv）

![L2She17Alt12 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She17Alt12.png)

- SHEPWM｜L2｜N=8｜K=17｜s₀=0｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23}。
- 有解域 m∈[0.020, 1.035]（1016 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.30°。主段 m∈[0.143, 1.019]，Ne=9，α∈[6.31°, 88.35°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.306] | 0.902 | 0.102 | 0.869 | 0.0536 |
| [0.332, 0.696] | 0.927 | 0.075 | 0.575 | 0.0381 |
| [0.722, 1.035] | 0.933 | 0.069 | 0.262 | 0.0228 |

结论：m 由 0.020 增至 1.035 时，圆度由 0.902 升高至 0.933，纹波由 0.102 变为 0.069。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She17Alt2.1.csv（数据文件 L2She17Alt13.csv）

![L2She17Alt13 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She17Alt13.png)

- SHEPWM｜L2｜N=8｜K=17｜s₀=0｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23}。
- 有解域 m∈[0.020, 1.035]（1016 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.30°。主段 m∈[0.175, 1.015]，Ne=9，α∈[1.00°, 88.32°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.332] | 0.899 | 0.105 | 0.850 | 0.0533 |
| [0.358, 0.722] | 0.921 | 0.081 | 0.540 | 0.0386 |
| [0.748, 1.035] | 0.920 | 0.083 | 0.213 | 0.0247 |

结论：m 由 0.020 增至 1.035 时，圆度由 0.899 升高至 0.920，纹波由 0.105 变为 0.083。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She17Alt3.1.csv（数据文件 L2She17Alt14.csv）

![L2She17Alt14 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She17Alt14.png)

- SHEPWM｜L2｜N=8｜K=17｜s₀=0｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23}。
- 有解域 m∈[0.020, 1.022]（1003 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.19°。主段 m∈[0.474, 1.013]，Ne=9，α∈[6.35°, 88.30°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.354] | 0.893 | 0.112 | 0.846 | 0.0546 |
| [0.379, 0.688] | 0.920 | 0.083 | 0.528 | 0.0408 |
| [0.713, 1.022] | 0.930 | 0.072 | 0.214 | 0.0257 |

结论：m 由 0.020 增至 1.022 时，圆度由 0.893 升高至 0.930，纹波由 0.112 变为 0.072。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She17Alt4.1.csv（数据文件 L2She17Alt15.csv）

![L2She17Alt15 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She17Alt15.png)

- SHEPWM｜L2｜N=8｜K=17｜s₀=0｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23}。
- 有解域 m∈[0.020, 1.022]（1003 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.20°。主段 m∈[0.349, 1.009]，Ne=9，α∈[2.81°, 88.27°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.302] | 0.723 | 0.294 | 0.842 | 0.0717 |
| [0.328, 0.662] | 0.878 | 0.127 | 0.519 | 0.0500 |
| [0.688, 1.022] | 0.909 | 0.095 | 0.162 | 0.0298 |

结论：m 由 0.020 增至 1.022 时，圆度由 0.723 升高至 0.909，纹波由 0.294 变为 0.095。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---
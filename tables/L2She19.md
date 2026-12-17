# L2She19 开关角策略逐表分析

族 `L2She19`（电平 L2，SHEPWM，角数 N=9，脉冲数 K=19）共 15 条分支：复现 7 条，表外 8 条。

族的定义为相同电平、相同方法（SHE/CHM）与相同开关角数。每条分支仅在其真实有解 m 区间内分析，不外延拓；不连续处按段记录。分段明细见 `../analysis/analysis_segments.csv`，逐点磁链与谐波指标见 `../analysis/analysis_flux.csv`，均以 `file` 列关联 `../index.csv`。

## 族内开关角表对照

下表按文件名顺序列出本族各分支的关键量。同名族内不同后缀对应方程的不同解分支，其角度初值、有解区间与分段结构由此表客观呈现。

| 开关角表 | 类别 | s₀ | 有解 m 区间 | 点数 | 段数 | Ne 范围 | 圆度中位 | WTHD 中位 |
|---|---|---:|---|---:|---:|---|---:|---:|
| `L2She19Default.csv` | VVVF | 2 | [0.022, 1.159] | 1138 | 7 | 7–10 | 0.947 | 0.0332 |
| `L2She19Alt1.csv` | VVVF | 0 | [0.022, 1.159] | 1138 | 6 | 7–10 | 0.941 | 0.0346 |
| `L2She19Alt2.csv` | VVVF | 2 | [0.022, 1.159] | 1138 | 5 | 7–10 | 0.941 | 0.0318 |
| `L2She19Alt3.csv` | VVVF | 2 | [0.020, 1.160] | 1141 | 7 | 7–10 | 0.945 | 0.0326 |
| `L2She19Alt4.csv` | VVVF | 0 | [0.022, 1.159] | 1138 | 4 | 8–10 | 0.928 | 0.0337 |
| `L2She19Alt5.csv` | VVVF | 0 | [0.021, 1.159] | 1139 | 6 | 7–10 | 0.930 | 0.0379 |
| `L2She19Alt6.csv` | VVVF | 0 | [0.021, 1.159] | 1139 | 7 | 6–10 | 0.925 | 0.0406 |
| `L2She19Default.1.csv` | 衍生 | 2 | [0.020, 1.160] | 1141 | 7 | 7–10 | 0.947 | 0.0332 |
| `L2She19Alt3.1.csv` | 衍生 | 2 | [0.020, 1.160] | 1141 | 7 | 7–10 | 0.945 | 0.0326 |
| `L2She19Alt2.1.csv` | 衍生 | 2 | [0.020, 1.160] | 1141 | 5 | 7–10 | 0.942 | 0.0318 |
| `L2She19Alt3.2.csv` | 衍生 | 2 | [0.020, 1.160] | 1141 | 8 | 6–10 | 0.943 | 0.0334 |
| `L2She19Alt5.1.csv` | 衍生 | 0 | [0.020, 1.160] | 1141 | 7 | 7–10 | 0.930 | 0.0374 |
| `L2She19Alt1.1.csv` | 衍生 | 0 | [0.020, 1.158] | 1139 | 6 | 7–10 | 0.940 | 0.0346 |
| `L2She19Alt6.1.csv` | 衍生 | 0 | [0.020, 1.160] | 1141 | 8 | 6–10 | 0.925 | 0.0401 |
| `L2She19Alt4.1.csv` | 衍生 | 0 | [0.020, 1.158] | 1139 | 4 | 8–10 | 0.928 | 0.0338 |

---

### L2She19Default.csv

![L2She19Default 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She19Default.png)

（同图另存于 [`figs_vvvf/L2She19Default.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She19Default.png)）

- SHEPWM｜L2｜N=9｜K=19｜s₀=2｜L2She19Default。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25}。
- 有解域 m∈[0.022, 1.159]（1138 点）；来源 global:multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 1.61°。主段 m∈[0.228, 1.068]，Ne=10，α∈[1.00°, 88.87°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.342] | 0.912 | 0.094 | 0.856 | 0.0523 |
| [0.371, 0.838] | 0.948 | 0.054 | 0.502 | 0.0326 |
| [0.867, 1.159] | 0.947 | 0.054 | 0.140 | 0.0156 |

结论：m 由 0.022 增至 1.159 时，圆度由 0.912 升高至 0.947，纹波由 0.094 变为 0.054。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She19Alt1.csv

![L2She19Alt1 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She19Alt1.png)

（同图另存于 [`figs_vvvf/L2She19Alt1.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She19Alt1.png)）

- SHEPWM｜L2｜N=9｜K=19｜s₀=0｜L2She19Alt1。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25}。
- 有解域 m∈[0.022, 1.159]（1138 点）；来源 global:multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 2.15°。主段 m∈[0.316, 1.076]，Ne=10，α∈[1.36°, 82.58°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.316] | 0.913 | 0.090 | 0.847 | 0.0519 |
| [0.342, 0.809] | 0.943 | 0.059 | 0.516 | 0.0340 |
| [0.838, 1.159] | 0.941 | 0.060 | 0.134 | 0.0163 |

结论：m 由 0.022 增至 1.159 时，圆度由 0.913 升高至 0.941，纹波由 0.090 变为 0.060。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She19Alt2.csv

![L2She19Alt2 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She19Alt2.png)

（同图另存于 [`figs_vvvf/L2She19Alt2.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She19Alt2.png)）

- SHEPWM｜L2｜N=9｜K=19｜s₀=2｜L2She19Alt2。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25}。
- 有解域 m∈[0.022, 1.159]（1138 点）；来源 global:multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 1.64°。主段 m∈[0.419, 1.068]，Ne=10，α∈[6.31°, 88.87°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.419] | 0.912 | 0.093 | 0.787 | 0.0503 |
| [0.430, 0.867] | 0.942 | 0.061 | 0.441 | 0.0319 |
| [0.896, 1.159] | 0.944 | 0.058 | 0.116 | 0.0157 |

结论：m 由 0.022 增至 1.159 时，圆度由 0.912 升高至 0.944，纹波由 0.093 变为 0.058。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She19Alt3.csv

![L2She19Alt3 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She19Alt3.png)

（同图另存于 [`figs_vvvf/L2She19Alt3.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She19Alt3.png)）

- SHEPWM｜L2｜N=9｜K=19｜s₀=2｜L2She19Alt3。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25}。
- 有解域 m∈[0.020, 1.160]（1141 点）；来源 global:table。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 2.91°。主段 m∈[0.203, 0.662]，Ne=9，α∈[1.00°, 87.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.370] | 0.917 | 0.089 | 0.837 | 0.0524 |
| [0.400, 0.838] | 0.945 | 0.057 | 0.457 | 0.0332 |
| [0.867, 1.160] | 0.947 | 0.055 | 0.111 | 0.0163 |

结论：m 由 0.020 增至 1.160 时，圆度由 0.917 升高至 0.947，纹波由 0.089 变为 0.055。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She19Alt4.csv

![L2She19Alt4 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She19Alt4.png)

（同图另存于 [`figs_vvvf/L2She19Alt4.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She19Alt4.png)）

- SHEPWM｜L2｜N=9｜K=19｜s₀=0｜L2She19Alt4。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25}。
- 有解域 m∈[0.022, 1.159]（1138 点）；来源 global:multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 2.23°。主段 m∈[0.319, 1.077]，Ne=10，α∈[5.64°, 82.58°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.401] | 0.898 | 0.106 | 0.793 | 0.0507 |
| [0.430, 0.838] | 0.928 | 0.073 | 0.433 | 0.0332 |
| [0.867, 1.159] | 0.935 | 0.067 | 0.090 | 0.0174 |

结论：m 由 0.022 增至 1.159 时，圆度由 0.898 升高至 0.935，纹波由 0.106 变为 0.067。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She19Alt5.csv

![L2She19Alt5 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She19Alt5.png)

（同图另存于 [`figs_vvvf/L2She19Alt5.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She19Alt5.png)）

- SHEPWM｜L2｜N=9｜K=19｜s₀=0｜L2She19Alt5。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25}。
- 有解域 m∈[0.021, 1.159]（1139 点）；来源 global:table。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 1.15°。主段 m∈[0.204, 1.079]，Ne=10，α∈[1.00°, 71.02°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.021, 0.312] | 0.914 | 0.089 | 0.861 | 0.0540 |
| [0.341, 0.808] | 0.932 | 0.070 | 0.486 | 0.0375 |
| [0.838, 1.159] | 0.934 | 0.069 | 0.072 | 0.0203 |

结论：m 由 0.021 增至 1.159 时，圆度由 0.914 升高至 0.934，纹波由 0.089 变为 0.069。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She19Alt6.csv

![L2She19Alt6 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She19Alt6.png)

（同图另存于 [`figs_vvvf/L2She19Alt6.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She19Alt6.png)）

- SHEPWM｜L2｜N=9｜K=19｜s₀=0｜L2She19Alt6。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25}。
- 有解域 m∈[0.021, 1.159]（1139 点）；来源 global:table。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 1.16°。主段 m∈[0.144, 1.079]，Ne=10，α∈[5.94°, 59.25°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.021, 0.283] | 0.902 | 0.101 | 0.875 | 0.0553 |
| [0.312, 0.779] | 0.927 | 0.075 | 0.495 | 0.0402 |
| [0.808, 1.159] | 0.927 | 0.077 | 0.053 | 0.0224 |

结论：m 由 0.021 增至 1.159 时，圆度由 0.902 升高至 0.927，纹波由 0.101 变为 0.077。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She19Default.1.csv（数据文件 L2She19Alt7.csv）

![L2She19Alt7 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She19Alt7.png)

- SHEPWM｜L2｜N=9｜K=19｜s₀=2｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25}。
- 有解域 m∈[0.020, 1.160]（1141 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 2.73°。主段 m∈[0.228, 1.068]，Ne=10，α∈[1.00°, 88.87°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.341] | 0.915 | 0.089 | 0.858 | 0.0523 |
| [0.370, 0.838] | 0.948 | 0.054 | 0.502 | 0.0327 |
| [0.867, 1.160] | 0.947 | 0.054 | 0.139 | 0.0156 |

结论：m 由 0.020 增至 1.160 时，圆度由 0.915 升高至 0.947，纹波由 0.089 变为 0.054。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She19Alt3.1.csv（数据文件 L2She19Alt8.csv）

![L2She19Alt8 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She19Alt8.png)

- SHEPWM｜L2｜N=9｜K=19｜s₀=2｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25}。
- 有解域 m∈[0.020, 1.160]（1141 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 2.91°。主段 m∈[0.203, 0.662]，Ne=9，α∈[1.00°, 87.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.370] | 0.917 | 0.089 | 0.837 | 0.0524 |
| [0.400, 0.838] | 0.945 | 0.057 | 0.457 | 0.0332 |
| [0.867, 1.160] | 0.947 | 0.055 | 0.111 | 0.0163 |

结论：m 由 0.020 增至 1.160 时，圆度由 0.917 升高至 0.947，纹波由 0.089 变为 0.055。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She19Alt2.1.csv（数据文件 L2She19Alt9.csv）

![L2She19Alt9 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She19Alt9.png)

- SHEPWM｜L2｜N=9｜K=19｜s₀=2｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25}。
- 有解域 m∈[0.020, 1.160]（1141 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 2.74°。主段 m∈[0.419, 1.068]，Ne=10，α∈[6.31°, 88.87°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.419] | 0.912 | 0.094 | 0.789 | 0.0504 |
| [0.429, 0.867] | 0.942 | 0.060 | 0.441 | 0.0319 |
| [0.896, 1.160] | 0.944 | 0.058 | 0.115 | 0.0156 |

结论：m 由 0.020 增至 1.160 时，圆度由 0.912 升高至 0.944，纹波由 0.094 变为 0.058。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She19Alt3.2.csv（数据文件 L2She19Alt10.csv）

![L2She19Alt10 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She19Alt10.png)

- SHEPWM｜L2｜N=9｜K=19｜s₀=2｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25}。
- 有解域 m∈[0.020, 1.160]（1141 点）；来源 augment:independent-multistart。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 2.90°。主段 m∈[0.649, 1.068]，Ne=10，α∈[6.37°, 88.87°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.370] | 0.924 | 0.081 | 0.838 | 0.0530 |
| [0.400, 0.838] | 0.944 | 0.058 | 0.446 | 0.0339 |
| [0.867, 1.160] | 0.944 | 0.058 | 0.096 | 0.0167 |

结论：m 由 0.020 增至 1.160 时，圆度由 0.924 升高至 0.944，纹波由 0.081 变为 0.058。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She19Alt5.1.csv（数据文件 L2She19Alt11.csv）

![L2She19Alt11 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She19Alt11.png)

- SHEPWM｜L2｜N=9｜K=19｜s₀=0｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25}。
- 有解域 m∈[0.020, 1.160]（1141 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 1.15°。主段 m∈[0.204, 1.079]，Ne=10，α∈[1.00°, 71.02°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.312] | 0.912 | 0.092 | 0.862 | 0.0540 |
| [0.341, 0.809] | 0.932 | 0.069 | 0.485 | 0.0375 |
| [0.838, 1.160] | 0.935 | 0.067 | 0.068 | 0.0198 |

结论：m 由 0.020 增至 1.160 时，圆度由 0.912 升高至 0.935，纹波由 0.092 变为 0.067。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She19Alt1.1.csv（数据文件 L2She19Alt12.csv）

![L2She19Alt12 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She19Alt12.png)

- SHEPWM｜L2｜N=9｜K=19｜s₀=0｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25}。
- 有解域 m∈[0.020, 1.158]（1139 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 1.10°。主段 m∈[0.316, 1.076]，Ne=10，α∈[1.36°, 82.58°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.316] | 0.913 | 0.090 | 0.848 | 0.0519 |
| [0.340, 0.807] | 0.942 | 0.059 | 0.519 | 0.0341 |
| [0.837, 1.158] | 0.941 | 0.060 | 0.132 | 0.0164 |

结论：m 由 0.020 增至 1.158 时，圆度由 0.913 升高至 0.941，纹波由 0.090 变为 0.060。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She19Alt6.1.csv（数据文件 L2She19Alt13.csv）

![L2She19Alt13 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She19Alt13.png)

- SHEPWM｜L2｜N=9｜K=19｜s₀=0｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25}。
- 有解域 m∈[0.020, 1.160]（1141 点）；来源 augment:independent-multistart。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 1.16°。主段 m∈[0.144, 1.079]，Ne=10，α∈[5.94°, 59.25°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.283] | 0.904 | 0.099 | 0.875 | 0.0553 |
| [0.312, 0.809] | 0.926 | 0.076 | 0.481 | 0.0397 |
| [0.838, 1.160] | 0.928 | 0.074 | 0.040 | 0.0212 |

结论：m 由 0.020 增至 1.160 时，圆度由 0.904 升高至 0.928，纹波由 0.099 变为 0.074。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She19Alt4.1.csv（数据文件 L2She19Alt14.csv）

![L2She19Alt14 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She19Alt14.png)

- SHEPWM｜L2｜N=9｜K=19｜s₀=0｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25}。
- 有解域 m∈[0.020, 1.158]（1139 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 1.08°。主段 m∈[0.319, 1.077]，Ne=10，α∈[5.64°, 82.58°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.399] | 0.902 | 0.103 | 0.794 | 0.0508 |
| [0.428, 0.837] | 0.928 | 0.074 | 0.435 | 0.0332 |
| [0.866, 1.158] | 0.935 | 0.067 | 0.091 | 0.0175 |

结论：m 由 0.020 增至 1.158 时，圆度由 0.902 升高至 0.935，纹波由 0.103 变为 0.067。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---
# L2She21 开关角策略逐表分析

族 `L2She21`（电平 L2，SHEPWM，角数 N=10，脉冲数 K=21）共 15 条分支：复现 7 条，表外 8 条。

族的定义为相同电平、相同方法（SHE/CHM）与相同开关角数。每条分支仅在其真实有解 m 区间内分析，不外延拓；不连续处按段记录。分段明细见 `../analysis/analysis_segments.csv`，逐点磁链与谐波指标见 `../analysis/analysis_flux.csv`，均以 `file` 列关联 `../index.csv`。

## 族内开关角表对照

下表按文件名顺序列出本族各分支的关键量。同名族内不同后缀对应方程的不同解分支，其角度初值、有解区间与分段结构由此表客观呈现。

| 开关角表 | 类别 | s₀ | 有解 m 区间 | 点数 | 段数 | Ne 范围 | 圆度中位 | WTHD 中位 |
|---|---|---:|---|---:|---:|---|---:|---:|
| `L2She21Default.csv` | VVVF | 2 | [0.022, 1.022] | 1001 | 7 | 6–11 | 0.946 | 0.0317 |
| `L2She21Alt1.csv` | VVVF | 2 | [0.021, 1.026] | 1006 | 6 | 7–11 | 0.943 | 0.0311 |
| `L2She21Alt2.csv` | VVVF | 2 | [0.020, 1.034] | 1015 | 4 | 9–11 | 0.938 | 0.0319 |
| `L2She21Alt3.csv` | VVVF | 2 | [0.022, 1.159] | 1138 | 7 | 8–11 | 0.928 | 0.0320 |
| `L2She21Alt4.csv` | VVVF | 2 | [0.022, 1.159] | 1138 | 6 | 8–11 | 0.920 | 0.0328 |
| `L2She21Alt5.csv` | VVVF | 2 | [0.022, 1.159] | 1138 | 8 | 6–11 | 0.910 | 0.0444 |
| `L2She21Alt6.csv` | VVVF | 2 | [0.022, 1.159] | 1138 | 6 | 8–11 | 0.896 | 0.0417 |
| `L2She21Alt2.1.csv` | 衍生 | 2 | [0.020, 1.037] | 1018 | 6 | 7–11 | 0.938 | 0.0345 |
| `L2She21Alt3.1.csv` | 衍生 | 2 | [0.020, 1.158] | 1139 | 6 | 8–11 | 0.923 | 0.0323 |
| `L2She21Alt1.1.csv` | 衍生 | 2 | [0.020, 1.026] | 1007 | 6 | 7–11 | 0.943 | 0.0311 |
| `L2She21Alt4.1.csv` | 衍生 | 2 | [0.020, 1.158] | 1139 | 5 | 9–11 | 0.915 | 0.0331 |
| `L2She21Alt5.1.csv` | 衍生 | 2 | [0.020, 1.158] | 1139 | 8 | 6–11 | 0.908 | 0.0464 |
| `L2She21Alt2.2.csv` | 衍生 | 2 | [0.020, 1.034] | 1015 | 4 | 9–11 | 0.938 | 0.0319 |
| `L2She21Alt6.1.csv` | 衍生 | 2 | [0.020, 1.158] | 1139 | 6 | 8–11 | 0.887 | 0.0427 |
| `L2She21Alt2.3.csv` | 衍生 | 0 | [1.024, 1.158] | 135 | 5 | 8–11 | 0.955 | 0.0120 |

---

### L2She21Default.csv

![L2She21Default 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She21Default.png)

（同图另存于 [`figs_vvvf/L2She21Default.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She21Default.png)）

- SHEPWM｜L2｜N=10｜K=21｜s₀=2｜L2She21Default。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25;29}。
- 有解域 m∈[0.022, 1.022]（1001 点）；来源 global:table。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.12°。主段 m∈[0.598, 1.007]，Ne=11，α∈[6.62°, 88.98°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.304] | 0.920 | 0.085 | 0.861 | 0.0438 |
| [0.321, 0.637] | 0.947 | 0.055 | 0.606 | 0.0320 |
| [0.663, 1.022] | 0.948 | 0.054 | 0.278 | 0.0198 |

结论：m 由 0.022 增至 1.022 时，圆度由 0.920 升高至 0.948，纹波由 0.085 变为 0.054。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She21Alt1.csv

![L2She21Alt1 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She21Alt1.png)

（同图另存于 [`figs_vvvf/L2She21Alt1.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She21Alt1.png)）

- SHEPWM｜L2｜N=10｜K=21｜s₀=2｜L2She21Alt1。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25;29}。
- 有解域 m∈[0.021, 1.026]（1006 点）；来源 global:table。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.12°。主段 m∈[0.593, 1.011]，Ne=11，α∈[2.80°, 88.99°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.021, 0.304] | 0.925 | 0.080 | 0.848 | 0.0435 |
| [0.330, 0.665] | 0.944 | 0.059 | 0.575 | 0.0312 |
| [0.691, 1.026] | 0.947 | 0.055 | 0.267 | 0.0194 |

结论：m 由 0.021 增至 1.026 时，圆度由 0.925 升高至 0.947，纹波由 0.080 变为 0.055。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She21Alt2.csv

![L2She21Alt2 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She21Alt2.png)

（同图另存于 [`figs_vvvf/L2She21Alt2.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She21Alt2.png)）

- SHEPWM｜L2｜N=10｜K=21｜s₀=2｜L2She21Alt2。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25;29}。
- 有解域 m∈[0.020, 1.034]（1015 点）；来源 global:table。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.12°。主段 m∈[0.286, 1.018]，Ne=11，α∈[6.51°, 88.99°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.306] | 0.905 | 0.101 | 0.826 | 0.0431 |
| [0.332, 0.696] | 0.936 | 0.067 | 0.556 | 0.0315 |
| [0.722, 1.034] | 0.946 | 0.056 | 0.248 | 0.0191 |

结论：m 由 0.020 增至 1.034 时，圆度由 0.905 升高至 0.946，纹波由 0.101 变为 0.056。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She21Alt3.csv

![L2She21Alt3 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She21Alt3.png)

（同图另存于 [`figs_vvvf/L2She21Alt3.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She21Alt3.png)）

- SHEPWM｜L2｜N=10｜K=21｜s₀=2｜L2She21Alt3。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25;29}。
- 有解域 m∈[0.022, 1.159]（1138 点）；来源 global:multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 1.12°。主段 m∈[0.310, 1.069]，Ne=11，α∈[6.23°, 79.37°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.313] | 0.910 | 0.095 | 0.850 | 0.0440 |
| [0.342, 0.809] | 0.910 | 0.094 | 0.470 | 0.0321 |
| [0.838, 1.159] | 0.944 | 0.057 | 0.108 | 0.0166 |

结论：m 由 0.022 增至 1.159 时，圆度由 0.910 升高至 0.944，纹波由 0.095 变为 0.057。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She21Alt4.csv

![L2She21Alt4 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She21Alt4.png)

（同图另存于 [`figs_vvvf/L2She21Alt4.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She21Alt4.png)）

- SHEPWM｜L2｜N=10｜K=21｜s₀=2｜L2She21Alt4。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25;29}。
- 有解域 m∈[0.022, 1.159]（1138 点）；来源 global:multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 1.12°。主段 m∈[0.202, 1.069]，Ne=11，α∈[1.00°, 79.58°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.371] | 0.898 | 0.108 | 0.831 | 0.0440 |
| [0.401, 0.838] | 0.905 | 0.099 | 0.420 | 0.0318 |
| [0.867, 1.159] | 0.947 | 0.055 | 0.109 | 0.0159 |

结论：m 由 0.022 增至 1.159 时，圆度由 0.898 升高至 0.947，纹波由 0.108 变为 0.055。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She21Alt5.csv

![L2She21Alt5 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She21Alt5.png)

（同图另存于 [`figs_vvvf/L2She21Alt5.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She21Alt5.png)）

- SHEPWM｜L2｜N=10｜K=21｜s₀=2｜L2She21Alt5。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25;29}。
- 有解域 m∈[0.022, 1.159]（1138 点）；来源 global:multistart。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 1.69°。主段 m∈[0.141, 1.069]，Ne=11，α∈[1.45°, 59.30°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.255] | 0.800 | 0.242 | 0.814 | 0.0730 |
| [0.284, 0.780] | 0.903 | 0.105 | 0.438 | 0.0439 |
| [0.809, 1.159] | 0.946 | 0.055 | 0.141 | 0.0173 |

结论：m 由 0.022 增至 1.159 时，圆度由 0.800 升高至 0.946，纹波由 0.242 变为 0.055。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She21Alt6.csv

![L2She21Alt6 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She21Alt6.png)

（同图另存于 [`figs_vvvf/L2She21Alt6.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She21Alt6.png)）

- SHEPWM｜L2｜N=10｜K=21｜s₀=2｜L2She21Alt6。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25;29}。
- 有解域 m∈[0.022, 1.159]（1138 点）；来源 global:multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 1.71°。主段 m∈[0.174, 1.069]，Ne=11，α∈[6.19°, 69.98°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.313] | 0.809 | 0.208 | 0.812 | 0.0539 |
| [0.342, 0.809] | 0.893 | 0.115 | 0.398 | 0.0406 |
| [0.838, 1.159] | 0.945 | 0.057 | 0.124 | 0.0170 |

结论：m 由 0.022 增至 1.159 时，圆度由 0.809 升高至 0.945，纹波由 0.208 变为 0.057。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She21Alt2.1.csv（数据文件 L2She21Alt7.csv）

![L2She21Alt7 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She21Alt7.png)

- SHEPWM｜L2｜N=10｜K=21｜s₀=2｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25;29}。
- 有解域 m∈[0.020, 1.037]（1018 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.11°。主段 m∈[0.279, 1.021]，Ne=11，α∈[1.43°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.278] | 0.908 | 0.100 | 0.866 | 0.0450 |
| [0.279, 0.671] | 0.938 | 0.065 | 0.599 | 0.0340 |
| [0.698, 1.037] | 0.946 | 0.055 | 0.260 | 0.0195 |

结论：m 由 0.020 增至 1.037 时，圆度由 0.908 升高至 0.946，纹波由 0.100 变为 0.055。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She21Alt3.1.csv（数据文件 L2She21Alt8.csv）

![L2She21Alt8 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She21Alt8.png)

- SHEPWM｜L2｜N=10｜K=21｜s₀=2｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25;29}。
- 有解域 m∈[0.020, 1.158]（1139 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 1.12°。主段 m∈[0.310, 1.069]，Ne=11，α∈[6.23°, 79.37°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.311] | 0.908 | 0.097 | 0.849 | 0.0440 |
| [0.340, 0.778] | 0.909 | 0.095 | 0.484 | 0.0325 |
| [0.807, 1.158] | 0.943 | 0.059 | 0.127 | 0.0176 |

结论：m 由 0.020 增至 1.158 时，圆度由 0.908 升高至 0.943，纹波由 0.097 变为 0.059。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She21Alt1.1.csv（数据文件 L2She21Alt9.csv）

![L2She21Alt9 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She21Alt9.png)

- SHEPWM｜L2｜N=10｜K=21｜s₀=2｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25;29}。
- 有解域 m∈[0.020, 1.026]（1007 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.12°。主段 m∈[0.593, 1.011]，Ne=11，α∈[2.80°, 88.99°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.303] | 0.925 | 0.080 | 0.848 | 0.0435 |
| [0.329, 0.664] | 0.944 | 0.059 | 0.576 | 0.0312 |
| [0.690, 1.026] | 0.947 | 0.055 | 0.267 | 0.0194 |

结论：m 由 0.020 增至 1.026 时，圆度由 0.925 升高至 0.947，纹波由 0.080 变为 0.055。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She21Alt4.1.csv（数据文件 L2She21Alt10.csv）

![L2She21Alt10 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She21Alt10.png)

- SHEPWM｜L2｜N=10｜K=21｜s₀=2｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25;29}。
- 有解域 m∈[0.020, 1.158]（1139 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 1.12°。主段 m∈[0.202, 1.069]，Ne=11，α∈[1.00°, 79.58°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.370] | 0.899 | 0.107 | 0.830 | 0.0439 |
| [0.399, 0.807] | 0.903 | 0.101 | 0.432 | 0.0324 |
| [0.837, 1.158] | 0.945 | 0.056 | 0.129 | 0.0168 |

结论：m 由 0.020 增至 1.158 时，圆度由 0.899 升高至 0.945，纹波由 0.107 变为 0.056。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She21Alt5.1.csv（数据文件 L2She21Alt11.csv）

![L2She21Alt11 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She21Alt11.png)

- SHEPWM｜L2｜N=10｜K=21｜s₀=2｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25;29}。
- 有解域 m∈[0.020, 1.158]（1139 点）；来源 augment:independent-multistart。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 1.11°。主段 m∈[0.141, 1.069]，Ne=11，α∈[1.45°, 59.30°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.224] | 0.794 | 0.251 | 0.825 | 0.0738 |
| [0.253, 0.749] | 0.898 | 0.110 | 0.459 | 0.0459 |
| [0.778, 1.158] | 0.945 | 0.056 | 0.151 | 0.0183 |

结论：m 由 0.020 增至 1.158 时，圆度由 0.794 升高至 0.945，纹波由 0.251 变为 0.056。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She21Alt2.2.csv（数据文件 L2She21Alt12.csv）

![L2She21Alt12 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She21Alt12.png)

- SHEPWM｜L2｜N=10｜K=21｜s₀=2｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25;29}。
- 有解域 m∈[0.020, 1.034]（1015 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.12°。主段 m∈[0.286, 1.018]，Ne=11，α∈[6.51°, 88.99°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.306] | 0.905 | 0.101 | 0.826 | 0.0431 |
| [0.332, 0.696] | 0.936 | 0.067 | 0.556 | 0.0315 |
| [0.722, 1.034] | 0.946 | 0.056 | 0.248 | 0.0191 |

结论：m 由 0.020 增至 1.034 时，圆度由 0.905 升高至 0.946，纹波由 0.101 变为 0.056。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She21Alt6.1.csv（数据文件 L2She21Alt13.csv）

![L2She21Alt13 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She21Alt13.png)

- SHEPWM｜L2｜N=10｜K=21｜s₀=2｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25;29}。
- 有解域 m∈[0.020, 1.158]（1139 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 1.11°。主段 m∈[0.174, 1.069]，Ne=11，α∈[6.19°, 69.98°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.311] | 0.815 | 0.197 | 0.813 | 0.0539 |
| [0.340, 0.778] | 0.891 | 0.117 | 0.406 | 0.0416 |
| [0.807, 1.158] | 0.944 | 0.058 | 0.135 | 0.0178 |

结论：m 由 0.020 增至 1.158 时，圆度由 0.815 升高至 0.944，纹波由 0.197 变为 0.058。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She21Alt2.3.csv（数据文件 L2She21Alt14.csv）

![L2She21Alt14 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She21Alt14.png)

- SHEPWM｜L2｜N=10｜K=21｜s₀=0｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19;23;25;29}。
- 有解域 m∈[1.024, 1.158]（135 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 1.17°。主段 m∈[1.115, 1.158]，Ne=8，α∈[3.52°, 89.41°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.024, 1.068] | 0.953 | 0.049 | 0.114 | 0.0149 |
| [1.069, 1.113] | 0.957 | 0.044 | 0.089 | 0.0121 |
| [1.114, 1.158] | 0.957 | 0.044 | 0.054 | 0.0109 |

结论：m 由 1.024 增至 1.158 时，圆度由 0.953 基本不变至 0.957，纹波由 0.049 变为 0.044。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---
# L3Chm5 开关角策略逐表分析

族 `L3Chm5`（电平 L3，CHMPWM，角数 N=3，脉冲数 K=5）共 18 条分支：复现 6 条，表外 12 条。

族的定义为相同电平、相同方法（SHE/CHM）与相同开关角数。每条分支仅在其真实有解 m 区间内分析，不外延拓；不连续处按段记录。分段明细见 `../analysis/analysis_segments.csv`，逐点磁链与谐波指标见 `../analysis/analysis_flux.csv`，均以 `file` 列关联 `../index.csv`。

## 族内开关角表对照

下表按文件名顺序列出本族各分支的关键量。同名族内不同后缀对应方程的不同解分支，其角度初值、有解区间与分段结构由此表客观呈现。

| 开关角表 | 类别 | s₀ | 有解 m 区间 | 点数 | 段数 | Ne 范围 | 圆度中位 | WTHD 中位 |
|---|---|---:|---|---:|---:|---|---:|---:|
| `L3Chm5Default.csv` | VVVF | 1 | [0.693, 1.219] | 527 | 2 | 3–4 | 0.964 | 0.0206 |
| `L3Chm5Alt1.csv` | VVVF | 1 | [0.799, 1.268] | 469 | 3 | 3–4 | 0.963 | 0.0312 |
| `L3Chm5Alt2.csv` | VVVF | 1 | [0.661, 1.221] | 561 | 4 | 2–4 | 0.961 | 0.0239 |
| `L3Chm5Alt3.csv` | VVVF | 1 | [0.021, 1.219] | 1197 | 5 | 2–4 | 0.909 | 0.0284 |
| `L3Chm5Alt4.csv` | VVVF | 1 | [0.022, 0.605] | 584 | 3 | 2–4 | 0.866 | 0.0769 |
| `L3Chm5Alt2.1.csv` | 衍生 | 1 | [0.022, 1.214] | 1193 | 3 | 3–4 | 0.708 | 0.1130 |
| `L3Chm5Alt4.1.csv` | 衍生 | 1 | [0.022, 0.605] | 584 | 3 | 2–4 | 0.949 | 0.1008 |
| `L3Chm5Alt1.1.csv` | 衍生 | 1 | [0.811, 1.219] | 409 | 3 | 3–4 | 0.945 | 0.0339 |
| `L3Chm5Alt1.2.csv` | 复现分支 | 1 | [0.031, 0.133] | 103 | 1 | 3–3 | 0.866 | 0.2750 |
| `L3Chm5Default.1.csv` | 衍生 | 1 | [0.693, 0.761] | 69 | 1 | 4–4 | 0.954 | 0.0245 |
| `L3Chm5Alt4.2.csv` | 衍生 | 1 | [0.020, 0.605] | 586 | 3 | 2–4 | 0.866 | 0.0770 |
| `L3Chm5Alt2.2.csv` | 衍生 | 1 | [0.020, 1.214] | 1195 | 3 | 3–4 | 0.708 | 0.1132 |
| `L3Chm5Alt3.1.csv` | 衍生 | 1 | [0.020, 0.761] | 742 | 3 | 2–4 | 0.847 | 0.0816 |
| `L3Chm5Alt4.3.csv` | 衍生 | 1 | [0.020, 0.605] | 586 | 3 | 2–4 | 0.949 | 0.1010 |
| `L3Chm5Default.2.csv` | 衍生 | 1 | [0.694, 1.220] | 527 | 2 | 3–4 | 0.964 | 0.0206 |
| `L3Chm5Alt2.3.csv` | 衍生 | 1 | [0.661, 1.226] | 566 | 4 | 2–4 | 0.961 | 0.0239 |
| `L3Chm5Alt1.3.csv` | 衍生 | 1 | [0.799, 1.272] | 474 | 4 | 2–4 | 0.962 | 0.0322 |
| `L3Chm5Alt1.4.csv` | 衍生 | 1 | [0.811, 1.220] | 410 | 3 | 3–4 | 0.945 | 0.0339 |

---

### L3Chm5Default.csv

![L3Chm5Default 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm5Default.png)

（同图另存于 [`figs_vvvf/L3Chm5Default.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm5Default.png)）

- CHMPWM｜L3｜N=3｜K=5｜s₀=1｜L3Chm5Default。
- 目标：CHM J_q，q=2.001，n≤801。
- 有解域 m∈[0.693, 1.219]（527 点）；来源 global:multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 1.12°。主段 m∈[0.693, 1.198]，Ne=4，α∈[17.57°, 61.17°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.693, 0.868] | 0.942 | 0.060 | 0.004 | 0.0226 |
| [0.881, 1.057] | 0.965 | 0.036 | 0.000 | 0.0224 |
| [1.070, 1.219] | 0.966 | 0.034 | 0.000 | 0.0163 |

结论：m 由 0.693 增至 1.219 时，圆度由 0.942 升高至 0.966，纹波由 0.060 变为 0.034。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm5Alt1.csv

![L3Chm5Alt1 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm5Alt1.png)

（同图另存于 [`figs_vvvf/L3Chm5Alt1.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm5Alt1.png)）

- CHMPWM｜L3｜N=3｜K=5｜s₀=1｜L3Chm5Alt1。
- 目标：CHM J_q，q=2.001，n≤801。
- 有解域 m∈[0.799, 1.268]（469 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.52°。主段 m∈[0.836, 1.257]，Ne=4，α∈[5.92°, 49.15°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.799, 0.956] | 0.963 | 0.038 | 0.000 | 0.0408 |
| [0.968, 1.124] | 0.962 | 0.039 | 0.000 | 0.0282 |
| [1.136, 1.268] | 0.954 | 0.047 | 0.000 | 0.0188 |

结论：m 由 0.799 增至 1.268 时，圆度由 0.963 基本不变至 0.954，纹波由 0.038 变为 0.047。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm5Alt2.csv

![L3Chm5Alt2 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm5Alt2.png)

（同图另存于 [`figs_vvvf/L3Chm5Alt2.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm5Alt2.png)）

- CHMPWM｜L3｜N=3｜K=5｜s₀=1｜L3Chm5Alt2。
- 目标：CHM J_q，q=2.001，n≤801。
- 有解域 m∈[0.661, 1.221]（561 点）；来源 global:table。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.15°。主段 m∈[0.715, 1.203]，Ne=4，α∈[8.66°, 88.99°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.661, 0.847] | 0.940 | 0.062 | 0.000 | 0.0262 |
| [0.862, 1.063] | 0.960 | 0.041 | 0.000 | 0.0239 |
| [1.077, 1.221] | 0.965 | 0.036 | 0.000 | 0.0132 |

结论：m 由 0.661 增至 1.221 时，圆度由 0.940 升高至 0.965，纹波由 0.062 变为 0.036。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm5Alt3.csv

![L3Chm5Alt3 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm5Alt3.png)

（同图另存于 [`figs_vvvf/L3Chm5Alt3.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm5Alt3.png)）

- CHMPWM｜L3｜N=3｜K=5｜s₀=1｜L3Chm5Alt3。
- 目标：CHM J_q，q=2.001，n≤801。
- 有解域 m∈[0.021, 1.219]（1197 点）；来源 global:multistart。
- 分段：5 段（不连续成因 Ne_change×3、angle_jump×1），最大相邻角跃变 1.12°。主段 m∈[0.045, 0.690]，Ne=4，α∈[50.15°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.021, 0.358] | 0.820 | 0.186 | 0.747 | 0.1173 |
| [0.389, 0.789] | 0.905 | 0.099 | 0.104 | 0.0377 |
| [0.820, 1.219] | 0.962 | 0.039 | 0.000 | 0.0197 |

结论：m 由 0.021 增至 1.219 时，圆度由 0.820 升高至 0.962，纹波由 0.186 变为 0.039。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm5Alt4.csv

![L3Chm5Alt4 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm5Alt4.png)

（同图另存于 [`figs_vvvf/L3Chm5Alt4.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm5Alt4.png)）

- CHMPWM｜L3｜N=3｜K=5｜s₀=1｜L3Chm5Alt4。
- 目标：CHM J_q，q=2.001，n≤801。
- 有解域 m∈[0.022, 0.605]（584 点）；来源 global:multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.38°。主段 m∈[0.063, 0.605]，Ne=4，α∈[57.65°, 88.99°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.171] | 0.866 | 0.146 | 0.866 | 0.1054 |
| [0.186, 0.395] | 0.866 | 0.147 | 0.540 | 0.0761 |
| [0.410, 0.605] | 0.873 | 0.138 | 0.215 | 0.0501 |

结论：m 由 0.022 增至 0.605 时，圆度由 0.866 基本不变至 0.873，纹波由 0.146 变为 0.138。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm5Alt2.1.csv（数据文件 L3Chm5Alt5.csv）

![L3Chm5Alt5 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm5Alt5.png)

- CHMPWM｜L3｜N=3｜K=5｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.001，n≤801。
- 有解域 m∈[0.022, 1.214]（1193 点）；来源 global:multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.08°。主段 m∈[0.139, 1.191]，Ne=4，α∈[17.93°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.388] | 0.645 | 0.499 | 0.598 | 0.2306 |
| [0.419, 0.847] | 0.725 | 0.327 | 0.064 | 0.1125 |
| [0.877, 1.214] | 0.902 | 0.104 | 0.001 | 0.0396 |

结论：m 由 0.022 增至 1.214 时，圆度由 0.645 升高至 0.902，纹波由 0.499 变为 0.104。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm5Alt4.1.csv（数据文件 L3Chm5Alt6.csv）

![L3Chm5Alt6 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm5Alt6.png)

- CHMPWM｜L3｜N=3｜K=5｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.001，n≤801。
- 有解域 m∈[0.022, 0.605]（584 点）；来源 global:multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.35°。主段 m∈[0.044, 0.605]，Ne=4，α∈[55.53°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.171] | 0.940 | 0.061 | 0.898 | 0.1377 |
| [0.186, 0.395] | 0.955 | 0.046 | 0.633 | 0.0993 |
| [0.410, 0.605] | 0.935 | 0.067 | 0.328 | 0.0578 |

结论：m 由 0.022 增至 0.605 时，圆度由 0.940 基本不变至 0.935，纹波由 0.061 变为 0.067。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm5Alt1.1.csv（数据文件 L3Chm5Alt7.csv）

![L3Chm5Alt7 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm5Alt7.png)

- CHMPWM｜L3｜N=3｜K=5｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.001，n≤801。
- 有解域 m∈[0.811, 1.219]（409 点）；来源 global:multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.13°。主段 m∈[0.845, 1.200]，Ne=4，α∈[12.30°, 48.72°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.811, 0.936] | 0.951 | 0.050 | 0.000 | 0.0414 |
| [0.947, 1.093] | 0.924 | 0.079 | 0.000 | 0.0331 |
| [1.103, 1.219] | 0.947 | 0.055 | 0.000 | 0.0181 |

结论：m 由 0.811 增至 1.219 时，圆度由 0.951 基本不变至 0.947，纹波由 0.050 变为 0.055。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm5Alt1.2.csv（数据文件 L3Chm5Alt8.csv）

![L3Chm5Alt8 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm5Alt8.png)

（同图另存于 [`figs_vvvf/L3Chm5Alt8.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm5Alt8.png)）

- CHMPWM｜L3｜N=3｜K=5｜s₀=1｜L3Chm5Alt8。
- 目标：CHM J_q，q=2.001，n≤801。
- 有解域 m∈[0.031, 0.133]（103 点）；来源 global:multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.49°。主段 m∈[0.031, 0.133]，Ne=3，α∈[1.10°, 88.64°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.031, 0.065] | 0.839 | 0.165 | 0.924 | 0.2893 |
| [0.067, 0.099] | 0.849 | 0.155 | 0.872 | 0.2745 |
| [0.101, 0.133] | 0.861 | 0.142 | 0.823 | 0.2599 |

结论：m 由 0.031 增至 0.133 时，圆度由 0.839 升高至 0.861，纹波由 0.165 变为 0.142。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm5Default.1.csv（数据文件 L3Chm5Alt9.csv）

![L3Chm5Alt9 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm5Alt9.png)

- CHMPWM｜L3｜N=3｜K=5｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.001，n≤801。
- 有解域 m∈[0.693, 0.761]（69 点）；来源 global:multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.23°。主段 m∈[0.693, 0.761]，Ne=4，α∈[48.10°, 63.33°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.693, 0.715] | 0.947 | 0.054 | 0.072 | 0.0250 |
| [0.717, 0.738] | 0.954 | 0.047 | 0.086 | 0.0240 |
| [0.740, 0.761] | 0.958 | 0.043 | 0.064 | 0.0250 |

结论：m 由 0.693 增至 0.761 时，圆度由 0.947 升高至 0.958，纹波由 0.054 变为 0.043。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm5Alt4.2.csv（数据文件 L3Chm5Alt10.csv）

![L3Chm5Alt10 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm5Alt10.png)

- CHMPWM｜L3｜N=3｜K=5｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.001，n≤801。
- 有解域 m∈[0.020, 0.605]（586 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.38°。主段 m∈[0.063, 0.605]，Ne=4，α∈[57.65°, 88.99°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.170] | 0.866 | 0.146 | 0.868 | 0.1055 |
| [0.185, 0.395] | 0.866 | 0.147 | 0.545 | 0.0762 |
| [0.410, 0.605] | 0.873 | 0.138 | 0.215 | 0.0501 |

结论：m 由 0.020 增至 0.605 时，圆度由 0.866 基本不变至 0.873，纹波由 0.146 变为 0.138。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm5Alt2.2.csv（数据文件 L3Chm5Alt11.csv）

![L3Chm5Alt11 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm5Alt11.png)

- CHMPWM｜L3｜N=3｜K=5｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.001，n≤801。
- 有解域 m∈[0.020, 1.214]（1195 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.08°。主段 m∈[0.139, 1.191]，Ne=4，α∈[17.93°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.387] | 0.647 | 0.496 | 0.603 | 0.2311 |
| [0.418, 0.846] | 0.725 | 0.328 | 0.064 | 0.1126 |
| [0.877, 1.214] | 0.902 | 0.104 | 0.002 | 0.0396 |

结论：m 由 0.020 增至 1.214 时，圆度由 0.647 升高至 0.902，纹波由 0.496 变为 0.104。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm5Alt3.1.csv（数据文件 L3Chm5Alt12.csv）

![L3Chm5Alt12 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm5Alt12.png)

- CHMPWM｜L3｜N=3｜K=5｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.001，n≤801。
- 有解域 m∈[0.020, 0.761]（742 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.11°。主段 m∈[0.045, 0.761]，Ne=4，α∈[48.12°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.210] | 0.816 | 0.190 | 0.843 | 0.1274 |
| [0.229, 0.495] | 0.849 | 0.157 | 0.406 | 0.0794 |
| [0.514, 0.761] | 0.915 | 0.089 | 0.046 | 0.0301 |

结论：m 由 0.020 增至 0.761 时，圆度由 0.816 升高至 0.915，纹波由 0.190 变为 0.089。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm5Alt4.3.csv（数据文件 L3Chm5Alt13.csv）

![L3Chm5Alt13 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm5Alt13.png)

- CHMPWM｜L3｜N=3｜K=5｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.001，n≤801。
- 有解域 m∈[0.020, 0.605]（586 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.35°。主段 m∈[0.044, 0.605]，Ne=4，α∈[55.53°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.170] | 0.941 | 0.059 | 0.899 | 0.1379 |
| [0.185, 0.395] | 0.954 | 0.046 | 0.634 | 0.0994 |
| [0.410, 0.605] | 0.935 | 0.067 | 0.328 | 0.0578 |

结论：m 由 0.020 增至 0.605 时，圆度由 0.941 基本不变至 0.935，纹波由 0.059 变为 0.067。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm5Default.2.csv（数据文件 L3Chm5Alt14.csv）

![L3Chm5Alt14 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm5Alt14.png)

- CHMPWM｜L3｜N=3｜K=5｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.001，n≤801。
- 有解域 m∈[0.694, 1.220]（527 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 1.12°。主段 m∈[0.694, 1.198]，Ne=4，α∈[17.57°, 61.05°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.694, 0.869] | 0.942 | 0.060 | 0.004 | 0.0226 |
| [0.882, 1.058] | 0.965 | 0.036 | 0.000 | 0.0223 |
| [1.071, 1.220] | 0.966 | 0.034 | 0.000 | 0.0163 |

结论：m 由 0.694 增至 1.220 时，圆度由 0.942 升高至 0.966，纹波由 0.060 变为 0.034。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm5Alt2.3.csv（数据文件 L3Chm5Alt15.csv）

![L3Chm5Alt15 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm5Alt15.png)

- CHMPWM｜L3｜N=3｜K=5｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.001，n≤801。
- 有解域 m∈[0.661, 1.226]（566 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.18°。主段 m∈[0.715, 1.203]，Ne=4，α∈[8.66°, 88.99°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.661, 0.849] | 0.940 | 0.062 | 0.000 | 0.0262 |
| [0.863, 1.066] | 0.960 | 0.041 | 0.000 | 0.0238 |
| [1.081, 1.226] | 0.965 | 0.036 | 0.000 | 0.0132 |

结论：m 由 0.661 增至 1.226 时，圆度由 0.940 升高至 0.965，纹波由 0.062 变为 0.036。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm5Alt1.3.csv（数据文件 L3Chm5Alt16.csv）

![L3Chm5Alt16 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm5Alt16.png)

- CHMPWM｜L3｜N=3｜K=5｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.001，n≤801。
- 有解域 m∈[0.799, 1.272]（474 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.72°。主段 m∈[0.836, 1.257]，Ne=4，α∈[5.92°, 49.15°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.799, 0.956] | 0.963 | 0.038 | 0.000 | 0.0408 |
| [0.968, 1.138] | 0.962 | 0.039 | 0.000 | 0.0272 |
| [1.150, 1.272] | 0.946 | 0.056 | 0.000 | 0.0215 |

结论：m 由 0.799 增至 1.272 时，圆度由 0.963 降低至 0.946，纹波由 0.038 变为 0.056。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm5Alt1.4.csv（数据文件 L3Chm5Alt17.csv）

![L3Chm5Alt17 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm5Alt17.png)

- CHMPWM｜L3｜N=3｜K=5｜s₀=1｜表外解。
- 目标：CHM J_q，q=2.001，n≤801。
- 有解域 m∈[0.811, 1.220]（410 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.13°。主段 m∈[0.845, 1.200]，Ne=4，α∈[12.30°, 48.72°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.811, 0.936] | 0.951 | 0.050 | 0.000 | 0.0414 |
| [0.947, 1.094] | 0.924 | 0.079 | 0.000 | 0.0331 |
| [1.104, 1.220] | 0.947 | 0.055 | 0.000 | 0.0180 |

结论：m 由 0.811 增至 1.220 时，圆度由 0.951 基本不变至 0.947，纹波由 0.050 变为 0.055。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---
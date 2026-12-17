# L2Chm7 开关角策略逐表分析

族 `L2Chm7`（电平 L2，CHMPWM，角数 N=3，脉冲数 K=7）共 16 条分支：复现 5 条，表外 11 条。

族的定义为相同电平、相同方法（SHE/CHM）与相同开关角数。每条分支仅在其真实有解 m 区间内分析，不外延拓；不连续处按段记录。分段明细见 `../analysis/analysis_segments.csv`，逐点磁链与谐波指标见 `../analysis/analysis_flux.csv`，均以 `file` 列关联 `../index.csv`。

## 族内开关角表对照

下表按文件名顺序列出本族各分支的关键量。同名族内不同后缀对应方程的不同解分支，其角度初值、有解区间与分段结构由此表客观呈现。

| 开关角表 | 类别 | s₀ | 有解 m 区间 | 点数 | 段数 | Ne 范围 | 圆度中位 | WTHD 中位 |
|---|---|---:|---|---:|---:|---|---:|---:|
| `L2Chm7Alt1.csv` | VVVF | 2 | [0.176, 1.231] | 1056 | 3 | 3–4 | 0.923 | 0.1227 |
| `L2Chm7Alt2.csv` | VVVF | 0 | [0.335, 1.269] | 935 | 1 | 4–4 | 0.866 | 0.0991 |
| `L2Chm7Alt3.csv` | VVVF | 0 | [0.060, 1.238] | 1179 | 5 | 2–4 | 0.907 | 0.0737 |
| `L2Chm7Alt4.csv` | VVVF | 0 | [0.022, 1.238] | 1217 | 3 | 3–4 | 0.826 | 0.0893 |
| `L2Chm7Alt5.csv` | VVVF | 2 | [0.021, 1.272] | 1252 | 5 | 0–4 | 0.866 | 0.0578 |
| `L2Chm7Alt3.1.csv` | 衍生 | 0 | [0.022, 1.235] | 1214 | 2 | 3–4 | 0.673 | 0.2095 |
| `L2Chm7Alt4.1.csv` | 衍生 | 2 | [0.022, 1.126] | 1105 | 2 | 3–4 | 0.759 | 0.2387 |
| `L2Chm7Alt2.1.csv` | 衍生 | 0 | [0.335, 1.235] | 901 | 2 | 3–4 | 0.724 | 0.1089 |
| `L2Chm7Alt4.2.csv` | 衍生 | 2 | [0.020, 1.125] | 1106 | 2 | 3–4 | 0.755 | 0.2397 |
| `L2Chm7Alt1.1.csv` | 衍生 | 2 | [0.020, 1.232] | 1213 | 4 | 2–4 | 0.922 | 0.1501 |
| `L2Chm7Alt5.1.csv` | 衍生 | 2 | [0.020, 1.271] | 1252 | 5 | 0–4 | 0.866 | 0.0587 |
| `L2Chm7Alt4.3.csv` | 衍生 | 0 | [0.020, 1.238] | 1219 | 3 | 3–4 | 0.826 | 0.0894 |
| `L2Chm7Alt3.2.csv` | 衍生 | 0 | [0.020, 1.235] | 1216 | 2 | 3–4 | 0.673 | 0.2101 |
| `L2Chm7Alt3.3.csv` | 衍生 | 0 | [0.020, 1.242] | 1223 | 5 | 2–4 | 0.908 | 0.0758 |
| `L2Chm7Alt2.2.csv` | 衍生 | 0 | [0.335, 1.236] | 902 | 2 | 3–4 | 0.724 | 0.1087 |
| `L2Chm7Alt2.3.csv` | 衍生 | 0 | [0.335, 1.272] | 938 | 3 | 2–4 | 0.870 | 0.0931 |

---

### L2Chm7Alt1.csv

![L2Chm7Alt1 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm7Alt1.png)

（同图另存于 [`figs_vvvf/L2Chm7Alt1.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm7Alt1.png)）

- CHMPWM｜L2｜N=3｜K=7｜s₀=2｜L2Chm7Alt1。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.176, 1.231]（1056 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.03°。主段 m∈[0.213, 1.186]，Ne=4，α∈[1.01°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.176, 0.500] | 0.927 | 0.078 | 0.730 | 0.2215 |
| [0.527, 0.906] | 0.917 | 0.087 | 0.405 | 0.1195 |
| [0.933, 1.231] | 0.927 | 0.076 | 0.102 | 0.0336 |

结论：m 由 0.176 增至 1.231 时，圆度由 0.927 基本不变至 0.927，纹波由 0.078 变为 0.076。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm7Alt2.csv

![L2Chm7Alt2 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm7Alt2.png)

（同图另存于 [`figs_vvvf/L2Chm7Alt2.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm7Alt2.png)）

- CHMPWM｜L2｜N=3｜K=7｜s₀=0｜L2Chm7Alt2。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.335, 1.269]（935 点）；来源 global:table。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.49°。主段 m∈[0.335, 1.269]，Ne=4，α∈[1.39°, 51.83°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.335, 0.646] | 0.809 | 0.216 | 0.512 | 0.1750 |
| [0.670, 0.957] | 0.866 | 0.143 | 0.298 | 0.0965 |
| [0.981, 1.269] | 0.907 | 0.097 | 0.074 | 0.0352 |

结论：m 由 0.335 增至 1.269 时，圆度由 0.809 升高至 0.907，纹波由 0.216 变为 0.097。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm7Alt3.csv

![L2Chm7Alt3 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm7Alt3.png)

（同图另存于 [`figs_vvvf/L2Chm7Alt3.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm7Alt3.png)）

- CHMPWM｜L2｜N=3｜K=7｜s₀=0｜L2Chm7Alt3。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.060, 1.238]（1179 点）；来源 global:multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.17°。主段 m∈[0.157, 1.198]，Ne=4，α∈[1.00°, 88.26°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.060, 0.422] | 0.910 | 0.095 | 0.822 | 0.1251 |
| [0.452, 0.875] | 0.908 | 0.097 | 0.466 | 0.0721 |
| [0.905, 1.238] | 0.906 | 0.099 | 0.112 | 0.0304 |

结论：m 由 0.060 增至 1.238 时，圆度由 0.910 基本不变至 0.906，纹波由 0.095 变为 0.099。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm7Alt4.csv

![L2Chm7Alt4 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm7Alt4.png)

（同图另存于 [`figs_vvvf/L2Chm7Alt4.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm7Alt4.png)）

- CHMPWM｜L2｜N=3｜K=7｜s₀=0｜L2Chm7Alt4。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.022, 1.238]（1217 点）；来源 global:multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.05°。主段 m∈[0.045, 1.194]，Ne=4，α∈[10.59°, 59.42°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.396] | 0.777 | 0.239 | 0.841 | 0.1331 |
| [0.427, 0.863] | 0.830 | 0.177 | 0.466 | 0.0877 |
| [0.895, 1.238] | 0.883 | 0.122 | 0.118 | 0.0430 |

结论：m 由 0.022 增至 1.238 时，圆度由 0.777 升高至 0.883，纹波由 0.239 变为 0.122。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm7Alt5.csv

![L2Chm7Alt5 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm7Alt5.png)

（同图另存于 [`figs_vvvf/L2Chm7Alt5.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm7Alt5.png)）

- CHMPWM｜L2｜N=3｜K=7｜s₀=2｜L2Chm7Alt5。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.021, 1.272]（1252 点）；来源 global:table。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.33°。主段 m∈[0.069, 1.136]，Ne=4，α∈[60.64°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.021, 0.438] | 0.867 | 0.147 | 0.835 | 0.0899 |
| [0.470, 0.951] | 0.866 | 0.148 | 0.438 | 0.0585 |
| [0.983, 1.272] | 0.866 | 0.147 | 0.090 | 0.0451 |

结论：m 由 0.021 增至 1.272 时，圆度由 0.867 基本不变至 0.866，纹波由 0.147 变为 0.147。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm7Alt3.1.csv（数据文件 L2Chm7Alt6.csv）

![L2Chm7Alt6 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm7Alt6.png)

- CHMPWM｜L2｜N=3｜K=7｜s₀=0｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.022, 1.235]（1214 点）；来源 global:multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.03°。主段 m∈[0.022, 1.193]，Ne=4，α∈[10.15°, 76.86°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.426] | 0.297 | 0.975 | 0.000 | 1.5917 |
| [0.457, 0.861] | 0.640 | 0.414 | 0.000 | 0.2203 |
| [0.892, 1.235] | 0.840 | 0.171 | 0.000 | 0.0616 |

结论：m 由 0.022 增至 1.235 时，圆度由 0.297 升高至 0.840，纹波由 0.975 变为 0.171。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm7Alt4.1.csv（数据文件 L2Chm7Alt7.csv）

![L2Chm7Alt7 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm7Alt7.png)

- CHMPWM｜L2｜N=3｜K=7｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.022, 1.126]（1105 点）；来源 global:multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.03°。主段 m∈[0.022, 1.075]，Ne=4，α∈[22.29°, 88.98°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.390] | 0.328 | 0.944 | 0.000 | 1.6743 |
| [0.418, 0.786] | 0.744 | 0.299 | 0.000 | 0.2503 |
| [0.814, 1.126] | 0.867 | 0.146 | 0.000 | 0.0825 |

结论：m 由 0.022 增至 1.126 时，圆度由 0.328 升高至 0.867，纹波由 0.944 变为 0.146。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm7Alt2.1.csv（数据文件 L2Chm7Alt8.csv）

![L2Chm7Alt8 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm7Alt8.png)

- CHMPWM｜L2｜N=3｜K=7｜s₀=0｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.335, 1.235]（901 点）；来源 global:multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.08°。主段 m∈[0.335, 1.199]，Ne=4，α∈[6.83°, 51.84°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.335, 0.635] | 0.711 | 0.349 | 0.405 | 0.1781 |
| [0.658, 0.958] | 0.735 | 0.307 | 0.059 | 0.1085 |
| [0.981, 1.235] | 0.861 | 0.150 | 0.000 | 0.0458 |

结论：m 由 0.335 增至 1.235 时，圆度由 0.711 升高至 0.861，纹波由 0.349 变为 0.150。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm7Alt4.2.csv（数据文件 L2Chm7Alt9.csv）

![L2Chm7Alt9 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm7Alt9.png)

- CHMPWM｜L2｜N=3｜K=7｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 1.125]（1106 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.03°。主段 m∈[0.020, 1.075]，Ne=4，α∈[22.29°, 88.98°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.388] | 0.329 | 0.942 | 0.000 | 1.7547 |
| [0.416, 0.785] | 0.742 | 0.302 | 0.000 | 0.2512 |
| [0.813, 1.125] | 0.867 | 0.146 | 0.000 | 0.0827 |

结论：m 由 0.020 增至 1.125 时，圆度由 0.329 升高至 0.867，纹波由 0.942 变为 0.146。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm7Alt1.1.csv（数据文件 L2Chm7Alt10.csv）

![L2Chm7Alt10 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm7Alt10.png)

- CHMPWM｜L2｜N=3｜K=7｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 1.232]（1213 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.03°。主段 m∈[0.213, 1.186]，Ne=4，α∈[1.01°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.361] | 0.920 | 0.087 | 0.844 | 0.2589 |
| [0.392, 0.828] | 0.920 | 0.083 | 0.492 | 0.1465 |
| [0.859, 1.232] | 0.926 | 0.077 | 0.127 | 0.0406 |

结论：m 由 0.020 增至 1.232 时，圆度由 0.920 基本不变至 0.926，纹波由 0.087 变为 0.077。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm7Alt5.1.csv（数据文件 L2Chm7Alt11.csv）

![L2Chm7Alt11 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm7Alt11.png)

- CHMPWM｜L2｜N=3｜K=7｜s₀=2｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 1.271]（1252 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.33°。主段 m∈[0.069, 1.136]，Ne=4，α∈[60.64°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.437] | 0.867 | 0.147 | 0.835 | 0.0900 |
| [0.469, 0.950] | 0.866 | 0.148 | 0.438 | 0.0586 |
| [0.982, 1.271] | 0.866 | 0.147 | 0.095 | 0.0450 |

结论：m 由 0.020 增至 1.271 时，圆度由 0.867 基本不变至 0.866，纹波由 0.147 变为 0.147。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm7Alt4.3.csv（数据文件 L2Chm7Alt12.csv）

![L2Chm7Alt12 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm7Alt12.png)

- CHMPWM｜L2｜N=3｜K=7｜s₀=0｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 1.238]（1219 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.05°。主段 m∈[0.045, 1.194]，Ne=4，α∈[10.59°, 59.42°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.394] | 0.773 | 0.245 | 0.843 | 0.1333 |
| [0.426, 0.863] | 0.830 | 0.177 | 0.466 | 0.0878 |
| [0.894, 1.238] | 0.883 | 0.122 | 0.118 | 0.0431 |

结论：m 由 0.020 增至 1.238 时，圆度由 0.773 升高至 0.883，纹波由 0.245 变为 0.122。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm7Alt3.2.csv（数据文件 L2Chm7Alt13.csv）

![L2Chm7Alt13 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm7Alt13.png)

- CHMPWM｜L2｜N=3｜K=7｜s₀=0｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 1.235]（1216 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.03°。主段 m∈[0.020, 1.193]，Ne=4，α∈[10.15°, 76.89°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.425] | 0.300 | 0.970 | 0.000 | 1.6703 |
| [0.456, 0.861] | 0.639 | 0.416 | 0.000 | 0.2208 |
| [0.892, 1.235] | 0.840 | 0.171 | 0.000 | 0.0617 |

结论：m 由 0.020 增至 1.235 时，圆度由 0.300 升高至 0.840，纹波由 0.970 变为 0.171。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm7Alt3.3.csv（数据文件 L2Chm7Alt14.csv）

![L2Chm7Alt14 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm7Alt14.png)

- CHMPWM｜L2｜N=3｜K=7｜s₀=0｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.020, 1.242]（1223 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.19°。主段 m∈[0.157, 1.198]，Ne=4，α∈[1.00°, 88.26°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.364] | 0.906 | 0.100 | 0.859 | 0.1308 |
| [0.396, 0.866] | 0.910 | 0.095 | 0.490 | 0.0759 |
| [0.897, 1.242] | 0.906 | 0.099 | 0.107 | 0.0305 |

结论：m 由 0.020 增至 1.242 时，圆度由 0.906 基本不变至 0.906，纹波由 0.100 变为 0.099。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm7Alt2.2.csv（数据文件 L2Chm7Alt15.csv）

![L2Chm7Alt15 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm7Alt15.png)

- CHMPWM｜L2｜N=3｜K=7｜s₀=0｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.335, 1.236]（902 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.08°。主段 m∈[0.335, 1.199]，Ne=4，α∈[6.83°, 51.84°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.335, 0.635] | 0.711 | 0.349 | 0.406 | 0.1781 |
| [0.658, 0.958] | 0.735 | 0.307 | 0.059 | 0.1084 |
| [0.981, 1.236] | 0.861 | 0.149 | 0.000 | 0.0457 |

结论：m 由 0.335 增至 1.236 时，圆度由 0.711 升高至 0.861，纹波由 0.349 变为 0.149。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm7Alt2.3.csv（数据文件 L2Chm7Alt16.csv）

![L2Chm7Alt16 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm7Alt16.png)

- CHMPWM｜L2｜N=3｜K=7｜s₀=0｜表外解。
- 目标：CHM J_q，q=2.0，n≤801。
- 有解域 m∈[0.335, 1.272]（938 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.55°。主段 m∈[0.335, 1.270]，Ne=4，α∈[1.21°, 51.83°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.335, 0.647] | 0.808 | 0.216 | 0.511 | 0.1748 |
| [0.671, 0.983] | 0.868 | 0.141 | 0.290 | 0.0934 |
| [1.007, 1.272] | 0.904 | 0.101 | 0.053 | 0.0348 |

结论：m 由 0.335 增至 1.272 时，圆度由 0.808 升高至 0.904，纹波由 0.216 变为 0.101。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---
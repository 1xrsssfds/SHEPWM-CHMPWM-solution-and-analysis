# L2She15 开关角策略逐表分析

族 `L2She15`（电平 L2，SHEPWM，角数 N=7，脉冲数 K=15）共 8 条分支：复现 4 条，表外 4 条。

族的定义为相同电平、相同方法（SHE/CHM）与相同开关角数。每条分支仅在其真实有解 m 区间内分析，不外延拓；不连续处按段记录。分段明细见 `../analysis/analysis_segments.csv`，逐点磁链与谐波指标见 `../analysis/analysis_flux.csv`，均以 `file` 列关联 `../index.csv`。

## 族内开关角表对照

下表按文件名顺序列出本族各分支的关键量。同名族内不同后缀对应方程的不同解分支，其角度初值、有解区间与分段结构由此表客观呈现。

| 开关角表 | 类别 | s₀ | 有解 m 区间 | 点数 | 段数 | Ne 范围 | 圆度中位 | WTHD 中位 |
|---|---|---:|---|---:|---:|---|---:|---:|
| `L2She15Default.csv` | VVVF | 0 | [0.020, 1.158] | 1139 | 7 | 4–8 | 0.935 | 0.0444 |
| `L2She15Alt1.csv` | VVVF | 0 | [0.020, 1.163] | 1144 | 4 | 6–8 | 0.920 | 0.0467 |
| `L2She15Alt2.csv` | VVVF | 0 | [0.022, 1.159] | 1138 | 5 | 6–8 | 0.909 | 0.0444 |
| `L2She15Alt3.csv` | VVVF | 0 | [0.021, 1.162] | 1142 | 5 | 5–8 | 0.908 | 0.0498 |
| `L2She15Alt3.1.csv` | 衍生 | 0 | [0.020, 1.163] | 1144 | 5 | 5–8 | 0.908 | 0.0511 |
| `L2She15Alt1.1.csv` | 衍生 | 0 | [0.020, 1.163] | 1144 | 4 | 6–8 | 0.920 | 0.0467 |
| `L2She15Default.1.csv` | 衍生 | 0 | [0.020, 1.158] | 1139 | 7 | 4–8 | 0.935 | 0.0444 |
| `L2She15Alt2.1.csv` | 衍生 | 0 | [0.020, 1.158] | 1139 | 5 | 6–8 | 0.909 | 0.0444 |

---

### L2She15Default.csv

![L2She15Default 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She15Default.png)

（同图另存于 [`figs_vvvf/L2She15Default.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She15Default.png)）

- SHEPWM｜L2｜N=7｜K=15｜s₀=0｜L2She15Default。
- 方程：b₁=m，消去 {5;7;11;13;17;19}。
- 有解域 m∈[0.020, 1.158]（1139 点）；来源 global:table。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.58°。主段 m∈[0.303, 1.100]，Ne=8，α∈[1.46°, 88.30°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.302] | 0.912 | 0.092 | 0.866 | 0.0657 |
| [0.303, 0.749] | 0.935 | 0.066 | 0.575 | 0.0445 |
| [0.778, 1.158] | 0.936 | 0.066 | 0.180 | 0.0197 |

结论：m 由 0.020 增至 1.158 时，圆度由 0.912 升高至 0.936，纹波由 0.092 变为 0.066。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She15Alt1.csv

![L2She15Alt1 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She15Alt1.png)

（同图另存于 [`figs_vvvf/L2She15Alt1.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She15Alt1.png)）

- SHEPWM｜L2｜N=7｜K=15｜s₀=0｜L2She15Alt1。
- 方程：b₁=m，消去 {5;7;11;13;17;19}。
- 有解域 m∈[0.020, 1.163]（1144 点）；来源 global:table。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 2.17°。主段 m∈[0.168, 1.106]，Ne=8，α∈[1.00°, 74.01°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.342] | 0.908 | 0.094 | 0.855 | 0.0669 |
| [0.371, 0.782] | 0.923 | 0.079 | 0.496 | 0.0461 |
| [0.811, 1.163] | 0.921 | 0.082 | 0.105 | 0.0254 |

结论：m 由 0.020 增至 1.163 时，圆度由 0.908 升高至 0.921，纹波由 0.094 变为 0.082。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She15Alt2.csv

![L2She15Alt2 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She15Alt2.png)

（同图另存于 [`figs_vvvf/L2She15Alt2.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She15Alt2.png)）

- SHEPWM｜L2｜N=7｜K=15｜s₀=0｜L2She15Alt2。
- 方程：b₁=m，消去 {5;7;11;13;17;19}。
- 有解域 m∈[0.022, 1.159]（1138 点）；来源 global:multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.84°。主段 m∈[0.347, 1.100]，Ne=8，α∈[6.49°, 88.07°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.347] | 0.889 | 0.116 | 0.819 | 0.0642 |
| [0.371, 0.809] | 0.909 | 0.094 | 0.456 | 0.0435 |
| [0.838, 1.159] | 0.921 | 0.082 | 0.112 | 0.0212 |

结论：m 由 0.022 增至 1.159 时，圆度由 0.889 升高至 0.921，纹波由 0.116 变为 0.082。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She15Alt3.csv

![L2She15Alt3 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She15Alt3.png)

（同图另存于 [`figs_vvvf/L2She15Alt3.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She15Alt3.png)）

- SHEPWM｜L2｜N=7｜K=15｜s₀=0｜L2She15Alt3。
- 方程：b₁=m，消去 {5;7;11;13;17;19}。
- 有解域 m∈[0.021, 1.162]（1142 点）；来源 global:table。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 1.15°。主段 m∈[0.109, 1.106]，Ne=8，α∈[7.01°, 59.29°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.021, 0.342] | 0.896 | 0.107 | 0.857 | 0.0682 |
| [0.372, 0.781] | 0.909 | 0.094 | 0.463 | 0.0493 |
| [0.810, 1.162] | 0.909 | 0.095 | 0.058 | 0.0289 |

结论：m 由 0.021 增至 1.162 时，圆度由 0.896 升高至 0.909，纹波由 0.107 变为 0.095。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She15Alt3.1.csv（数据文件 L2She15Alt4.csv）

![L2She15Alt4 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She15Alt4.png)

- SHEPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19}。
- 有解域 m∈[0.020, 1.163]（1144 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 1.85°。主段 m∈[0.109, 1.106]，Ne=8，α∈[7.01°, 59.29°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.283] | 0.894 | 0.109 | 0.884 | 0.0696 |
| [0.313, 0.752] | 0.910 | 0.093 | 0.507 | 0.0512 |
| [0.782, 1.163] | 0.909 | 0.095 | 0.070 | 0.0295 |

结论：m 由 0.020 增至 1.163 时，圆度由 0.894 升高至 0.909，纹波由 0.109 变为 0.095。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She15Alt1.1.csv（数据文件 L2She15Alt5.csv）

![L2She15Alt5 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She15Alt5.png)

- SHEPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19}。
- 有解域 m∈[0.020, 1.163]（1144 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 2.17°。主段 m∈[0.168, 1.106]，Ne=8，α∈[1.00°, 74.01°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.342] | 0.908 | 0.094 | 0.855 | 0.0669 |
| [0.371, 0.782] | 0.923 | 0.079 | 0.496 | 0.0461 |
| [0.811, 1.163] | 0.921 | 0.082 | 0.105 | 0.0254 |

结论：m 由 0.020 增至 1.163 时，圆度由 0.908 升高至 0.921，纹波由 0.094 变为 0.082。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She15Default.1.csv（数据文件 L2She15Alt6.csv）

![L2She15Alt6 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She15Alt6.png)

- SHEPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19}。
- 有解域 m∈[0.020, 1.158]（1139 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.58°。主段 m∈[0.303, 1.100]，Ne=8，α∈[1.46°, 88.30°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.302] | 0.912 | 0.092 | 0.866 | 0.0657 |
| [0.303, 0.749] | 0.935 | 0.066 | 0.575 | 0.0445 |
| [0.778, 1.158] | 0.936 | 0.066 | 0.180 | 0.0197 |

结论：m 由 0.020 增至 1.158 时，圆度由 0.912 升高至 0.936，纹波由 0.092 变为 0.066。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She15Alt2.1.csv（数据文件 L2She15Alt7.csv）

![L2She15Alt7 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She15Alt7.png)

- SHEPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 方程：b₁=m，消去 {5;7;11;13;17;19}。
- 有解域 m∈[0.020, 1.158]（1139 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.57°。主段 m∈[0.347, 1.100]，Ne=8，α∈[6.49°, 88.07°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.347] | 0.889 | 0.117 | 0.820 | 0.0643 |
| [0.370, 0.807] | 0.909 | 0.094 | 0.457 | 0.0436 |
| [0.837, 1.158] | 0.921 | 0.082 | 0.113 | 0.0214 |

结论：m 由 0.020 增至 1.158 时，圆度由 0.889 升高至 0.921，纹波由 0.117 变为 0.082。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---
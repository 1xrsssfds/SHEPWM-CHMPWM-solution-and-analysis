# L2She7 开关角策略逐表分析

族 `L2She7`（电平 L2，SHEPWM，角数 N=3，脉冲数 K=7）共 6 条分支：复现 2 条，表外 4 条。

族的定义为相同电平、相同方法（SHE/CHM）与相同开关角数。每条分支仅在其真实有解 m 区间内分析，不外延拓；不连续处按段记录。分段明细见 `../analysis/analysis_segments.csv`，逐点磁链与谐波指标见 `../analysis/analysis_flux.csv`，均以 `file` 列关联 `../index.csv`。

## 族内开关角表对照

下表按文件名顺序列出本族各分支的关键量。同名族内不同后缀对应方程的不同解分支，其角度初值、有解区间与分段结构由此表客观呈现。

| 开关角表 | 类别 | s₀ | 有解 m 区间 | 点数 | 段数 | Ne 范围 | 圆度中位 | WTHD 中位 |
|---|---|---:|---|---:|---:|---|---:|---:|
| `L2She7Default.csv` | VVVF | 0 | [0.022, 1.166] | 1145 | 3 | 2–4 | 0.886 | 0.0868 |
| `L2She7Alt1.csv` | VVVF | 0 | [0.022, 1.187] | 1166 | 2 | 3–4 | 0.812 | 0.1035 |
| `L2She7Alt1.1.csv` | 衍生 | 2 | [1.167, 1.188] | 22 | 2 | 3–4 | 0.905 | 0.0231 |
| `L2She7Alt1.2.csv` | 衍生 | 2 | [1.167, 1.188] | 22 | 2 | 3–4 | 0.905 | 0.0231 |
| `L2She7Alt1.3.csv` | 衍生 | 0 | [0.020, 1.187] | 1168 | 2 | 3–4 | 0.811 | 0.1036 |
| `L2She7Default.1.csv` | 衍生 | 0 | [0.020, 1.166] | 1147 | 3 | 2–4 | 0.885 | 0.0888 |

---

### L2She7Default.csv

![L2She7Default 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She7Default.png)

（同图另存于 [`figs_vvvf/L2She7Default.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She7Default.png)）

- SHEPWM｜L2｜N=3｜K=7｜s₀=0｜L2She7Default。
- 方程：b₁=m，消去 {5;7}。
- 有解域 m∈[0.022, 1.166]（1145 点）；来源 global:multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.70°。主段 m∈[0.110, 1.166]，Ne=4，α∈[1.01°, 88.95°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.344] | 0.874 | 0.132 | 0.867 | 0.1324 |
| [0.374, 0.755] | 0.885 | 0.120 | 0.542 | 0.0852 |
| [0.784, 1.166] | 0.888 | 0.117 | 0.207 | 0.0407 |

结论：m 由 0.022 增至 1.166 时，圆度由 0.874 升高至 0.888，纹波由 0.132 变为 0.117。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She7Alt1.csv

![L2She7Alt1 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She7Alt1.png)

（同图另存于 [`figs_vvvf/L2She7Alt1.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2She7Alt1.png)）

- SHEPWM｜L2｜N=3｜K=7｜s₀=0｜L2She7Alt1。
- 方程：b₁=m，消去 {5;7}。
- 有解域 m∈[0.022, 1.187]（1166 点）；来源 global:multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 1.11°。主段 m∈[0.045, 1.187]，Ne=4，α∈[4.17°, 59.41°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.350] | 0.807 | 0.197 | 0.851 | 0.1381 |
| [0.380, 0.768] | 0.812 | 0.198 | 0.463 | 0.1035 |
| [0.798, 1.187] | 0.828 | 0.188 | 0.059 | 0.0612 |

结论：m 由 0.022 增至 1.187 时，圆度由 0.807 升高至 0.828，纹波由 0.197 变为 0.188。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She7Alt1.1.csv（数据文件 L2She7Alt2.csv）

![L2She7Alt2 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She7Alt2.png)

- SHEPWM｜L2｜N=3｜K=7｜s₀=2｜表外解。
- 方程：b₁=m，消去 {5;7}。
- 有解域 m∈[1.167, 1.188]（22 点）；来源 global:alt-elim。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 2.74°。主段 m∈[1.176, 1.188]，Ne=3，α∈[11.10°, 89.96°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.167, 1.174] | 0.920 | 0.084 | 0.043 | 0.0211 |
| [1.175, 1.181] | 0.907 | 0.098 | 0.028 | 0.0223 |
| [1.182, 1.188] | 0.893 | 0.113 | 0.010 | 0.0282 |

结论：m 由 1.167 增至 1.188 时，圆度由 0.920 降低至 0.893，纹波由 0.084 变为 0.113。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She7Alt1.2.csv（数据文件 L2She7Alt3.csv）

![L2She7Alt3 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She7Alt3.png)

- SHEPWM｜L2｜N=3｜K=7｜s₀=2｜表外解。
- 方程：b₁=m，消去 {5;7}。
- 有解域 m∈[1.167, 1.188]（22 点）；来源 global:alt-elim。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 2.74°。主段 m∈[1.176, 1.188]，Ne=3，α∈[11.10°, 89.96°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.167, 1.174] | 0.920 | 0.084 | 0.043 | 0.0211 |
| [1.175, 1.181] | 0.907 | 0.098 | 0.028 | 0.0223 |
| [1.182, 1.188] | 0.893 | 0.113 | 0.010 | 0.0282 |

结论：m 由 1.167 增至 1.188 时，圆度由 0.920 降低至 0.893，纹波由 0.084 变为 0.113。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She7Alt1.3.csv（数据文件 L2She7Alt4.csv）

![L2She7Alt4 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She7Alt4.png)

- SHEPWM｜L2｜N=3｜K=7｜s₀=0｜表外解。
- 方程：b₁=m，消去 {5;7}。
- 有解域 m∈[0.020, 1.187]（1168 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 1.11°。主段 m∈[0.045, 1.187]，Ne=4，α∈[4.17°, 59.41°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.349] | 0.805 | 0.199 | 0.852 | 0.1383 |
| [0.379, 0.768] | 0.812 | 0.198 | 0.465 | 0.1035 |
| [0.798, 1.187] | 0.828 | 0.188 | 0.059 | 0.0612 |

结论：m 由 0.020 增至 1.187 时，圆度由 0.805 升高至 0.828，纹波由 0.199 变为 0.188。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2She7Default.1.csv（数据文件 L2She7Alt5.csv）

![L2She7Alt5 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2She7Alt5.png)

- SHEPWM｜L2｜N=3｜K=7｜s₀=0｜表外解。
- 方程：b₁=m，消去 {5;7}。
- 有解域 m∈[0.020, 1.166]（1147 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.70°。主段 m∈[0.110, 1.166]，Ne=4，α∈[1.01°, 88.95°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.313] | 0.874 | 0.132 | 0.880 | 0.1344 |
| [0.343, 0.754] | 0.884 | 0.121 | 0.556 | 0.0871 |
| [0.784, 1.166] | 0.888 | 0.117 | 0.208 | 0.0407 |

结论：m 由 0.020 增至 1.166 时，圆度由 0.874 升高至 0.888，纹波由 0.132 变为 0.117。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---
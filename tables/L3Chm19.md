# L3Chm19 开关角策略逐表分析

族 `L3Chm19`（电平 L3，CHMPWM，角数 N=10，脉冲数 K=19）共 84 条分支：复现 36 条，表外 48 条。

族的定义为相同电平、相同方法（SHE/CHM）与相同开关角数。每条分支仅在其真实有解 m 区间内分析，不外延拓；不连续处按段记录。分段明细见 `../analysis/analysis_segments.csv`，逐点磁链与谐波指标见 `../analysis/analysis_flux.csv`，均以 `file` 列关联 `../index.csv`。

## 族内开关角表对照

下表按文件名顺序列出本族各分支的关键量。同名族内不同后缀对应方程的不同解分支，其角度初值、有解区间与分段结构由此表客观呈现。

| 开关角表 | 类别 | s₀ | 有解 m 区间 | 点数 | 段数 | Ne 范围 | 圆度中位 | WTHD 中位 |
|---|---|---:|---|---:|---:|---|---:|---:|
| `L3Chm19Default.csv` | VVVF | 1 | [1.146, 1.186] | 41 | 3 | 9–11 | 0.985 | 0.0040 |
| `L3Chm19Alt1.csv` | VVVF | 1 | [0.482, 0.608] | 126 | 5 | 10–11 | 0.968 | 0.0146 |
| `L3Chm19Alt2.csv` | VVVF | 1 | [0.661, 0.721] | 61 | 1 | 11–11 | 0.975 | 0.0099 |
| `L3Chm19Alt3.csv` | VVVF | 1 | [0.662, 0.721] | 60 | 1 | 11–11 | 0.975 | 0.0099 |
| `L3Chm19Alt4.csv` | VVVF | 1 | [1.006, 1.177] | 172 | 5 | 9–11 | 0.983 | 0.0061 |
| `L3Chm19Alt5.csv` | VVVF | 1 | [0.841, 1.172] | 332 | 3 | 9–11 | 0.980 | 0.0086 |
| `L3Chm19Alt6.csv` | VVVF | 1 | [0.625, 1.167] | 539 | 11 | 10–11 | 0.974 | 0.0094 |
| `L3Chm19Alt7.csv` | VVVF | 1 | [0.910, 1.166] | 257 | 5 | 8–11 | 0.980 | 0.0062 |
| `L3Chm19Alt8.csv` | VVVF | 1 | [0.672, 1.168] | 496 | 5 | 8–11 | 0.977 | 0.0081 |
| `L3Chm19Alt9.csv` | VVVF | 1 | [0.022, 0.590] | 567 | 13 | 6–11 | 0.934 | 0.0350 |
| `L3Chm19Alt10.csv` | VVVF | 1 | [0.022, 0.857] | 836 | 7 | 6–11 | 0.946 | 0.0239 |
| `L3Chm19Alt11.csv` | VVVF | 1 | [0.691, 0.942] | 252 | 2 | 10–11 | 0.975 | 0.0081 |
| `L3Chm19Alt12.csv` | VVVF | 1 | [0.022, 0.605] | 584 | 28 | 6–11 | 0.933 | 0.0441 |
| `L3Chm19Alt13.csv` | VVVF | 1 | [0.022, 0.567] | 546 | 11 | 6–11 | 0.948 | 0.0392 |
| `L3Chm19Alt14.csv` | VVVF | 1 | [0.021, 1.167] | 1147 | 14 | 6–11 | 0.953 | 0.0178 |
| `L3Chm19Alt15.csv` | VVVF | 1 | [0.022, 0.604] | 583 | 6 | 6–11 | 0.953 | 0.0344 |
| `L3Chm19Alt16.csv` | VVVF | 1 | [0.606, 0.660] | 55 | 3 | 10–11 | 0.971 | 0.0077 |
| `L3Chm19Alt17.csv` | VVVF | 1 | [0.021, 0.598] | 577 | 10 | 6–11 | 0.940 | 0.0346 |
| `L3Chm19Alt19.csv` | VVVF | 1 | [0.024, 0.634] | 478 | 18 | 5–11 | 0.960 | 0.0467 |
| `L3Chm19Alt20.csv` | VVVF | 1 | [0.101, 0.647] | 532 | 9 | 8–11 | 0.959 | 0.0265 |
| `L3Chm19Alt21.csv` | VVVF | 1 | [0.063, 0.647] | 562 | 6 | 8–11 | 0.962 | 0.0345 |
| `L3Chm19Alt22.csv` | VVVF | 1 | [0.023, 0.591] | 569 | 8 | 6–11 | 0.955 | 0.0302 |
| `L3Chm19Alt23.csv` | VVVF | 1 | [0.022, 0.668] | 646 | 12 | 6–11 | 0.953 | 0.0204 |
| `L3Chm19Alt24.csv` | VVVF | 1 | [0.023, 0.649] | 627 | 8 | 6–11 | 0.947 | 0.0244 |
| `L3Chm19Alt25.csv` | VVVF | 1 | [0.020, 0.588] | 569 | 17 | 6–11 | 0.937 | 0.0298 |
| `L3Chm19Alt13.1.csv` | 衍生 | 1 | [0.021, 1.168] | 1148 | 17 | 6–11 | 0.957 | 0.0121 |
| `L3Chm19Alt7.1.csv` | 衍生 | 1 | [0.140, 0.979] | 743 | 4 | 9–11 | 0.906 | 0.0321 |
| `L3Chm19Alt12.1.csv` | 衍生 | 1 | [0.025, 0.612] | 587 | 14 | 5–11 | 0.910 | 0.0424 |
| `L3Chm19Alt16.1.csv` | 衍生 | 1 | [0.022, 0.593] | 572 | 8 | 6–11 | 0.949 | 0.0346 |
| `L3Chm19Alt6.1.csv` | 衍生 | 1 | [0.633, 1.166] | 534 | 4 | 9–11 | 0.976 | 0.0085 |
| `L3Chm19Alt1.1.csv` | 衍生 | 1 | [0.127, 0.600] | 473 | 18 | 10–11 | 0.956 | 0.0432 |
| `L3Chm19Alt2.1.csv` | 衍生 | 1 | [0.775, 1.172] | 392 | 9 | 10–11 | 0.979 | 0.0133 |
| `L3Chm19Alt15.1.csv` | 复现分支 | 1 | [0.776, 1.162] | 387 | 5 | 9–11 | 0.977 | 0.0099 |
| `L3Chm19Alt7.2.csv` | 衍生 | 1 | [0.711, 1.096] | 386 | 1 | 10–10 | 0.973 | 0.0089 |
| `L3Chm19Alt16.2.csv` | 衍生 | 1 | [0.235, 0.599] | 365 | 2 | 10–11 | 0.945 | 0.0251 |
| `L3Chm19Alt12.2.csv` | 复现分支 | 1 | [0.564, 0.928] | 362 | 10 | 9–11 | 0.963 | 0.0105 |
| `L3Chm19Alt11.1.csv` | 复现分支 | 1 | [0.792, 1.140] | 349 | 5 | 7–11 | 0.974 | 0.0082 |
| `L3Chm19Alt21.1.csv` | 复现分支 | 1 | [0.846, 1.170] | 325 | 4 | 10–11 | 0.983 | 0.0086 |
| `L3Chm19Alt12.3.csv` | 衍生 | 1 | [0.805, 1.125] | 321 | 5 | 7–11 | 0.976 | 0.0096 |
| `L3Chm19Alt13.2.csv` | 复现分支 | 1 | [0.846, 1.160] | 315 | 5 | 8–11 | 0.980 | 0.0066 |
| `L3Chm19Alt1.2.csv` | 衍生 | 1 | [0.364, 0.613] | 250 | 6 | 10–11 | 0.966 | 0.0181 |
| `L3Chm19Alt5.1.csv` | 复现分支 | 1 | [0.668, 0.899] | 232 | 2 | 10–11 | 0.972 | 0.0115 |
| `L3Chm19Alt17.1.csv` | 衍生 | 1 | [0.067, 0.243] | 176 | 7 | 9–11 | 0.920 | 0.0508 |
| `L3Chm19Alt16.3.csv` | 复现分支 | 1 | [1.000, 1.173] | 174 | 4 | 9–11 | 0.984 | 0.0092 |
| `L3Chm19Alt16.4.csv` | 复现分支 | 1 | [0.451, 0.606] | 156 | 1 | 11–11 | 0.954 | 0.0176 |
| `L3Chm19Default.1.csv` | 衍生 | 1 | [1.057, 1.203] | 147 | 10 | 9–11 | 0.982 | 0.0065 |
| `L3Chm19Alt15.2.csv` | 衍生 | 1 | [0.584, 0.725] | 140 | 3 | 9–11 | 0.973 | 0.0083 |
| `L3Chm19Alt10.1.csv` | 衍生 | 1 | [0.677, 0.779] | 103 | 2 | 10–11 | 0.966 | 0.0104 |
| `L3Chm19Alt16.5.csv` | 衍生 | 1 | [0.613, 0.705] | 93 | 4 | 10–11 | 0.975 | 0.0082 |
| `L3Chm19Alt9.1.csv` | 衍生 | 1 | [0.641, 0.713] | 73 | 3 | 10–11 | 0.964 | 0.0100 |
| `L3Chm19Alt24.1.csv` | 衍生 | 1 | [0.605, 0.669] | 65 | 3 | 9–10 | 0.956 | 0.0120 |
| `L3Chm19Alt9.2.csv` | 衍生 | 1 | [0.533, 0.591] | 55 | 10 | 10–11 | 0.951 | 0.0153 |
| `L3Chm19Alt19.1.csv` | 衍生 | 1 | [0.688, 0.740] | 53 | 1 | 11–11 | 0.964 | 0.0188 |
| `L3Chm19Alt20.1.csv` | 复现分支 | 1 | [0.622, 0.671] | 50 | 3 | 9–10 | 0.969 | 0.0093 |
| `L3Chm19Alt4.1.csv` | 复现分支 | 1 | [1.079, 1.117] | 39 | 1 | 11–11 | 0.983 | 0.0056 |
| `L3Chm19Alt16.6.csv` | 衍生 | 1 | [0.616, 0.638] | 23 | 1 | 11–11 | 0.974 | 0.0074 |
| `L3Chm19Alt16.7.csv` | 复现分支 | 1 | [0.595, 0.610] | 16 | 4 | 9–10 | 0.964 | 0.0094 |
| `L3Chm19Alt1.3.csv` | 衍生 | 1 | [0.482, 0.491] | 10 | 1 | 11–11 | 0.954 | 0.0288 |
| `L3Chm19Alt17.2.csv` | 衍生 | 1 | [0.298, 0.629] | 332 | 2 | 10–11 | 0.936 | 0.0220 |
| `L3Chm19Alt17.3.csv` | 衍生 | 1 | [0.020, 0.494] | 475 | 6 | 6–11 | 0.949 | 0.0437 |
| `L3Chm19Alt14.1.csv` | 衍生 | 1 | [0.137, 0.533] | 397 | 2 | 10–11 | 0.882 | 0.0480 |
| `L3Chm19Alt10.2.csv` | 衍生 | 1 | [0.020, 0.780] | 761 | 8 | 6–11 | 0.929 | 0.0317 |
| `L3Chm19Alt14.2.csv` | 衍生 | 1 | [0.020, 0.494] | 475 | 7 | 6–11 | 0.886 | 0.0409 |
| `L3Chm19Alt10.3.csv` | 衍生 | 1 | [0.020, 0.557] | 538 | 6 | 6–11 | 0.939 | 0.0375 |
| `L3Chm19Alt10.4.csv` | 衍生 | 1 | [0.020, 0.557] | 538 | 6 | 6–11 | 0.921 | 0.0346 |
| `L3Chm19Alt9.3.csv` | 衍生 | 1 | [0.020, 0.599] | 580 | 6 | 6–11 | 0.940 | 0.0327 |
| `L3Chm19Alt23.1.csv` | 衍生 | 1 | [0.020, 0.542] | 523 | 7 | 6–11 | 0.952 | 0.0327 |
| `L3Chm19Alt16.8.csv` | 衍生 | 1 | [0.422, 0.557] | 136 | 1 | 11–11 | 0.941 | 0.0260 |
| `L3Chm19Alt24.2.csv` | 衍生 | 1 | [0.020, 0.593] | 574 | 6 | 6–11 | 0.943 | 0.0388 |
| `L3Chm19Alt13.3.csv` | 衍生 | 1 | [0.020, 0.576] | 557 | 6 | 6–11 | 0.930 | 0.0540 |
| `L3Chm19Alt21.2.csv` | 衍生 | 1 | [0.458, 0.557] | 100 | 3 | 8–10 | 0.925 | 0.0254 |
| `L3Chm19Alt14.3.csv` | 衍生 | 1 | [0.487, 0.833] | 347 | 4 | 9–11 | 0.950 | 0.0150 |
| `L3Chm19Alt20.2.csv` | 衍生 | 1 | [0.476, 0.897] | 422 | 6 | 7–11 | 0.935 | 0.0209 |
| `L3Chm19Alt6.2.csv` | 衍生 | 1 | [0.634, 0.861] | 228 | 2 | 10–11 | 0.962 | 0.0170 |
| `L3Chm19Alt11.2.csv` | 衍生 | 1 | [0.020, 0.891] | 872 | 8 | 6–11 | 0.914 | 0.0345 |
| `L3Chm19Alt14.4.csv` | 衍生 | 1 | [0.623, 0.773] | 151 | 3 | 8–10 | 0.959 | 0.0120 |
| `L3Chm19Alt14.5.csv` | 衍生 | 1 | [0.634, 1.014] | 381 | 1 | 11–11 | 0.957 | 0.0158 |
| `L3Chm19Alt7.3.csv` | 衍生 | 1 | [0.631, 0.978] | 348 | 3 | 9–11 | 0.944 | 0.0202 |
| `L3Chm19Alt14.6.csv` | 衍生 | 1 | [0.020, 1.077] | 1058 | 9 | 6–11 | 0.922 | 0.0291 |
| `L3Chm19Alt14.7.csv` | 衍生 | 1 | [0.634, 1.014] | 381 | 1 | 11–11 | 0.965 | 0.0160 |
| `L3Chm19Alt5.2.csv` | 衍生 | 1 | [0.700, 1.173] | 474 | 4 | 9–11 | 0.976 | 0.0108 |
| `L3Chm19Alt5.3.csv` | 衍生 | 1 | [0.890, 1.157] | 268 | 3 | 9–11 | 0.965 | 0.0131 |
| `L3Chm19Alt8.1.csv` | 衍生 | 1 | [0.670, 1.119] | 450 | 4 | 9–11 | 0.963 | 0.0117 |
| `L3Chm19Alt15.3.csv` | 衍生 | 1 | [1.076, 1.154] | 79 | 2 | 9–10 | 0.974 | 0.0082 |

---

### L3Chm19Default.csv

![L3Chm19Default 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Default.png)

（同图另存于 [`figs_vvvf/L3Chm19Default.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Default.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Default。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[1.146, 1.186]（41 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.12°。主段 m∈[1.146, 1.163]，Ne=11，α∈[7.38°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.146, 1.159] | 0.985 | 0.015 | 0.000 | 0.0044 |
| [1.160, 1.172] | 0.986 | 0.014 | 0.000 | 0.0039 |
| [1.173, 1.186] | 0.985 | 0.015 | 0.000 | 0.0040 |

结论：m 由 1.146 增至 1.186 时，圆度由 0.985 基本不变至 0.985，纹波由 0.015 变为 0.015。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt1.csv

![L3Chm19Alt1 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt1.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt1.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt1.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt1。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.482, 0.608]（126 点）；来源 global:table。
- 分段：5 段（不连续成因 angle_jump+Ne_change×3、angle_jump×1），最大相邻角跃变 0.30°。主段 m∈[0.482, 0.602]，Ne=11，α∈[2.70°, 60.30°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.482, 0.526] | 0.959 | 0.042 | 0.138 | 0.0248 |
| [0.530, 0.574] | 0.968 | 0.032 | 0.079 | 0.0144 |
| [0.578, 0.608] | 0.972 | 0.029 | 0.018 | 0.0080 |

结论：m 由 0.482 增至 0.608 时，圆度由 0.959 升高至 0.972，纹波由 0.042 变为 0.029。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt2.csv

![L3Chm19Alt2 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt2.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt2.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt2.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt2。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.661, 0.721]（61 点）；来源 global:table。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.07°。主段 m∈[0.661, 0.721]，Ne=11，α∈[2.56°, 77.85°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.661, 0.681] | 0.973 | 0.027 | 0.000 | 0.0089 |
| [0.682, 0.701] | 0.975 | 0.025 | 0.000 | 0.0099 |
| [0.702, 0.721] | 0.975 | 0.025 | 0.000 | 0.0112 |

结论：m 由 0.661 增至 0.721 时，圆度由 0.973 基本不变至 0.975，纹波由 0.027 变为 0.025。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt3.csv

![L3Chm19Alt3 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt3.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt3.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt3.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt3。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.662, 0.721]（60 点）；来源 global:table。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.06°。主段 m∈[0.662, 0.721]，Ne=11，α∈[2.56°, 77.85°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.662, 0.681] | 0.973 | 0.027 | 0.000 | 0.0090 |
| [0.683, 0.701] | 0.975 | 0.025 | 0.000 | 0.0100 |
| [0.702, 0.721] | 0.975 | 0.025 | 0.000 | 0.0112 |

结论：m 由 0.662 增至 0.721 时，圆度由 0.973 基本不变至 0.975，纹波由 0.027 变为 0.025。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt4.csv

![L3Chm19Alt4 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt4.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt4.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt4.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt4。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[1.006, 1.177]（172 点）；来源 global:table-rescue。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.24°。主段 m∈[1.009, 1.097]，Ne=10，α∈[1.12°, 88.81°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.006, 1.063] | 0.981 | 0.020 | 0.000 | 0.0084 |
| [1.067, 1.118] | 0.983 | 0.017 | 0.000 | 0.0061 |
| [1.120, 1.177] | 0.984 | 0.016 | 0.000 | 0.0046 |

结论：m 由 1.006 增至 1.177 时，圆度由 0.981 基本不变至 0.984，纹波由 0.020 变为 0.016。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt5.csv

![L3Chm19Alt5 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt5.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt5.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt5.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt5。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.841, 1.172]（332 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.05°。主段 m∈[0.841, 1.124]，Ne=11，α∈[4.79°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.841, 0.959] | 0.976 | 0.025 | 0.000 | 0.0113 |
| [0.968, 1.087] | 0.980 | 0.020 | 0.000 | 0.0084 |
| [1.095, 1.172] | 0.982 | 0.018 | 0.000 | 0.0051 |

结论：m 由 0.841 增至 1.172 时，圆度由 0.976 基本不变至 0.982，纹波由 0.025 变为 0.018。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt6.csv

![L3Chm19Alt6 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt6.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt6.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt6.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt6。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.625, 1.167]（539 点）；来源 global:table。
- 分段：11 段（不连续成因 angle_jump×6、Ne_change×4），最大相邻角跃变 2.81°。主段 m∈[0.961, 1.125]，Ne=11，α∈[10.89°, 88.65°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.625, 0.787] | 0.971 | 0.029 | 0.000 | 0.0094 |
| [0.790, 0.946] | 0.974 | 0.026 | 0.000 | 0.0112 |
| [0.960, 1.167] | 0.982 | 0.018 | 0.000 | 0.0068 |

结论：m 由 0.625 增至 1.167 时，圆度由 0.971 升高至 0.982，纹波由 0.029 变为 0.018。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt7.csv

![L3Chm19Alt7 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt7.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt7.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt7.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt7。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.910, 1.166]（257 点）；来源 global:table。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.04°。主段 m∈[0.979, 1.086]，Ne=11，α∈[11.25°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.910, 0.995] | 0.979 | 0.021 | 0.000 | 0.0079 |
| [1.001, 1.087] | 0.982 | 0.018 | 0.000 | 0.0062 |
| [1.093, 1.166] | 0.979 | 0.021 | 0.000 | 0.0056 |

结论：m 由 0.910 增至 1.166 时，圆度由 0.979 基本不变至 0.979，纹波由 0.021 变为 0.021。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt8.csv

![L3Chm19Alt8 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt8.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt8.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt8.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt8。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.672, 1.168]（496 点）；来源 global:table。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.40°。主段 m∈[0.746, 1.107]，Ne=11，α∈[8.69°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.672, 0.838] | 0.971 | 0.029 | 0.000 | 0.0095 |
| [0.850, 1.041] | 0.978 | 0.022 | 0.000 | 0.0079 |
| [1.053, 1.168] | 0.978 | 0.022 | 0.000 | 0.0058 |

结论：m 由 0.672 增至 1.168 时，圆度由 0.971 基本不变至 0.978，纹波由 0.029 变为 0.022。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt9.csv

![L3Chm19Alt9 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt9.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt9.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt9.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt9。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.022, 0.590]（567 点）；来源 global:table。
- 分段：13 段（不连续成因 Ne_change×8、angle_jump×2、angle_jump+Ne_change×2），最大相邻角跃变 2.66°。主段 m∈[0.155, 0.569]，Ne=11，α∈[16.35°, 73.28°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.152] | 0.918 | 0.084 | 0.871 | 0.0486 |
| [0.154, 0.399] | 0.933 | 0.068 | 0.550 | 0.0350 |
| [0.413, 0.590] | 0.947 | 0.055 | 0.144 | 0.0177 |

结论：m 由 0.022 增至 0.590 时，圆度由 0.918 升高至 0.947，纹波由 0.084 变为 0.055。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt10.csv

![L3Chm19Alt10 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt10.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt10.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt10.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt10。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.022, 0.857]（836 点）；来源 global:table。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.10°。主段 m∈[0.160, 0.779]，Ne=11，α∈[18.50°, 84.22°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.171] | 0.935 | 0.066 | 0.835 | 0.0393 |
| [0.193, 0.535] | 0.946 | 0.056 | 0.396 | 0.0240 |
| [0.557, 0.857] | 0.969 | 0.031 | 0.009 | 0.0095 |

结论：m 由 0.022 增至 0.857 时，圆度由 0.935 升高至 0.969，纹波由 0.066 变为 0.031。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt11.csv

![L3Chm19Alt11 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt11.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt11.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt11.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt11。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.691, 0.942]（252 点）；来源 global:table。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.13°。主段 m∈[0.747, 0.942]，Ne=11，α∈[18.85°, 88.01°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.691, 0.761] | 0.966 | 0.034 | 0.000 | 0.0097 |
| [0.768, 0.851] | 0.975 | 0.026 | 0.000 | 0.0081 |
| [0.858, 0.942] | 0.979 | 0.021 | 0.000 | 0.0074 |

结论：m 由 0.691 增至 0.942 时，圆度由 0.966 升高至 0.979，纹波由 0.034 变为 0.021。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt12.csv

![L3Chm19Alt12 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt12.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt12.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt12.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt12。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.022, 0.605]（584 点）；来源 global:table。
- 分段：28 段（不连续成因 angle_jump×17、angle_jump+Ne_change×6、Ne_change×4），最大相邻角跃变 2.44°。主段 m∈[0.215, 0.587]，Ne=11，α∈[21.36°, 80.24°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.073] | 0.909 | 0.095 | 0.928 | 0.0502 |
| [0.074, 0.261] | 0.926 | 0.076 | 0.762 | 0.0432 |
| [0.276, 0.605] | 0.942 | 0.059 | 0.242 | 0.0220 |

结论：m 由 0.022 增至 0.605 时，圆度由 0.909 升高至 0.942，纹波由 0.095 变为 0.059。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt13.csv

![L3Chm19Alt13 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt13.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt13.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt13.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt13。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.022, 0.567]（546 点）；来源 global:table。
- 分段：11 段（不连续成因 Ne_change×6、angle_jump×4），最大相邻角跃变 1.69°。主段 m∈[0.181, 0.529]，Ne=11，α∈[4.37°, 81.67°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.119] | 0.932 | 0.071 | 0.898 | 0.0523 |
| [0.133, 0.343] | 0.944 | 0.058 | 0.606 | 0.0380 |
| [0.357, 0.567] | 0.952 | 0.049 | 0.206 | 0.0191 |

结论：m 由 0.022 增至 0.567 时，圆度由 0.932 升高至 0.952，纹波由 0.071 变为 0.049。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt14.csv

![L3Chm19Alt14 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt14.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt14.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt14.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt14。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.021, 1.167]（1147 点）；来源 global:table。
- 分段：14 段（不连续成因 Ne_change×7、angle_jump×5、angle_jump+Ne_change×1），最大相邻角跃变 2.32°。主段 m∈[0.112, 1.099]，Ne=11，α∈[6.01°, 88.41°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.021, 0.138] | 0.921 | 0.082 | 0.880 | 0.0436 |
| [0.167, 0.755] | 0.957 | 0.044 | 0.274 | 0.0187 |
| [0.785, 1.167] | 0.977 | 0.023 | 0.000 | 0.0072 |

结论：m 由 0.021 增至 1.167 时，圆度由 0.921 升高至 0.977，纹波由 0.082 变为 0.023。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt15.csv

![L3Chm19Alt15 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt15.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt15.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt15.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt15。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.022, 0.604]（583 点）；来源 global:multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.59°。主段 m∈[0.107, 0.604]，Ne=11，α∈[3.46°, 78.32°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.111] | 0.932 | 0.070 | 0.882 | 0.0478 |
| [0.126, 0.365] | 0.953 | 0.048 | 0.594 | 0.0338 |
| [0.380, 0.604] | 0.958 | 0.043 | 0.186 | 0.0156 |

结论：m 由 0.022 增至 0.604 时，圆度由 0.932 升高至 0.958，纹波由 0.070 变为 0.043。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt16.csv

![L3Chm19Alt16 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt16.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt16.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt16.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt16。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.606, 0.660]（55 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.58°。主段 m∈[0.606, 0.635]，Ne=10，α∈[2.79°, 68.59°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.606, 0.624] | 0.970 | 0.031 | 0.000 | 0.0082 |
| [0.625, 0.643] | 0.973 | 0.028 | 0.000 | 0.0072 |
| [0.644, 0.660] | 0.971 | 0.030 | 0.000 | 0.0080 |

结论：m 由 0.606 增至 0.660 时，圆度由 0.970 基本不变至 0.971，纹波由 0.031 变为 0.030。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt17.csv

![L3Chm19Alt17 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt17.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt17.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt17.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt17。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.021, 0.598]（577 点）；来源 global:table。
- 分段：10 段（不连续成因 Ne_change×6、angle_jump×2、angle_jump+Ne_change×1），最大相邻角跃变 2.59°。主段 m∈[0.087, 0.560]，Ne=11，α∈[8.59°, 64.94°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.021, 0.124] | 0.916 | 0.090 | 0.893 | 0.0509 |
| [0.139, 0.405] | 0.941 | 0.062 | 0.550 | 0.0340 |
| [0.419, 0.598] | 0.955 | 0.046 | 0.124 | 0.0150 |

结论：m 由 0.021 增至 0.598 时，圆度由 0.916 升高至 0.955，纹波由 0.090 变为 0.046。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt19.csv

![L3Chm19Alt19 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt19.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt19.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt19.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt19。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.024, 0.634]（478 点）；来源 global:table。
- 分段：18 段（不连续成因 Ne_change×13、angle_jump×4），最大相邻角跃变 1.51°。主段 m∈[0.229, 0.536]，Ne=11，α∈[2.81°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.024, 0.160] | 0.937 | 0.065 | 0.828 | 0.0642 |
| [0.161, 0.377] | 0.957 | 0.044 | 0.581 | 0.0456 |
| [0.389, 0.634] | 0.969 | 0.031 | 0.163 | 0.0156 |

结论：m 由 0.024 增至 0.634 时，圆度由 0.937 升高至 0.969，纹波由 0.065 变为 0.031。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt20.csv

![L3Chm19Alt20 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt20.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt20.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt20.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt20。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.101, 0.647]（532 点）；来源 global:table。
- 分段：9 段（不连续成因 Ne_change×6、angle_jump+Ne_change×2），最大相邻角跃变 1.92°。主段 m∈[0.219, 0.483]，Ne=11，α∈[3.30°, 88.99°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.101, 0.232] | 0.949 | 0.052 | 0.733 | 0.0419 |
| [0.246, 0.477] | 0.959 | 0.042 | 0.413 | 0.0259 |
| [0.483, 0.647] | 0.966 | 0.035 | 0.090 | 0.0110 |

结论：m 由 0.101 增至 0.647 时，圆度由 0.949 升高至 0.966，纹波由 0.052 变为 0.035。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt21.csv

![L3Chm19Alt21 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt21.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt21.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt21.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt21。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.063, 0.647]（562 点）；来源 global:table。
- 分段：6 段（不连续成因 Ne_change×4、angle_jump+Ne_change×1），最大相邻角跃变 0.13°。主段 m∈[0.185, 0.647]，Ne=11，α∈[2.51°, 84.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.063, 0.185] | 0.950 | 0.052 | 0.780 | 0.0504 |
| [0.186, 0.416] | 0.961 | 0.039 | 0.500 | 0.0338 |
| [0.431, 0.647] | 0.967 | 0.034 | 0.117 | 0.0126 |

结论：m 由 0.063 增至 0.647 时，圆度由 0.950 升高至 0.967，纹波由 0.052 变为 0.034。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt22.csv

![L3Chm19Alt22 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt22.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt22.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt22.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt22。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.023, 0.591]（569 点）；来源 global:table。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 0.03°。主段 m∈[0.101, 0.532]，Ne=11，α∈[3.71°, 88.98°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.023, 0.139] | 0.940 | 0.062 | 0.869 | 0.0445 |
| [0.154, 0.387] | 0.954 | 0.047 | 0.554 | 0.0298 |
| [0.401, 0.591] | 0.959 | 0.042 | 0.172 | 0.0139 |

结论：m 由 0.023 增至 0.591 时，圆度由 0.940 升高至 0.959，纹波由 0.062 变为 0.042。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt23.csv

![L3Chm19Alt23 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt23.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt23.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt23.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt23。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.022, 0.668]（646 点）；来源 global:table。
- 分段：12 段（不连续成因 Ne_change×7、angle_jump×4），最大相邻角跃变 1.26°。主段 m∈[0.135, 0.480]，Ne=11，α∈[8.34°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.220] | 0.939 | 0.063 | 0.815 | 0.0363 |
| [0.237, 0.518] | 0.952 | 0.049 | 0.365 | 0.0203 |
| [0.534, 0.668] | 0.962 | 0.039 | 0.039 | 0.0103 |

结论：m 由 0.022 增至 0.668 时，圆度由 0.939 升高至 0.962，纹波由 0.063 变为 0.039。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt24.csv

![L3Chm19Alt24 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt24.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt24.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt24.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt24。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.023, 0.649]（627 点）；来源 global:table。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 0.14°。主段 m∈[0.155, 0.500]，Ne=11，α∈[45.29°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.023, 0.167] | 0.938 | 0.064 | 0.830 | 0.0341 |
| [0.183, 0.440] | 0.946 | 0.055 | 0.490 | 0.0240 |
| [0.456, 0.649] | 0.951 | 0.050 | 0.116 | 0.0143 |

结论：m 由 0.023 增至 0.649 时，圆度由 0.938 升高至 0.951，纹波由 0.064 变为 0.050。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt25.csv

![L3Chm19Alt25 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt25.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt25.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt25.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt25。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 0.588]（569 点）；来源 global:table。
- 分段：17 段（不连续成因 angle_jump×7、Ne_change×7、angle_jump+Ne_change×2），最大相邻角跃变 0.03°。主段 m∈[0.111, 0.460]，Ne=11，α∈[48.53°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.103] | 0.929 | 0.075 | 0.887 | 0.0363 |
| [0.104, 0.354] | 0.936 | 0.066 | 0.654 | 0.0294 |
| [0.369, 0.588] | 0.937 | 0.065 | 0.209 | 0.0191 |

结论：m 由 0.020 增至 0.588 时，圆度由 0.929 基本不变至 0.937，纹波由 0.075 变为 0.065。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt13.1.csv（数据文件 L3Chm19Alt26.csv）

![L3Chm19Alt26 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt26.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.021, 1.168]（1148 点）；来源 global:table。
- 分段：17 段（不连续成因 Ne_change×10、angle_jump+Ne_change×4、angle_jump×2），最大相邻角跃变 1.70°。主段 m∈[0.676, 1.103]，Ne=11，α∈[3.03°, 88.20°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.021, 0.373] | 0.933 | 0.070 | 0.766 | 0.0436 |
| [0.403, 0.756] | 0.961 | 0.040 | 0.083 | 0.0123 |
| [0.785, 1.168] | 0.977 | 0.023 | 0.000 | 0.0078 |

结论：m 由 0.021 增至 1.168 时，圆度由 0.933 升高至 0.977，纹波由 0.070 变为 0.023。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt7.1.csv（数据文件 L3Chm19Alt27.csv）

![L3Chm19Alt27 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt27.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.140, 0.979]（743 点）；来源 global:multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 2.11°。主段 m∈[0.299, 0.851]，Ne=11，α∈[19.90°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.140, 0.387] | 0.855 | 0.158 | 0.456 | 0.0539 |
| [0.406, 0.769] | 0.914 | 0.090 | 0.177 | 0.0319 |
| [0.788, 0.979] | 0.948 | 0.054 | 0.011 | 0.0175 |

结论：m 由 0.140 增至 0.979 时，圆度由 0.855 升高至 0.948，纹波由 0.158 变为 0.054。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt12.1.csv（数据文件 L3Chm19Alt28.csv）

![L3Chm19Alt28 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt28.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.025, 0.612]（587 点）；来源 global:multistart。
- 分段：14 段（不连续成因 Ne_change×7、angle_jump+Ne_change×4、angle_jump×2），最大相邻角跃变 2.95°。主段 m∈[0.108, 0.569]，Ne=11，α∈[20.71°, 78.64°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.025, 0.107] | 0.889 | 0.116 | 0.887 | 0.0534 |
| [0.108, 0.401] | 0.897 | 0.109 | 0.591 | 0.0418 |
| [0.416, 0.612] | 0.942 | 0.060 | 0.146 | 0.0211 |

结论：m 由 0.025 增至 0.612 时，圆度由 0.889 升高至 0.942，纹波由 0.116 变为 0.060。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt16.1.csv（数据文件 L3Chm19Alt29.csv）

![L3Chm19Alt29 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt29.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.022, 0.593]（572 点）；来源 global:table。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 0.07°。主段 m∈[0.083, 0.543]，Ne=11，α∈[4.25°, 59.67°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.153] | 0.932 | 0.071 | 0.874 | 0.0534 |
| [0.168, 0.402] | 0.948 | 0.054 | 0.527 | 0.0341 |
| [0.417, 0.593] | 0.954 | 0.047 | 0.145 | 0.0153 |

结论：m 由 0.022 增至 0.593 时，圆度由 0.932 升高至 0.954，纹波由 0.071 变为 0.047。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt6.1.csv（数据文件 L3Chm19Alt30.csv）

![L3Chm19Alt30 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt30.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.633, 1.166]（534 点）；来源 global:table。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.09°。主段 m∈[0.668, 1.130]，Ne=11，α∈[3.09°, 88.67°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.633, 0.783] | 0.971 | 0.030 | 0.000 | 0.0087 |
| [0.797, 0.988] | 0.976 | 0.025 | 0.000 | 0.0102 |
| [1.002, 1.166] | 0.979 | 0.021 | 0.000 | 0.0064 |

结论：m 由 0.633 增至 1.166 时，圆度由 0.971 基本不变至 0.979，纹波由 0.030 变为 0.021。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt1.1.csv（数据文件 L3Chm19Alt31.csv）

![L3Chm19Alt31 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt31.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.127, 0.600]（473 点）；来源 global:table。
- 分段：18 段（不连续成因 Ne_change×12、angle_jump×3、angle_jump+Ne_change×2），最大相邻角跃变 0.32°。主段 m∈[0.203, 0.564]，Ne=11，α∈[3.57°, 59.73°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.127, 0.164] | 0.941 | 0.062 | 0.747 | 0.0579 |
| [0.176, 0.382] | 0.953 | 0.049 | 0.546 | 0.0428 |
| [0.394, 0.600] | 0.961 | 0.040 | 0.167 | 0.0168 |

结论：m 由 0.127 增至 0.600 时，圆度由 0.941 升高至 0.961，纹波由 0.062 变为 0.040。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt2.1.csv（数据文件 L3Chm19Alt32.csv）

![L3Chm19Alt32 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt32.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.775, 1.172]（392 点）；来源 global:table。
- 分段：9 段（不连续成因 Ne_change×7、angle_jump×1），最大相邻角跃变 1.23°。主段 m∈[0.775, 0.970]，Ne=11，α∈[4.20°, 85.18°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.775, 0.945] | 0.977 | 0.024 | 0.000 | 0.0159 |
| [0.955, 1.041] | 0.979 | 0.021 | 0.000 | 0.0132 |
| [1.051, 1.172] | 0.983 | 0.017 | 0.000 | 0.0072 |

结论：m 由 0.775 增至 1.172 时，圆度由 0.977 基本不变至 0.983，纹波由 0.024 变为 0.017。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt15.1.csv（数据文件 L3Chm19Alt33.csv）

![L3Chm19Alt33 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt33.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt33.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt33.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt33。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.776, 1.162]（387 点）；来源 global:table。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.06°。主段 m∈[0.861, 1.123]，Ne=11，α∈[4.31°, 88.28°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.776, 0.884] | 0.976 | 0.025 | 0.000 | 0.0105 |
| [0.894, 1.043] | 0.977 | 0.023 | 0.000 | 0.0097 |
| [1.053, 1.162] | 0.980 | 0.020 | 0.000 | 0.0064 |

结论：m 由 0.776 增至 1.162 时，圆度由 0.976 基本不变至 0.980，纹波由 0.025 变为 0.020。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt7.2.csv（数据文件 L3Chm19Alt34.csv）

![L3Chm19Alt34 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt34.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.711, 1.096]（386 点）；来源 global:multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.06°。主段 m∈[0.711, 1.096]，Ne=10，α∈[14.85°, 90.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.711, 0.839] | 0.958 | 0.043 | 0.007 | 0.0123 |
| [0.849, 0.967] | 0.976 | 0.024 | 0.004 | 0.0090 |
| [0.977, 1.096] | 0.974 | 0.027 | 0.004 | 0.0083 |

结论：m 由 0.711 增至 1.096 时，圆度由 0.958 升高至 0.974，纹波由 0.043 变为 0.027。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt16.2.csv（数据文件 L3Chm19Alt35.csv）

![L3Chm19Alt35 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt35.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.235, 0.599]（365 点）；来源 global:table。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.06°。主段 m∈[0.235, 0.558]，Ne=11，α∈[3.89°, 59.83°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.235, 0.356] | 0.937 | 0.065 | 0.485 | 0.0397 |
| [0.365, 0.487] | 0.945 | 0.056 | 0.283 | 0.0252 |
| [0.496, 0.599] | 0.957 | 0.044 | 0.090 | 0.0132 |

结论：m 由 0.235 增至 0.599 时，圆度由 0.937 升高至 0.957，纹波由 0.065 变为 0.044。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt12.2.csv（数据文件 L3Chm19Alt36.csv）

![L3Chm19Alt36 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt36.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt36.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt36.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt36。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.564, 0.928]（362 点）；来源 global:table。
- 分段：10 段（不连续成因 Ne_change×8、angle_jump+Ne_change×1），最大相邻角跃变 1.11°。主段 m∈[0.680, 0.928]，Ne=11，α∈[17.25°, 86.45°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.564, 0.632] | 0.952 | 0.049 | 0.060 | 0.0146 |
| [0.633, 0.761] | 0.963 | 0.037 | 0.005 | 0.0105 |
| [0.770, 0.928] | 0.978 | 0.022 | 0.000 | 0.0079 |

结论：m 由 0.564 增至 0.928 时，圆度由 0.952 升高至 0.978，纹波由 0.049 变为 0.022。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt11.1.csv（数据文件 L3Chm19Alt37.csv）

![L3Chm19Alt37 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt37.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt37.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt37.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt37。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.792, 1.140]（349 点）；来源 global:table。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.08°。主段 m∈[0.792, 1.058]，Ne=11，α∈[17.44°, 88.58°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.792, 0.925] | 0.973 | 0.028 | 0.001 | 0.0081 |
| [0.934, 1.058] | 0.977 | 0.023 | 0.000 | 0.0076 |
| [1.059, 1.140] | 0.970 | 0.030 | 0.000 | 0.0092 |

结论：m 由 0.792 增至 1.140 时，圆度由 0.973 基本不变至 0.970，纹波由 0.028 变为 0.030。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt21.1.csv（数据文件 L3Chm19Alt38.csv）

![L3Chm19Alt38 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt38.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt38.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt38.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt38。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.846, 1.170]（325 点）；来源 global:table。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.14°。主段 m∈[0.867, 1.134]，Ne=11，α∈[4.25°, 88.78°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.846, 0.937] | 0.980 | 0.020 | 0.000 | 0.0102 |
| [0.945, 1.062] | 0.983 | 0.017 | 0.000 | 0.0085 |
| [1.070, 1.170] | 0.983 | 0.017 | 0.000 | 0.0055 |

结论：m 由 0.846 增至 1.170 时，圆度由 0.980 基本不变至 0.983，纹波由 0.020 变为 0.017。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt12.3.csv（数据文件 L3Chm19Alt39.csv）

![L3Chm19Alt39 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt39.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.805, 1.125]（321 点）；来源 global:table。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.05°。主段 m∈[0.805, 1.052]，Ne=11，α∈[19.30°, 87.06°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.805, 0.928] | 0.975 | 0.025 | 0.001 | 0.0082 |
| [0.936, 1.052] | 0.979 | 0.021 | 0.000 | 0.0095 |
| [1.053, 1.125] | 0.973 | 0.028 | 0.000 | 0.0108 |

结论：m 由 0.805 增至 1.125 时，圆度由 0.975 基本不变至 0.973，纹波由 0.025 变为 0.028。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt13.2.csv（数据文件 L3Chm19Alt40.csv）

![L3Chm19Alt40 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt40.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt40.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt40.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt40。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.846, 1.160]（315 点）；来源 global:table。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.07°。主段 m∈[0.900, 1.085]，Ne=11，α∈[13.65°, 88.26°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.846, 0.950] | 0.978 | 0.022 | 0.000 | 0.0083 |
| [0.958, 1.079] | 0.984 | 0.016 | 0.000 | 0.0067 |
| [1.085, 1.160] | 0.978 | 0.022 | 0.000 | 0.0064 |

结论：m 由 0.846 增至 1.160 时，圆度由 0.978 基本不变至 0.978，纹波由 0.022 变为 0.022。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt1.2.csv（数据文件 L3Chm19Alt41.csv）

![L3Chm19Alt41 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt41.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.364, 0.613]（250 点）；来源 global:table。
- 分段：6 段（不连续成因 angle_jump×4、Ne_change×1），最大相邻角跃变 0.26°。主段 m∈[0.364, 0.585]，Ne=11，α∈[3.05°, 60.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.364, 0.459] | 0.956 | 0.045 | 0.308 | 0.0331 |
| [0.466, 0.555] | 0.965 | 0.036 | 0.155 | 0.0177 |
| [0.561, 0.613] | 0.969 | 0.032 | 0.026 | 0.0088 |

结论：m 由 0.364 增至 0.613 时，圆度由 0.956 升高至 0.969，纹波由 0.045 变为 0.032。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt5.1.csv（数据文件 L3Chm19Alt42.csv）

![L3Chm19Alt42 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt42.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt42.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt42.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt42。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.668, 0.899]（232 点）；来源 global:table。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 2.54°。主段 m∈[0.738, 0.899]，Ne=11，α∈[3.37°, 86.97°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.668, 0.738] | 0.970 | 0.030 | 0.000 | 0.0103 |
| [0.739, 0.816] | 0.972 | 0.029 | 0.000 | 0.0115 |
| [0.822, 0.899] | 0.972 | 0.028 | 0.000 | 0.0118 |

结论：m 由 0.668 增至 0.899 时，圆度由 0.970 基本不变至 0.972，纹波由 0.030 变为 0.028。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt17.1.csv（数据文件 L3Chm19Alt43.csv）

![L3Chm19Alt43 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt43.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.067, 0.243]（176 点）；来源 global:table。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 2.87°。主段 m∈[0.076, 0.228]，Ne=10，α∈[14.55°, 65.80°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.067, 0.130] | 0.910 | 0.095 | 0.822 | 0.0571 |
| [0.135, 0.198] | 0.921 | 0.083 | 0.699 | 0.0506 |
| [0.202, 0.243] | 0.921 | 0.083 | 0.593 | 0.0451 |

结论：m 由 0.067 增至 0.243 时，圆度由 0.910 升高至 0.921，纹波由 0.095 变为 0.083。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt16.3.csv（数据文件 L3Chm19Alt44.csv）

![L3Chm19Alt44 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt44.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt44.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt44.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt44。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[1.000, 1.173]（174 点）；来源 global:table。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.10°。主段 m∈[1.008, 1.150]，Ne=11，α∈[10.11°, 88.11°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.000, 1.053] | 0.980 | 0.020 | 0.000 | 0.0122 |
| [1.057, 1.115] | 0.984 | 0.016 | 0.000 | 0.0091 |
| [1.119, 1.173] | 0.985 | 0.015 | 0.000 | 0.0062 |

结论：m 由 1.000 增至 1.173 时，圆度由 0.980 基本不变至 0.985，纹波由 0.020 变为 0.015。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt16.4.csv（数据文件 L3Chm19Alt45.csv）

![L3Chm19Alt45 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt45.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt45.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt45.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt45。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.451, 0.606]（156 点）；来源 global:table。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.09°。主段 m∈[0.451, 0.606]，Ne=11，α∈[6.12°, 66.72°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.451, 0.502] | 0.939 | 0.063 | 0.184 | 0.0254 |
| [0.506, 0.554] | 0.955 | 0.047 | 0.116 | 0.0173 |
| [0.558, 0.606] | 0.967 | 0.033 | 0.041 | 0.0100 |

结论：m 由 0.451 增至 0.606 时，圆度由 0.939 升高至 0.967，纹波由 0.063 变为 0.033。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Default.1.csv（数据文件 L3Chm19Alt46.csv）

![L3Chm19Alt46 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt46.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[1.057, 1.203]（147 点）；来源 global:table。
- 分段：10 段（不连续成因 Ne_change×8、angle_jump×1），最大相邻角跃变 0.16°。主段 m∈[1.113, 1.163]，Ne=11，α∈[6.47°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.057, 1.094] | 0.977 | 0.023 | 0.000 | 0.0101 |
| [1.098, 1.158] | 0.983 | 0.018 | 0.000 | 0.0063 |
| [1.161, 1.203] | 0.986 | 0.015 | 0.000 | 0.0044 |

结论：m 由 1.057 增至 1.203 时，圆度由 0.977 基本不变至 0.986，纹波由 0.023 变为 0.015。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt15.2.csv（数据文件 L3Chm19Alt47.csv）

![L3Chm19Alt47 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt47.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.584, 0.725]（140 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 2.76°。主段 m∈[0.584, 0.660]，Ne=11，α∈[2.68°, 76.99°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.584, 0.632] | 0.969 | 0.032 | 0.011 | 0.0086 |
| [0.635, 0.678] | 0.974 | 0.026 | 0.000 | 0.0072 |
| [0.682, 0.725] | 0.972 | 0.028 | 0.000 | 0.0090 |

结论：m 由 0.584 增至 0.725 时，圆度由 0.969 基本不变至 0.972，纹波由 0.032 变为 0.028。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt10.1.csv（数据文件 L3Chm19Alt48.csv）

![L3Chm19Alt48 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt48.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.677, 0.779]（103 点）；来源 global:table。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 1.79°。主段 m∈[0.723, 0.779]，Ne=10，α∈[19.39°, 84.54°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.677, 0.711] | 0.964 | 0.036 | 0.010 | 0.0102 |
| [0.713, 0.742] | 0.965 | 0.036 | 0.027 | 0.0106 |
| [0.745, 0.779] | 0.967 | 0.034 | 0.010 | 0.0104 |

结论：m 由 0.677 增至 0.779 时，圆度由 0.964 基本不变至 0.967，纹波由 0.036 变为 0.034。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt16.5.csv（数据文件 L3Chm19Alt49.csv）

![L3Chm19Alt49 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt49.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.613, 0.705]（93 点）；来源 global:table。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.18°。主段 m∈[0.641, 0.672]，Ne=11，α∈[2.55°, 74.18°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.613, 0.643] | 0.973 | 0.028 | 0.000 | 0.0076 |
| [0.646, 0.674] | 0.976 | 0.024 | 0.000 | 0.0079 |
| [0.676, 0.705] | 0.975 | 0.026 | 0.000 | 0.0100 |

结论：m 由 0.613 增至 0.705 时，圆度由 0.973 基本不变至 0.975，纹波由 0.028 变为 0.026。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt9.1.csv（数据文件 L3Chm19Alt50.csv）

![L3Chm19Alt50 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt50.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.641, 0.713]（73 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.14°。主段 m∈[0.673, 0.713]，Ne=10，α∈[14.40°, 78.50°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.641, 0.665] | 0.967 | 0.033 | 0.001 | 0.0089 |
| [0.666, 0.689] | 0.964 | 0.037 | 0.000 | 0.0101 |
| [0.690, 0.713] | 0.962 | 0.039 | 0.000 | 0.0110 |

结论：m 由 0.641 增至 0.713 时，圆度由 0.967 基本不变至 0.962，纹波由 0.033 变为 0.039。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt24.1.csv（数据文件 L3Chm19Alt51.csv）

![L3Chm19Alt51 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt51.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.605, 0.669]（65 点）；来源 global:table。
- 分段：3 段（不连续成因 angle_jump+Ne_change×1、Ne_change×1），最大相邻角跃变 0.03°。主段 m∈[0.619, 0.669]，Ne=9，α∈[44.37°, 89.97°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.605, 0.624] | 0.955 | 0.046 | 0.062 | 0.0127 |
| [0.626, 0.647] | 0.957 | 0.044 | 0.040 | 0.0120 |
| [0.649, 0.669] | 0.960 | 0.041 | 0.026 | 0.0114 |

结论：m 由 0.605 增至 0.669 时，圆度由 0.955 基本不变至 0.960，纹波由 0.046 变为 0.041。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt9.2.csv（数据文件 L3Chm19Alt52.csv）

![L3Chm19Alt52 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt52.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.533, 0.591]（55 点）；来源 global:table。
- 分段：10 段（不连续成因 Ne_change×5、angle_jump×2、angle_jump+Ne_change×2），最大相邻角跃变 2.43°。主段 m∈[0.565, 0.591]，Ne=10，α∈[16.06°, 72.59°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.533, 0.555] | 0.951 | 0.050 | 0.139 | 0.0167 |
| [0.556, 0.571] | 0.950 | 0.051 | 0.097 | 0.0152 |
| [0.573, 0.591] | 0.952 | 0.049 | 0.063 | 0.0140 |

结论：m 由 0.533 增至 0.591 时，圆度由 0.951 基本不变至 0.952，纹波由 0.050 变为 0.049。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt19.1.csv（数据文件 L3Chm19Alt53.csv）

![L3Chm19Alt53 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt53.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.688, 0.740]（53 点）；来源 global:multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.08°。主段 m∈[0.688, 0.740]，Ne=11，α∈[4.98°, 88.58°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.688, 0.705] | 0.963 | 0.038 | 0.037 | 0.0177 |
| [0.706, 0.722] | 0.964 | 0.037 | 0.036 | 0.0189 |
| [0.724, 0.740] | 0.966 | 0.034 | 0.029 | 0.0199 |

结论：m 由 0.688 增至 0.740 时，圆度由 0.963 基本不变至 0.966，纹波由 0.038 变为 0.034。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt20.1.csv（数据文件 L3Chm19Alt54.csv）

![L3Chm19Alt54 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt54.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt54.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt54.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt54。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.622, 0.671]（50 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.76°。主段 m∈[0.640, 0.663]，Ne=10，α∈[3.19°, 89.93°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.622, 0.638] | 0.969 | 0.032 | 0.034 | 0.0092 |
| [0.639, 0.654] | 0.969 | 0.032 | 0.007 | 0.0093 |
| [0.655, 0.671] | 0.968 | 0.032 | 0.004 | 0.0095 |

结论：m 由 0.622 增至 0.671 时，圆度由 0.969 基本不变至 0.968，纹波由 0.032 变为 0.032。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt4.1.csv（数据文件 L3Chm19Alt55.csv）

![L3Chm19Alt55 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt55.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt55.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt55.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt55。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[1.079, 1.117]（39 点）；来源 global:table。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.03°。主段 m∈[1.079, 1.117]，Ne=11，α∈[11.10°, 88.60°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.079, 1.091] | 0.983 | 0.017 | 0.000 | 0.0059 |
| [1.092, 1.104] | 0.983 | 0.017 | 0.000 | 0.0056 |
| [1.105, 1.117] | 0.983 | 0.017 | 0.000 | 0.0053 |

结论：m 由 1.079 增至 1.117 时，圆度由 0.983 基本不变至 0.983，纹波由 0.017 变为 0.017。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt16.6.csv（数据文件 L3Chm19Alt56.csv）

![L3Chm19Alt56 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt56.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.616, 0.638]（23 点）；来源 global:table。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.23°。主段 m∈[0.616, 0.638]，Ne=11，α∈[5.54°, 64.76°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.616, 0.623] | 0.974 | 0.026 | 0.000 | 0.0073 |
| [0.624, 0.631] | 0.975 | 0.026 | 0.000 | 0.0075 |
| [0.632, 0.638] | 0.972 | 0.028 | 0.000 | 0.0080 |

结论：m 由 0.616 增至 0.638 时，圆度由 0.974 基本不变至 0.972，纹波由 0.026 变为 0.028。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt16.7.csv（数据文件 L3Chm19Alt57.csv）

![L3Chm19Alt57 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt57.png)

（同图另存于 [`figs_vvvf/L3Chm19Alt57.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L3Chm19Alt57.png)）

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜L3Chm19Alt57。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.595, 0.610]（16 点）；来源 global:table。
- 分段：4 段（不连续成因 angle_jump+Ne_change×3），最大相邻角跃变 0.76°。主段 m∈[0.595, 0.603]，Ne=10，α∈[3.41°, 69.08°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.595, 0.600] | 0.964 | 0.037 | 0.012 | 0.0095 |
| [0.601, 0.605] | 0.965 | 0.036 | 0.008 | 0.0095 |
| [0.606, 0.610] | 0.964 | 0.037 | 0.001 | 0.0095 |

结论：m 由 0.595 增至 0.610 时，圆度由 0.964 基本不变至 0.964，纹波由 0.037 变为 0.037。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt1.3.csv（数据文件 L3Chm19Alt58.csv）

![L3Chm19Alt58 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt58.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.482, 0.491]（10 点）；来源 global:table。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.11°。主段 m∈[0.482, 0.491]，Ne=11，α∈[4.09°, 57.55°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.482, 0.486] | 0.953 | 0.048 | 0.158 | 0.0294 |
| [0.487, 0.491] | 0.954 | 0.047 | 0.155 | 0.0283 |

结论：m 由 0.482 增至 0.491 时，圆度由 0.953 基本不变至 0.954，纹波由 0.048 变为 0.047。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt17.2.csv（数据文件 L3Chm19Alt59.csv）

![L3Chm19Alt59 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt59.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.298, 0.629]（332 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.12°。主段 m∈[0.298, 0.586]，Ne=11，α∈[12.81°, 73.81°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.298, 0.408] | 0.927 | 0.076 | 0.368 | 0.0312 |
| [0.416, 0.527] | 0.936 | 0.066 | 0.158 | 0.0216 |
| [0.535, 0.629] | 0.957 | 0.044 | 0.020 | 0.0124 |

结论：m 由 0.298 增至 0.629 时，圆度由 0.927 升高至 0.957，纹波由 0.076 变为 0.044。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt17.3.csv（数据文件 L3Chm19Alt60.csv）

![L3Chm19Alt60 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt60.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 0.494]（475 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.04°。主段 m∈[0.104, 0.494]，Ne=11，α∈[6.69°, 61.11°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.104] | 0.938 | 0.065 | 0.905 | 0.0552 |
| [0.105, 0.299] | 0.950 | 0.051 | 0.692 | 0.0432 |
| [0.311, 0.494] | 0.948 | 0.054 | 0.367 | 0.0261 |

结论：m 由 0.020 增至 0.494 时，圆度由 0.938 升高至 0.948，纹波由 0.065 变为 0.054。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt14.1.csv（数据文件 L3Chm19Alt61.csv）

![L3Chm19Alt61 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt61.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.137, 0.533]（397 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.33°。主段 m∈[0.299, 0.533]，Ne=11，α∈[19.90°, 86.60°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.137, 0.269] | 0.833 | 0.184 | 0.546 | 0.0600 |
| [0.279, 0.401] | 0.880 | 0.128 | 0.376 | 0.0477 |
| [0.411, 0.533] | 0.900 | 0.106 | 0.271 | 0.0384 |

结论：m 由 0.137 增至 0.533 时，圆度由 0.833 升高至 0.900，纹波由 0.184 变为 0.106。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt10.2.csv（数据文件 L3Chm19Alt62.csv）

![L3Chm19Alt62 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt62.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 0.780]（761 点）；来源 augment:independent-multistart。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 0.05°。主段 m∈[0.140, 0.628]，Ne=10，α∈[31.09°, 88.93°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.195] | 0.918 | 0.086 | 0.863 | 0.0496 |
| [0.214, 0.546] | 0.929 | 0.074 | 0.459 | 0.0316 |
| [0.565, 0.780] | 0.953 | 0.048 | 0.063 | 0.0151 |

结论：m 由 0.020 增至 0.780 时，圆度由 0.918 升高至 0.953，纹波由 0.086 变为 0.048。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt14.2.csv（数据文件 L3Chm19Alt63.csv）

![L3Chm19Alt63 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt63.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 0.494]（475 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.04°。主段 m∈[0.111, 0.378]，Ne=11，α∈[8.49°, 87.36°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.111] | 0.861 | 0.149 | 0.850 | 0.0522 |
| [0.117, 0.311] | 0.883 | 0.125 | 0.614 | 0.0409 |
| [0.323, 0.494] | 0.931 | 0.072 | 0.340 | 0.0259 |

结论：m 由 0.020 增至 0.494 时，圆度由 0.861 升高至 0.931，纹波由 0.149 变为 0.072。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt10.3.csv（数据文件 L3Chm19Alt64.csv）

![L3Chm19Alt64 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt64.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 0.557]（538 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.22°。主段 m∈[0.155, 0.557]，Ne=11，α∈[22.65°, 82.93°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.143] | 0.942 | 0.060 | 0.876 | 0.0451 |
| [0.154, 0.336] | 0.940 | 0.062 | 0.646 | 0.0370 |
| [0.350, 0.557] | 0.936 | 0.066 | 0.296 | 0.0254 |

结论：m 由 0.020 增至 0.557 时，圆度由 0.942 基本不变至 0.936，纹波由 0.060 变为 0.066。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt10.4.csv（数据文件 L3Chm19Alt65.csv）

![L3Chm19Alt65 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt65.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 0.557]（538 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.18°。主段 m∈[0.101, 0.557]，Ne=11，α∈[22.65°, 84.07°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.116] | 0.918 | 0.087 | 0.859 | 0.0414 |
| [0.130, 0.336] | 0.920 | 0.084 | 0.608 | 0.0344 |
| [0.350, 0.557] | 0.923 | 0.081 | 0.253 | 0.0247 |

结论：m 由 0.020 增至 0.557 时，圆度由 0.918 基本不变至 0.923，纹波由 0.087 变为 0.081。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt9.3.csv（数据文件 L3Chm19Alt66.csv）

![L3Chm19Alt66 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt66.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 0.599]（580 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.07°。主段 m∈[0.113, 0.599]，Ne=11，α∈[17.40°, 77.42°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.113] | 0.925 | 0.078 | 0.876 | 0.0426 |
| [0.123, 0.361] | 0.939 | 0.063 | 0.597 | 0.0322 |
| [0.376, 0.599] | 0.950 | 0.052 | 0.193 | 0.0174 |

结论：m 由 0.020 增至 0.599 时，圆度由 0.925 升高至 0.950，纹波由 0.078 变为 0.052。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt23.1.csv（数据文件 L3Chm19Alt67.csv）

![L3Chm19Alt67 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt67.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 0.542]（523 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.08°。主段 m∈[0.304, 0.514]，Ne=11，α∈[4.31°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.140] | 0.940 | 0.062 | 0.885 | 0.0452 |
| [0.153, 0.341] | 0.953 | 0.048 | 0.614 | 0.0327 |
| [0.354, 0.542] | 0.952 | 0.049 | 0.300 | 0.0192 |

结论：m 由 0.020 增至 0.542 时，圆度由 0.940 升高至 0.952，纹波由 0.062 变为 0.049。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt16.8.csv（数据文件 L3Chm19Alt68.csv）

![L3Chm19Alt68 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt68.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.422, 0.557]（136 点）；来源 augment:independent-multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.09°。主段 m∈[0.422, 0.557]，Ne=11，α∈[5.48°, 61.85°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.422, 0.467] | 0.939 | 0.063 | 0.263 | 0.0333 |
| [0.470, 0.512] | 0.940 | 0.062 | 0.167 | 0.0257 |
| [0.515, 0.557] | 0.945 | 0.056 | 0.087 | 0.0185 |

结论：m 由 0.422 增至 0.557 时，圆度由 0.939 基本不变至 0.945，纹波由 0.063 变为 0.056。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt24.2.csv（数据文件 L3Chm19Alt69.csv）

![L3Chm19Alt69 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt69.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 0.593]（574 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.18°。主段 m∈[0.116, 0.417]，Ne=10，α∈[33.08°, 87.48°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.137] | 0.947 | 0.054 | 0.895 | 0.0488 |
| [0.152, 0.387] | 0.943 | 0.058 | 0.640 | 0.0383 |
| [0.402, 0.593] | 0.933 | 0.069 | 0.303 | 0.0267 |

结论：m 由 0.020 增至 0.593 时，圆度由 0.947 降低至 0.933，纹波由 0.054 变为 0.069。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt13.3.csv（数据文件 L3Chm19Alt70.csv）

![L3Chm19Alt70 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt70.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 0.576]（557 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.06°。主段 m∈[0.111, 0.576]，Ne=11，α∈[6.86°, 87.96°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.119] | 0.923 | 0.081 | 0.897 | 0.0689 |
| [0.134, 0.347] | 0.932 | 0.071 | 0.670 | 0.0532 |
| [0.362, 0.576] | 0.929 | 0.074 | 0.327 | 0.0312 |

结论：m 由 0.020 增至 0.576 时，圆度由 0.923 基本不变至 0.929，纹波由 0.081 变为 0.074。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt21.2.csv（数据文件 L3Chm19Alt71.csv）

![L3Chm19Alt71 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt71.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.458, 0.557]（100 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.14°。主段 m∈[0.499, 0.552]，Ne=9，α∈[5.28°, 89.91°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.458, 0.493] | 0.902 | 0.103 | 0.084 | 0.0309 |
| [0.496, 0.526] | 0.924 | 0.079 | 0.061 | 0.0251 |
| [0.529, 0.557] | 0.942 | 0.060 | 0.037 | 0.0197 |

结论：m 由 0.458 增至 0.557 时，圆度由 0.902 升高至 0.942，纹波由 0.103 变为 0.060。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt14.3.csv（数据文件 L3Chm19Alt72.csv）

![L3Chm19Alt72 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt72.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.487, 0.833]（347 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.22°。主段 m∈[0.505, 0.655]，Ne=10，α∈[11.98°, 89.42°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.487, 0.602] | 0.932 | 0.070 | 0.057 | 0.0208 |
| [0.611, 0.726] | 0.951 | 0.050 | 0.017 | 0.0150 |
| [0.735, 0.833] | 0.961 | 0.040 | 0.021 | 0.0148 |

结论：m 由 0.487 增至 0.833 时，圆度由 0.932 升高至 0.961，纹波由 0.070 变为 0.040。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt20.2.csv（数据文件 L3Chm19Alt73.csv）

![L3Chm19Alt73 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt73.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.476, 0.897]（422 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.13°。主段 m∈[0.759, 0.897]，Ne=10，α∈[7.22°, 89.27°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.476, 0.587] | 0.907 | 0.098 | 0.052 | 0.0298 |
| [0.594, 0.745] | 0.934 | 0.068 | 0.007 | 0.0209 |
| [0.756, 0.897] | 0.940 | 0.062 | 0.004 | 0.0203 |

结论：m 由 0.476 增至 0.897 时，圆度由 0.907 升高至 0.940，纹波由 0.098 变为 0.062。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt6.2.csv（数据文件 L3Chm19Alt74.csv）

![L3Chm19Alt74 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt74.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.634, 0.861]（228 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.11°。主段 m∈[0.720, 0.861]，Ne=11，α∈[8.13°, 88.99°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.634, 0.709] | 0.963 | 0.037 | 0.043 | 0.0140 |
| [0.715, 0.779] | 0.962 | 0.038 | 0.056 | 0.0169 |
| [0.785, 0.861] | 0.961 | 0.040 | 0.052 | 0.0178 |

结论：m 由 0.634 增至 0.861 时，圆度由 0.963 基本不变至 0.961，纹波由 0.037 变为 0.040。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt11.2.csv（数据文件 L3Chm19Alt75.csv）

![L3Chm19Alt75 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt75.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 0.891]（872 点）；来源 augment:independent-multistart。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 0.06°。主段 m∈[0.141, 0.684]，Ne=11，α∈[24.53°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.198] | 0.888 | 0.120 | 0.837 | 0.0539 |
| [0.221, 0.600] | 0.912 | 0.092 | 0.323 | 0.0338 |
| [0.623, 0.891] | 0.942 | 0.060 | 0.005 | 0.0177 |

结论：m 由 0.020 增至 0.891 时，圆度由 0.888 升高至 0.942，纹波由 0.120 变为 0.060。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt14.4.csv（数据文件 L3Chm19Alt76.csv）

![L3Chm19Alt76 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt76.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.623, 0.773]（151 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.03°。主段 m∈[0.651, 0.769]，Ne=9，α∈[4.64°, 89.97°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.623, 0.669] | 0.956 | 0.045 | 0.021 | 0.0123 |
| [0.673, 0.723] | 0.960 | 0.041 | 0.004 | 0.0118 |
| [0.726, 0.773] | 0.961 | 0.039 | 0.003 | 0.0122 |

结论：m 由 0.623 增至 0.773 时，圆度由 0.956 基本不变至 0.961，纹波由 0.045 变为 0.039。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt14.5.csv（数据文件 L3Chm19Alt77.csv）

![L3Chm19Alt77 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt77.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.634, 1.014]（381 点）；来源 augment:independent-multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.07°。主段 m∈[0.634, 1.014]，Ne=11，α∈[6.37°, 86.08°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.634, 0.760] | 0.954 | 0.047 | 0.022 | 0.0150 |
| [0.770, 0.887] | 0.956 | 0.045 | 0.018 | 0.0174 |
| [0.897, 1.014] | 0.962 | 0.039 | 0.005 | 0.0147 |

结论：m 由 0.634 增至 1.014 时，圆度由 0.954 基本不变至 0.962，纹波由 0.047 变为 0.039。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt7.3.csv（数据文件 L3Chm19Alt78.csv）

![L3Chm19Alt78 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt78.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.631, 0.978]（348 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.34°。主段 m∈[0.631, 0.851]，Ne=11，α∈[20.81°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.631, 0.755] | 0.923 | 0.080 | 0.093 | 0.0261 |
| [0.764, 0.871] | 0.945 | 0.057 | 0.026 | 0.0202 |
| [0.880, 0.978] | 0.950 | 0.051 | 0.004 | 0.0157 |

结论：m 由 0.631 增至 0.978 时，圆度由 0.923 升高至 0.950，纹波由 0.080 变为 0.051。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt14.6.csv（数据文件 L3Chm19Alt79.csv）

![L3Chm19Alt79 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt79.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.077]（1058 点）；来源 augment:independent-multistart。
- 分段：9 段（不连续成因 Ne_change×8），最大相邻角跃变 0.38°。主段 m∈[0.169, 0.707]，Ne=11，α∈[9.87°, 77.16°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.236] | 0.903 | 0.104 | 0.821 | 0.0595 |
| [0.263, 0.707] | 0.932 | 0.071 | 0.235 | 0.0284 |
| [0.708, 1.077] | 0.970 | 0.031 | 0.032 | 0.0122 |

结论：m 由 0.020 增至 1.077 时，圆度由 0.903 升高至 0.970，纹波由 0.104 变为 0.031。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt14.7.csv（数据文件 L3Chm19Alt80.csv）

![L3Chm19Alt80 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt80.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.634, 1.014]（381 点）；来源 augment:independent-multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.14°。主段 m∈[0.634, 1.014]，Ne=11，α∈[6.95°, 86.08°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.634, 0.760] | 0.963 | 0.038 | 0.076 | 0.0152 |
| [0.770, 0.887] | 0.966 | 0.035 | 0.065 | 0.0177 |
| [0.897, 1.014] | 0.964 | 0.037 | 0.023 | 0.0148 |

结论：m 由 0.634 增至 1.014 时，圆度由 0.963 基本不变至 0.964，纹波由 0.038 变为 0.037。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt5.2.csv（数据文件 L3Chm19Alt81.csv）

![L3Chm19Alt81 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt81.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.700, 1.173]（474 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.32°。主段 m∈[0.728, 1.139]，Ne=11，α∈[4.19°, 88.77°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.700, 0.857] | 0.969 | 0.031 | 0.000 | 0.0117 |
| [0.869, 1.039] | 0.976 | 0.024 | 0.000 | 0.0105 |
| [1.051, 1.173] | 0.981 | 0.020 | 0.000 | 0.0061 |

结论：m 由 0.700 增至 1.173 时，圆度由 0.969 升高至 0.981，纹波由 0.031 变为 0.020。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt5.3.csv（数据文件 L3Chm19Alt82.csv）

![L3Chm19Alt82 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt82.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.890, 1.157]（268 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.13°。主段 m∈[0.890, 1.038]，Ne=11，α∈[8.93°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.890, 0.985] | 0.956 | 0.045 | 0.027 | 0.0169 |
| [0.992, 1.074] | 0.964 | 0.037 | 0.008 | 0.0131 |
| [1.081, 1.157] | 0.972 | 0.029 | 0.004 | 0.0094 |

结论：m 由 0.890 增至 1.157 时，圆度由 0.956 升高至 0.972，纹波由 0.045 变为 0.029。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt8.1.csv（数据文件 L3Chm19Alt83.csv）

![L3Chm19Alt83 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt83.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.670, 1.119]（450 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.79°。主段 m∈[0.767, 0.965]，Ne=11，α∈[4.76°, 87.65°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.670, 0.796] | 0.960 | 0.041 | 0.000 | 0.0119 |
| [0.808, 0.965] | 0.963 | 0.037 | 0.000 | 0.0116 |
| [0.966, 1.119] | 0.971 | 0.030 | 0.000 | 0.0089 |

结论：m 由 0.670 增至 1.119 时，圆度由 0.960 升高至 0.971，纹波由 0.041 变为 0.030。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L3Chm19Alt15.3.csv（数据文件 L3Chm19Alt84.csv）

![L3Chm19Alt84 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L3Chm19Alt84.png)

- CHMPWM｜L3｜N=10｜K=19｜s₀=1｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[1.076, 1.154]（79 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.09°。主段 m∈[1.076, 1.118]，Ne=10，α∈[8.66°, 89.43°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.076, 1.102] | 0.973 | 0.027 | 0.004 | 0.0094 |
| [1.104, 1.128] | 0.974 | 0.027 | 0.004 | 0.0082 |
| [1.130, 1.154] | 0.976 | 0.025 | 0.004 | 0.0072 |

结论：m 由 1.076 增至 1.154 时，圆度由 0.973 基本不变至 0.976，纹波由 0.027 变为 0.025。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---
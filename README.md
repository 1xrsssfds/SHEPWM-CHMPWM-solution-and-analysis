# SHEPWM / CHMPWM 开关角正向求解交付集

## 概览

- 解分支总数 **2044**（族数 **44**）：VVVF 复现 **412** 条，表外解 **1632** 条。
- 分段总数 **9799**，其中 **1819** 条分支存在数学不连续。
- 全部 **2044** 条解均通过逐解方程残差验证，容差 `1e-4`。
- 所有结果由正向求解得到；未对官方 VVVFSim 表进行插值或人为延拓。
- VVVFSimulator 原始开关角表（341 个 CSV）单独保存在 `vvvf_tables/`，未作修改；正向求解输出单独保存在 `solutions/`。

## 数据来源与目录分层

- `vvvf_tables/`：VVVFSimulator 原始开关角表，逐字复制自 `D:/output`，文件名与内容均保持原样。
- `solutions/`：正向求解得到的 2044 条解分支，包含 VVVF 复现分支与表外解。它与原始表目录分离，避免把“输入表”和“求解输出”混在同一层。

## 快速开始

直接在浏览器中打开根目录的 `explorer.html` 即可离线浏览，无需网络或本地服务。

交互页面支持：

- 按类别（VVVF 复现 / 表外解）、电平、方法、族、角数筛选，以及文件名搜索。
- 表格列排序，显示 m 区间、点数、段数、Ne、圆度、WTHD、THD 与残差。
- 点击任一行查看该表的角度—电平—磁链图与完整指标；点击图可放大。
- WTHD–圆度散点图，可悬停查看文件名 / 指标并点击定位到表。
- 调制比 `m` 联动：滑条与 `◀ / ▶` 按钮按 `0.001` 步长改变，也可直接输入 `m`（精度 `0.001`）。
- 时刻联动：第二条滑条（`0–360°`，步长 `0.5°`，可输入）在线电压波形上绘制橙色游标并标出该时刻 `Vab`，同时在磁链轨迹上高亮对应点。

## 目录结构

| 路径 | 说明 |
| --- | --- |
| `README.md` | 本说明 |
| `explorer.html` | 交互式浏览页，离线可用：筛选 / 搜索开关角表并查看指标与逐表图 |
| `index.csv` | 唯一索引：族 / 拓扑 / 方法 / 角数 / 目标 / 初值来源 / 有解区间 / 复现关系。<br>`file` 为数据文件名，`display` 为展示名，`disp_kind` 取 `official` / `vvvf-extra` / `der` |
| `vvvf_tables/` | 341 个 VVVFSimulator 原始开关角表 CSV，逐字复制、未修改 |
| `solutions/` | 正向求解输出：2044 条解分支 CSV，列 `m,a1..aN,s0..sN`，按 m 升序 |
| `tables/` | 44 个族汇总 Markdown：族内对照表 + 每表结论 + 图片引用 |
| `figs_all/` | 2044 张逐表图（全部解） |
| `figs_vvvf/` | 412 张逐表图（仅 VVVF 复现） |
| `scripts/` | 交付脚本：`she_solver.py`、`chm_solver.py`、`solution_analysis.py`、`visualize.py`；其余为核心支持模块 |
| `analysis/` | 逐表分析数据 |
| `analysis/analysis_segments.csv` | 逐表逐段明细：m 起止 / 行数 / Ne / 成因 |
| `analysis/analysis_flux.csv` | 逐表逐 m 采样点磁链与谐波指标 |
| `analysis/analysis_summary.csv` | 逐表汇总指标 |
| `analysis/analysis_stats.json` | 全解集统计 |
| `verification/` | 验证与完备性 |
| `verification/verify_report.csv` | 逐解残差验证 |
| `verification/summary.json` | 解集汇总统计 |
| `verification/completeness_audit.csv` | 完备性审计逐锚点结果 |
| `verification/completeness_summary.json` | 完备性审计汇总 |

## 族定义与命名规则

族的定义为：**相同电平（L2 / L3） + 相同方法（SHE / CHM） + 相同开关角数 N**。

物理文件名沿用 VVVFSimulator 规律：

```text
{Lx}{My}{K}{Default|AltN}.csv
```

展示名由 `index.csv` 的 `display` 列给出：

- 官方 VVVFSim 表沿用原名，整数 `Alt` 连续排列，保持官方排列顺序不变。
- 表外分支及超编号复现分支以小数点后缀表达，例如 `L2Chm11Alt8.1`。
- 衍生项按开关角矢量最近邻插入到对应官方表之后，不占用整数序号、不打断官方表连续序列。
- 物理文件名（`file` 列）保持不变，以保证逐表图、族 Markdown 图片链接与验证报告一致；界面与族 Markdown 均显示展示名。

## 逐表图

逐表图纵向自上而下：

1. 每个开关角 `α–m` 轨迹；
2. 该角下方紧跟其对应电平 `s→s` 随 m 的变化曲线；
3. 末行按段自左向右绘制磁链轨迹并标注 m 区间。

族汇总 Markdown 当前使用 GitHub raw URL 引用图片，便于在仓库页面直接显示。若需在本地离线恢复绝对路径引用，可在交付目录内执行：

```bash
python scripts/visualize.py --img-base D:/solutions_all
```

若需切换到其它仓库地址，将 `--img-base` 替换为对应 raw 前缀，例如：

```bash
python scripts/visualize.py --img-base https://raw.githubusercontent.com/<用户>/<仓库>/<分支>
```

## 波形与磁链口径

交互页中的线电压与磁链按 `main.py` 口径计算：

- 合并 A / B / C 三相 `0 / -120° / +120°` 事件边沿；
- 半波中心对称；
- 横轴采用 `+30°` 显示偏移；
- 磁链按同一口径积分，并使用等比例坐标绘制，不被压扁。

底层开关角采用自适应降采样：每表不超过 160 点，保留首尾、均匀骨架、曲率关键点与跳变两侧，区间内线性插值恢复。

## 完备性审计

`verification/completeness_audit.csv` 记录补充搜索之前的审计结果。要在本解集上重新评估，运行：

```bash
python scripts/solution_analysis.py --audit
```

该命令会覆盖 `verification/` 下对应文件。

## 重新生成

数据变更后，在交付目录内重新生成浏览页与族 Markdown 图片引用：

```bash
python scripts/visualize.py
```

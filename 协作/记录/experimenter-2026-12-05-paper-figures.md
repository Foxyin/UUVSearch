# experimenter 记录 — 论文图 T-FIG-02/03（2026-12-05）

## 1. 任务与对象

- 任务：T-FIG-02（fig4 三条阈值线加图例、重跑并确认其余六图不变）+ T-FIG-03（附录 Fig A1：P5 的 1.5× 能量 Δ 与删失率并列）+ 本轮记录（交付物第 1 项）。
- 对象：`scripts/paper_figures.py`；输入只读 `results/gate2_20261203/gate2_summary.json` 与各 run 的 `episodes.csv`（final 行）。
- 分支：`feat/gate1-protocol`；开工 HEAD `4e69572`。不训练、不改 `results/`。

## 2. 做了什么

1. **fig4 三条阈值线 + 图例**（`scripts/paper_figures.py:375-419`）
   - 每图三条竖线：MDE（`:`, 黑）、20%×参照中位（`--`, 灰）、实际阈值 `actual = max(ref20, mde)`（`-.`, 深灰）。
   - 加断言：`abs(max(0.20*reference_median_ttf, mde_steps) - threshold_steps) <= 1e-6`，五图全过（否则 `SystemExit`）。
   - 图例 5 项（P1、P2、MDE、20%、actual）移到轴下 3 列；manifest 的 `numbers.thresholds` 记录每图 `mde` / `ref20` / `actual`。
2. **`--figs` 子集重建**（`:669`）
   - `--figs fig4,figA1` 只重建指定图；manifest 采用“保留未重建条目、替换本批条目”的合并逻辑，全量运行仍重建 8 图。
3. **Fig A1**（`figA1_p5_energy`，`:612` 起，新增）
   - 左：P5（C4_1.5 − C0）每图 Δ 与 95% CI（`gate2_summary.json` 的 `p5_by_algo` 合并 dqn+sac），0 线先画、误差棒后画，M5 标注 `M5 = -69: censoring 75.7% vs 71.3%`。
   - 右：C0（2.5×）与 C4_1.5（1.5×）每图删失率并列柱；`_pooled_censoring()` 按 cond/algo/seed 聚合，每臂 n=3000。
   - 产物：`paper/figures/figA1_p5_energy.pdf` / `.png`；manifest 增 `figA1` 条目（来源、行数、数字、命令）。
4. **只重建 fig4/figA1 的字节核验**
   - 重建前对 fig1/2/3/5/6/7 的 PDF+PNG 共 12 个文件取 SHA256，重建后比对，`diff_count = 0`（两次子集重建各核一次）。
5. **分支切换事故**
   - 执行中发现工作树被 owner 切到 `main`（`3f46f47`，含 T-FIG-01 cherry-pick `8ce7fbf`），`envs/maps/factory.py` 不存在，脚本报 `ModuleNotFoundError`；
   - `git switch feat/gate1-protocol` 切回（HEAD `4e69572`），未提交的 `scripts/paper_figures.py` 随分支保留；`paper/materials/` 为他人未跟踪目录，未动、未提交。

## 3. 证据

### 3.1 fig4 阈值（五图；`threshold_steps` 断言全过）

| 图 | MDE | 20%×参照 | actual=max |
|---|---|---|---|
| M1 | 5.20 | 7.00 | 7.00 |
| M2 | 5.06 | 7.60 | 7.60 |
| M3 | 4.80 | 7.40 | 7.40 |
| M4 | 9.57 | 14.80 | 14.80 |
| M5 | 8.61 | 9.30 | 9.30 |

- 五图上 20% 参照均比 MDE 更严，`actual` 与 20% 线**完全重合**（数据事实，未做视觉偏移）。
- 六图哈希：`Compare-Object` 结果 `0` 行差异（PDF+PNG 共 12 文件）。

### 3.2 Fig A1 数字（`paper/figures/manifest.json` 的 `figA1.numbers`）

| 图 | P5 Δ [95% CI] | 删失率 C0(2.5×) | 删失率 C4_1.5(1.5×) | n/臂 |
|---|---|---|---|---|
| M1 | 1.0 [1,2] | 0.1240 | 0.2357 | 3000 |
| M2 | 0.0 [0,1] | 0.1627 | 0.2780 | 3000 |
| M3 | 0.0 [0,0] | 0.2757 | 0.3617 | 3000 |
| M4 | 0.0 [−1,0] | 0.2780 | 0.4073 | 3000 |
| M5 | −69.0 [−70,−68] | 0.7133 | 0.7567 | 3000 |

- 读法（只描述）：M1–M4 的 Δ 中位为 0–1 步、CI 窄；M5 的 −69 步与 1.5× 臂更高删失率（75.7% vs 71.3%）同时出现，不能读作“更快”。
- 左图 0 线不再遮挡 M2–M4 的点（已把 `axvline(0)` 放到 `errorbar` 之前）。

## 4. 结论

- T-FIG-02 完成：fig4 三条阈值线可读，图例与 manifest 一致；其余六图字节未变（`diff_count=0`），满足“只变被改图”的验收。
- T-FIG-03 完成：Fig A1 把 P5 的 Δ 与删失率并置，M5 的负 Δ 与高删失同时可见，避免把截断伪影误读为加速。
- 20%×参照与 actual 在五图完全重合，是 `threshold_steps = max(20%×ref, MDE)` 的直接结果；若论文需要三条线视觉可分，只能在 caption 说明或改画表格，不能用偏移造假。

## 5. 卡点

- 共享工作树被其他角色切到 `main`，导致脚本 import 失败；已切回 `feat/gate1-protocol`，未丢改动。建议后续跨角色长任务开始前先断言分支，并在记录里写明。
- `paper/materials/`（课程 docx）是他人未跟踪目录，本记录与提交均未包含。

## 6. 机制反馈

- 帮上忙的规则：`docs/04-maps` 之外的产物路径限定（`scripts/` + `paper/figures/`）让 T-FIG-01/02 的改动边界清晰；`--figs` 子集 + 哈希比对把“其余图不变”变成可验收的证据。
- 碍事的规则/缺口：T-FIG-01 时 “只写 scripts/ 与 paper/figures/” 与 “记录是交付物” 字面冲突，导致 T-FIG-01 未写记录；本轮 brief 已显式把记录列为第 1 项交付物，建议以后把“记录文件 + README 索引”写进每轮 brief 的固定交付清单。
- 缺的规则：同一工作树多角色切换分支没有提示；建议实验脚本启动时打印/断言 `git rev-parse --abbrev-ref HEAD`，并在 owner 切分支前知会 experimenter。

## 7. 下一步

- writer 接图时以 `paper/figures/manifest.json` 的 `numbers` 与 `command` 为准写 caption；fig4 的 caption 需注明“20% 与 actual 在五图重合”。
- 若期刊要求 Fig A1 的 M5 −69 有单独解释，直接引用本记录 §3.2 的删失率并列值，不要写“更快”。

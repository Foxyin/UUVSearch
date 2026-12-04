# experimenter 记录 — Fig A2 训练进度曲线（2026-12-05）

## 1. 任务与对象

- 任务：补附录 Fig A2（E1 训练进度曲线：200k 内检查点的 KM 中位 TTF，5 图一行或 2×3 布局）；改 `scripts/paper_figures.py`，`--figs figA2` 单独可跑；manifest 加条目；不动其余图；同时把 brief 模板的“记录”改为第 1 项交付物。
- 对象：`results/expl_training_progress_20261204/episodes.csv`（只读，4800 行 = 2 algo × 4 step × 2 map × 300 seed）；`experiments/logs/` 下无逐检查点评估 CSV。
- 分支：`feat/gate1-protocol`（开工前工作树再次被切到 `main`，已切回）；不改 `results/`、不训练。

## 2. 做了什么

1. **Fig A2 函数**（`scripts/paper_figures.py`，`figA2_training_progress`，新增约 55 行）
   - 读 E1 CSV；`method` 解析为 `algo:step_<n>`；按 map × algo × step 分组，要求每组恰 300 行（不足即 `SystemExit`）。
   - 每点用 `utils.metrics.km_median(steps, success)` 计算 KM 中位 TTF（删失用 steps，事件=success）；同一函数同时算删失率。
   - 布局 1×2（M1、M4），DQN 实线圆点、SAC 虚线方点，共享 y 轴；图底注记写明实际数据网格与缺失网格。
2. **`--figs figA2`**：`main()` 的 `order` 与 `builders` 注册 figA2；只重建该图，manifest 保留其余 8 条。
3. **manifest**：新增 `figA2` 条目，`rows_used` 含 `n_episodes=4800`、`checkpoints=[20000,60000,100000,200000]`、`maps=[M1,M4]`、`missing_grid`（40k–180k 与 M2/M3/M5 无评估）；`numbers` 记录每图每算法每检查点的 KM 中位与删失率。
4. **brief 模板**：`协作/启动提示词.md` §C 的 brief 模板新增“交付物 1（必写）：记录文件 + README 索引行；不写视为未完成”。
5. **旧图不变核验**：生成 A2 前后对 fig1/2/3/4/5/6/7/A1 的 PDF+PNG 共 16 文件取 SHA256，`diff_count=0`。

## 3. 证据

### 3.1 Fig A2 数字（KM 中位 TTF，步；括号为删失率）

| 图 | 算法 | 20k | 60k | 100k | 200k |
|---|---|---|---|---|---|
| M1 | DQN | 35 (.083) | 30 (.177) | 30 (.130) | 28 (.123) |
| M1 | SAC | 55 (.190) | 33 (.210) | 28 (.080) | 25 (.060) |
| M4 | DQN | 120 (.263) | 108 (.277) | 133 (.387) | 95 (.200) |
| M4 | SAC | 163 (.327) | 145 (.433) | 101 (.310) | 87 (.160) |

- 每点 n=300（同一批 eval seeds 1000–1299，CRN 与 Gate 2 一致）。
- 读法（只描述）：M1 两算法都随训练步数下降并收敛到 25–28 步；M4 的 DQN 在 100k 出现 108→133 的回弹，SAC 单调下降；M4 的删失率始终高于 M1。

### 3.2 数据网格事实（与 brief 的差异）

- `results/` 中只有 E1 的 **4 个检查点**（20k/60k/100k/200k）与 **2 张图**（M1/M4）；不存在 40k/80k/120k/140k/160k/180k 的评估 CSV，也不存在 M2/M3/M5 的逐检查点评估 CSV。
- `experiments/checkpoints/gate2_*/` 虽每 20k 存了 checkpoint，但没有对应的评估 CSV；要补 20k 网格需新跑评估（不训练）：M1/M4 补 6 点×2 algo×2 map×300 = 7,200 回合；加 M2/M3/M5 再 +21,600 回合（共 28,800）。
- 因此 Fig A2 只画现有网格，图内注记与 manifest `missing_grid` 均写明缺失，不用插值/不造点。

### 3.3 旧图不变

- `Compare-Object` 结果 `0`（16 个 PDF/PNG 文件的 SHA256 前后完全一致）。

## 4. 结论

- Fig A2 已生成：`paper/figures/figA2_training_progress.pdf/.png`，`--figs figA2` 可单独重建；其余 8 图字节未变。
- brief 模板已把“记录”列为第 1 项交付物（`协作/启动提示词.md` §C）。
- 曲线本身只支持描述性读法：M1 收敛、M4 训练进度更慢且 DQN 有回弹；不写“显著”或方法优劣。

## 5. 卡点

- **数据缺口**：brief 要求“每 20k × 5 图”，现有 results 只有 4 点 × 2 图。补全需新跑评估（约 7,200 或 28,800 回合，纯评估、不训练），超出本轮“只读 results/”的授权；未自行开跑。
- 工作树在开工时又被切到 `main`，`utils/metrics.py`、`envs/maps/factory.py` 缺失导致脚本不可导入；已 `git switch feat/gate1-protocol` 切回，未丢改动。

## 6. 机制反馈

- 帮上忙的规则：`--figs` 子集 + SHA256 比对，把“不动其余图”从口头承诺变成可验收证据；E1 CSV 的 `method` 自带 `step_<n>`，让逐检查点分组无需额外映射。
- 碍事的规则/缺口：brief 写作时假设了不存在的数据网格（每 20k × 5 图），但 `results/` 只有 4 点 × 2 图；建议 owner 在写图任务前先让 experimenter 回一行“现有网格是什么”，或在 brief 里写“按现有网格出图并标注缺失”。
- 已落实：brief 模板新增“交付物 1 = 记录 + 索引”，避免再出现“记录漏写”。

## 7. 下一步

- 若 owner 要完整“每 20k × 5 图”：批准一次**纯评估**（不训练）——复用 `expl_training_progress.py` 的评估逻辑，从 `experiments/checkpoints/gate2_C0__{dqn,sac}__s0/step_*.pt` 评 40k–180k 六点；M1/M4 约 7,200 回合，加 M2/M3/M5 共 28,800 回合，产出新 tag 后 Fig A2 自动扩展（函数已按 CSV 的 step 集合自适应）。
- 写作侧用本记录 §3.1 的数字写 caption，并保留“仅 M1/M4、仅 4 检查点”的限制说明。

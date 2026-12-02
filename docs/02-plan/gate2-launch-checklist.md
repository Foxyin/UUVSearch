# Gate 2 启动清单（owner 维护，Gate 1 通过后逐项勾）

> 目的：Gate 1 一过就能开训，不在开训当天现攒配置。
> 状态：**未启动**（Gate 1 v3.11 收口中）。

## 0. 开训前置（缺一不可）

- [ ] Gate 1 v3.11 双过：1a′（MDE ≤20%×参照，5/5）+ 2b 对称（`max/min(三者) ≤1.15`，5/5）。
- [ ] `gate1_verdict_v38.json` 由 experimenter 提交，owner 独立复算一致。
- [ ] R1c 轻审（可合并进 R2）：只审 2b 判据实现与改强后的 `coverage_greedy` 是否引入新特权信息。
- [x] **用户批准 80 run**（m02653，5 训练 seed；本条已清）。
- [x] **预注册冻结**（2026-12-03 01:08；最早开训 2026-12-04 01:08）。
- [ ] `docs/02-plan/gate2-analysis-plan.md` 去掉 DRAFT、加冻结日期戳与 commit。
- [ ] `feat/gate1-protocol` 合回 `main`（owner 执行，需用户同意）。

## 1. 矩阵（80 run）

| 条件 | 检测 | 能量预算 | 观测 | runs |
|---|---|---|---|---|
| C0 | deterministic | 2.5× | 全观测 | 6 |
| C0c | deterministic | 2.5× | coverage-only（prob patch=0） | 6 |
| C1 | Pd .9 | 2.5× | 全观测 | 6 |
| C2 | Pd .7 | 2.5× | 全观测 | 6 |
| C3 | Pd .5 + Pfa .02 | 2.5× | 全观测 | 6 |
| C3c | Pd .5 + Pfa .02 | 2.5× | coverage-only | 6 |
| C4 | deterministic | 1.5× 与 4× 各半 | 全观测 | 12 |

- 每 run = 1 训练 seed（6 个：`s0`–`s5`）× 200k 步；`episodes_per_method_map` 仍为 1。
- 评估：每 run 后 **300 seeds/图 × 5 图**（1500 回合），`evaluation_seeds` 独立于训练 seed。
- 训练图：**M1**；评估图：M1–M5（M4/M5 是 held-out）。

## 2. 命名与目录

```
config/suites/gate2/<cond>_<seed>.yaml     # 生成，不手改
results/gate2_<YYYYMMDD>/<cond>_<seed>/    # episodes.csv / summary.json / meta.json / events.csv
results/gate2_<YYYYMMDD>/manifest.json     # 48 行：run_id / cond / seed / commit / config_hash
```

- `meta.json` 必须含：`commit`、`git_dirty`、`config_hash`、`suite_tag`、`evaluation_seeds`、`map_ids`。
- 断点续跑：已有 `summary.json` 且 `commit` 一致的 run 直接跳过；不一致则报错停，不覆盖。

## 3. 机时与并行

- 训练：200k 步 ≈ 35 min/run（单进程 97 步/s）。80 run 单进程 ≈ 45 h；**8 进程 ≈ 5.7 h**、10 进程 ≈ 4.6 h。
- 评估：1500 回合/run × 80 run ≈ 1 h（8 进程并行，可并进训练进程）。
- 并行：`OMP_NUM_THREADS=1`、`MKL_NUM_THREADS=1`；沙箱内多进程需 **danger-full-access**（命名管道）。
- 磁盘：每 run CSV ≈ 1500 行 × 22 列 ≈ 2 MB；80 run + 日志 < 800 MB。

## 4. 开训当天顺序

1. `git switch feat/gate1-protocol && git pull`；确认 `git status` 干净、commit 与清单一致。
2. 生成 48 份 suite yaml（脚本生成，不手写），`manifest.json` 落盘。
3. 先跑 **1 个 run 的 sanity**（C0_s0，200k 步），确认：success_rate 从 ~15% 升到 >80%、无 NaN、CSV 列齐全。
4. sanity 通过才放 8 进程全量；**sanity 不过就停，报 owner**。
5. 跑完先看 `make_tables.py` 的 6 对预设比较表，再写任何结论。

## 5. 停止与偏离

- 80 run 跑完即停，不因中途结果加 run、不加条件。
- 某 run 训练崩溃（success_rate 不升）：保留并报告；仅 `success_rate < random` 且 loss NaN 时标 `invalid` 单列。
- 任何偏离（改矩阵、改判据、改评估 seeds）→ 记 `docs/03-decisions/` + 重跑受影响 run + 重跑 Gate 1。

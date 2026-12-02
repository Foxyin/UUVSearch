# Gate 2 分析计划（预注册 · 已冻结）

> **状态：FROZEN（2026-12-03 01:08, Asia/Hong_Kong = commit 6e79c07 时间）。**
> 冻结人：`owner`；批准人：用户（m02653「批，5个吧」）。
> **最早合法开训时间：2026-12-04 01:08**（规则 §6.2：冻结后 ≥24 h 才允许开跑正式数据）。
> 冻结后任何改动 = 重跑 Gate 1 + 新 decisions 条目；规则 §6.2b 的“只重判”例外**不适用于本 Gate**。

## 0. 冻结记录

| 项 | 值 |
|---|---|
| 冻结时间 | 2026-12-03 01:08（HKT，= 本文件首个 FROZEN commit 6e79c07 的时间） |
| 冻结文件 commit | 见 `git log -1 -- docs/02-plan/gate2-analysis-plan.md`（本文件所在 commit） |
| 批准 | 用户 m02653；训练 seed 数 = **5**（0–4） |
| 矩阵 | **80 run**（C0/C0c/C1/C2/C3/C3c 各 10 + C4 20） |
| 每 run | 200k 训练步；评估 **300 seeds/图 × 5 图 = 1500 回合** |
| 评估 seed | **1000–1299**（所有方法/条件共用，CRN） |
| 训练地图 | 只用 M1（用户 2026-11-28 定） |
| 主检验族 | 6 个预设比较（P1–P6），Holm 校正 |

## 1. 主估计量

**CRN 配对 ΔTTF**：同一 `(map, seed)` 上方法 A 与方法 B 的 `t = steps`（删失用 `steps`）之差。
每个比较报：中位 Δ、bootstrap 95% CI（1000 次，`BOOTSTRAP_SEED=11`）、符号检验 p、Wilcoxon 符号秩 p（稳健性）。**不用“条件均值”作主报告**（长度偏差，issues E7）。

## 2. 预设比较（6 对，Holm 校正）

| # | 比较 | 检验的假设 |
|---|---|---|
| P1 | DQN(C0) vs `coverage_greedy`(C0) | H1：确定性检测下无显著差异 |
| P2 | SAC(C0) vs `coverage_greedy`(C0) | H1（同上，异算法） |
| P3 | [DQN(C3) − DQN(C0)] vs [`coverage_greedy`(C3) − `coverage_greedy`(C0)] | H2：退化下学习型的相对变化 |
| P4 | DQN(C3) vs DQN(C3c)（信念观测 vs 覆盖-only 观测） | H4：信念观测的增益只在退化时出现 |
| P5 | 各方法（C4，1.5× 能量）vs 同方法 C0 | H3：能量越紧，学习型优势越大 |
| P6 | SAC(C3) vs DQN(C3) | 算法差异（exploratory，不作强结论） |

- `coverage_oracle` 与 `coverage_ref` 只作**参照线**画进图，**不进入 P1–P6**（避免与 2b 的判据混用）。
- 每对比较的 n = 5 maps × 300 eval seeds × 5 train seeds（若两方法训练 seed 不同，按 train seed 分层后合并；分层结果单列）。

## 3. 判读规则

- 效应阈值：**|Δ| ≥ 20% × 参照中位** 才允许写“更快/更慢”；小于此一律写“不可区分”。
- **噪声地板**：300 seeds/图 的 MDE（80% 功效、α=.05 双侧）= M1 5.2 / M2 5.1 / M3 4.8 / M4 9.6 / M5 8.6 步。**小于该图 MDE 一律报“不可区分”**；两个门槛取**更严者**。
- MDE 由 `scripts/check_gate1.py --mde` 从 Gate 1 配对 ΔTTF 方差算出并写入 `gate2_prereg.json`；Gate 2 只用该冻结值，不事后重算。
- `p` 值只作辅助；主结论看 CI 是否跨 0 **且** |Δ| 是否过阈值。
- P1–P5 用 Holm；P6 标 exploratory，不进 Holm 家族（单独报，不作结论）。

## 4. 次要指标

成功率（Wilson 95% CI）、energy、`false_alarm_contacts`、`wasted_steps`、`coverage_detected`、路径长度。
KM 曲线仅作图示与次报；RMST 作稳健性。

## 5. 训练与评估协议

- 训练 seed：**0,1,2,3,4**；每条件每算法 5 个 seed，**全部报告**，不挑最好。
- 每 run 200k 步，DQN/SAC 用各自 `config/algo/*.yaml`，不改超参；`ε` 线性衰减按既有配置。
- 评估：`deterministic=True`（argmax），`best.pt` 与 `final.pt` **都评**，主表用 `final.pt`，`best.pt` 放附录（SAC 有训练/评估 gap）。
- 评估 seed：1000–1299；同一 `(map, seed)` 在所有方法/条件间复用（CRN）。
- 结果落 `results/gate2_<date>/<cond>_<algo>_s<seed>/`，含 `episodes.csv` + `summary.json` + `meta.json`。

## 6. 无效 run 规则

- 训练崩溃（success_rate 不升）：**保留并报告，不重跑替换**。
- 仅当 `train/success_rate < random` **且** loss 出现 NaN 时标 `invalid` 并单列；是否剔除由本规则定，不事后挑。
- 剔除上限：每条件每算法 ≤1 个 seed；超过则整条件标 degraded，结论降级为“探索性”。

## 7. 停止规则

- 80 run 跑完即停，不因中途结果加 run、不加条件。
- 若 48 h 内未跑完，按已完成 run 分析并把未完成标 `incomplete`，不补跑（除非 owner 记新 decisions）。

## 8. 偏离处理

任何偏离（改判据、加 run、改估计量、换评估 seed 区间）→ 记录在本文件 + decisions + **重跑 Gate 1**。

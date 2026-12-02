# Gate 2 分析计划（预注册草案）

> **状态：DRAFT — 未冻结。** 冻结条件：owner 定稿 + 用户批准 Gate 2 + 打上日期戳。
> 冻结后任何改动 = 重跑 Gate 1 + 新 decisions 条目（规则 §6.2/§6.3）。

- 草案日期：2026-12-03
- 计划版本：对应 `plan v3.11`
- 预期数据：48 run（C0/C0c/C1/C2/C3/C3c/C4），每 run 200k 训练步；
  评估 **300 seeds/图 × 5 图 = 1500 回合/run**（v3.11 由 20 提到 300；100/200 不足以让 MDE ≤20%，见 decisions §23.3）

## 1. 主估计量

**CRN 配对 ΔTTF**：同一 `(map, seed)` 上方法 A 与方法 B 的 `t = steps`（删失用 `steps`）之差。
每个比较报：中位 Δ、bootstrap 95% CI（1000 次，`BOOTSTRAP_SEED=11`）、符号检验 p、
Wilcoxon 符号秩 p（稳健性）。**不用“条件均值”作主报告**（长度偏差，见 issues E7）。

## 2. 预设比较（6 对，Holm 校正）

| # | 比较 | 检验的假设 |
|---|---|---|
| P1 | DQN(C0) vs `coverage_greedy`(C0) | H1：确定性检测下无显著差异 |
| P2 | SAC(C0) vs `coverage_greedy`(C0) | H1（同上，异算法） |
| P3 | [DQN(C3) − DQN(C0)] vs [`coverage_greedy`(C3) − `coverage_greedy`(C0)] | H2：退化下学习型的相对变化 |
| P4 | DQN(C3) vs DQN(C3c)（信念观测 vs 覆盖-only 观测） | H4：信念观测的增益只在退化时出现 |
| P5 | 各方法（C4，1.5× 能量）vs 同方法 C0 | H3：能量越紧，学习型优势越大 |
| P6 | SAC(C3) vs DQN(C3) | 算法差异（exploratory，不作强结论） |

## 3. 判读规则

- 效应阈值：**|Δ| ≥ 20% × 参照中位** 才允许写“更快/更慢”；小于此一律写“不可区分”。
- **噪声地板（新增，Gate 1 实测）**：300 seeds/图 的 MDE（80% 功效、α=.05 双侧）为
  M1 5.2 / M2 5.1 / M3 4.8 / M4 9.6 / M5 8.6 步。**小于该图的 MDE 一律报“不可区分”**；
  两个门槛（20% 与 MDE）取**更严者**。MDE 由 `scripts/check_gate1.py --mde` 从 Gate 1
  配对 ΔTTF 方差算出并写入 `gate2_prereg.json`，Gate 2 只用该冻结值，不用事后重算。
- `p` 值只作辅助；主结论看 CI 是否跨 0 **且** |Δ| 是否过阈值。
- P1–P5 用 Holm；P6 标 exploratory，不进 Holm 家族（单独报，不作结论）。
- 训练崩溃（success_rate 不升）：**保留并报告，不重跑替换**。仅当
  `train/success_rate < random` 且 loss 出现 NaN 时标 `invalid` 并单列；是否剔除由预注册规则定，不事后挑。

## 4. 次要指标

成功率（Wilson 95% CI）、能源、`false_alarm_contacts`、`wasted_steps`、`coverage_detected`、路径长度。
KM 曲线仅作图示与次报；RMST 作稳健性。

## 5. 停止与偏离

- 48 run 跑完即停，不因中途结果加 run。
- 任何偏离（改判据、加 run、改估计量）→ 记录在此文件 + decisions + 重跑 Gate 1。

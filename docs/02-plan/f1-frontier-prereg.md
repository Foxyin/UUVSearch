# F1 预注册：全局覆盖记忆 + 前沿势（新确认性实验块）

> **状态：DRAFT → 冻结后开跑。** 本块独立于 Gate 2 的 P1–P6；不修改、不重解读已有结论。

## 1. 假设

Gate 2/3 显示：RL 的失败 100% 是能量耗尽或慢成功（无"走满步数"），案例中 373 步只经过 43 格、重复 88.5%、轨迹为窄带锯齿。据此：

**H-F1**：C0 的分布外差距至少部分源于"局部即时覆盖奖励导致的条带锁死"。加入 (a) agent 自维护的全局访问图、(b) 前沿势奖励后，M4 与 M5 上与 `coverage_greedy` 的差距缩小 ≥20%，且 M1 不退化。

## 2. 改动规格（实现时不得偏离）

### 2.1 观测（`obs.mode: frontier_v1`）
- 局部 11×11 × 3：coverage、probability、obstacle（去掉 uncertainty —— 恒等于 1−coverage，已验证）；
- 全局 7×7 × 2：visited 降采样、belief 降采样（均为 agent 自身记忆，非特权全图）；
- 状态 4：`x_norm, y_norm, sinψ, cosψ`；
- 总维 **465**。旧的 `obs.mode: v1`（488 维）保留为默认，Gate 2 复现不受影响。

### 2.2 奖励（PBRS）
- `Φ(s) = −d_frontier(s) / D_diag`，`d_frontier` = 从 AUV 当前格到最近"未覆盖自由格"的 BFS 距离；
- `r_shape = β · (γ·Φ(s') − Φ(s))`，`β = 1.0`，`γ = 0.99`；
- 势函数在**训练期**用仿真器已知自由空间计算（评估期不参与决策）；此特权必须在论文 limitations 披露。

### 2.3 不变项
算法超参、200k 步、buffer、动作空间、检测层、能量、碰撞处理全部不变。

## 3. 条件与规模

| 条件 | 训练图 | 算法 | seeds | run |
|---|---|---|---|---|
| F1a | M1 | DQN, SAC | 0,1,2 | 6 |
| F1b | M1–M3 轮换 | DQN, SAC | 0,1,2 | 6 |

评估：M1–M5 × 300 eval seeds（1000–1299）× {final, best}，deterministic，能量 2.5×。

## 4. 对照

`C0` 的 seeds 0–2（final），CRN 键 `(map, eval_seed)`。基线仍是 `coverage_greedy`。

## 5. 判据（三条全过才算 F1 成功）

| 编号 | 判据 |
|---|---|
| F1-C1 | M4 上 `gap_F1 − gap_C0` 的中位改善 ≥ 20% × gap_C0（配对 bootstrap 95% CI 不跨 0） |
| F1-C2 | M5 同 F1-C1 |
| F1-C3 | M1 不退化：`gap_F1 ≤ gap_C0 + 3 步` |

- `gap_X = median(TTF_X) − median(TTF_greedy)`，删失用 steps；
- 三判据 Holm 校正 α=0.05；
- 无论方向如实报告，失败即失败。

## 6. 无效与偏离

- run 缺失或 `episodes.csv` ≠ 3000 行 → 该 run 无效；
- 任何偏离 §2 → 必须先写 decisions 再跑，不得静默改；
- 不得用 F1 结果回头修改 Gate 2 的 P1–P6。

## 7. 冻结

| 项 | 值 |
|---|---|
| 冻结时间 | 2026-12-04 21:05（本地） |
| 冻结 commit | 本文件首次提交（git log --follow 可查） |
| 开跑时间 | 2026-12-04 21:40（见 decisions §32.5 的冻结-开跑间隔例外） |

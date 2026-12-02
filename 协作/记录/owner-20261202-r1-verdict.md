# owner 记录：R1 审查结果裁决（2026-12-02）

## 1. 任务与对象

- 对象：`协作/评审/survey-2026-12-02-项目.md`（R0）、`协作/评审/review-2026-12-02-gate1-and-phase0.md`（R1，正式）。
- 任务：独立核对 R1 的 5 项必改是否成立，裁决处置，写入计划与决策。

## 2. 做了什么

1. 复读 R1 全文（§1 判据审计 / §2 A1–A8 / §3 必改 / §4 建议 / §5 可忽略 / §6 机制反馈），逐条对照我 12-02 的裁决记录。
2. **独立核对**（不看 R1 结论先查代码）：
   - `grep np.random` 于 `scripts/run_suite.py` → 无 `np.random.seed`；`random_search.py:25`、`greedy_prob.py:72/81`、`info_gain.py:65/73/82`、`bayes_myopic.py:93/106/112/117/123`、`online_lawnmower.py:136/149/159/170` 走全局 → B1 成立。
   - `online_lawnmower.py:72` `cov = self.env.info_map.coverage > 0` → B4 成立（读全局覆盖）。
   - `info_gain.py:85` 读 `env.info_map.probability`（全局后验）、`:109` `get_detection_probability` 在确定性档也被调用 → B5 成立。
   - `bayes_myopic.py:102` 改写 `self.env.info_map.probability[target] *= 0.01`（越界写 env）→ S7 成立。
3. 裁决并落盘：decisions §20、plan v3.8（§4 四档信息标注、§6 Gate 1 降级说明、§9 B1 收紧、§9.1 写作义务）、WBS T-G1-16…19 + T-R1b-01、规则 §6.1/§6.2、问题清单 E9–E11、STATUS。
4. 写 experimenter 第五轮提示词（入职文档 §13）。

## 3. 证据

- 三代覆盖轮 `path_at_95` 逐 (map,seed) 500/500 零差异（R1 §1.1；与此前我核对的 v3.6 数字一致）。
- 1b 剔除样本 97/143 为“双方都删失”（R1 §1.2）。
- 两轮同协议 greedy_prob 剔并列 0.576 → 0.608（B1 的实测后果）。

## 4. 结论

R1 判定“部分正当”成立。Gate 1 由 PASS 降为条件性通过；在 B1 修完并重跑前，1a/1b 的显著性结论只能算“在不可复现的 RNG 上得到”。我的处置与 R1 建议的差异只有一处：B4 我选“降级标注”而非“改实现”（改实现会改变基线强度，需另立消融；标注+limitations 足以守住结论边界）。

## 5. 卡点

- 无外部卡点。内部：第五轮重跑（3500+1500）约 40–60 min，R1b 复核 0.5 天。

## 6. 机制反馈

- 这轮是“owner 判 PASS → reviewer 找出换尺子”的典型；**若 R1 只在 Gate 2 之后做，48 个 run 会全部白跑**。建议把“阶段审查”写死在 Gate 之间（已入规则 §7.1）。
- 我自己的失误：R0/R1 提示词里都写了“先跑通 tests”，但没要求 reviewer **独立复算旧轮**；下次阶段审查清单应默认包含“用新判据回算旧数据”。

## 7. 下一步

第五轮（T-G1-16…19）→ R1b 复核 → 报用户批 Gate 2。

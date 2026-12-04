# 评审：Gate 1 v3.12 的 2b 判据改动——构念效度审查（R1c）

- 对象：v3.12 把 2b 从「对称 15% 带 max/min(三者)≤1.15」改为「2b-i `greedy≤oracle` + 2b-ii `min(o,g)≤ref`」（方向性核查，无硬带），审其构念效度
- 数据：`results/gate1_r1fix_20261203/`（搜索 3500 + 覆盖 1500，2026-12-02 产出，只重算不重跑）、`gate1_verdict_v38.json`、`docs/02-plan/gates.md`、decisions §22–§25、plan v3.12 块、`scripts/check_gate1.py` v38（commit `9c4e577`）、`results/gate1_cov2_greedy100/`（lane-greedy，仅佐证）
- 效力：正式
- 结论：**构念有效，但披露不足**（不是「为让结果通过而改」；存在一条规则合规缺口必须补）
- 必改数：3（M1–M3 均为披露/标注/冻结地位，不涉及任何数字改动）

---

## §1 四问逐条

### Q1 旧判据在 v3.8 数据上是否同样 FAIL？——是（对称版 4/5 FAIL），但证据要拆开看

把 R1b-F2 修正的对称带 `max/min(三者) ≤ 1.15` 应用到 v3.8 覆盖数据（`gate1_r1fix_20261203/coverage_episodes.csv`，p95 中位 o/g/ref）：

| 图 | p95 oracle | p95 greedy | p95 ref | max/min(三者) | ≤1.15 |
|---|---|---|---|---|---|
| M1 | 76.5 | 67.0 | 77.0 | 77/67 = 1.149 | PASS（贴线） |
| M2 | 77.0 | 73.5 | 82.0 | 82/73.5 = 1.116 | PASS |
| M3 | 72.0 | 66.0 | 72.0 | 72/66 = 1.091 | PASS |
| M4 | 147.0 | 132.5 | 148.5 | 148.5/132.5 = 1.121 | PASS |
| M5 | 111.0 | 103.5 | 137.0 | 137/103.5 = **1.324** | **FAIL** |

→ **4/5，FAIL**。与 owner §23.4「现 4/5（M5 1.324）」一致；我上一轮 R1b 独立复算同值。

但两点必须说清，否则「旧判据也 FAIL ⇒ 不是为过而改」这个推理不成立：

1. **旧判据有两种读数**。v3.6/v37 的**实现版**是非对称的（`max(两基线)/min(三者)`，ref 只进分母），它在 v3.8 数据上是 **5/5 PASS**（最大 1.142）。也就是说，v38 之前 2b 本来就 PASS——v3.12 没有把任何 FAIL 翻成 PASS。
2. **改强 greedy 后对称带更差（2/5）**：decisions §24.2 佐证行用 lane-greedy 数据（`gate1_cov2_greedy100/`）得 1.176/1.197/1.007/1.125/1.317。M1 从 1.149 恶化到 1.176 的原因是**新 greedy 更快**（65.5 < 67）。一个"变快反而破线"的判据测的是"三控制器聚合度"，而 ref 是故意盲的、设计上就该慢——要求它距最优 ≤15% 是**结构不可达**（§24.2 的论证成立，与 F3 同类错误）。

**Q1 结论**：v3.12 的改动不是"为了让结果通过"——2b 在旧实现版判据下已 PASS，对称版 FAIL 是 R1b-F2 裁决（撤销虚假的"三控制器 ≤15%"表述）逼出来的修复，而非 v38 结果逼出来的翻盘。但"旧判据同样 FAIL"这句话只在对称读数下成立，论文里引用时必须带"对称版"三个字。

### Q2 五个控制器全慢 3 倍，2b-i/2b-ii 是否仍 PASS？——会，而且 1a′ 也一样

- 2b-i `greedy ≤ oracle`：不等式两边同乘 3 不变 ⇒ PASS。
- 2b-ii `min(o,g) ≤ ref`：ref 同为盲控制器，同尺度减速 ⇒ PASS。
- 1a′（MDE ≤ 20%×oracle 中位）：MDE 与阈值同乘 3，比值不变 ⇒ PASS。2a 与速度无关。

⇒ **整套 v3.12 判据对全体等比减速不变**：一个"所有控制器都比最优慢 3 倍"的世界会得到和现在完全相同的 5/5。这不是 2b 的独有缺陷——任何纯相对/一致性判据都测不出绝对平庸，1a′ 也不例外。因此必须有一句成文披露（见 M2）：Gate 1 认证的是"协议可解析性 + 控制器一致性"，**不是**基线绝对效率；绝对效率在附录只报不判，基线"有意义"的论证由 Gate 2 的 RL-vs-基线比较承载、其解释边界由该附录限定。

### Q3 原对称带想防两件事：基线太弱、参照太慢。新判据防住了吗？

**基线太弱**：2b-i 只防一个方向——"greedy 明显慢于 oracle"（greedy 是共享实现里更弱的那一方）。实测 greedy 反而处处**快于** oracle（差 4.76%–14.18%），所以 2b-i 目前防的是"两个共享实现的覆盖控制器不互相矛盾"，这是协议验证该测的构念（覆盖动力学可重复）。漏掉的是反向大分歧（greedy 远快于 oracle）——由 25% 软报警 + ≤17% 披露兜底，不进 Gate。可接受：反向分歧的"稻草人"担忧在方向性框架下不成立（greedy 更快不会让 oracle 显得像稻草人，除非差距大到互恰性失效，那时软报警触发）。

**参照太慢**：2b-ii `min(o,g) ≤ ref` 在 5 张图上全部平凡成立——ref 比 min(o,g) 慢 9.09%–32.37%（verdict 字段 `ref_slower_pct`），且 ref 是故意盲的，结构上永远最慢 ⇒ 2b-ii **不可能触发**（除非协议出 bug）。v3.12 的实质是把 ref 的角色从"效率锚"改为"**健全性下界**"：防的是"informed 输给 blind"这种协议退化。"参照太慢"这件事从此**只靠披露、不靠判据**——这在构念上成立（对称带测错了构念，见 Q1），但必须承认：若未来换图/换实现后 ref 退化到慢 100%，2b-ii 依然 PASS，Gate 不会响。建议加对称软报警（S1）。

**Q3 结论**：2b-i 防住了它该防的（共享实现互恰）；2b-ii 防"协议退化"（informed 不输 blind）。原意图中"参照太慢"一项被**有意重新定性而非防住**——这个定性是正确的一步（与 F3 同构），但论文必须明说，不能静默。

### Q4 limitations 段（英文，可直接进论文）

> The Gate-1 validation protocol was revised eight times before its final form, and two consequential revisions were adopted after the validation data had been collected: the replacement of the split-half Kendall-τ on Kaplan–Meier medians with a restricted-mean ranking, and the replacement of the symmetric 15% consistency band with directional consistency checks. We therefore present the Gate-1 results as post-hoc protocol validation rather than as a pre-registered success, and we report the outcomes of each superseded criterion on the same data in Appendix A.3. The final criteria certify measurement resolvability and controller consistency but not baseline near-optimality: they are invariant to a uniform slowdown of all controllers, and the absolute efficiency of the coverage controllers relative to computed lower bounds is reported without judgment. All confirmatory comparisons (Gate 2) follow an analysis plan frozen in a dated document before training.

4 句：承认 8 次修订与两次事后关键替换、把 Gate 1 定性为事后协议验证、点明判据的尺度不变性边界、用预注册把 Gate 2 与这一段切割开。诚实且不自毁。

---

## §2 必改（3 条）

**M1 冻结地位冲突（最高优先）**。`协作/协作规则.md:131-132`（§6.2）：「判据在其数据开始跑之前冻结……冻结后 ≥24 h 才允许开跑正式数据；冻结后变更判据 = 新 decisions + 重跑全套 pilot + 旧结论作废，**不允许只重判不重跑**」；`docs/02-plan/gates.md` 页头同样要求未满足的轮次标 `⚠ 未冻结`、**「其结论不得进入论文」**。v3.12 冻结于 2026-12-03 00:0x，数据 tag 产出于 2026-12-02 22:34——冻结晚于数据，且 v38 正是"只重判不重跑"。gates.md 的 v3.12 行没有 ⚠ 标记，STATUS 写「Gate 1 关闭」。二选一，不得静默：
- (a) gates.md v3.12 行加 `⚠ 未冻结`，论文配套句：「The final Gate-1 criteria were frozen after the validation data were collected; accordingly, Gate-1 outcomes are presented as protocol validation, and no claim of a pre-registered pass is made.」
- (b) decisions 新增豁免条：写明数据不可重跑（结论只会复现同一批数）、R1c 审查 + 双口径诊断替代 24h 冻结、并承担"结论不得表述为预注册通过"的限制。
判过标准：gates.md v3.12 行有 ⚠ 标记或 decisions 有豁免条，二者其一 + 上述英文句进 §9.1。

**M2 尺度不变性披露句**（Q2 的直接产出，进 §9.1）：
> All Gate-1 criteria are invariant to a uniform multiplicative slowdown of every controller: a configuration in which all controllers are three times slower than optimal would still satisfy 1a′, 2a, 2b-i and 2b-ii. The gate therefore certifies measurement resolvability and controller consistency, not baseline near-optimality; absolute efficiency of the coverage controllers (median path length relative to the L_plan/L_cov lower bounds) is reported without judgment, and claims about the meaningfulness of the classical baselines rely on the Gate-2 comparisons bounded by that report.

判过标准：该句或其等价文本出现在 plan §9.1 义务清单。

**M3 Q4 英文 limitation 段**（上文 §1 Q4 整段）进论文 limitations 或 §9.1，不得删减其两个核心断言（post-hoc validation、尺度不变性）。

## §3 建议（5 条）

**S1** 2b-ii 加对称软报警：`ref 慢于 min(o,g) 超 50%` 时 owner 复核 ref 实现是否退化（与 oracle–greedy 25% 软报警对应）。防止"参照太慢"从判据全面退化为披露后失去一切预警。不进 Gate 判定。
**S2** verdict provenance 补判据代码 commit：`gate1_verdict_v38.json` 的 `meta.commit = c5ca613` 是数据代码 commit；v38 判据代码在 `9c4e577`（verdict 生成 00:21:57 早于该提交 00:22:51）。补 `criteria_commit` 字段，否则"哪个判据代码生成的判定"不可由 JSON 自证。
**S3** 统一披露数字口径（三处互相矛盾）：「oracle–greedy 差 ≤17%」出自 lane-greedy 数据（76.5/65.5≈1.168），v3.8 数据实为 **14.18%**（verdict `gap_oracle_greedy_pct` 最大值，M1）；「ref 慢 5–32%」的下界 5% 疑似串列（4.76% 是 M2 的 oracle–greedy 差），verdict 正确值为 **9.09–32.37%**（`ref_slower_pct`），plan v3.10 块又写 8–32%。§9.1 披露句必须统一为 14.18% 与 9.09–32.37%（均对 `gate1_r1fix_20261203`），并注明口径（vs min(o,g)）。
**S4** decisions §24.2 佐证行补数据来源标注：对称值 1.176/1.197/1.007/1.125/1.317（2/5）用的是 lane-greedy 数据（`gate1_cov2_greedy100/`），与正文 4/5（原 greedy）不冲突但当前未标注，容易被后人读成矛盾。
**S5** 固定 1b 诊断双口径（主 5/6、字面 4/6）在论文中的位置：只出现在协议验证附录（与 KM τ=0.60、8 次修订、对称 sensitivity 4/5 同页），正文方法/结果段不出现。防"诊断数字被读者当判据"。

## §4 可忽略（3 条）

**I1** `gate1_verdict_v38.json` 中 `criterion2a` / `criterion2b_i` / `criterion2b_ii` 三个 detail 块重复同一 maps 数组（600 行 JSON 冗余，不伤正确性）。
**I2** 提案以 `gate1_cov2_smoke`（25 回合）作 smoke 证据——不影响任何判定，Gate 3 若启用需先满 500 回合。
**I3** M2 的 `coverage_ref` 有 1 条 `path_at_95` 缺失按 nanmedian 处理——§25.1 已注明并列口径仍 5/5，处理得当。

---

## §5 判定口径与敏感点留存

判定 = **「构念有效，但披露不足」**（§18.5 第二档）：2b-i/2b-ii 测的构念（共享实现互恰 + informed 不输 blind）正是协议验证该测的，且对称带的结构不可达已被数据证明（Q1）；不判"为过而改"。但冻结地位冲突（M1）、尺度不变性（M2）、事后修订叙事（M3）三项披露义务未清前，Gate 1 的论文叙事仍存在被审稿人一枪击穿的风险。

保留的敏感性问题清单（§9.1 必须并报，现有材料已覆盖）：① KM 分半 τ=0.60（诊断）与 RMST τ=0.867 并存的原因（KM 中位穿 S(t)≈0.5 平台的不稳定 + M5 三方法中位未定义）；② 1b 字面 4/6（greedy_prob/info_gain 与 random 不可区分，记方法学发现）；③ 判据 8 版修订、1a 统计量替换与 2b 重构均发生在数据之后；④ 对称 sensitivity 4/5（M5 1.324）；⑤ 绝对效率三把尺（path/L_plan 1.15–1.33×、path/L_cov 2.31–5.25×）只报不判。

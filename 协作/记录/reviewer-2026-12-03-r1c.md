# 记录：reviewer / R1c 构念效度审查

- **日期**：2026-12-03
- **角色 / ID**：`reviewer`
- **任务来源**：用户直接要求（m00419；`协作/入职与首个任务.md` §18，owner 落于 main `fd83cf4`）
- **对象**：Gate 1 v3.12 的 2b 判据改动（对称 15% 带 → 2b-i/2b-ii 方向性核查）；`docs/02-plan/gates.md`、decisions §22–§25、plan v3.12 块、`scripts/check_gate1.py` v38（`9c4e577`）、`results/gate1_r1fix_20261203/`（含 `gate1_verdict_v38.json`）、`results/gate1_cov2_greedy100/`、`协作/提案/gate1-greedy-strengthen-20261203.md`、`协作/记录/experimenter-2026-12-03-gate1-v312.md`
- **耗时**：约 1.5 小时

## 1. 我做了什么

1. 入职读取：启动提示词 B 段、入职与首个任务 §18（`git show fd83cf4:` 读取，HEAD 为 `9c4e577` 无 §18）、STATUS/gates/decisions §22–§25/plan v3.10–v3.12（fd83cf4 版）、上一轮 review-2026-12-03-r1b.md。
2. 核对 v3.12 判据的落地实现：`check_gate1.py` v38（`9c4e577`）与 `gate1_verdict_v38.json` 逐字段。
3. 四问取证：对称带在 v3.8 数据重算（复用 R1b 独立复算值 + verdict 字段核对）；2b-i/2b-ii 尺度不变性推演；披露数字三处交叉核对（plan/decisions/verdict）；冻结规则冲突核对（`协作/协作规则.md` §6.2 vs gates.md 页头 vs v3.12 行）。
4. 读 lane-greedy 提案与 experimenter v312 记录，确认 T-G1-25 撤销链与数字出处。
5. 写 `协作/评审/review-2026-12-03-criterion-validity.md` 与本记录。

## 2. 证据

- 命令：`git show fd83cf4:docs/STATUS.md`、`git show fd83cf4:docs/02-plan/gates.md`、`git show fd83cf4:docs/03-decisions/2026-11-28-decisions.md`、`git branch -a --contains fd83cf4`（= main）、读 `results/gate1_r1fix_20261203/gate1_verdict_v38.json`。
- 产物：`协作/评审/review-2026-12-03-criterion-validity.md`；本文件。
- 关键数字（v3.8 数据，`gate1_r1fix_20261203`）：
  - 对称带 max/min(三者)：M1 1.149 / M2 1.116 / M3 1.091 / M4 1.121 / **M5 1.324** → 4/5 FAIL；非对称实现版 5/5 PASS（最大 1.142）。
  - verdict v38：1a′ MDE 5.20/5.06/4.80/9.57/8.61 vs 阈值 7.0/7.6/7.4/14.8/9.3 → 5/5；2a 500/500×2；2b-i 5/5；2b-ii 5/5；`gap_oracle_greedy_pct` 最大 **14.18**（M1）；`ref_slower_pct` **9.09–32.37**。
  - 诊断：1a KM τ 均值 0.5467 / RMST 0.84；1b 主 5/6、字面 4/6。
  - 披露数字矛盾：「≤17%」出自 lane-greedy 数据（76.5/65.5=1.168）；「5–32%」下界 5 与 verdict 的 9.09 不符（4.76% 是 M2 的 oracle–greedy 差，疑串列）；plan v3.10 块写 8–32%。
  - provenance：verdict `meta.commit=c5ca613`（数据代码），v38 判据代码在 `9c4e577`，生成 00:21:57 早于提交 00:22:51。

## 3. 结论

- **构念有效，但披露不足**（§18.5 第二档）：2b-i/2b-ii 测的构念（共享实现互恰 + informed 不输 blind）正确；对称带要求故意盲的 ref 距最优 ≤15% 属结构不可达；v3.12 未翻盘任何 FAIL（2b 在旧实现版下已 PASS）。
- 必改 3：M1 冻结地位冲突（§6.2 vs v3.12，gates.md 未标 ⚠ 未冻结）；M2 尺度不变性披露句；M3 limitations 段（Q4 英文 4 句）。均为披露/标注，无数字改动。
- 建议 5：S1 2b-ii 对称软报警（>50%）；S2 verdict 补 criteria_commit；S3 披露数字统一（14.18%、9.09–32.37%）；S4 §24.2 佐证补 lane-greedy 数据标注；S5 1b 诊断固定附录位置。
- 可忽略 3：verdict JSON 重复块 / smoke 25 回合证据 / M2 nanmedian 处理（已注明）。

## 3.1 本轮**没有**核什么（必填）

- 没有重跑任何 CSV 复算（Q1 数值沿用 R1b 独立复算 + verdict 字段核对；两者此前已确认与交付逐位一致）。
- 没有审 v3.10/v3.11 的 1a→RMST→1a′ 替换是否构念有效（任务书限定只审 v3.12 的 2b；该替换只在 Q4 与 M1/M3 中作叙事处理，未下构念结论）。
- 没有重做 A1–A8 代码审计（R1 已做）。
- 没有核 `gate1_cov2_greedy100/` 原始 CSV 每一行（只采信提案 §3 汇总表与 §24.2 佐证行）。
- 没有核 `协作/记录/README.md` 与 `协作/评审/README.md` 索引（owner 维护，本轮不写）。
- 没有验证 §6.2 是否还有其它轮次同样违规（只核了 v3.12 行；v3.10/v3.11 行同样晚于数据，属同一问题的延伸，未逐行展开）。

## 4. 卡点

- 任务书引用的 §18、decisions §22–§25、plan v3.10–v3.12 均不在当前 checkout（feat/gate1-protocol @ `9c4e577`），而在 main 的 `fd83cf4`；需 `git show fd83cf4:<path>` 读取。已解决；建议 owner 在派单时注明「读取对象在 main 的 fd83cf4」。

## 5. 机制反馈（必填）

- 哪条规则帮了忙：「证据 file:行/commit/CSV 列名」——Q1 的「两种读数」和 S3 的「串列」都是靠逐字段核对 verdict 才抓到的。
- 哪条规则碍事 / 定义不清：§6.2「冻结后变更判据 = 新 decisions + 重跑 + 旧结论作废，不允许只重判不重跑」与 v3.10–v3.12 的事实（三版都只重算不重跑）正面冲突，但 decisions 从未引用或豁免该条——规则被事实绕过而没有留下任何裁决痕迹，这是本轮最大的机制漏洞。
- 缺什么规则：判据版本与数据 tag 的「冻结关系」应在 gates.md 每行自动核对（数据时间 vs 冻结时间），而不是靠人肉发现；verdict JSON 应强制带 criteria_commit。
- 角色边界是否需要调整：无。owner 把「§18 落 main、代码落 feat」的分叉事实留给 reviewer 自己发现，属可接受的仓库管理；但 §18.2 的阅读清单应给出 commit 而不是裸文件名。

## 6. 下一步建议

1. owner 按 M1 二选一处理冻结地位（gates.md ⚠ 标记或 decisions 豁免条），并把 M2/M3 两句写进 §9.1 义务清单，再报用户批 Gate 2。
2. owner 统一 S3 的三处披露数字（14.18%、9.09–32.37%，口径 = vs min(o,g)，数据 = gate1_r1fix_20261203）。
3. 若采纳 S1/S2，建议并入 T-G1-31（判据单一来源）一并改 check_gate1.py，由 experimenter 执行、我复核。

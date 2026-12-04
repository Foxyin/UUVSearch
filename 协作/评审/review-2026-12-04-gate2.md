# review-2026-12-04-gate2.md

- 对象：Gate 2 结果链（80 run → gate2_summary.json → owner 复算）、治理链（decisions §28/§29/§30/§31）、E1/E2 exploratory 标注（任务书 m00489）
- 任务：三块审查 + 必改/建议/可忽略三档，必改项可直接改文档、不要求重做实验
- 角色：reviewer（独立复查，非 owner 框架）
- 是否借用：本文件全部证据独立核自工件/代码/CSV，仅交叉引用 decisions 文本
- 效力：正式

---

## §0 结论

**结果链成立、治理链基本成立、E1/E2 边界守住。** 无需要重做实验的缺陷；有 3 条必改（全是文档/工件一致性），7 条建议，4 条可忽略。

| 档 | 条 | 内容 |
|---|---|---|
| 必改 | B1 | 发布版 gate2_summary.json 仍指向 `.tmp/gate2_prereg.json`，与 §30.4 声明不符（重跑件在 .tmp/gate2b01_summary.json，数字逐位相同） |
| 必改 | B2 | P5 M5：analyzer 机器判决 "更快（−69，阈值通过）" 与 §30.3 规定的"主表写不可区分+删失说明"矛盾，工件与治理文本二选一须一致 |
| 必改 | B3 | P1/P2 的 M5 列（+139/+146）受同款删失污染，§30.3 的脚注义务只覆盖 C4，须扩展到 P1/P2 M5 及 STATUS:88 的 headline |
| 建议 | S1–S7 | 见 §4 |
| 可忽略 | I1–I4 | 见 §5 |

独立复算证据：我用仓内代码 + 仓内 prereg 重跑 `scripts/gate2_analyze.py`（job 结果 exit 0），`primary/appendix_best/verdicts/indistinguishable` 与发布件**逐位相同**（唯一差异 = meta.prereg 路径）。owner 复算数字（§30：P1 +28.5 n=7500、P2 +15.0、M1 Δ=0.0；§31.1：E2 每图 medΔ）与工件全部吻合。**无注水。**

---

## §1 结果链

### 1.1 80 run → summary → owner 复算：成立 ✓

- 80/80 完成：`_driver.json` executed=65 + skipped=15（15 个 C0/C0c 是 12-03 18:37–20:02 早批次，meta.created_at 佐证），failed=0。
- 复算：见 §0。判"成立"。

### 1.2 n 与配对：严格按预注册 ✓

- P1/P2：per-(map, eval_seed) CRN 配对、按 train seed 分层，n=1500/图、pooled 7500（=5 train seed × 300 eval seed），与 `gate2_prereg.json` 的 comparisons 一致。
- 基线数据：`gate2_cov_eval_c0/c3` 的 meta.json 证实 `mode="search"`、seeds 1000–1299、C0/C3 配置——§29.4 的补跑产物合格。
- P3–P6 构造与 prereg 一致（P3=差之差；P4=C3 vs C3c；P5=C4_1.5 vs C0（两算法池化+分算法子报）；P6=exploratory 不进 Holm；Holm 家族=[P1..P5]，且 analyzer 判决实际只看 CI/阈值，Holm p 仅作字段）。

### 1.3 删失用 steps：无方向性偏袒，但 M5 是"混合量" → B3

- 机制：`scripts/gate2_analyze.py:13`（docstring）`t = steps（删失也用 steps）`；同图同预算 → 两臂删失上限一致，**不存在系统性偏袒某一方**。
- 但 M5 上 P1/P2 的差值不是 TTF 对 TTF：我的 CSV 探针（`.tmp/r2_ties.py`）显示 P1 M5（单 train seed 内 n=300）：**DQN 删失 233/300（78%）、greedy 删失 0/300**。因此 "+139" ≈ DQN 能量耗尽步数（~165）− greedy 找到步数（~26），是"找不到"与"找到"的混合量。方向结论（DQN 在 M5 大面积失败）成立，但 +139/+146 这两个数字本身必须带删失限定。
- §30.3 对 C4/M5 已立同款义务（"−69 是截断伪影"），P1/P2 M5 却没有 → B3。
- 附带发现：P4 的 M5 上 64% 配对双方都删失且步数不同（max|Δ|=182），sign test 的 722/594 胜负里混有截断步数噪声（p=.000459）。判决不受影响（CI 规则），但附录若印 p 值需加注（S6）。

### 1.4 M1 Δ=0.0：是打平，不是伪装；过拟合证据在 OOD 崩 ✓（附 S6 措辞义务）

- P1 M1：sign 724 胜/577 负/199 并列、p_sign=5.1e-05、CI[0,1]——非退化分布，DQN 在其训练图上**并不优于** greedy（互相打平），无注水迹象。
- "分布内打平、分布外崩塌"（STATUS:88）措辞成立；过拟合的证据是 M4 +56/+26.5、M5 大面积删失，不是 M1 的 0。
- 论文义务：M1 行不能只印 "0.0"，须附 sign 胜负数或"不显著优于"限定，防读者把 Δ=0 读作逐回合等价（S6）。

### 1.5 best 与 final 的分歧：final 更保守，选择诚实 ✓

- appendix_best：P1=35.0 CI[30,40]、P2=19.0 CI[17,22]，均**差于** final（28.5/15.0）→ primary=final 是保守选择，无 best-picking 迹象；E2 同款双报 ✓。

### 1.6 P3–P6 判"不可区分"的功效：足够 ✓

- 判据实现不看 p 值，只看 CI 跨 0/阈值（analyzer `summarize` :304-339）。被判定"不可区分"的格子 CI 都很窄：P3 pooled CI[−1,0]、P4 pooled CI[0,0]、P5 pooled CI[−2,−1]、P6 pooled CI[0,0]；每图 n=1500（P5 每图 3000）。这些是真实等价/小效应，**不是低功效**。
- prereg 的 MDE 功效认证只覆盖 P1/P2（n=300 时 1a′ 5/5）；P3–P6 沿用同一 20%×ref 阈值而 n 更大 → 功效只高不低。唯一建议：下次预注册给 P3–P6 也写一行 MDE（机制反馈 §6-3）。
- P4 的 CI[0,0] 机制：C3/C3c 在 M5 上 64% 双方删失，中位数被正负差对称压到 0，bootstrap 锁 0——不是"逐回合相同"，判"不可区分"方向仍正确。

---

## §2 治理链

### 2.1 §28 提前 17.5 h：成立、有据、义务已前置 ✓

- run 级 meta：C0__dqn__s0 created_at=2026-12-03T18:37:39（≈18:40 开跑）✓；冻结 01:08（ac816ce 修正）→ 17.5 h ✓。
- 开跑前判据未动：`git log -- config/suites/gate2.yaml` 只有 9ee6ac7（01:20）一条；`gate2-analysis-plan.md` 的提交止于 ac816ce（01:09）→ 18:40 前无任何改动 ✓。
- 用户授权（m02778）在 decisions §28 留档；三条义务（R2 单列审计/论文如实写"约 17.5 h"/不构成先例）已写——本文件 §2.1 即履行第一条。定性"治理层例外、非分析层偏离"成立，**不撤销**。

### 2.2 §29 预注册产物事后补：成立，判"非实质补全" ✓（附 S3）

- 物化 commit：c7e8ce9（12-03 21:26）→ 3e28b1c（21:37 修正搜索口径）。§29 条目落盘时间 22:10 与 commit 时间不符（S3：补 hash）。
- 结构证据强：**JSON 物化（21:26）早于 analyzer 首个 commit（1122d11，21:31）**——"物化时无工具可读 run 结果"成立；常量来源全为 12-02 冻结的 Gate 1 工件（MDE 出自 gate1_verdict_v38.json criterion1a_prime；参照中位 35/38/37/74/46.5 为冻结值）✓。
- 物化晚于 15 个早批 run 完成（~20:49）："未读结果"无法技术证伪，但（a）数值与 12-02 冻结文本一致、（b）无分析工具存在 → 接受 §29.3 建议的"非实质补全"定性，不构成重跑条件。

### 2.3 §29.6 覆盖口径 ttf 语义：已闭环 ✓

- prereg 初版 comparator 抄自覆盖口径（80/92/74.5/155/110.5）→ 3e28b1c 改为搜索口径（26/36/22/48.5/26）；当前仓内 `docs/02-plan/gate2_prereg.json` 已含 comparator_note ✓。
- `gate2_cov_eval_c0` meta 证实 `mode="search"` ✓；eval-seed 参照核查（35/37/31/71/39 vs 冻结 35/38/37/74/46.5，M3 −16.2%、M5 −16.1%，保留冻结值=更严）✓。
- 论文义务：引用 comparator 值必须用搜索口径（26/36/22/48.5/26）。

### 2.4 §31.3 接受 dirty：可接受 ✓（附 S1）

- E2 预注册 §5 的无效条件只含"run 缺失 / 行数≠3000"，**dirty 不在其中** → 接受 dirty 是 prereg-consistent，不是破例。
- dirty 构成：driver（cripts/run_gate2.py 路径截断 bug，T-G2b-06 已修，`scripts/train_gate2.py:107` 改 `line[2:].lstrip()`）+ 未跟踪 gate2b_analyze.py；训练路径（envs/algorithms/trainers/utils）干净；train_gate2.py 18:34 提交、运行期未变（记录 §8.2.2）✓。
- prereg_commit 不回填：可接受——gate2b_summary.meta.prereg_commit=755b86c 正确；论文只引 summary 不引 per-run meta（§31.3 已定）。建议给 10 个 E2 meta 加一行 prereg_note（S1，不重跑、不动 schema）。

### 2.5 §30.4 与工件不符 → B1

- 发布件 `results/gate2_20261203/gate2_summary.json`：mtime=2026-12-04 09:24:35、`meta.prereg=".tmp/gate2_prereg.json"`。
- T-G2b-01（241b4c0）的重跑件在 `.tmp/gate2b01_summary.json`（记录 §3 自述 meta.prereg 已变为仓内路径），但**从未覆盖发布件**。
- 修法（一条命令，零风险）：把重跑件覆盖到发布路径；我已独立验证两件数字逐位相同，只有 prereg 路径不同。

### 2.6 其它工件卫生

- `results/gate2b_multimap_20261204/failures.json` 记 10/10 rc=1 ok=false（秒级），与 _driver.json（done=10, failed=0）及实际产物（每 run 3000 行 CSV+summary）矛盾——首轮 driver 的 --suite-config 未转发残留（记录 §5.3），成功重跑后未清理 → S2。
- E2 prereg 冻结表写"冻结 commit 755b86c"，文件实际位于 c11532c（初版 vs 冻结版）→ I3。

---

## §3 E1/E2 标注

### 3.1 边界：守住 ✓

- E1：meta `exploratory=true, confirmatory=false`、purpose="curves only, no inference"；记录 §4.1"只报曲线，不推断收敛/平台"；8 组 KM 中位/成功率与 summary.json 一致（我逐格核对过）。
- E2：gate2b_summary.meta `exploratory=true` + note "descriptive only; no threshold, no multiplicity correction, no 'significant' wording"；prereg §4.3 措辞上限="Δ 的 95% CI 是否跨 0"；记录 §4.2 无"显著"字样；§8.2.3 不进 confirmatory、不进 P1–P6 表。
- E2 冻结 14:30（c11532c）< 开跑 18:38:56（_driver.json）✓；prereg §6"开跑前是否查看过任何 E2 数据：否"。
- STATUS:91 禁止清单（E1/E2 不进 confirmatory、不改 Gate 2 结论、P5/M5 的 −69 不作效率提升）✓。

### 3.2 措辞两处待修 → S4/S5

- STATUS:93 / §31.2 的"M4 113→97，仍慢于 greedy 约 40 步"：40 步是 C0 时的差距（113−74≈39）；E2 后是 97−74≈23。句子把 E2 后的中位与 C0 的差距并列，数字对不上（S4）。
- §31.2 结论句"训练分布覆盖修复的是分布内性能，不是几何泛化"带因果语气；记录 §6 版"训练分布多样化在本设计下未消除 M4 的 TTF 差距"更符合 exploratory 上限（S5）。
- "多图训练无效"未在文档出现 ✓（记录 §6 明确禁止）。

---

## §4 必改（3 条，全部文档/工件级，不重做实验）

**B1｜发布件 prereg 路径**。改：把 `.tmp/gate2b01_summary.json` 覆盖到 `results/gate2_20261203/gate2_summary.json`（或 decisions 增补一句说明工件位置与原因）。为什么必须改：§30.4 声明"meta.prereg 指向仓内路径"，实际发布件仍指 `.tmp/`；溯源链停在临时目录，与"溯源不停 .tmp/"自相矛盾。验收：`grep '"prereg"' results/gate2_20261203/gate2_summary.json` 输出 `docs/02-plan/gate2_prereg.json`。

**B2｜P5 M5 判决口径二选一**。改：主表行印 analyzer 机器判决"更快 −69（C4_1.5）"+ 紧随脚注"*C4_1.5 删失 80.7% vs C0 74.1%（M5），差值主要由截断步数差异驱动，不作效率结论"；或按 §30.3 文本执行并在 analyzer 的 verdicts 字段加 override 标注。为什么必须改：工件（verdict=更快、threshold_pass=true）与治理文本（"主表写不可区分"）现在互相矛盾，任何读者核对都会发现。验收：gate2_summary.json 的 verdicts 行与 decisions §30.3 表述一致（含脚注或 override 字段其一）。

**B3｜P1/P2 M5 删失脚注义务**。改：decisions §30.3 或 plan §9.1 增补"P1/P2 的 M5 列同款义务：表内附删失率（DQN 74%、SAC 69%、greedy 0%），+139/+146 写作'能量预算内未找到目标为主'，不作纯 TTF 差距解读"；STATUS:88 的 headline 同款限定。为什么必须改：+139/+146 是"能量耗尽步数−找到步数"的混合量，§30.3 的删失义务只覆盖 C4，不覆盖 P1/P2；这是论文主表第一行数字，审稿人会算删失率。验收：plan §9.1 与 STATUS 出现 P1/P2 M5 删失限定句。

---

## §5 建议（7 条）

- **S1**：10 个 E2 meta.json 加 `"prereg_note": "E2 prereg = 755b86c (docs/02-plan/gate2b-multimap-prereg.md); 6e79c07 is the Gate-2 protocol commit"`（批量一条命令，不动 schema）。
- **S2**：driver 成功收尾时删除/标记 failures.json（或写入 superseded 说明），避免 stale 工件误导。
- **S3**：decisions §29 补 c7e8ce9/3e28b1c 两个 hash，并把"22:10"改为 commit 时间 21:26/21:37（或注明 22:10 是条目落盘时间）。
- **S4**：§31.2/STATUS:93 的"仍慢约 40 步"改为"C0 差距约 39 步、E2 后约 23 步，未消除"（或指明 40 步是 C0 口径）。
- **S5**：§31.2 结论句改用记录 §6 措辞（去掉"修复的是"因果语气）。
- **S6**：论文 M1 行附 sign 724/577（或"不显著优于 greedy"）；附录若印 P4 的 p_sign/wilcoxon，加注"删失回合按截断步数计差，胜负含截断噪声"。
- **S7**：gate2b_summary.json 的 meta 加 analyzer/data 的 data_commit 字段（溯源字段，当前缺失）。

---

## §6 可忽略（4 条）

- I1：failures.json 里 10 条 rc=1 瞬时条目本身（记录 §5.3 已解释，S2 处理工件层面）。
- I2：STATUS:46 写冻结 01:20 vs decisions/ac816ce 的 01:08（统一即可，不实质）。
- I3：E2 prereg §6 冻结 commit 写 755b86c（初版）而文件在 c11532c。
- I4：_driver.json workers=12 与 CLAUDE.md 建议 8–10 不一致（性能建议，非纪律）。

---

## §7 机制反馈

1. **"工件—声明不同步"是本轮唯一重复出现的病**：gate2_summary.json 的 .tmp 路径、P5 M5 判决、failures.json、STATUS 冻结时间、40 步口径——五处全是声明写在 decisions/record 之后、发布工件没跟着改。根因：收口流程没有"工件核对清单"。建议：每轮 decisions 收口附一个 checklist（列出需要更新/覆盖的文件），或把 provenance 字段写入 analyzer 收尾脚本强制回填。
2. **§28/§29 的"自报+审计义务前置"机制有效**：owner 把义务写进 decisions（"R2 必须单列审计…"），reviewer 拿任务书逐条核——本次全部核完、可追溯。这个模式值得继续。
3. **预注册的 MDE 只覆盖 P1/P2**：P3–P6 的功效靠大 n 兜底（CI 窄），但预注册没给它们写 MDE 行。建议下次预注册补上（一行数字的事）。
4. **driver 的 failures.json 与 _driver.json 双写语义不清**：一个 tag 目录里两处矛盾记录，建议合并为单一 driver 报告。
5. **E2 的 exploratory 上限约束写得很具体**（"不做 Holm、不写显著、不与 P1-P6 混表"），这是 R1b 之后机制收敛的表现——但结论句仍被 §31.2 写得偏因果（S5），说明"措辞上限"需要例例句（正面+反面各一句）而不是形容词约束。

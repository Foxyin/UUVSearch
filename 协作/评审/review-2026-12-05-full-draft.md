# R3 全文预审（Gate 3 后投稿预审）

- 对象：`paper/latex/` 全文（main.tex + 9 节 + 2 附录 + 4 表 + references.bib；PDF 23 页）
- 版本：main `6275d68`（"paper: LaTeX build (23 pp, shim class) + writer record"）
- 效力：正式
- 必改数：P0 × 4（另有 P1 × 4、P2 × 6）
- 结论：可修后投（大修）。骨架、统计披露与负结果措辞已达可投水准；四条约 P0 为事实/承诺级硬伤，必须改文档即可修复。

---

## 1. 六项重点逐项结论

### 1.1 主张与证据匹配（K0–K3b）
**通过，除一处事实错误。** K0 有 §3/§4/T1/T2/台账支撑；K1/K2 有 T3 逐图行+fig4+边界倍数支撑；K3a 有 fig5+failure_modes（80 格、B/D 恒 0、A 非零）；K3b 有案例集+fig3（illustrative）+F1（§7）。唯一硬伤在 `sections/01_intro.tex:13` 的 K3 句（见 P0-2）。§8/§9 无超出数据的断言：§9 只回收 K0–K3b 五条，无新数字、无因果升级。

### 1.2 统计口径
**基本如实，一处声称未实现。** CRN 配对（(map,seed)+训练 seed 分层）、KM 中位+右删失、bootstrap 1000+sign+Wilcoxon、MDE 五图值与 20% 边界并报、P1–P5 Holm（T4 有 Sign p/Holm p 列）、P6 exploratory——全部与实际 pipeline（gate2_analyze.py / gate2_summary.json）一致。post-hoc 与预注册的边界诚实：Gate 1 明写 "post-hoc protocol validation"（§1:15、§4.5:53、§8.1:7）；pooled 阈值非预注册在 T4 表注（"is not part of the frozen pre-registration"）与 §8.1 双处披露。**但 §4.4（04_protocol.tex:39）声称 "We report ... and a log-rank test"：该检验不在冻结预注册、不在 analyzer 实现、不在 summary 字段、不在 T4 列——全文没有一处 log-rank p 值（P0-1）。**

### 1.3 披露完整性（十条）
**十条全部在正文可见**（不只附录）：①post-hoc（§1:15/§4.5:53/§8.1:7）②基线特权（§1:9/§4.3/§8.2:18）③M5 +139 删失伪影与 74.1% 同句（§1:13/§5/§8.4:26）④参照慢 9.09–32.37%（§4.5:53）⑤200k 无平台期（§6:11/§8.3:22）⑥E1/E2/F1 非消融标注（§6/§7:5/§8.3:22）⑦回波四假设（§3.3）⑧运动学简化+3-DOF 对照（§3.1/§8.5:30）⑨无实机验证+照片非测量（§8.5:30/appendix A）⑩九版修订本身是发现（§8.7:38+台账）。**缺的是"best checkpoint 在附录"这个承诺没有兑现（P1-1）**——披露承诺与披露内容不一致。

### 1.4 可复现性
**未达标：全文无 Data Availability / 代码位置声明。** grep 全文 `available|repository|Data availability` 零匹配；`main.tex:79-81` 的 TODO 承认 back matter 缺失。正文引用的路径只到 `config/*.yaml`、`docs/04-maps/maps_meta.json`（T1/T2 表注），但从未说明：仓库在哪、`results/gate2_20261203/` 是什么、`gate2_analyze.py` 在 feat/gate1-protocol 分支（main 上没有）、T3/T4 生成器 `scripts/paper_tables.py` 在 main。JMSE（MDPI）强制 Data Availability Statement，缺失即退修（P0-4）。

### 1.5 写作与结构
**摘要与结论逐句一致**（Abstract 的 "DQN slower on all four / SAC on three of them"、"14.95 times ... with 74.1 percent censoring"、"reduces success on M4 and on the M5 arms that degrade" 与 §5/§7/§9 完全对应）。无夸大：全篇无 scaling law、无 "RL is worse" 无条件句、禁写词扫描 0 命中（13_consistency 记录）。E2 结论句合规（"did not eliminate the M4 TTF gap"），仅 "The held-out M4 difference is not reduced" 与同段 −1.0 一步自相矛盾（P1-4）。图表：fig1–fig7、figA1/A2 共 9 图、T1–T4+A1/A2 共 6 表全部被正文/附录引用（fig4→§5.1、fig7→§4.3、figA1/A2→附录 B）。AI 腔：抽象段句式重复（"reduces success on M4 and on the M5 arms that degrade" 与 intro 的 K3 句同构），密度高但不浮夸；未见 "delve/novel/SOTA" 类词。

### 1.6 期刊适配（JMSE 假设目标）
三类具体拒稿风险见 §4：格式层（shim class/占位作者 → desk return）、验证层（纯仿真+单训练图+无实机 → "simulation-only" 意见）、定位层（水下搜索相关文献零引用 → 审稿人质疑 novelty 与相关度）。

---

## 2. 问题表

| 编号 | 位置 | 问题 | 证据 | 建议 | 严重度 |
|---|---|---|---|---|---|
| P0-1 | §4.4（sections/04_protocol.tex:39） | 声称报告 log-rank 检验，但该检验从未实现、计算或发布 | 冻结预注册 `docs/02-plan/gate2-analysis-plan.md:24` 只列 bootstrap/sign/Wilcoxon；`scripts/gate2_analyze.py` 无 log-rank 函数；`gate2_summary.json` 实测字段只有 ci95/median_delta/p_sign/p_wilcoxon/p_sign_holm 等（无 logrank）；T4 只有 Sign p/Holm p 列 | 删掉 "and a log-rank test"（或真正实现并在 T4 增列）；同句核对 "conditional mean ... reported only with its sample size"——T3/T4 目前没有任何条件均值行，建议一并改为只描述实际报告的统计量 | P0 |
| P0-2 | §1（sections/01_intro.tex:13） | K3 句把 M4 错标为 "the hardest map"（同一句上文 hardest map = M5），且用单 seed 例（0.80→0.483）当主口径 | 01_intro.tex:13 "reducing the DQN success rate on the hardest map from 0.80 to 0.483"；decisions §33.2 记录 0.80→0.483 是 **M4**；匹配 3-seed 主口径是 0.739→0.506（07_f1.tex:17）；Abstract 与 §7 均正确写 "on M4" | 改为 "reducing the DQN success rate on M4 from 0.80 to 0.483 in a single-seed example (0.739 to 0.506 over three matched seeds)"，与 Abstract 口径统一 | P0 |
| P0-3 | §4.4（sections/04_protocol.tex:55） | "no threshold was changed after data collection" 未加限定，与 T4 表注/§8.1 自述的 "pooled 阈值分析期才定义" 相矛盾，有把 post-hoc 写成预注册的嫌疑 | 04_protocol.tex:55；T4_comparisons.tex:26-31 表注明说 pooling rule "is not part of the frozen pre-registration"；08_discussion.tex:7 同 | 改为 "no per-map threshold was changed after data collection; the pooled-row threshold is defined in Table 4's note and appears in no preregistration (Section 8.1)" | P0 |
| P0-4 | 全篇（无 Data Availability 段；main.tex:79-81） | 无数据/代码可得性声明；JMSE（MDPI）强制，缺失即退修；且未说明代码所在分支（analyzer 在 feat/gate1-protocol） | 全文 grep `available|repository|Data availability` 零匹配；main.tex:79-81 TODO 自认 back matter 缺失；BUILD.md Unresolved 2 | 补 Data Availability Statement：仓库地址、`results/gate2_20261203/`（80 run CSV+summary）、`results/gate2_cov_eval_c0/c3/`、`docs/02-plan/gate2-analysis-plan.md`（FROZEN）、`docs/04-maps/maps_meta.json`；写明 `gate2_analyze.py` 在 feat/gate1-protocol 分支；投稿前决定是否将 feat 合并/归档进 main 再声明 | P0 |
| P1-1 | §4.4（04_protocol.tex:31）→ 附录 B | 承诺 "the training-selected best is in the appendix"，但附录 A/B 没有任何 best-checkpoint 数字——承诺未兑现 | 04_protocol.tex:31；appendix_a.tex/appendix_b.tex 全文无 best 表；数据实际存在（gate2_summary.json appendix_best：P1 pooled 35.0 [30,40]、P2 19.0 [17,22]，均差于 final 28.5/15.0——这一"best 更差"的事实对 final=primary 的正当性很重要） | 在附录 B 加一小段或一行表：best-checkpoint pooled P1=35.0、P2=19.0（CI 同），注明 final 为 primary；或删掉 "is in the appendix" 并在 §4.4 直接给这两个数 | P1 |
| P1-2 | §2（sections/02_related.tex:15-19） | 水下 DRL 搜索线零引用：两处 "as reviews ... also note" 无 \cite，仅 % TODO 占位；对 JMSE 目标刊这是定位硬伤 | 02_related.tex:15-19；BUILD.md Unresolved 3（`underwater-search-review`、`multi-uuv-ccpp`）；decisions §39.2 已给出两条候选（Front. Mar. Sci. 13, 2026, doi:10.3389/fmars.2026.2018441；AIP Advances 15(12):125017, 2025）但缺作者元数据 | 补全作者元数据后引用这两条；"as reviews ... also note" 改为带 \cite 的表述 | P1 |
| P1-3 | 附录 B 台账 v3.4 行（appendix_b.tex:19 区） | 台账 v3.4 行的 1a 摘要写成 "sign test at least 4 of 5"——v3.4 的 1a 实为分半 Kendall τ≥0.7 + 中位比 [0.8,1.25]（sign test 4/5 是 v3.3 的判据）；台账是 K0 的卖点，格错连累整表可信度 | appendix_b.tex v3.4 行；plan-2026-11-28.md:341（v3.4 变更：判据 1 改"分半复现+成对 CRN 符号检验"）；check_gate1.py v34 实现（1a=分半 τ+比值） | 更正 v3.4 行 1a 摘要；顺带把九行摘要逐条与 check_gate1 四版实现比对一遍（一次性的账实核对） | P1 |
| P1-4 | §6（sections/06_exploratory.tex:19） | E2 措辞自相矛盾："The held-out M4 difference is not reduced"，但同段自己说 "changes are at most one to two steps on M1 to M4" 且 DQN M4 实为 −1.0（确实减少 1 步）。结论句本身合规，这是精确性滑边 | 06_exploratory.tex:15（−1.0）vs :19（"not reduced"） | 改 "The held-out M4 difference shrinks by at most one step, far short of closing the gap"；结论句 "did not eliminate the M4 TTF gap" 保持不动 | P1 |
| P2-1 | 表 4 表注（tables/T4_comparisons.tex） | "38.0 steps steady-state coverage time" 措辞易被读成搜索口径 TTF；38.0 是五图 oracle 覆盖口径中位的集中值，与全文 KM/搜索口径并列出现会混 | T4_comparisons.tex 表注；decisions §37.3（pooled reference = 38.0） | 改 "38.0 steps (the median of the per-map frozen reference medians)" | P2 |
| P2-2 | §6（06_exploratory.tex:7） | E1 未写四个检查点来自哪个训练 seed（单 run 的检查点与 5-seed 池化中位数 35.0/37.0 的口径差未说明） | 06_exploratory.tex:7（"DQN and SAC checkpoints at four training steps"） | 加 "(checkpoints of training seed 0)" 与一句口径说明 | P2 |
| P2-3 | 标题（main.tex:27） | 标题主打 "Detection and Energy"，但 confirmatory 结论里检测/能量两维全是"不可区分"（P3/P4/P5；P5 还是删失伪影），真正显著的是几何泛化差距——标题承诺的维度与结果重心错位 | main.tex:27；T4 的 P3–P5 行全 "indistinguishable"；§5.1 主发现是 M2–M5 差距 | 换候选 2 "Budget, Information, and Censoring: Learned Target Search under Degraded Sonar"，或改 "A Controlled Study of Detection and Energy" 为点明几何泛化的措辞（此条尊重 owner 判断，仅提示错位） | P2 |
| P2-4 | 投稿格式（BUILD.md Unresolved 1-2） | 官方 mdpi.cls 不可用、现用 shim；bibliography 用 unsrt 而非 mdpi.bst；作者/单位/资助/贡献/COI/样本可得性全为占位；23 页为 shim 版式 | BUILD.md:72-82,104-117；main.tex:32-34 | 投稿前按 BUILD.md 清单逐项替换（作者已知的 TODO，但列入以免漏） | P2 |
| P2-5 | §4.2/§4.4 | "seven scripted controllers" 是事实，但 confirmatory 六对（T4）只出现 coverage 层的 greedy/oracle/ref，其余四者（random/prob-greedy/entropy/bayes）只活在 Gate 1/信息分档——预判审稿人第一问"其他基线去哪了" | Abstract:36；04_protocol.tex:29-33；T4 六行 | 在 §4.4 加一句："of the seven, only the coverage tier enters the confirmatory comparisons; the others anchor the information tiers in Gate 1 (§4.3, Appendix B)" | P2 |
| P2-6 | 仓库事实源（docs/STATUS.md:93） | STATUS 12-04 晚段仍写 "M4 113→97，仍慢于 greedy 约 40 步"——R2 已裁决正确口径为 47 步、40 无出处；论文干净未用此数，但事实源未同步（机制反馈） | STATUS.md:93；decisions §32（R2 纠正两数字） | owner 改 STATUS:93 与表头时间戳（"最后更新 2026-12-03"已过期） | P2 |

---

## 3. P0 详述

**P0-1（log-rank 声称未实现）。** `sections/04_protocol.tex:39`："We report the Kaplan–Meier median TTF, the censoring rate, and a log-rank test." 三查皆空：①冻结预注册 `docs/02-plan/gate2-analysis-plan.md:24` 规定的统计只有"中位 Δ、bootstrap 95% CI（seed=11）、符号检验 p、Wilcoxon p"；②`scripts/gate2_analyze.py` 全文无 log-rank 实现（只有 sign_test/wilcoxon/holm）；③实测 `results/gate2_20261203/gate2_summary.json` 的 P1 行字段 = {ci95, median_delta, n, p_sign, p_sign_holm, p_sign_log10, p_wilcoxon, sign_pos/neg, threshold_*, verdict, mde_steps, reference_median_ttf}——无 log-rank。T4 也只有 Sign p/Holm p 两列。这是全文唯一一处"声称做了但没做"的统计描述；审稿人核对 T4 找不到该检验时会直接质疑 §4 的整体可信度。**修法（改文档即可）**：删去 "and a log-rank test"；同句的 "Conditional mean TTF ... is reported only with its sample size" 也核对——T3/T4 无任何条件均值行，建议整句改成只描述实际报告的统计量，避免第二处空承诺。

**P0-2（intro 地图错标 + 单 seed 口径）。** `sections/01_intro.tex:13` 的 K3 句："reducing the DQN success rate on the hardest map from 0.80 to 0.483"。同一句前文刚用 "hardest map" 指 M5（"139 steps, 14.95 times the frozen threshold"）。但 0.80→0.483 是 **M4**（decisions §33.2：`C0 dqn M4` 0.80→F1a 0.483），M5 的 F1 成功率带是 0.19–0.33。两处叠加：地图错标 + 用单 seed 例（0.80→0.483）替代匹配 3-seed 主口径（0.739→0.506，07_f1.tex:17 已正确给出）。Abstract（"reduces success on M4"）与 §7 是对的，只有 intro 这句错。**修法**：按问题表 P0-2 的改写，一行内修完。

**P0-3（阈值句缺 per-map 限定）。** `sections/04_protocol.tex:55`："no threshold was changed after data collection"。逐图阈值确实未改（属实），但 pooled 阈值 7.6 是分析期才定义（decisions §37.3），T4 表注与 §8.1 都如实披露了这一点。§4.4 这句话作为"冻结声明"与同文的两处披露并读，读法分裂：严谨读者看 T4 注会认为 §4.4 在粉饰。**修法**：加 "per-map" 限定并把 pooled 的定义指到表注与 §8.1（见问题表）。

**P0-4（无 Data Availability 声明）。** 全文没有任何数据/代码可得性声明（grep `available|repository|Data availability` 零匹配；main.tex:79-81 的 TODO 自认 back matter 缺失）。MDPI/JMSE 模板强制 Data Availability Statement，缺失会被直接退修；且本文是 benchmark 论文，K0 的可复现性主张（§4.5/台账/表注指向 config 与 maps_meta.json）缺一个"去哪拿"的总入口，而实际代码还分居两分支（`gate2_analyze.py` 在 feat/gate1-protocol，`paper_tables.py` 在 main）。**修法**：补 Data Availability 段（内容见问题表），投稿前决定 feat 分支的合并/归档方式。

---

## 4. JMSE 适配（scope / novelty / validation 三类拒稿理由）

**Scope（风险中）。** AUV 目标搜索在 JMSE 主题范围内；但全文是纯仿真 benchmark，正文除 §3.1 的 3-DOF 对照与附录 A 的平台背景外没有海洋工程内容。审稿人可接受的路线是"工程相关的基准/负结果"，Appendix A 的 framing（"not measurements, not the modeled vehicle, no calibration claimed"）是正确的自证方式——建议把其中一句提前到 §1 或 §8.5 首句，主动声明"this is a simulation benchmark; hardware context is provided, not used as evidence"，把可能的 scope 质疑堵在正文层。

**Novelty（风险中高）。** 无新算法、无新理论，卖点是协议（K0）+负结果（K1–K3b）。JMSE 审稿人对"benchmark 论文"的新意门槛不高，但会问两个问题：①代码与数据是否可得（P0-4 不修则 novelty 主张无从验证，直接退修）；②与已有水下搜索文献的差异（P1-2 的零引用会让审稿人认为定位缺失）。P0-4 + P1-2 修完，novelty 才立得住。

**Validation（风险高，最可能被拒的点）。** 三点会被具体点名：①单训练图 M1 + 200k 步无平台期（§8.3 已诚实披露，但审稿人会问"为什么不做第二张训练图"——§8.9 的五个翻转条件已预先回答，可在 §8.3 处加一句交叉引用）；②无实机验证且平台声呐 2 m 与模拟 90 m 差 45 倍（Appendix A 已如实写，但 validation 类意见仍会来）；③协议本身 post-hoc 验证（§8.7 已把它转成方法学发现，这是全文最强的防御，保持）。这三条都已被现稿正面披露，拒稿风险主要来自"披露得再诚实也改变不了 validation 缺失"——因此建议在 cover letter/abstract 层面就把定位钉死为 "benchmark + negative result with documented protocol revisions"，避免审稿人按"提出新方法的论文"标准审。

---

## 5. 值得肯定的部分（不要动）

1. §8.7 + 附录 B 台账把"判据修订九版"从丑闻变成方法学贡献，且每个 superseded 判据都带日期/公式/data tag/结果——这是本稿最有区分度的内容。
2. §4.3 信息分档与 "No scripted controller matches the learned observation exactly" + §8.2 "same-info comparison remains open"——基线特权问题被正面处理而不是藏着。
3. M5/P5 的删失纪律：每个 M5 数字同句带删失率（74.1% vs 0%），P5 的 −69 被明确标注为删失伪影。
4. T4 表注对 pooled 阈值非预注册的直白披露（"is not part of the frozen pre-registration"）+ §5.1 的保守替代阈值鲁棒性句（14.8 时 P1 仍过、P2 仅超 0.2）。
5. Abstract–结论逐句一致；全文无 scaling law、无条件式 "RL is worse"。

---

## 6. 机制反馈（本文件可兼作记录）

1. 13/14 两轮自查+decisions §40 的流水线有效：三处 P0（held-out 过宽、7500/15000、K 改名）都在成稿前被抓住；本轮发现的 P0-2（intro 错标）说明**数字进入散文句子后的"再读一遍"仍缺一道**——建议 writer 规则加一条"intro/abstract 中的每个数字必须能在 Results 表格里定位到同一行、同一地图名"。
2. P0-1（log-rank）暴露的是**protocol 描述与实现核对**缺位：§4 是"我们做了什么"的合同，必须逐句可被 analyzer/summary 的字段名印证。建议 13_consistency 增加一个扫描类别：统计量名 vs gate2_summary.json 字段名的逐项比对。
3. P1-1（best-checkpoint 承诺落空）是跨文件承诺漂移：draft 有 appendix_best 数字、summary 有 appendix_best 字段，但 LaTeX 化时丢了。建议 T4/附录的"来源字段"清单化（类似 T1 表注的 source-key 写法）。
4. STATUS.md:93 的 "40 步/113→97" 未随 R2 裁决同步，且表头"最后更新 2026-12-03"过期——事实源更新纪律松动，建议 owner 在每次 decisions 裁决后检查 STATUS 对应段落。
5. 图形本轮无法目检（本会话无视觉通道）：fig4 图例修复与 figA1 新增以 STATUS:122 与 outline v2 状态列为据，未实际打开图片；建议下一轮由有视觉能力的会话做一次纯图形 pass。

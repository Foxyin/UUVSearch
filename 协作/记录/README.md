# 角色工作记录

**用途**：每个角色完成一次任务后，写一份**自己的**记录，供迭代机制和角色设定用。
**不是事实源**：项目事实仍以 `docs/STATUS.md` 为准；记录只回答“这个角色这次干得怎么样、机制哪里不好用”。

## 规则

1. **谁做谁写**：完成任务的角色本人写，`owner` 不代写。
2. **一次任务一个文件**：`<role>-YYYYMMDD-<主题>.md`，不合并、不补写。
3. **当轮写**：任务结束就写，下一轮开始前不写视为没完成。
4. **只写事实与证据**：命令、文件:行、数字；不写“我觉得很好”。
5. **必须有一条机制反馈**：这次哪条规则帮了忙 / 哪条碍事 / 缺什么规则。
6. **索引**：写完在本文件表格加一行。

## 索引

| 日期 | 角色 | 主题 | 一句话结论 | 文件 |
|---|---|---|---|---|
| 2026-11-28 | owner | 协作机制与写边界落地 | 规则 §3 完整路径表 + 记录机制 | `owner-20261128-collab-boundaries.md` |
| 2026-11-30 | owner | 正式评审收口（v3.3） | 44 条无漏，4 必改修入计划 | `owner-20261130-review-closeout.md` |
| 2026-12-01 | owner | Gate 1 v3.5 裁决 | 1b 并列改 McNemar、2b 分母不可用被测方法输出 | `owner-20261201-gate1-v35.md` |
| 2026-12-02 | owner | R1 裁决落地（v3.8） | 5 必改全接受，Gate 1 降为条件性通过 | `owner-20261202-r1-verdict.md` |
| 2026-12-03 | owner | Gate 1 v3.9→v3.11 | 弃“换尺子”路线，改 1a′ 功效 + 对称 2b | `owner-20261203-gate1-v311.md` |
| 2026-12-03 | owner | Gate 1 v3.12 定稿 | 撤销 T-G1-25；2b 改方向性核查 | `owner-20261203-gate1-v312.md` |
| 2026-12-03 | owner | v38 复核 | 四项 5/5，独立复算一致，Gate 1 关闭 | `owner-20261203-gate1-v38.md` |
| 2026-12-03 | reviewer | R1c 构念效度 | 构念有效、披露不足；3 必改（冻结/尺度/limitation） | `reviewer-2026-12-03-r1c.md` |
| 2026-12-03 | experimenter | Gate 1 v3.12 重算（6b 轮） | v38 四项全过（1a′ 5/5、2a 5/5、2b-i 5/5、2b-ii 5/5），未重跑 | `experimenter-2026-12-03-gate1-v312.md` |
| 2026-12-03 | experimenter | Gate 2 前置：判据文档化 + verdict 溯源 | v3.12 判据进 docstring；verdict 增 criteria_commit/data_commit | `experimenter-2026-12-03-gate2-prep.md` |
| 2026-12-03 | experimenter | Gate 2 训练入口（T-G2-01） | 80-run 配置 + train_gate2.py + C0/C3c 冒烟全过；未跑正式训练 | `experimenter-2026-12-03-gate2-runner.md` |
| 2026-12-03 | experimenter | Gate 2 批量驱动（T-G2-03） | run_gate2.py：80 run 8 并发、resume、failures.json、dry-run；未跑训练 | `experimenter-2026-12-03-gate2-driver.md` |
| 2026-12-03 | experimenter | Gate 2 正式批量 + 覆盖基线 + 预注册分析（T-G2-05/06） | 80/80 完成（8.63 h、0 失败）；P1/P2 显著更慢（+28.5/+15.0 步），P3–P6 不可区分；P5/M5 −69 为删失伪影 | `experimenter-20261203-gate2.md` |
| 2026-12-04 | experimenter | Gate 2b 多图训练 + 训练进度诊断（T-G2b-01…05） | E2 vs C0 中位 Δ 多在 ±7 步内、M4 差距未消失（描述性）；E1 曲线随步数下降 | `experimenter-2026-12-04-gate2b.md` |
| 2026-12-04 | experimenter | Gate 3 失败边界与案例（T-G3-01…04） | 边界表：P1/P2 的 Δ 随图增大（M5 139/146 步）；失败模式仅 A_energy 与 C_slow_success（B/D 恒 0）；7 案例（6 个 A_energy 全为 C4_4.0、重复格约 89%） | `experimenter-2026-12-04-gate3.md` |
| 2026-12-04 | experimenter | Gate 3 案例重选 + F1 前沿势（T-G3-05、T-F1-01…04） | 12/12 run（1 h 49 m）：F1-C1/C2 大幅 FAIL（M4 gap 47→289.5/204）、F1-C3 点估计过但 Holm 不显著；F1b 改善 M2/M3；总判定 FAIL | `experimenter-2026-12-04-f1.md` |
| 2026-12-05 | experimenter | 论文图 T-FIG-02/03（fig4 阈值线 + Fig A1） | fig4 三条阈值线加图例（20% 与 actual 五图重合）；Fig A1：P5 Δ 仅 M5 −69 且删失 75.7% vs 71.3%；其余六图 SHA256 未变 | `experimenter-2026-12-05-paper-figures.md` |
| 2026-12-05 | owner | 论文骨架与图件口径（§34/§35） | outline v2 按结构预审去因果化、补 C0、拆 C3；fig4/Fig A1 口径定稿 | `owner-20261205-paper-skeleton.md` |
| 2026-12-05 | experimenter | 附录 Fig A2（E1 训练进度曲线） | 现有网格仅 4 检查点×M1/M4（E1）；M1 收敛 25–28 步、M4 DQN 100k 回弹 108→133；缺失网格已在图/manifest/记录标注 | `experimenter-2026-12-05-figA2.md` |
| 2026-12-05 | writer | §3/§4 五处修订 + §5.1–5.3 初稿 | §36.2 五处已改；§5 数字由 Gate 2/3 CSV 重算（M1 打平、M4/M5 超阈值、M5 14.95× 含 74.1% 删失） | `writer-2026-12-05-method-protocol-results.md` |
| 2026-12-05 | writer | §5.1 两处小改 + §6/§7 初稿 | §5.1 加 pooled 阈值鲁棒性；§6 E1/E2、§7 F1 各 500–700 词（613/699），各 5 行 claim check | `writer-2026-12-05-exploratory-f1.md` |
| 2026-12-05 | writer | §7.2 四处修订 + §8/§9 初稿 | §7.2 对齐 F1b/SAC C3 口径与 M5 范围；§8 九小节覆盖十条披露（1498 词）、§9 回收 C0–C3b（297 词）；未新增表 | `writer-2026-12-05-discussion-conclusion.md` |
| 2026-12-05 | writer | §2 Related Work + §1 Introduction/Abstract 初稿 | §2 四小节各 5 句（880 词，12 个白名单引用）；§1 含 Abstract 215 词、Intro 776 词；04/08 修订数统一为十版（八次改判据） | `writer-2026-12-05-related-intro.md` |
| 2026-12-05 | writer | 五处修正 + 附录 A/B + 标题元数据 | 修订数统一为九版（八次改判据）；恢复 stone2016/christodoulou2019 并留两个 CIT-TODO；附录 A 平台表全标 estimate、附录 B T.A2 九行含 ⚠、frontmatter 3 标题/6 关键词 | `writer-2026-12-05-appendix.md` |
| 2026-12-05 | writer | 附录 A 末段修订 + changelog 清理 + cover letter | 末段换 owner 给定 90 m vs 2 m 句并在表注补同口径；04/08 changelog 删 earlier ten 行；cover letter 257 词含 a/b/c 三要素 | `writer-2026-12-05-cover-letter.md` |
| 2026-12-05 | writer | 全文一致性核对（只读） | 14 条问题（P0 4/P1 7/P2 3）：held-out 过度概括、7,500 vs 15,000、claim/condition 标签撞名、F1 held-out 过度概括；附录 B 新旧数字并存 | `writer-2026-12-05-consistency.md` |
| 2026-12-05 | writer | 全文修订（owner 裁决 §40，承接 13_consistency 14 行） | claim 标签 C→K（条件标签未动）、held-out/F1 限定、n 写法、coverage_reference/C4 定义、附录 B glossary 与观测值、Fig.4/7 入正文、Table 5/6 删、内部溯源标签迁 13a_provenance、Intro 虚警句、数字格式与 outline 同步；14_revision_log 逐条留痕 | `writer-2026-12-05-revision.md` |
## 记录缺口（2026-12-03 审计）
| 项目 | 应有记录 | 现状 | 证据就近位置 |
|---|---|---|---|
| Phase 0 验收（11-30） | owner | ❌ 缺 | decisions §16、git 历史 |
| Gate 1 v3.4 重判（11-30） | owner | ❌ 缺 | plan §12 v3.4 行、`results/gate1_100_20261130/` |
| Gate 1 v3.6（12-02） | owner | ❌ 缺 | plan §12 v3.6/v3.7 行、decisions §18 |
| Phase 0 交付（11-30） | experimenter | ❌ 缺 | 6 段在会话里，未落盘 |
| 第 2–3 轮（12-01） | experimenter | ❌ 缺 | `results/<tag>/meta.json` 有 commit |
| 第 4–6b 轮（12-02～12-03） | experimenter | ✅ 有（feat 分支） | `experimenter-2026120{2,3}-gate1-v3{5,6,7,12}.md` |
| R0/R1/R1b（12-02～12-03） | reviewer | ⚠️ 部分 | 机制反馈附在 `协作/评审/review-*.md` 末尾 |
**处置**：不补写历史（违反规则 2/3）；缺口记表。从 R1c 起，reviewer 也必须落独立记录（不再只附在评审文件末尾）。
| 2026-12-05 | experimenter | 论文 Table 1/2（T1/T2） | T1 24 行参数 + T2 五图统计，全部标 yaml/json 来源键；3 条代码常量与 1 条协议层数值已披露；tests 11/11 | `experimenter-2026-12-05-paper-tables.md` |
| 2026-12-05 | writer | LaTeX 工程转版（paper/draft 00–11 → paper/latex） | 19 个源文件（main/preamble/mdpi shim/9 sections+2 appendices/4 tables/bib）；9 张 PDF 图按 draft 编号；T1/T2 Source 入表注、T3 转置数值未改；latexmk 零错误 23 页 0 警告；BUILD.md 记录官方 mdpi.cls/bst 缺失等未决项 | writer-2026-12-05-latex.md |
| 2026-12-05 | writer | R3 预审 P0 修订（4 条） | 04_protocol.tex:39 删未实现的 log-rank 声称、改实际统计量；04_protocol.tex:55 加 per-map 限定与 pooled 指向 §8.1；01_intro.tex:13 改 M4 三 seed 口径 0.739→0.506 并引 Fig. 6；新增 Data and Code Availability（仓库/分支/results/判据台账/复现命令）。重建 24 页、0 错误、0 警告、0 overfull；14 log R15 | writer-2026-12-05-r3-p0.md |
| 2026-12-05 | writer | P0-5 Data Availability + R3 P1/P2 处置 | Data Availability 4 条全改（tag v1.0-submission、run 目录不入 git、审查期私有、DATA-DOI 占位）；附录 B 加 Table A3（appendix_best 两行，final 仍主口径）；§2 留 uw-drl-search/uw-coverage 注释键；附录 B v3.4 行 1a 更正为分半 τ；§6 E2 按 decisions §31.3 收口；P2-1/2/5 一句话改；P2-3/4/6 列 owner。重建 24 页、0 错误、0 警告、0 overfull/51 underfull | writer-2026-12-05-p1p2.md |
| 2026-12-05 | writer | R16 水下文献接入（20 条） | `refs_underwater.bib` 20 条并入 references.bib（键不变，共 34 条）；§2.1/2.2/2.3/gap 段按映射插 `\cite`，§3.2 引侧扫/方位依据；§2.3 与 §8.2 各加 Li et al. (2024) 非复现句；删 uw-drl-search/uw-coverage 占位；draft 02/03/08 同步；重建 26 页、0 错误、0 警告、0 overfull/51 underfull、34 条全被引 | writer-2026-12-05-underwater-lit.md |
| 2026-12-05 | writer | R17 §2 引文归类修正 + cai2022prior（35 条） | liu2020/li2021map 从 §2.3 移入 §2.1（信念图启发式），cai2023 移入 §2.2（Morse 分区 + 覆盖分开求解）；§2.2 段末加 cai2022prior 开环覆盖对照；§2.3 仅保留学习型（cao2019/wang2022/wang2023/hadi2022/liu2024/xing2023/li2024multi）；draft 02 同步；重建 26 页、0 错误、0 警告、0 overfull/51 underfull、bib 35/被引 35/孤儿 0 | writer-2026-12-05-citation-classification.md |
| 2026-12-05 | writer | R18 §2.2 归因修正 + MDPI back matter + 投稿形态 | §2.2 一句改为“覆盖=分区+单机覆盖 [cai2022]，分配方法优化分区 [cai2023]”，去先后依赖；Data Availability 按定稿重写；新增 sections/11_back_matter.tex（Author Contributions/Funding/Conflicts/Abbreviations）；main.tex 元数据占位统一 [[...]]；新增 paper/submission/（README 清单、cover_letter_jmse、title_page、highlights 5 条 ≤85 字符）；重建 26 页、0 错误、0 警告、0 overfull/48 underfull、35/35/0 | writer-2026-12-05-submission-form.md |

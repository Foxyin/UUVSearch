# 15 — P0-5 + R3 P1/P2 处置日志

日期：2026-12-05；分支 main（基线 `8943ea1`）；执行：writer。
依据：owner 本轮指令 + `协作/评审/review-2026-12-05-full-draft.md` 的 R3 清单 + `docs/03-decisions/2026-11-28-decisions.md` §31.3 + `docs/02-plan/gates.md`。
范围：Data and Code Availability 节、附录 B、§2、§4、§6、Table 4 表注；同步对应 draft 文本（`paper/draft/02`、`04`、`06`）。未改 K 标签、未改任何结果数值、未新增文献。§G 为 2026-12-05 后续 R16 水下文献接入（20 条 owner 已核实引用，见 §G）。

## A. P0-5 Data and Code Availability（全改）

| # | 文件:行 | 原文 | 新文 | 依据 |
|---|---|---|---|---|
| A1 | `paper/latex/sections/10_data_availability.tex:6` | `at commit \texttt{6275d68}`（同段末只有 fork 说明） | `at the version tagged \texttt{v1.0-submission}`；段末加 `The repository is private during review and will be made public upon acceptance.` | owner P0-5-1/3；tag 由 owner 打，正文只写引用 |
| A2 | `.../10_data_availability.tex:8` | `The 80 Gate 2 runs are stored under \code{results/gate2\_20261203/}, one directory per run, alongside the pooled \code{gate2\_summary.json}` | `were produced under \code{results/gate2\_20261203/} ... ; that directory is not tracked by git, and the runs are regenerated from \code{config/suites/gate2.yaml} by \code{scripts/run\_gate2.py}`（目标句保留 5-config×5-seed 描述与评估种子区间） | owner P0-5-2（run 目录不进 git） |
| A3 | `.../10_data_availability.tex:6`（同段末） | 无公开性说明 | 补 `The repository is private during review and will be made public upon acceptance.` | owner P0-5-3（若后续决定公开，只需改这一句） |
| A4 | `.../10_data_availability.tex:10-11` | `A public deposit of the CSV tree will accompany the published version.`（无 DOI） | `... at DOI \texttt{[[DATA-DOI]]}.`；其后加 `% TODO: replace [[DATA-DOI]] with the deposit DOI before submission.` | owner P0-5-4；DOI 占位，不编造 |

## B. R3 P1（4 条）

| # | 文件:行 | 原文 | 新文 | 依据 |
|---|---|---|---|---|
| B1a | `paper/latex/sections/04_protocol.tex:31` | `the training-selected best is in the appendix` | `the training-selected best is reported in Appendix B (Table~\ref{tab:best})` | R3 P1-1；兑现原承诺 |
| B1b | `paper/latex/appendix_b.tex:35-50` | 无 best-checkpoint 表 | 新增说明段 + **Table A3**（`tab:best`）：caption 说明 final 为主、best 仅附录；两行数值仅取自 `results/gate2_20261203/gate2_summary.json:appendix_best`：P1 n=7,500，median 35.0 [30.0, 40.0]，threshold 7.6，slower；P2 n=7,500，19.0 [17.0, 22.0]，7.6，slower | R3 P1-1；与 JSON 逐字段核对一致（未手工推算） |
| B2a | `paper/latex/sections/02_related.tex:16-19` | `% TODO` 注释只含旧键名 underwater-search-review / multi-uuv-ccpp | 改为保留键 `[[CIT:uw-drl-search]]`、`[[CIT:uw-coverage]]`，注明"待文献项目回件后插入 `\cite{uw-drl-search}` / `\cite{uw-coverage}`"；正文不出现裸占位符（仍为注释） | R3 P1-2；文献项目未回件，不新增未核实文献 |
| B2b | `paper/draft/02_related.md:15` | `[[CIT-TODO: underwater-search-review]] [[CIT-TODO: multi-uuv-ccpp]]` | `[[CIT:uw-drl-search]] [[CIT:uw-coverage]]` | 与 LaTeX 注释键统一 |
| B3 | `paper/latex/appendix_b.tex:20` | v3.4 行 1a 摘要 `1a sign test at least 4 of 5` | `1a split-half Kendall $\tau$ at least 0.7 with two-half ratio in [0.8, 1.25]; 1b literal sign test with censored episodes as infinite` | R3 P1-3；gates.md v3.4 行 + `git show feat/gate1-protocol:scripts/check_gate1.py` v34（`_split_half_kendall`、`tau_twohalf_ratio`）；"sign test 4/5" 实为 v3.3 判据，故补正 |
| B4a | `paper/latex/sections/06_exploratory.tex:19` | `The held-out M4 difference is not reduced. In this design, multi-map training did not eliminate the M4 TTF gap.` | `The held-out M4 difference shrinks by at most one step, far short of closing the gap. In this design, multi-map training does not remove the out-of-distribution gap on M4.` | R3 P1-4；decisions §31.3 口径（未消除 OOD gap），数值为 E2 相对 C0 的 63→47 |
| B4b | `paper/draft/06_exploratory.md:19` | 同上旧句 | 同上新句 | 与 LaTeX 同步 |

## C. R3 P2（6 条）

| # | 文件:行 | 处置 | 依据/备注 |
|---|---|---|---|
| C1 | `paper/latex/tables/T4_comparisons.tex`（表注）；`paper/tables/T4_gate2_comparisons.md:3` | 已改：`(38.0 steps steady-state coverage time)` → `The pooled reference is the median of the five per-map frozen reference medians (38.0 steps)` | P2-1；38.0 是 M2 的 per-map 中位，不是稳态覆盖时间 |
| C2 | `paper/latex/sections/06_exploratory.tex:7`；draft 06:7 | 已改：在 300-episode 说明后加 `The checkpoints come from training seed 0; because a single training run underlies them, their medians are not directly comparable to the five-seed pooled medians in the main tables.` | P2-2；E1 检查点来自 DQN/SAC seed 0 |
| C3 | 标题（`main.tex` `\Title`） | 未改；列入 owner 裁 | P2-3：现标题 "When Learned Search Does Not Beat Coverage: A Controlled Study of Detection and Energy" 与"分布内打平、分布外更慢"重心偏移；需 owner 决定是否改题（候选见 00 frontmatter） |
| C4 | 投稿模板 | 未改；BUILD 未决项保留 | P2-4：正式投稿需换官方 mdpi.cls/mdpi.bst，本轮不联网、无官方类，坚守 shim 并披露 |
| C5 | `paper/latex/sections/04_protocol.tex:47`；draft 04:29 | 已改：P1–P6 句末加 `Of the seven scripted controllers, only the two full-information coverage controllers enter the confirmatory comparisons; the other five anchor the information tiers in Gate 1 (Section 4.2 and Appendix B).` | P2-5；解释其他基线去向，不改比较集合 |
| C6 | `docs/STATUS.md:93` | 未改（非 writer 文件） | P2-6：STATUS 中旧数/旧口径需 owner 处理；writer 只报不改 |

## D. 未改项汇总（owner 待裁）

1. **P2-3 标题**：需要 owner 从 00 的候选里定稿（涉及 claim 重心与检索词）。
2. **P2-4 投稿模板**：官方 mdpi.cls/mdpi.bst 离线不可得；当前 `Definitions/mdpi.cls` 是兼容 shim，BUILD.md 已披露。
3. **P2-6 STATUS.md**：owner 文件，writer 不写。
4. **两个保留文献键** `uw-drl-search`、`uw-coverage`：待文献项目回件后插入 `\cite` 并补 refs.bib（当前只在注释中）。
5. **`[[DATA-DOI]]`**：待 owner 生成 deposit DOI 后替换。

## E. 验证

- 编译：`latexmk -g -pdf -interaction=nonstopmode main.tex`（PATH 前置 TeX Live tlperl）→ exit 0；`main.pdf` 24 页，680,741 B；`^! `=0、`LaTeX Warning:`=0、Overfull=0、Underfull=51；`\ref`/`\cite` 全解析；Table A3 编号页 23。
- 数值：Table A3 两行与 `gate2_summary.json:appendix_best` 逐字段核对一致；本轮未改动任何既有结果值；E2 的 "one step" 来自 E2 表（63→47 的配对中位差缩小），未新增数值。
- 文本：`v1.0-submission`、`private during review`、`not tracked by git`、`DATA-DOI`、`does not remove the out-of-distribution` 均在 PDF 中可见（`pdftotext` 各 1 处；Table A3 引用 3 处）；正文无 `[[...]]` 裸占位符。
- 同步：`paper/draft/02_related.md`、`04_protocol.md`、`06_exploratory.md` 与本轮 LaTeX 改动对应；其余 draft 未动。

## F. 改后差异

`git diff --stat`（基线 8943ea1）：13 files changed, 83 insertions(+), 32 deletions(-)：`paper/draft/{02_related,04_protocol,06_exploratory}.md`、`paper/latex/{BUILD.md,appendix_b.tex,main.pdf,sections/02_related.tex,sections/04_protocol.tex,sections/06_exploratory.tex,sections/10_data_availability.tex,tables/T4_comparisons.tex}`、`paper/tables/T4_gate2_comparisons.md`、`协作/记录/README.md`；另新增 `paper/draft/15_p1p2_log.md` 与 `协作/记录/writer-2026-12-05-p1p2.md`。未 commit（留 owner 审）。

## G. R16 水下文献接入（2026-12-05，基线 66a2f6f）

依据：owner 指令 m01967 + owner 已核实 DOI 的 `paper/refs_underwater.bib`。硬约束：不引入 owner 未给文献；不改 K 标签、不改任何结果值、不改既有主张；每条文献最多两句并挂在具体主张后，不罗列。

### G.1 bib 合并与占位符

| # | 文件 | 动作 | 说明 |
|---|---|---|---|
| G1 | `paper/latex/references.bib` | 追加 20 条（键名不变），总 34 条 | 来源 `paper/refs_underwater.bib`；原有 14 条未动；`paper/refs.bib` 未动 |
| G2 | `paper/latex/sections/02_related.tex`（旧 16–20 行） | 删除 `% TODO` 注释块与 `uw-drl-search`/`uw-coverage` 两个保留键 | 由 G.2 的真实引用替代；全文不再有保留 cite 键 |
| G3 | `paper/draft/02_related.md` | 同步：删除 uw 键，新增 `[[CIT:...]]` 键与 Li 句 | 与 LaTeX §2 逐句对应 |
| G4 | `paper/draft/03_method.md:9`、`paper/draft/08_discussion.md:11` | 同步：§3.2 侧扫/方位句、§8.2 Li 句 | 保持 draft 与 LaTeX 一致 |

### G.2 引用映射（每条文献 → 支撑的句子；均 ≤2 句）

| 文献 | 文件:行 | 支撑句/主张 |
|---|---|---|
| tan2026 | `sections/02_related.tex:7` | "Underwater search has its own review literature that classifies sensing, perception, and autonomous search methods." |
| yan2023 | `sections/02_related.tex:7` | "mission-planning studies formulate AUV target search as a multi-objective optimization problem." |
| yordanova2020 | `sections/02_related.tex:11` | "For AUVs, coverage planners adapt track spacing during surveys." |
| kim2025 | `sections/02_related.tex:11` | "and react to changing currents during sonar scans." |
| mu2025 | `sections/02_related.tex:11` | "Multi-vehicle coverage has been extended to ocean currents and sonar performance." |
| cai2022 | `sections/02_related.tex:11` | "and to maritime search and rescue." |
| shi2020 | `sections/02_related.tex:11` | "data-driven intermittent planning has been applied to bathymetric mapping by AUVs." |
| panda2020 | `sections/02_related.tex:11` | "A survey of AUV path planning places these algorithms within the broader planning family." |
| cao2019 | `sections/02_related.tex:15` | "learned controllers have been applied to single-vehicle search." |
| li2021map | `sections/02_related.tex:15` | "to search guided by real-time perception maps." |
| liu2020 | `sections/02_related.tex:15` | "and to cooperative multi-AUV search." |
| li2024multi | `sections/02_related.tex:15`（§2.3 末）、`sections/08_discussion.tex:18`（§8.2 末） | 必加句："Li et al. (2024) study cooperative area search with three AUVs and a discretized detection model; our setting is single-vehicle, search-only, with range-dependent detection, false alarms, and an energy budget, and is not a reproduction of that work."（两处措辞相同；§8.2 版之前已有信息档讨论） |
| cai2023 | `sections/02_related.tex:15` | "Related learning formulations address task allocation for multi-AUV search and rescue." |
| wang2022 | `sections/02_related.tex:15` | "path planning with soft actor-critic." |
| wang2023 | `sections/02_related.tex:15` | "and multi-AUV hunting with a state-super-sampling variant." |
| hadi2022 | `sections/02_related.tex:15` | "Learned planners have also been applied to adaptive path planning and control." |
| liu2024 | `sections/02_related.tex:15` | "and to maritime search and rescue and coverage with surface vehicles."（与 xing2023 同句，分别对应 USV SAR 与 USV coverage） |
| xing2023 | `sections/02_related.tex:15` | 同句：surface-vehicle complete coverage 的 RL 方法。 |
| qiao2026 | `sections/02_related.tex:20`、`sections/03_method.tex:9` | §2 gap 段："Sonar-based surveying treats detection as a function of the sensor and of the survey geometry"；§3.2："detection performance depends on range... (side-scan sonar review)" |
| sethuraman2024 | `sections/02_related.tex:20`、`sections/03_method.tex:9` | §2 gap 段："active side-scan perception must choose which side to scan"；§3.2 用其"扫哪一侧"作为方位依赖检测的动机 |

- 必加句位置：§2.3 末尾（L15）与 §8.2 末尾（L18）各一处；两处均带 `\cite{li2024multi}`，且都保留 "is not a reproduction of that work"。
- 引用强度：全部为方法/应用/综述类归属句，不引用其数值或结论；未新增任何由这些文献支撑之外的主张。

### G.3 编译与计数

- 编译：`latexmk -g -pdf -interaction=nonstopmode main.tex`（PATH 前置 TeX Live tlperl）→ exit 0；`main.pdf` **26 页**、689,506 B；`^! `=0、`LaTeX Warning:`=0、Overfull=0、Underfull=51；`undefined`=0。
- 引用计数：`references.bib` 34 条全部被 `\cite` 引用；新增 20 条全部出现（li2024multi、qiao2026、sethuraman2024 各 2 次，其余各 1 次）；无保留 cite 键、无裸 `[[CIT:...]]` 进入 PDF。
- 页数变化：24 → 26（新增 20 条参考文献约两页）；正文新增约 230 词；未改任何结果表、图或 K 标签。
- 未改项：未动 `paper/refs.bib`（旧副本）；BUILD.md 已同步 26 页/34 条/引文说明；`[[DATA-DOI]]`、P2-3/4/6 owner 项仍开放。
- 改后差异（基线 66a2f6f）：11 files changed, 307 insertions(+), 38 deletions(-)（含 `references.bib` +214 行合并）；另新增 `协作/记录/writer-2026-12-05-underwater-lit.md`；未 commit（留 owner 审）。

---

## H. R17 引文归类修正（2026-12-05）

范围：仅 §2 文本与 `references.bib`；不改数值、图、K 标签、其他节，不新增 owner 未给文献。

**H.1 归类修正（§2 内移动 + 一句新增）**

| 文献 | 原位置 | 新位置 | 支撑句（新句） |
|---|---|---|---|
| liu2020（ACOSLA） | §2.3 "learned controllers ... multi-AUV search" | §2.1 末段 | "ACOSLA distributes multiple AUVs with a target-existence probability map." |
| li2021map | §2.3 "search guided by real-time perception maps" | §2.1 末段 | "heuristic planners combine probability, uncertainty, and pheromone maps to guide a vehicle." |
| cai2023 | §2.3 "task allocation for multi-AUV search and rescue" | §2.2 | "Morse decomposition with angle optimization partitions the search area for task allocation." |
| cai2022（原句改写） | §2.2 "extended ... to maritime search and rescue" | §2.2 同段改写 | "coverage is then planned over the resulting regions." |
| cai2022prior（新增） | — | §2.2 段末，`coverage_oracle`/`coverage_greedy` 介绍之前 | "Prior-information-based coverage planning that models non-uniform detection ... still optimizes an open-loop coverage objective without updating a posterior." |

- 移动理由（owner 拿摘要反查）：三篇非学习型工作此前被 §2.3 的 "learned controllers" 栏误收；现按方法族归位（信念图启发式 → §2.1；区域划分 → §2.2）。
- §2.3 保留清单（现全部为学习型）：cao2019（A3C）、wang2022（SAC）、wang2023（SAC 变体）、hadi2022（TD3）、liu2024（POS-DQN，USV）、xing2023（RL 覆盖，USV）、li2024multi（由 Li et al. 2024 必加句承载）。每条仍挂在 "learned controllers/planners" 的具体主张后，未写成罗列。

**H.2 bib 与编译**

- `paper/latex/references.bib`：34 → 35 条（新增 `cai2022prior`，键名与 `paper/refs_underwater.bib` 一致；14 条原有 + 21 条水下）；`paper/refs.bib` 未动。
- `paper/latex/main.bbl`：35 条 `\bibitem`；孤儿 0（bib 35 / 被引 35 / 孤儿 0）。
- 重编译：`latexmk -g -pdf -interaction=nonstopmode main.tex`（PATH 前置 TeX Live tlperl）→ exit 0；`main.pdf` **26 页**、691,360 B；`^! `=0、`LaTeX Warning:`=0、Overfull=0、Underfull=51、`undefined`=0。
- 仅 §2 文本变化；未改任何数值、图、K 标签与其他节。

**H.3 改后差异（基线 f314c10）**

- 改后差异（基线 f314c10）：7 files changed, 64 insertions(+), 8 deletions(-)（`references.bib` +12 行；`main.pdf` 689,506 → 691,360 B）；另新增 `协作/记录/writer-2026-12-05-citation-classification.md`（untracked）；未 commit（留 owner 审）。

## I. R18：§2.2 归因修正 + MDPI back matter + 投稿形态（2026-12-05）

**I.1 改动**

- §2.2 一句话归因修正（只改这一句，draft 02 同步）：把 "...and coverage is then planned over the resulting regions [cai2022]" 改为 "...where multi-robot coverage is itself split into region partitioning and per-vehicle coverage [cai2022], and a related allocation method optimizes the partitioning for task assignment [cai2023]."，去掉 cai2022/cai2023 的先后依赖含义。
- Data and Code Availability（`sections/10_data_availability.tex`）按定稿措辞重写：仓库私有、接收后公开；`results/` 不入库、由脚本在 `feat/gate1-protocol` 分支再生；以 tag `v1.0-submission` 归档并申请 DOI（`[[DATA-DOI]]` 占位）。
- 新增 `sections/11_back_matter.tex`（MDPI back matter）：Author Contributions（CRediT 模板 + `[[AUTHORS]]` 占位 + 待作者确认注释）、Funding（`[[FUNDING]]` + 默认无外部资助句）、Conflicts of Interest（标准声明）、Abbreviations（AUV/CPP/CRN/DRL/KM/MDE/POMDP/TTF，字母序）。`main.tex` 在 §10 后、附录前 `\input`；文件头注明 OCEANS 时整块删除。
- `main.tex` 标题块元数据占位统一为 `[[...]]`：`[[AUTHORS]]`、`[[AFFILIATIONS]]`、`[[RECEIVED-DATE]]`、`[[ACCEPTED-DATE]]`、`[[PUBLISHED-DATE]]`。
- 新增 `paper/submission/`：`README.md`（投稿清单 + JMSE 版 vs OCEANS 版差异表）、`cover_letter_jmse.md`（`[[JOURNAL]]` 填 Journal of Marine Science and Engineering，其余占位保留）、`title_page.md`（作者/单位/通讯/基金/ORCID 集中占位）、`highlights.md`（5 条，最长 85 字符，均注出处）。
- `BUILD.md`：Result 表（26 页、692 KB、48 underfull、10,400 词）、revision note、Layout 增 `sections/11_back_matter.tex`、Unresolved 项同步。

**I.2 验证**

- 编译：`latexmk -g -pdf -interaction=nonstopmode main.tex` → exit 0；26 页、692,390 B；0 errors、0 warnings、0 overfull、48 underfull、0 undefined；bib 35 条 / 被引 35 / 孤儿 0。
- 新增块位置：Data and Code Availability 第 20 页（重写）；back matter（Author Contributions/Funding/Conflicts/Abbreviations）第 21 页；Appendix A 紧接着同页开始；References 从第 24 页起。
- 占位符扫描（`main.tex` + `sections/` + appendices）：26 处，全部 `[[...]]` 形式（`[[AUTHORS]]`、`[[AFFILIATIONS]]`、`[[RECEIVED-DATE]]`、`[[ACCEPTED-DATE]]`、`[[PUBLISHED-DATE]]`、`[[FUNDING]]`、`[[DATA-DOI]]`），无一处被手填；"[[...]]" 字样只出现在 `main.tex` 注释。
- 禁写词扫描（sections + appendices）：novel 0、state-of-the-art 0、significantly 0；first 7 处，均为非优先权用法（"First (K0)" 列举、"first averages"、"first-order"、"first audit"、"must first solve"），未改。
- 未改任何数值、图、K 标签、其他论证；未自行决定刊物。

**I.3 改后差异（基线 b43e563）**

- 改后差异（基线 b43e563）：8 files changed, 82 insertions(+), 30 deletions(-)；main.pdf 691,360 → 692,390 B。新增（untracked）：paper/latex/sections/11_back_matter.tex、paper/submission/（4 个文件）、协作/记录/writer-2026-12-05-submission-form.md；未 commit（留 owner 审）。


# 记录：writer / §2 Related Work + §1 Introduction 与 Abstract

- **日期**：2026-12-05
- **角色 / ID**：`writer`
- **任务来源**：用户直接要求（第 5 轮：§2、§1、Abstract；§8.1 首句统一）
- **对象**：`main`（ffef149 起）；`paper/draft/02_related.md`、`paper/draft/01_intro.md`、`paper/draft/04_protocol.md` §4.5、`paper/draft/08_discussion.md` §8.1/§8.2/§8.7；`协作/记录/README.md` 索引
- **耗时**：约 1.5 小时

## 1. 我做了什么

1. 读 `paper/outline.md` §1/§2（claim、禁写句、十条披露）、`docs/02-plan/gates.md`（T.A2 来源与 Gate 1 判据台账）、`paper/materials/INDEX.md`/`NOTES.md`（附录 A 素材）、`paper/draft/03_method.md`、`05_results.md`、`08_discussion.md`，确认数字与口径只来自 draft/decisions。
2. 新写 `paper/draft/02_related.md`：2.1 Bayesian search theory 与 belief-space planning、2.2 coverage path planning 与 boustrophedon、2.3 水下目标搜索与 DRL、2.4 评估严谨性与预注册；每小节 5 句，仅做分类与“与本基准的关系”，结尾 gap 段声明本文补的是“同一协议下分档信息访问 + 冻结分析计划”的对照与负结果；末尾 5 行 claim check。
3. 新写 `paper/draft/01_intro.md`：Abstract（215 词，含 M1 打平、held-out 更慢、F1 修复失败、post-hoc 验证四事实）+ Introduction（776 词，问题—两个相反压力—经典方法与 DRL—三个脆弱实践—本文做什么—C0/C1+C2/C3 三条贡献—负结果边界）；末尾 5 行 claim check。
4. 统一 Gate 1 修订数口径：`08_discussion.md` §8.1 首句改为 “The Gate 1 protocol went through ten documented revisions between v3.3 and v3.12; eight of them changed a criterion (v3.7 was wording only).”，删除冗余的 “eight documented versions” 从句；§8.2 的 online_lawnmower 记忆改为 “accumulates a coverage map within the episode”（与 §4.2 一致）；§8.7 标题/正文同步为 ten documented / eight criterion changes；`04_protocol.md` §4.5 同步为 “ten documented revisions, eight of which changed a criterion”。两文件均在既有 “Change log (round 2)” 追加对应行。
5. 字数与合规校验：`01_intro.md`（Abstract 215、Intro 776）、`02_related.md` 880、`08_discussion.md` 1498（≤1500）、`04_protocol.md` 1172；non-ASCII=0；禁写词/评价词零命中；引用仅使用给定白名单键（实际 12 个），无 BibTeX、无 `[[CIT:...]]` 以外的引用标记。

## 2. 证据

- 命令：`& D:\Anaconda\envs\UUVSearch\python.exe .tmp\count_words.py`（按节去标题/claim check 计数）；`& D:\Anaconda\envs\UUVSearch\python.exe .tmp\scan_drafts.py`（non-ASCII、禁写词、引用键白名单、claim check 行数、TODO/BibTeX 扫描）；`git status --short`（仅 `?? paper/draft/01_intro.md`、`?? paper/draft/02_related.md`）。
- 产物：
  - `paper/draft/01_intro.md`（29 行；Abstract 215 词 + Intro 776 词；5 行 claim check）
  - `paper/draft/02_related.md`（31 行；880 词；4 小节各 5 句；5 行 claim check；12 个 `[[CIT:key]]`）
  - `paper/draft/04_protocol.md` 第 35 行 + 第 53 行 changelog；`paper/draft/08_discussion.md` 第 7、11、29、31 行 + 末尾 Change log（3 行）
  - `协作/记录/README.md` 第 41 行索引（本记录）
- 关键数字：Abstract 215（目标 180–220）；Intro 776（目标约 800）；§2 880（目标约 900）；08 1498（上限 1500）；04 1172；引用键：stone1975、kaelbling1998、choset2000、choset2001、galceran2013、mnih2015、haarnoja2018、fossen2011、henderson2018、agarwal2021、pineau2021、kaplan1958。
- 数字溯源抽查：01 的 28.5 步、14.95×、74.1%、0.80→0.483 均见 `05_results.md`/`08_discussion.md`/decisions §30–§33；Abstract 不引入新数字；§2 不含结果数字。

## 3. 结论

- §1 与 §2 初稿达到字数预算，claim check 各 5 行，引用全部落在给定白名单内，禁写句与 SOTA/novel 类表述零命中；可交 reviewer 做结构与 claim 对齐审查。
- Gate 1 修订数在 `04 §4.5`、`08 §8.1`、`08 §8.7`、两文件 changelog 中已统一为 “ten documented revisions / eight criterion-changing / v3.7 wording only”。
- `08 §8.2` 的 coverage-memory 表述已与 `04 §4.2` 的 within-episode 口径一致，消除上一轮遗留的口径冲突。

## 3.1 本轮**没有**核什么（必填）

- 未核 `stone2016`、`christodoulou2019` 哪一条是“待核”：仓库内未找到“待核”标注，按最保守原则两条都不引用；需 owner 明确。
- 未核 `gates.md` 台账为何只有 9 行（v3.3–v3.12，缺 v3.9）：用户口径为 ten documented revisions，writer 按用户句写入，但未改 `docs/`，也未核 T.A2 是否已含 v3.9；交 owner 同步。
- 未核 12 条引用键对应的真实文献元数据（作者/年份/页码/内容）：无 BibTeX 文件，只核了键名白名单。
- 未跑 reviewer、未编译 LaTeX、未做全文 cross-reference 检查；08 改动后仅做字数与禁写词扫描，未逐句复核全节因果表述。
- 未核 `01_intro.md`/`02_related.md` 的引用位置是否与文献主张完全匹配（只按 outline 的分类意图放置）。

## 4. 卡点

- “ten documented revisions”与 `gates.md` 台账 9 行不一致，属事实源层面的缺口，writer 不能改 `docs/`。
- “待核的两条不要引”未标明具体键，只能按最保守推断（排除 stone2016、christodoulou2019）。
- 引用键到文献元数据的映射（.bib）缺失，无法在正文阶段完成引用准确性核查。

## 5. 机制反馈（必填）

- 哪条规则帮了忙：数字必须来自 draft/decisions 的约束让 §1 的每个结果数字都能回指 05/08；记录模板的 3.1 强制写了负面清单。
- 哪条规则碍事 / 定义不清：用户说“标 待核 的两条不要引”，但仓库里没有该标记，规则不可执行；修订数在 gates 台账与用户口径之间不一致，事实源不唯一。
- 缺什么规则：缺少 `paper/references.md` 或 `.bib` 作为引用键的唯一映射；缺少“用户口头口径 vs docs 台账冲突时以谁为准”的裁决规则（本轮按用户句执行并记录）。
- 角色边界是否需要调整：不需要；`docs/` 仍应由 owner 改，writer 不越界。

## 6. 下一步建议

1. owner 确认“待核”两键（stone2016 / christodoulou2019）并补 `gates.md` v3.9 行、同步 T.A2 十版口径；如口径最终不同，writer 再统一 04/08。
2. reviewer 对 §1/§2 做一次结构 + claim 对齐审查（重点：§2.4 的 post-hoc 表述与 §8.1 一致、§1 的 28.5/14.95×/74.1% 只作结果一句）。
3. 下一步 writer 可进入回填阶段：待目标刊物/LaTeX 模板与 `.bib` 就位后，补 T5/T6 表生成器（F1、E1/E2）与全文引用编号。

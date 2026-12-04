# writer 记录 · 2026-12-05 · 附录 A/B + 标题元数据 + 五处修正

- **日期**：2026-12-05
- **角色/ID**：writer
- **任务来源**：m00742（owner 转述用户）
- **对象**：`paper/draft/01_intro.md`、`02_related.md`、`04_protocol.md`、`08_discussion.md`、`10_appendix_a_platform.md`、`11_appendix_b_ledger.md`、`00_frontmatter.md`
- **耗时**：约 40 分钟

## 1. 我做了什么

- 逐条改五处：①`04_protocol.md` §4.5 与 `08_discussion.md` §8.1 的修订数改为 “nine recorded revisions (v3.3–v3.12), eight of which changed a criterion (v3.7 was wording only)”，依据 `docs/02-plan/gates.md` 的 9 行台账与 decisions §39.2；②`02_related.md` §2.1 恢复 `stone2016`（与 `stone1975` 同句）；③§2.3 恢复 `christodoulou2019`，加一句说明离散动作 SAC 变体（本文用于五档航向动作集）；④§2.3 水下搜索现状句加两个显式占位 `[[CIT-TODO: underwater-search-review]]` 与 `[[CIT-TODO: multi-uuv-ccpp]]`；⑤`01_intro.md` 第四段拆句，pooled 28.5 与 M5 的 139 步/14.95×/74.1% 删失分为两句，首段 “degraded conditions studied here” 改为 “sampled-detection configurations (C1–C3)”。
- 新建 `10_appendix_a_platform.md`：平台参数表（表 A1）+ 约 320 词正文，长度/直径/质量/续航/航速等未实测值全部标 `estimate`，模块指标标 `module spec`，源材料没有的（单推推力、声呐频率）标 `not specified`，不编造；照片只描述硬件与场地，不宣称验证。
- 新建 `11_appendix_b_ledger.md`：把 `docs/02-plan/gates.md` 的 Gate 1 台账 9 行转成英文 T.A2（version / freeze date / criterion summary / data tag / outcome / note），v3.10–v3.12 标 ⚠，表下 3 句说明为何保留废弃判据、⚠ 含义、与 §8.1 的对应。
- 新建 `00_frontmatter.md`：3 个 ≤14 词标题候选（均避免把 benchmark 单独作卖点）、6 个关键词、`[[AUTHORS]]`/`[[AFFILIATIONS]]`/`[[CORRESPONDING-AUTHOR]]` 占位、running title。
- 本记录 + `协作/记录/README.md` 索引行。

## 2. 证据

- 命令：`git pull --ff-only`（main `75e094b` 已最新）；`python .tmp\count_words.py`；`python .tmp\scan_drafts.py`；`Select-String` 核对修订数、引用键、占位。
- 关键数字：`01_intro.md` Abstract 215 / Intro 776；`02_related.md` 880；`04_protocol.md` 1172；`08_discussion.md` 1498；`10_appendix_a_platform.md` 正文约 320 词（表不计）；T.A2 共 9 行。
- 扫描：禁写词零命中；`01/02` 引用键全部在白名单（02 现为 13 个键 + 2 个 `CIT-TODO` 占位）；`10/11/00` 除 ⚠ 与用户给定的 en dash 外无异常；无 `[[TODO]]`、无 BibTeX。

## 3. 结论

五处修正完成，附录 A/B 与标题元数据就位；§2 引用恢复并留下两处水下文献占位；修订数口径与 `gates.md` 的 9 行台账一致，`04`/`08` 不再出现 “ten documented revisions”。

## 3.1 本轮没有核什么

- 未核对 `.bib` 的作者、卷期、页码；`stone2016` 与 `christodoulou2019` 仍为键级引用，两个 `CIT-TODO` 待补。
- 未核平台参数的一手来源（INDEX 与池试大纲为二手整理；单推推力、声呐频率源材料未给，标 `not specified` 而非估算）。
- 未跑 reviewer、未编译 LaTeX、未做全文 cross-reference 与图表编号核对。

## 4. 卡点

- 平台表要求“单推推力/声呐频率”，materials 中没有数值；选择 `not specified` 不编造，需 owner 决定补实测或从硬件 datasheet 补。
- 附录 A 的数字来自 `paper/materials/`（不在 draft/decisions/manifest 三处之内），与“数字只能引自三处”的硬约束存在边界；已按任务要求取 INDEX/池试大纲，并全部标 `estimate`/`module spec`。

## 5. 机制反馈

- 帮上忙：decisions §39 澄清“待核”指两条无键文献而非排除 `stone2016`/`christodoulou2019`，避免了继续误读；`gates.md` 一行一版使 nine/ten 可核。
- 碍事：materials 的参数分散在 INDEX、池试大纲与 sensors 文本中，没有唯一参数表；建议 owner 在 decisions 落一版“平台参数唯一来源”。
- 缺：`.bib` 与 `CIT-TODO` 的核实责任人未定，建议明确由 writer 在 .bib 阶段补、owner 提供条目。
- 角色边界：本轮只改 `paper/draft/**`、`协作/记录/**`，未触碰 `docs/`、`results/` 与其他角色文件。

## 6. 下一步建议

1. owner 确认单推推力/声呐频率是否补实测，并裁决附录 A 数字的三处来源豁免。
2. 补 `.bib` 与两条 `CIT-TODO` 的作者信息，再做 §2 引用样式替换。
3. 定刊物模板（OCEANS 4–6 页 / JMSE）后转 LaTeX，进入 R3 全文审。

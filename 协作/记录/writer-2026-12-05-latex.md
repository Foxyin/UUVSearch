# writer 记录 — LaTeX 工程转版（2026-12-05）

- 角色：writer
- 触发：owner 任务 m01404（`paper/draft/00–11` → 可编译 LaTeX 工程，落 `paper/latex/`）
- 分支/基线：main `e3cf6df`（pull 后核对一致），工作树仅有本任务新增的 `paper/latex/`。
- 输入：`paper/draft/00_frontmatter.md`、`01_intro.md`–`11_appendix_b_ledger.md`；`paper/tables/T1–T4.md`；`paper/figures/*.pdf`（9 张）；`paper/refs.bib`（14 键）；`.dsh/skills/latex-academic-publisher/reference/templates/mdpi/` 的 example 结构。

## 做了什么

1. 建立 `paper/latex/`：`main.tex`、`preamble.tex`、`Definitions/mdpi.cls`（MDPI 兼容 shim）、`sections/01_intro.tex`–`09_conclusion.tex`、`appendix_a.tex`、`appendix_b.tex`、`tables/T1_simulator.tex`–`T4_comparisons.tex`、`references.bib`。
2. 正文逐段对应 draft：§1（含 Abstract）/§2/§3/§4/§5/§6/§7/§8（8.1–8.9）/§9；draft 的 claim-check 块作为 `%` 注释附在各文件末尾，不排版。
3. 图 9 张按 draft 引用顺序浮置（Fig. 1–7、A1、A2；编号与 draft 一致）；表 T1–T4 用 booktabs 重排，T1/T2 的 Source 列移入表注；T2 用 `\resizebox` 适配页宽；T3 由 11 列宽表转置为 Metric×M1–M5（数值未改）；Table A1 平台参数、Table A2 九行判据台账（含 glossary、⚠ 标记）放入附录。
4. 引用键与 `paper/refs.bib` 一一对应（20 处 `\cite`，14 条文献）；两个 `[[CIT-TODO]]` 改为 `% TODO` 注释，正文无裸占位符；参考文献样式暂用 `unsrt`（`mdpi.bst` 不可得）。
5. 编译：`$env:PATH='C:\texlive\2026\tlpkg\tlperl\bin;'+$env:PATH`，`latexmk -pdf -interaction=nonstopmode main.tex`；修复两处问题后零错误。
6. 写 `paper/latex/BUILD.md`（命令、结果、偏差、未决项）。
7. 数值核验：用脚本把 00–11 的 numeric token 与对应 .tex 对比，差异仅为章节号/版式尺寸/表内重复计数（如 T3/T4 独立文件），未发现结果值变化；表格数值逐项照抄 T1–T4。

## 编译问题与修复

- `latexmk` 默认调用 Git Perl，报 `couldn't create signal pipe, Win32 error 5`；加 TeX Live `tlperl` 到 PATH 最前后正常。
- 首次编译：`figA2_e1_progress.pdf` 不存在（实际文件 `figA2_training_progress.pdf`），改正。
- BibTeX 报 `You're missing a field name`：`paper/refs.bib` 中 `% [V]` 注释被 BibTeX 误读；在副本中移除 `%` 注释（原文件未动），保留全部字段。
- 表格 overfull：T2（60 pt）、T4（24 pt）、A2 数据 tag（42 pt）等；以 `\resizebox`、列宽调整、`\allowbreak` 修复，最终 0 overfull。
- 补 Fig. 7 浮体（原只在 §4.3/§8.1 引用未放置），编号 1–7/A1–A2 与 draft 一致。

## 结果

- `main.pdf`：23 页；0 errors、0 LaTeX warnings、0 overfull、48 underfull；14 条参考文献全部解析；无 undefined ref/cite。
- `BUILD.md` 列未解决项：官方 `mdpi.cls`/`mdpi.bst` 缺失（shim 替代、提交前必须替换）、作者/期刊/funding 等元数据 TODO、两条 CIT-TODO、新写 caption 与表格版式需 owner 复核、23 页仅 shim 版式。

## 未做 / 边界

- 未改任何数值、claim 措辞、文献；未 commit（按协作纪律，留 owner 审）。
- 未生成/修改图片，未改 `paper/tables/` 与 `paper/draft/`。
- 官方模板字段（journal/authors/funding）无来源，一律 TODO，未编造。

## 下一步建议

1. owner 复核 `paper/latex/main.pdf`（标题页、图表落位、caption 措辞）。
2. 定刊后替换官方 `mdpi.cls`/`mdpi.bst` 重建，确认页数与 MDPI 版式。
3. 补齐作者/机构/期刊/日期/funding；补两条 Related Work 文献后替换 `% TODO`。
4. 若允许，再把 `paper/latex/` 纳入 commit（当前 untracked）。

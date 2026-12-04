# writer 记录 — 2026-12-05 §2.2 归因修正 + MDPI back matter + 投稿形态（R18）

## 触发

owner 指令 m02235：只做两件事——(A) §2.2 一句话归因修正（把 cai2022/cai2023 的"先分区再覆盖"先后依赖改掉）；(B) 补齐投稿形态：MDPI back matter（Author Contributions/Funding/Conflicts/Abbreviations）、按定稿重写 Data Availability、新建 `paper/submission/`（README、JMSE cover letter、title page、highlights），重编译并扫描。硬约束：不改数值/图/K 标签/其他论证；不自行决定刊物；不删 10_data_availability.tex 以外的既有内容。

## 做了什么

- **A. §2.2 归因修正**：原句 "…and coverage is then planned over the resulting regions \cite{cai2022}" 改为 "…where multi-robot coverage is itself split into region partitioning and per-vehicle coverage \cite{cai2022}, and a related allocation method optimizes the partitioning for task assignment \cite{cai2023}."；只改这一句，draft 02 同步。
- **B. MDPI back matter**：新增 `paper/latex/sections/11_back_matter.tex`——Author Contributions（CRediT 全角色模板，全部 `[[AUTHORS]]` 占位，注释注明待作者确认）、Funding（`[[FUNDING]]` + 默认句 "The authors declare that no external funding was received for this work."）、Conflicts of Interest（"The authors declare no conflicts of interest."）、Abbreviations（AUV/CPP/CRN/DRL/KM/MDE/POMDP/TTF，字母序）。`main.tex` 在 §10 后、附录前 `\input`；文件头注明 OCEANS 时整块删除。标题块元数据占位统一为 `[[...]]`（AUTHORS/AFFILIATIONS/RECEIVED-DATE/ACCEPTED-DATE/PUBLISHED-DATE）。
- **C. Data Availability 定稿**：`sections/10_data_availability.tex` 按指定措辞重写三段：仓库（私有，接收后公开）；`results/` 不入库、由脚本在 `feat/gate1-protocol` 分支再生；tag `v1.0-submission` + DOI（`[[DATA-DOI]]` 占位）。
- **D. 投稿包**：`paper/submission/README.md`（投稿清单 + JMSE vs OCEANS 差异：版式/页数/back matter/highlights/cover letter/references/appendices；OCEANS 页数上限标 `[[TODO]]` 待作者 kit）、`cover_letter_jmse.md`（`[[JOURNAL]]` 填 Journal of Marine Science and Engineering，`[[EDITOR]]`/`[[AUTHORS]]` 保留；数据句旁加 TODO 提示与定稿 DA 对齐）、`title_page.md`（作者/单位/通讯/邮箱/ORCID/基金/致谢集中占位）、`highlights.md`（5 条，最长 85 字符，逐条注出处）。
- **E. 构建记录**：`BUILD.md` Result 表、revision note、Layout、Unresolved 同步。

## 验证

- 重编译：`latexmk -g -pdf -interaction=nonstopmode main.tex` → exit 0；26 页、692,390 B；0 errors、0 warnings、0 overfull、48 underfull、0 undefined。
- bib 35 条 / 被引 35 / 孤儿 0。
- 新增块位置：Data and Code Availability 第 20 页；back matter 第 21 页；Appendix A 同页起；References 第 24 页起。
- 占位符扫描：26 处全部 `[[...]]` 形式，无一处被手填；`[[...]]` 字样只在 main.tex 注释。
- 禁写词扫描：novel 0、state-of-the-art 0、significantly 0；first 7 处均为非优先权用法（列举/技术/时序），未改。
- 未改任何结果值、图、K 标签、其他论证；未自行决定刊物。

## 未决

- 未 commit（按纪律留 owner 审）。
- 作者侧占位（[[AUTHORS]]/[[AFFILIATIONS]]/[[FUNDING]]/[[DATA-DOI]]/日期）待作者提供；CRediT 角色待确认。
- 目标刊物未定（JMSE 版已备；OCEANS 版差异表在 README，页数上限待 author kit）。
- 官方 `mdpi.cls`/`mdpi.bst` 仍缺（shim 构建）。

## 产物

- 修改：`paper/latex/sections/02_related.tex`、`paper/draft/02_related.md`、`paper/latex/sections/10_data_availability.tex`、`paper/latex/main.tex`、`paper/latex/BUILD.md`、`paper/latex/main.pdf`、`paper/draft/15_p1p2_log.md`、`协作/记录/README.md`。
- 新增：`paper/latex/sections/11_back_matter.tex`、`paper/submission/README.md`、`paper/submission/cover_letter_jmse.md`、`paper/submission/title_page.md`、`paper/submission/highlights.md`、本记录。

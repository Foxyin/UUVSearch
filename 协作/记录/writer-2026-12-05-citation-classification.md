# writer 记录 — 2026-12-05 §2 引文归类修正（R17）

## 触发

owner 指令 m02151：owner 拿文献摘要反查发现 §2.3 把三篇非学习型工作（liu2020 ACOSLA、li2021map 概率/不确定度/信息素图启发式、cai2023 Morse 分解+角度优化区域划分）归到了 "learned controllers" 名下。本轮只做 §2 引文归类修正 + 新增 cai2022prior，不改数值、图、K 标签与其他节；同步 draft 02，15 log 加 R17；重编译报 35 条 bib / 35 被引 / 0 孤儿。硬约束：不得改数值/图；不得新增未给文献；不得把 §2 写成清单。

## 做了什么

- **§2.3 移出三篇非学习型**：liu2020、li2021map 移入 §2.1 末段，作为"用信念图做分配/引导的启发式"（与 info_gain / bayes_myopic 同族）；cai2023 移入 §2.2，与 cai2022 并列写成"同一课题组把区域划分与覆盖分开求解"。
- **§2.1 新增句**：ACOSLA 用目标存在概率图分配多 AUV；启发式规划器组合概率、不确定度、信息素图引导单艇；并明确"这些是上文的启发式对应物，不是学习型策略"。
- **§2.2 新增/改写**：cai2022 句改写为"先 Morse 分解+角度优化分区（cai2023），再在分区上做覆盖（cai2022）"；段末、coverage_oracle/coverage_greedy 介绍之前加 cai2022prior 一句——"prior-information-based coverage planning that models non-uniform detection … still optimizes an open-loop coverage objective without updating a posterior"（本节关键对照）。
- **§2.3 保留清单**（现全部学习型）：cao2019（A3C）、wang2022（SAC）、wang2023（SAC 变体）、hadi2022（TD3）、liu2024（POS-DQN，USV）、xing2023（RL 覆盖，USV）、li2024multi（由 Li et al. 2024 必加句承载）；每条仍挂在具体主张后，未写成罗列。
- **bib**：`paper/latex/references.bib` 追加 `cai2022prior`（34→35 条；14 条原有 + 21 条水下），键名与 `paper/refs_underwater.bib` 一致；`paper/refs.bib` 未动。
- **同步**：`paper/draft/02_related.md` 按同一内容改（用 `[[CIT:...]]`）；`paper/draft/15_p1p2_log.md` 追加 §H（归类表、bib/编译、差异）；`BUILD.md` 更新 26 页/691 KB/35 条 + 本轮 revision note。

## 验证

- 重编译 `latexmk -g -pdf -interaction=nonstopmode main.tex`（PATH 前置 TeX Live tlperl）→ exit 0；`main.pdf` 26 页、691,360 B；`^! `=0、`LaTeX Warning:`=0、Overfull=0、Underfull=51、`undefined`=0。
- `main.bbl` 35 条 `\bibitem`；`references.bib` 35 条；孤儿 0（35/35/0）。
- 检查 liu2020/li2021map/cai2023 各只出现 1 次且均在 §2.1/§2.2；§2.3 无这三键。
- 未改任何数值、图、K 标签、其他节；未新增 owner 未给文献。

## 产物

- 修改：`paper/latex/sections/02_related.tex`、`paper/draft/02_related.md`、`paper/latex/references.bib`、`paper/latex/main.pdf`、`paper/latex/BUILD.md`、`paper/draft/15_p1p2_log.md`、`协作/记录/README.md`。
- 新增：本记录。
- 未 commit（按纪律留 owner 审）。

# writer 记录 · 2026-12-05 · 全文一致性核对（只读）

- 日期：2026-12-05
- 角色/ID：writer
- 任务来源：owner 会话任务 m00891
- 对象：`paper/draft/00–12`（12 个稿件文件 + 投稿信）、`paper/outline.md`、`paper/tables/T3/T4`、`paper/refs.bib`、`paper/figures/manifest.json`
- 耗时：约 30 分钟

## 1. 我做了什么

1. `git pull --ff-only` 确认 main `b4091a3` 与 origin 同步、工作树 clean。
2. 通读 `00–12` 全文（13 个文件），并核对 outline v2 的 claims/图列表、T3/T4 表头、refs.bib 的 14 个键、manifest 图题。
3. 用脚本扫描六类：数字串、claim/条件/控制器标签、Section/Table/Figure 引用、claim check 行数与内容、禁写词与 AI 腔、占位符；逐条人工判语境。
4. 写 `paper/draft/13_consistency.md`：14 条问题（P0 4 / P1 7 / P2 3）、占位符清单、已核一致清单；未改任何正文与数字。

## 2. 证据

- 命令：`git pull --ff-only`（Already up to date）；`git status -sb`（clean）；python 内联统计（`---` 前词数：00–11 合计 8,960，全部 13 文件 9,217）；占位符正则扫描；关键短语 grep 定位行号。
- 产物：`paper/draft/13_consistency.md`（新建）。
- 关键数字：P0=4/5；P1=7；P2=3；占位符 16 个 `[[CIT:]]`、2 个 `[[CIT-TODO:]]`、0 个 `[[TODO:]]`；13 个文件 claim check 均 5 行；禁写词零命中。
- P0 四条：①01:3/17、09:5 的 held-out 过度概括（M2 SAC 不可区分）；②05:3 “7,500 per pooled comparison” 与 T4 P5 n=15,000 矛盾；③claim 标签 C0–C3b 与条件标签 C0–C4/C0c/C3c 撞名，C3a/C3b 未先定义；④01:3 与 07:19 的 F1 “held-out 变差” 过度概括（F1b 改善 M2/M3，M5 接近 C0）。
- P1 重点：coverage_reference 三名一物；C4_1.5/C4_4.0 未定义；附录 B 使用 1a/2a/2b/RMST/L_plan/oracle_TTF 等未定义缩写，且 v3.11 “preregistered” 与 ⚠ 冲突、v3.12 “5–32%/17%” 与正文 9.09–32.37%/14.18% 新旧并存；Table 1/2 被引但不存在；Fig.4/Fig.7/Table 5/6 未被任何正文引用；正文混入 decisions/manifest/CSV 文件名等内部溯源标签；Intro 称 C1–C3 都有虚警（C1/C2 Pfa=0）。

## 3. 结论

本次只读核对完成，`13_consistency.md` 已落盘。稿件内部多数数字与 claim check 自洽（14.95×、74.1%、1,111/1,500、M1 tie、九版/八改），但存在 4 条须先修的 P0（三处 claim 与证据的过度概括、一处样本量数字矛盾、一套标签撞名未消歧）和附录 B 的新旧口径并存；这些不涉及新增实验，均可由文字修订解决。

### 3.1 本轮没有核什么

- 没有核图面与 manifest 的实际像素/数据是否一致（只核了图题与引用关系）。
- 没有核 T1/T2/T5/T6，因为它们尚不存在（只确认引用悬空）。
- 没有核 refs.bib 条目字段正确性（只核 key 与正文引用一一对应）。
- 没有重跑 Gate 2/3 统计量；T3/T4 数字与既有 CSV/表一致性的结论沿用上一轮重算。
- 没有核 cover letter 的期刊适配度（只核占位符数量）。
- 没有做 LaTeX 编译或 reviewer 级审读。

## 4. 卡点

- 13_consistency.md 的 P0 修复涉及跨节统一措辞（Abstract/§1/§9 与 §5/§7），需 owner 决定由 writer 统一改还是逐节交回原作者口径。
- 附录 B 的内部缩写与 v3.11/v3.12 表述需 experimenter/owner 提供权威版本，writer 不能自行判定哪一版是最终口径。
- Table 1/2、T5/T6 缺生成者归属，需 owner 指派。

## 5. 机制反馈

- 起作用：先只读、后集中出表，比边读边改更容易发现跨节冲突；“问题表 + 严重度”让 P0 收敛到 4 条，未超过上限。
- 碍事：草稿里保留了 decisions/manifest 等内部溯源标签，使“正文数字”与“内部证据”混层，核对时需反复分辨；建议下一轮改稿时把溯源标签集中到 draft note。
- 缺：claim 标签（C0–C3b）与条件标签（C0–C4）没有命名规则，是这次 P0 的根因；建议在 outline 或协作规则里写一句固定命名约定。
- 角色边界：本轮严格只读 + 报告，未碰正文数字与 results/docs，符合 writer 边界。

## 6. 下一步建议

1. owner 先裁 P0 四条与附录 B 口径，再指派 writer 统一修订 Abstract/§1/§9 与 05/07 的对应句。
2. experimenter/owner 补 Table 1/2 与 T5/T6 的生成归属，或授权 writer 用现有数据生成。
3. 完成修订后跑一次 reviewer D3 全文审，再进入 LaTeX 模板阶段。

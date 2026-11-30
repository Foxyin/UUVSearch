# owner 记录：评审收口（计划 v3.2 → v3.3）

- 日期：2026-11-30
- 角色：`owner`
- 模式：review（响应）+ close-out

## 1. 任务与对象

对象：`协作/评审/review-2026-11-29-plan-coverage.md`（正式，165 行）；被审对象 = 计划 v3.2 + 44 条问题清单 + TAOLUN §5/§6/§7/§8。

任务：逐条回应评审的 4 必改 / 11 建议 / 5 可忽略，修入 v3.3，并把处置写进 decisions 与评审索引。

## 2. 做了什么

1. 通读评审；确认 44 条矩阵无漏（39 完全吸纳、4 部分吸纳、1 冲突）。
2. 4 必改全部修入 `docs/02-plan/plan-2026-11-28.md`：
   - Gate 1 标准 2 从“≤1.3×oracle_TTF”（结构性不可达）改为“vs 覆盖路径下界”：`success ≥99%`、`path ≤1.5×L_cov`、`L_cov = free_cells/(2R)+2·lanes`。
   - Gate 1 标准 1 改为可执行：bootstrap 中位 TTF CI + 符号一致性 ≥4/5 + Kendall τ ≥0.7 + 25→50 ep 重判规则。
   - Pd 语义写死为 `pd_max` + linear/steep 两条公式；Pfa=0 特判（blip 置点质量）。
   - Gate 1 固定 `deterministic` + `2.5×`；results 统一 `results/<tag>/` + `RESULT_ROOT`。
3. 11 建议全部采纳（pure pursuit 注、逐 seed 全报、limitations、border 计 free、写作排期、Gate 3 S1、信念更新范围、默认 mode、Gate 2 统计程序、Phase 0 工期、措辞）。
4. 5 可忽略不改。
5. `docs/03-decisions/2026-11-28-decisions.md` §15 全量记录；`协作/评审/README.md` 加索引；WBS/README/CLAUDE/STATUS 同步 v3.3（`.tmp/sync_docs_v33.py` 一次过 4 文件）。

## 3. 证据

- `git log --oneline -1` 与 `git diff --stat`（本记录同一提交）。
- 计划头：`v3.3（2026-11-28，审查收口版）`，§12 有 v3.3 行。
- `grep "1.3 × oracle_TTF"` 在计划中已消失；`grep "L_cov"` 命中 Gate 1 与 §7。
- `docs/STATUS.md` 未决项清零。

## 4. 结论

评审结论成立（4 条必改都是真问题，其中第 1 条是设计级错误，不是措辞问题）；v3.3 已闭环，可以进 Phase 0。没有改动任何已拍板的设计选择（虚警 A、C0c/C3c、M1 先训、管线+礁石、写作暂缓）。

## 5. 卡点

无阻塞。唯一等用户：是否现在开 `experimenter`（用户此前说“到时候再说”）。

## 6. 机制反馈

- 评审文件里用 `§:行号` 引用计划，修订后必然漂移；本次已在 decisions 记“旧引用仅作历史”。建议以后评审只引章节标题 + 引用原文短句，不引行号。
- 44 行覆盖矩阵确实把“假落点”抓出来了（4 条），说明“逐条落点”这种形式有效，值得保留。
- 事实源口径不一致（results 路径、工期数字）是最容易漏的一类问题，原因是同一信息写在了多个文件；本次用 `RESULT_ROOT` 常量 + “工期只在 STATUS 出现一次”收口。

## 7. 下一步

1. commit + push（本记录、decisions §15、评审索引、v3.3 同步）。
2. 向用户汇报四必改与处置，问：现在开 `experimenter` 做 Phase 0？
3. 若开：从 `main` 建 `feat/gate1-protocol`，把 `协作/启动提示词.md` 的 experimenter 段 + 本记录给新会话。

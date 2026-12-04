# writer 记录：附录 A 末段修订 + changelog 清理 + cover letter

| 字段 | 内容 |
|---|---|
| 日期 | 2026-12-05 |
| 角色 / ID | writer |
| 任务来源 | 用户 m00848（main 75e094b） |
| 对象 | `paper/draft/10_appendix_a_platform.md`、`04_protocol.md`、`08_discussion.md`、`12_cover_letter.md`（新建） |
| 耗时 | 约 15 分钟 |

## 1. 我做了什么

- 按 owner 给定句替换 `10_appendix_a_platform.md` 末段关于“短量程声呐可作仿真感知尺度参照”的句子，改为明确的“硬件背景、非被建模平台、不做标定”表述；在表 A1 表注补一句 sim sonar 90 m vs platform 2 m。
- 删除 `04_protocol.md` 与 `08_discussion.md` changelog 中仍带 “earlier ten-revision wording” 的历史行（正文已统一为 nine，changelog 不留被取代的版本号）。
- 新建 `paper/draft/12_cover_letter.md`：≤350 词的期刊 cover letter 草稿，含 a（对照研究 + 负结果 + 可复现协议）、b（协议可复用、失败分析可操作）、c（未一稿多投、数据与代码可提供）三层，`[[JOURNAL]]`/`[[EDITOR]]`/`[[AUTHORS]]` 占位，不写 novel/first。
- 新增本记录并在 `协作/记录/README.md` 第 43 行加索引。

## 2. 证据

- `git pull --ff-only` → Already up to date（main 75e094b）。
- 语料检查：`10_appendix_a_platform.md` 中 owner 句存在、表注 90 m/2 m 句存在、旧句 “useful reference point” 已无；`04_protocol.md`/`08_discussion.md` 中 `ten-revision|ten documented|earlier ten` 零命中（Select-String 无输出）。
- `12_cover_letter.md` 正文 257 词（按 `---` 前统计），claim check 恰 5 条；禁写词扫描（novel/first/state-of-the-art/significantly）零命中；non-ASCII=0。
- 工作树变化：M `10_appendix_a_platform.md`、M `04_protocol.md`、M `08_discussion.md`、M `协作/记录/README.md`，?? `12_cover_letter.md`、?? 本记录。

## 3. 结论

三处修改与 cover letter 均按指令完成；cover letter 在词数上限内且逐段对应 (a)(b)(c) 三项要求；changelog 不再保留被取代的 “ten” 版本号；附录 A 的硬件/仿真差距已在表注与正文两处显式但不重复地说明。未 commit（任务未要求）。

## 3.1 本轮没有核什么

- 未核期刊/编辑/作者与单位（均为占位）、未核数据仓库 URL 与期刊数据政策。
- 未核附录 A 平台参数的原始材料（本轮只改末段与表注，未重新核对表内 estimate/module spec 值）。
- 未跑全文 reviewer、未编译 LaTeX、未检查 cover letter 与投稿系统字段（cover letter 长度按期刊常见上限 350 词控制，未按具体刊物模板核）。
- 未核 `12_cover_letter.md` 是否需引用稿件编号/日期字段（当前未加）。

## 4. 卡点

- 刊物未定（OCEANS/JMSE 未最终选择），cover letter 的期刊名、编辑称呼与数据可用性措辞需在定刊后替换。
- 无 `.bib`，cover letter 不引用文献，暂不受影响。

## 5. 机制反馈

- 有用：owner 给出逐字替换句（“The gap between this platform's 2 m sonar range and the simulator's 90 m is large; …”）避免了附录语气与披露强度的二次猜测；明确“表注也要补”使 90 m/2 m 在 caption 与正文口径一致。
- 有用：要求 changelog 只记录当前有效改动、不留被取代版本号的规则，减少了“修订史本身被误读为当前口径”的风险。
- 碍事/缺口：cover letter 的期刊字段没有单一事实源，`[[JOURNAL]]`/`[[EDITOR]]` 只能占位；建议 owner 在定刊任务里一并给模板与投稿系统要求。
- 角色边界：本轮只动 `paper/draft/` 与 writer 记录/README 索引行，未碰 `docs/`、`results/` 与其他角色文件。

## 6. 下一步建议

1. owner 定刊后替换 `[[JOURNAL]]`/`[[EDITOR]]`/`[[AUTHORS]]`，并按投稿系统字段补日期、稿件类型与数据可用性声明。
2. 补 `.bib` 并把 02 的两个 `CIT-TODO` 落到正式条目，再进 LaTeX 模板。
3. 全文 R3 审前把 `12_cover_letter.md` 与 Abstract 的事实句对齐（M1 打平、held-out 更慢、F1 失败、post-hoc 协议验证）。

# writer 记录：§7.2 四处修订 + §8 Discussion & limitations + §9 Conclusion

- 日期：2026-12-05
- 角色/ID：writer
- 任务来源：用户第四轮指令（m00448）；decisions §37；`paper/outline.md` §4、§8；`docs/02-plan/f1-frontier-prereg.md`
- 对象：`paper/draft/07_f1.md`、`paper/draft/08_discussion.md`、`paper/draft/09_conclusion.md`
- 耗时：约 0.5 h

## 1. 我做了什么

1. 先 `git pull --ff-only`（已是最新，main HEAD 0407b00），核对 decisions §37、§32–§33、outline §4/§8、`results/f1_frontier_20261204/f1_summary.json`、`paper/figures/manifest.json` 的 fig6/figA2，确认任务给的数字与权威文件一致。
2. 按任务给的措辞逐字改 `paper/draft/07_f1.md` §7.2 四处：F1-C3 失败口径（三臂在带内、F1b/SAC 5.0 vs limit 2.0，失败含 Holm 校正与该臂未达标）；F1b 的 0.504/0.621 注明 “aggregated over the three training seeds of F1b”；M5 范围改 0.19–0.33 success / 0.67–0.81 censoring；“essentially unchanged” → “close to the C0 band”。为守 500–700 词预算，同节压缩了 7.1 首段、7×7 图描述、评估句与三 seed 句，最终 696 词。
3. 新写 `paper/draft/08_discussion.md`（1498 词，八节 8.1–8.9）：按 outline 十条披露组织——post-hoc 协议验证（八版判据、1a 统计量换过一次、Table 4 pooled 阈值非预注册）、特权基线四档与“无完全同信息经典控制器”、200k 单图训练且 E1/E2 只作边界、M5 14.95× 与 P5 −69 的删失依赖（同句给 74.1%/0.0% 与 75.7%/71.3%）、仿真简化与无实体验证（附录 A 平台参数仅量级估算）、四条回波/检测建模假设、八版修订作为方法学发现及“为什么会修订”、实践启示、五个可检验的结论翻转条件。
4. 新写 `paper/draft/09_conclusion.md`（297 词）：只回收 C0–C3b（协议、训练图打平、held-out 更慢、能量耗尽主导、局部奖励+无全局记忆的解释），不引入新数字；两节末尾各 5 行 claim check。
5. 写本记录，并在 `协作/记录/README.md` 索引加一行。

## 2. 证据

- 字数/合规（python 脚本：按 `---` 拆正文、去标题、按空白分词；扫描禁写句/风险词与 non-ASCII）：
  - `paper/draft/07_f1.md`：正文 696 词，5 行 claim check，non-ASCII=0。
  - `paper/draft/08_discussion.md`：正文 1498 词，8.1–8.9 九个小节齐全，5 行 claim check，non-ASCII=0。
  - `paper/draft/09_conclusion.md`：正文 297 词，5 行 claim check，non-ASCII=0。
- 关键数字溯源：M4/M5 成功率与删失（manifest `fig6`，n=900，train seeds 0–2）；M1 F1-C3 gap（`results/f1_frontier_20261204/f1_summary.json`：F1a/dqn 0.0 vs 3.5、F1a/sac 1.0 vs −1.0、F1b/dqn 3.0 vs 3.5、F1b/sac 5.0 vs −1.0，limit 2.0）；14.95× 与 74.1%（boundary.csv / manifest）；P5 −69 与 75.7%/71.3%（boundary.csv）；9.09–32.37%（Gate 1 台账/plan §9.1）；八版判据（`docs/02-plan/gates.md`）；MDE 5.2–9.6 steps（manifest fig7 / gate2-analysis-plan）。
- 禁写句/风险词扫描（training budget was insufficient、multi-map training solved、reward shaping is harmful、proves the cause、scaling law、novel、state-of-the-art、SOTA、converged/convergence、significant、essentially unchanged、0.20 to 0.30）零命中；两处初稿中的“cannot claim convergence”与“training budget was insufficient”已改写为 “no plateau is reached” 与 “the budget was too small”。
- `git pull --ff-only` = Already up to date；`git status` 本轮结束时：M `paper/draft/05_results.md`（上轮遗留）、M `paper/draft/07_f1.md`、M `协作/记录/README.md`，?? `paper/draft/06_exploratory.md`、`paper/draft/08_discussion.md`、`paper/draft/09_conclusion.md`、本记录；未 commit（任务未要求）。

## 3. 结论

四处修订已按用户给定措辞完成且 §7 仍在 500–700 词内；§8 的十条披露全部落位（8.1–8.9），§9 只回收 C0–C3b、无新数字；未新增表格。

### 3.1 本轮没有核什么（负面清单）

- 未重算 F1-C3 的 Holm 原始 p 值与三 seed 配对细节；只把任务数字与 `f1_summary.json` 的 M1 gap 对照。
- 未逐柱核 Fig. 6 图面；0.19–0.33 / 0.67–0.81 是按 manifest 的成功率/删失率数值范围核对。
- 未生成或核 T5（F1 三判据）、T6（E1/E2）表；§6/§7 数字目前只以 manifest/decisions 溯源。
- 未跑 reviewer 自审、未做 LaTeX；未核附录 “Table A2” 是否已在附录中生成；未核 `Appendix A` 平台参数小节与 §8.5 引用完全一致。
- 未核 decisions §33.4 的 “点估计 4/4 臂满足” 表述与本轮 F1-C3 新口径的冲突是否已由 owner 处理（见卡点）。

## 4. 卡点

- decisions §33.4 仍写 “F1-C3 点估计 4/4 臂满足”，与本轮任务口径（三臂在带内、F1b/SAC 超出）冲突；三处文本（decisions、§7.2、§8.1）需要 owner 统一。
- §7 词数预算紧（696/700）；四处修订占用的篇幅靠压缩其他句腾出，若 reviewer 要求扩写会超预算。
- §6/§7 无 `scripts/` 生成器（`paper_tables.py` 只产 T3/T4），F1/E1/E2 表格数字只能引 manifest/decisions，无法按“表由脚本生成”口径闭环。

## 5. 机制反馈

- 帮上忙的：`f1_summary.json` + manifest 的交叉核对让四处修订一次对齐；前一轮记录模板与 README 索引规则明确，新增记录无歧义；先 `git pull` 避免与 owner 的 0407b00 提交冲突。
- 碍事的：decisions §33.4 未随 F1 口径更新；没有 T5/T6 生成器；F1-C3 的 “gap_C0+3” 判据要从 JSON 数字反推，文本里不易直接对齐；控制台 GBK 不能直读中文/Unicode，全程用 python 输出与 read 工具。
- 角色边界：不能改 `docs/`、`results/`、`scripts/`，因此 decisions 冲突与生成器缺口只能记录并上报，未自行修改。

## 6. 下一步建议

1. owner 更新 decisions §33.3/§33.4 的 F1-C3 口径（三臂在带内、F1b/SAC 5.0 > limit 2.0），避免 §7.2、§8.1 与 decisions 互查时出现第二套说法。
2. 补 T5/T6 生成器，或明确 §6/§7 数字的溯源规则（当前 manifest/decisions 直引）。
3. reviewer 对 §8 十条披露、§9 无新数字、§7.2 口径与词数预算做一次 D3 复核。
4. 按 outline 写作顺序，下一步写 §2 Related work，然后 §1 Introduction / Abstract；可同时补附录 T.A2 与平台参数小节。

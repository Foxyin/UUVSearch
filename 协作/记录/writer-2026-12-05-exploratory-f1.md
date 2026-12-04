# writer 工作记录：§5.1 两处小改与 §6/§7 初稿

- 日期：2026-12-05
- 角色/ID：writer
- 任务来源：用户会话（m00340）＋ decisions §37（§5 核验与 pooled 阈值口径）＋ paper/outline.md §6/§7
- 对象：`paper/draft/05_results.md`、`paper/draft/06_exploratory.md`、`paper/draft/07_f1.md`
- 耗时：约 0.4 h

## 1. 我做了什么

1. 读 decisions §37、`scripts/paper_tables.py`、`paper/tables/T4_gate2_comparisons.md` 新表头、outline §6/§7、F1 预注册、manifest 的 `figA2`/`fig6`；确认 main HEAD 0407b00、工作树 clean。
2. `05_results.md` 两处小改：§5.1 pooled 阈值句加 “(Table 4, whose caption defines the pooling rule)”；§5.1 末尾追加保守 pooling 鲁棒性段（最大逐图阈值 14.8 步下 P1 仍慢、P2 只超 0.2 步，P2 主张由 Table 3 逐图行承担）。
3. 新建 `06_exploratory.md`（613 词）：6.1 E1 只用四个检查点（20k/60k/100k/200k）× M1/M4，明写“仅这四个检查点被评估”、M4 DQN 非单调（108→133）、200k 仍在改善且未见平台、不称收敛；6.2 E2 十个 run、配对 Δ（DQN 0/0/−2/−1/0，SAC 0/0/0/0/−7）、估计量警告（先跨 seed 平均再差得 −28.2，不可混用）、措辞上限“在本设计下多图训练未消除 M4 的 TTF 差距”。
4. 新建 `07_f1.md`（699 词）：7.1 F1 设计（465 维 frontier_v1；局部 11×11×3 + 自维护 7×7×2 + 状态 4；PBRS Φ=−d_frontier/D_diag、β=1.0、γ=0.99；势函数训练期用仿真器自由空间的特权披露；F1a/F1b、12 run、三条判据与 Holm、冻结-开跑 35 分钟例外）；7.2 结果（M4 seed-0 0.80→0.483、删失 0.20→0.517；SAC 0.84→0.583；Fig. 6 三 seed 匹配口径同向；M5 低成功/高删失；M1 几乎不动；三条判据 FAIL；结论“最直接修复反而更差”，不作因果归因）。
5. 写本记录并在 `协作/记录/README.md` 索引加一行。

## 2. 证据

- 字数（按 `---` 前正文、去标题、空白分词）：05 = 1405 词（39 行正文，两处修改后），06 = 613 词（30 行），07 = 699 词（30 行）；三文件 non-ASCII=0。
- 禁写句/AI-tell 扫描（`training budget was insufficient`、`multi-map training solved`、`reward shaping is harmful`、`proves the cause`、`scaling law`、`novel`、`state-of-the-art`、`SOTA`、`converged`、`convergence`、`significant`）：三文件均零命中；06/07 各 5 行 claim check。
- 数字来源：06 全部来自 manifest `figA2`（4 检查点 × 2 图 × 2 算法、n=300/点）与 decisions §31（E2 配对 Δ 与 −28.2 警告）；07 全部来自 manifest `fig1`/`fig6` 与 decisions §32–§33（含 0.80/0.483/0.517/0.84/0.583、M5 0.20–0.30、>0.75、35 分钟例外）；未手抄 owner/experimenter 汇报。
- 命令：`read` 工具读 decisions/outline/prereg/T3/T4/05；`python`（UTF-8 输出）做字数与禁写扫描；`git status/log` 确认 main 0407b00 clean。未写 `results/`、未重跑。

## 3. 结论

- §5.1 两处已按 decisions §37.3 改到位，且 T4 表头/鲁棒性段落与正文不冲突。
- §6/§7 均落在 500–700 词（613/699），禁写句清单全部规避；E2 只报预注册配对估计量并显式拒绝 −28.2 的另一种估计量；F1 结论停在“最直接修复反而更差 + 这不是因果归因”。
- 本轮未新增表格：`scripts/paper_tables.py` 只生成 T3/T4；T5（F1 三判据）与 T6（E1/E2）无生成器，故 §6/§7 的数字以 manifest/decisions 为溯源并在正文内标注。

## 3.1 本轮没有核什么

- 未核 Fig. A2 / Fig. 6 的图面与正文数字逐点一致（只核 manifest 中的生成数字）。
- 未核 `results/gate2b_multimap_20261204/gate2b_summary.json` 与 decisions §31 的逐位一致；E2 数字按 decisions §31 引用，未独立重算。
- 未生成/核 T5、T6 表；未跑 reviewer 或 LaTeX。
- 未核 §6.1 中 E1 的 300 回合评估种子设置（按 manifest `rows_used.n_episodes=4800` 推断为每点 300）。
- 未核 §7 的 M5 “0.20–0.30、>0.75” 与 manifest 三 seed 匹配口径的差异（按 decisions §33.2 原文引用）。

## 4. 卡点

- §6/§7 无对应表生成器：`scripts/paper_tables.py` 只支持 T3/T4，T5/T6 仍需 owner 决定是否补；当前正文只能以 manifest/decisions 作内部溯源。
- E2 只有 decisions §31 的配对 Δ 与警告，若 reviewer 要求展示 E2 绝对 TTF 表，需先定一个不与配对估计量混用的表口径。

## 5. 机制反馈

- 帮上忙：decisions §37.3 的 pooled 阈值说明与 T4 caption 模板；“只报预注册配对估计量、−28.2 不可混用”在 §31.1 已写明，直接可引用。outline §6/§7 的禁写句清单让措辞边界很清楚。
- 碍事：T5/T6 缺生成器，导致 §6/§7 的数字溯源只能指 manifest/decisions（而非像 §5 一样指 paper/tables/）。
- 缺什么：F1/E2 的论文级表格生成脚本；E2 的绝对 gap 表若要用，需要先定义为独立的描述性估计量。
- 角色边界：writer 不能改 `results/`、不能重算统计量、不能手抄数字；因此本轮把“T5/T6 生成器”作为待 owner 决策项，而不是自行补脚本。

## 6. 下一步建议

1. owner 决定是否补 T5（F1 三判据）/T6（E1/E2）生成器，或接受 §6/§7 以 manifest/decisions 作内部溯源。
2. reviewer 复核 §6/§7 的高风险句：E1 “未见平台/不称收敛”、E2 估计量警告、F1 “最直接修复反而更差/不归因”。
3. 按 outline 写作顺序继续 §8 Discussion & limitations（十条披露 + 判据修订）与 §9 Conclusion，再由 §2/§1/Abstract/Discussion 收口。

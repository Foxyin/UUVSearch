# writer 工作记录：§3/§4 五处修订与 §5.1–5.3 初稿

- 日期：2026-12-05
- 角色/ID：writer
- 任务来源：用户会话（m00223）＋ decisions §36.2（五处必须改）＋ 论文写作计划
- 对象：`paper/draft/03_method.md`、`paper/draft/04_protocol.md`、`paper/draft/05_results.md`、`paper/tables/T3_main_results.md`、`paper/tables/T4_gate2_comparisons.md`
- 耗时：约 45 分钟（含只读数据重算与表生成）

## 1. 我做了什么

1. 读 `paper/outline.md`、decisions §36、`paper/figures/manifest.json`、`docs/STATUS.md`，把 §36.2 五处逐条对到 §3/§4 的具体句子。
2. 改 `03_method.md` 三处（§3.1 障碍图声明、§3.2 steep 曲线、§3.4 sonar-limited 附录从句）并追加 "Change log (round 2)" 三行。
3. 改 `04_protocol.md` 两处（§4.2 覆盖记忆“within episode”、§4.4 P5 联合变化披露）并追加 "Change log (round 2)" 两行；两文件合计五行。
4. 用只读副本从 80 个 per-run `episodes.csv` 重算 Gate 2：`python .tmp/gate2_analyze.py --tag gate2_20261203 --out .tmp/regen/gate2_summary.json`；再生成 `paper/tables/T3_main_results.md` 与 `T4_gate2_comparisons.md`（`.tmp/gen_paper_tables.py`），未写 `results/`。
5. 写 `paper/draft/05_results.md` 的 5.1–5.3，数字全部取自 Table 3/Table 4、`boundary.csv`、`failure_modes.csv`、`cases_v2.csv`，正文逐处标来源表号或 CSV 路径。
6. 写本记录并在 `协作/记录/README.md` 索引加一行。

## 2. 证据

- 命令：
  - `git branch --show-current` → `main`；`git rev-parse --short HEAD` → `447426c`。
  - `& D:\Anaconda\envs\UUVSearch\python.exe .tmp\gate2_analyze.py --tag gate2_20261203 --out .tmp\regen\gate2_summary.json` → 80 runs，P1 +28.5 [24,32]，P2 +15.0 [13,18]。
  - `& D:\Anaconda\envs\UUVSearch\python.exe .tmp\gen_paper_tables.py` → 写出 `paper/tables/T3_main_results.md`、`paper/tables/T4_gate2_comparisons.md`。
  - 词数：`03_method.md` 正文 935 词（改前 927）、`04_protocol.md` 正文 1166 词（改前 1142）、`05_results.md` 正文 1180 词。
  - 扫描：禁写句/AI-tell 零命中；三文件 non-ASCII=0；changelog 各在文件末尾。
- 关键数字（来源已在 §5 正文标注）：M1 P1 0.0 [0.0,1.0]、P2 0.0 [0.0,0.0]；M5 P1 139 步（阈值 9.3，14.95×，DQN 删失 74.1% = 1,111/1,500）、P2 146 步（15.70×，删失 68.6%）；boundary P1 倍数 0.00/1.51/2.70/3.78/14.95；`failure_modes.csv` 85 行中 B/D 全 0、A 最大 0.807；`cases_v2.csv` 8 个学习型案例 185–187 步、覆盖 6.1–14.2%，对照 greedy 122 步、覆盖 96.6%。
- 产物：`paper/draft/03_method.md`（44 行）、`04_protocol.md`（53 行）、`05_results.md`（38 行）；`paper/tables/T3_main_results.md`、`T4_gate2_comparisons.md`；本记录；README 索引一行。

## 3. 结论

- §36.2 五处均已按指定口径修正，并留五行 changelog 可逐条回查。
- §5.1–5.3 已覆盖 C1（M1 打平）、C2（M2–M5 更慢，M4/M5 超阈值）、C3a（B/D 恒 0、能量主导）与 C3b 的观察部分（条带锁死，标明“一致解释而非已证机制”）。
- 任务书要求“经 make_tables.py 生成”，但仓库实际不可用（见 §4）；本轮改用 Gate 2/3 的权威分析脚本与 CSV，数字未手抄，来源可追。

## 3.1 本轮没有核什么

- 没有核 §5 引用的 Fig. 3、Fig. 5、Fig. A1 图面内容与正文数字是否逐点一致（只核了文件存在与 manifest 条目）。
- 没有核 `cases_v2` 8 个案例的选取分布是否在统计上代表失败总体（正文已声明是分层选取、非随机样本）。
- 没有核 P4/P6 的 Holm 缺失与预注册文档的逐字一致性（按 §5/Table 4 的既有口径写）。
- 没有核 F1/E1/E2 与 §6/§7 的数字；没有核旧 `cases/`（v1）与 `cases_v2/` 的差异原因，只按 decisions §36 用 v2。
- 没有跑 reviewer、没有做 LaTeX 排版、没有生成 PDF。
- 没有核 T3/T4 在双栏模板下的列宽与字号；表文件为 Markdown 草表。

## 4. 卡点

- `scripts/make_tables.py` 不在 main，且只在 `feat/gate1-protocol`；它是 Gate-1 专用（读 `results/<tag>/summary.json`），而 Gate 2 只有 `gate2_summary.json` 与 80 个 per-run 目录，因此无法按任务字面执行。替代路径：`scripts/gate2_analyze.py`（从 per-run `episodes.csv` 重算，输出到 `.tmp/regen/`）＋ Gate 3 的 `boundary.csv`/`failure_modes.csv`/`cases_v2.csv` 直接引用。已在摘要与记录中说明，需要 owner 裁决是否接受。
- `scripts/gate3_tables.py` 读的是旧 `cases/cases.csv`（7 案例），与最终 `cases_v2/`（9 案例）不同步，因此未用它生成 Gate 3 表；正文只用 v2 CSV 与 Fig. 5/Fig. 3。
- 控制台 GBK：中文字符串直接打印会 `UnicodeEncodeError`，全程用 python 输出数字/ASCII 与 read 工具读文件。
- 工作分支是 main：`results/` 只读，生成物全部落在 `.tmp/` 与 `paper/`；未切换分支、未 commit。

## 5. 机制反馈

- 帮了忙的规则：decisions §36.2 给到“位置＋旧句＋英文新句＋证据”，改稿一次到位；记录模板强制“本轮没有核什么”，让这次的数据来源风险显式化；outline 的 claim 标签让 §5 每段都能挂到 C0–C3b，避免写爽文。
- 碍事的规则：任务书把 Gate 2/3 的表生成统称为 `make_tables.py`，但该脚本只在 feat 且仅 Gate 1；这迫使 writer 在“改 results/（越界）”与“用等价脚本（偏离字面）”之间选，建议把这类生成入口写进协作规则或由 experimenter 提供统一入口。
- 缺的规则：main 上没有 Gate 2/3 的只读分析脚本与一键生成命令；论文表格生成入口未统一（建议 experimenter 把 `gate2_analyze.py`、Gate 3 分析脚本合入 main，writer 再补 `paper/tables/README` 记录命令与来源）。
- 角色边界：本轮只改 `paper/**` 与 `协作/记录/writer-*` 及 README 索引一行，未碰 `docs/`、`results/`、其他角色文件；边界清楚。

## 6. 下一步建议

1. owner 裁决：T3/T4 与生成命令是否入库；若同意，请 experimenter 把 Gate 2/3 分析脚本合入 main，writer 补 `paper/tables/README.md` 的命令与来源说明。
2. 请 reviewer 复核 §5 的三处高风险句：M1“打平”措辞、M5 14.95× 与 74.1% 删失同句、P5 混杂披露；以及 T3/T4 与正文数字的一一对应。
3. 下一节按 outline 写 §6/§7（E1/E2 与 F1），或先补 §4.4 与 §5.2 的交叉引用核对；LaTeX 转换等刊物模板确定后再做。

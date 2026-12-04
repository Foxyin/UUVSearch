# writer 记录 · 2026-12-05 · 全文修订（owner 裁决 §40）

- 日期：2026-12-05
- 角色/ID：writer
- 任务来源：owner 会话任务 m00983（承接 13_consistency 的 14 行）
- 对象：`paper/draft/00–11`（12 个稿件文件）、`paper/outline.md`（owner 授权同步）
- 基线：main `0140154`（13_consistency 报告于 `b4091a3`）
- 耗时：约 40 分钟

## 1. 我做了什么

1. 确认 main `0140154` 工作树干净，读取 `13_consistency.md` 的 14 行问题（P0 4 / P1 7 / P2 3）与 owner 裁决 §40（decisions:931-954）。
2. P0：①claim 标签全文 `C0–C3b` → `K0–K3b`，§1 首现处加消歧句并定义 K3a/K3b，条件标签 `C0–C4/C0c/C3c` 一字未动；②§1 与 §9 的 held-out 限定为 DQN M2–M5、SAC M3–M5，M2 的 SAC 例外单独一句；③§5.1 样本量改为 “7,500 paired episodes unless noted (P5 uses 15,000)”；④§1 与 §7 的 F1 结论限定为 M4 与 M5 上退化的臂，保留 “most direct repair did not work”。
3. P1/P2：⑤`coverage_reference` 在 §4.2 定义并消别名，后续统一；`C4_1.5`/`C4_4.0` 在 §4.4 与附录 B 定义 tight/loose。⑥附录 B 表下加 glossary（1a/1b/2a/2b/1a-prime/RMST/oracle_TTF/L_plan/L_ach），v3.11 note 改为 “analysis plan documented before recomputation; data already collected (⚠)”，v3.12 改用观测值 9.09–32.37% 与 14.18%，17% 标为 criterion not observation。⑦Fig. 4 引入 §5.1、Fig. 7 引入 §4.3；Table 5/6 从 outline 删除（正文原本未引用）；Table 1/2 改为 `Table T1`/`Table T2`（文件待 experimenter 合入 main）。⑧正文内部溯源标签全部移除（decisions/manifest/CSV/表路径），共 28 条集中到新建 `paper/draft/13a_provenance.md`（原句→去向），03/04/08 三处 Change log 删除、事实保留在正文。⑨Intro 虚警句改为“C1–C3 会漏检；C3 还会产生虚警接触”。⑩数字格式统一（139 steps / 74.1% / 200,000 / 7,500 / coverage_greedy / Table A2）；outline 的 eight revisions 同步为 nine（九版修订、八次改判据）。
4. 新建 `paper/draft/14_revision_log.md`：14 行问题 → R1–R14 逐条记 文件:行 | 原文 | 新文 | 依据；保留项、偏离项、待办、验证证据单列。

## 2. 证据

- 命令：`git branch --show-current`（main）、`git rev-parse --short HEAD`（0140154）、`git diff --stat`（12 稿 + outline + 记录索引 = 14 files, 100 insertions, 115 deletions）、python 正则统计 C/K 与内部标签扫描、`Select-String` 禁写词扫描。
- 产物：12 个稿件 + `paper/outline.md` 修改；`paper/draft/13a_provenance.md`（新）；`paper/draft/14_revision_log.md`（新）。
- 标签核对：C→K 计数 00 0→2、01 5→14、02 0→9、03 2→5、04 22→7、05 13→4、06 2→0、07 11→3、08 0→5、09 0→10、10 0→5、11 3→1；残留 C 全为条件（C0–C4/C0c/C3c/C4_1.5/C4_4.0）或 F1 判据子标签 F1-C1/C2/C3，无 claim 残留。
- 内部标签扫描（00–11）：`decisions N`、`manifest`、`.csv`、`paper/tables/`、`f1_summary`、`gate2_summary`、`results/`、`Appendix Table`、`Table 5/6`、`coverage_ref` 均 0 命中。
- 未改数字：14.95×、74.1%、1,111/1,500、M1 tie 等结果值一字未动；未新增任何数字。
- claim check：00 为 8 条编号（3 行标题候选 + 5 行 claim），01–11 均 5 行；占位符 16 个 `[[CIT:]]`、2 个 `[[CIT-TODO:]]`、作者/期刊占位 7 个、0 个 `[[TODO:]]`，保持原样。

## 3. 结论

13_consistency 的 14 行全部处置：P0 4 条已修，P1 7 条已修，P2 3 条已修（其中 Table 5/6 按 owner 裁决删除而非补引，`Appendix Table A2` 按裁决统一为 `Table A2`，均记入 14_revision_log §2 偏离项）。正文不再含内部溯源标签，claim 体系与条件体系已分离且经脚本验证。

## 4. 卡点 / 未决

- `paper/tables/T1_simulator.md`、`T2_maps.md` 在 `feat/gate1-protocol` 上（experimenter 产出），尚未合入 main；正文已按 `Table T1/T2` 引用，待合并后即解析。
- 16 个 `[[CIT:...]]`、2 个 `[[CIT-TODO:...]]` 留待 style pass；作者/期刊占位符待定稿。
- 图件只核引用关系，未核 figure 像素与数据一致性（沿用实验角色与 manifest 口径）。
- 本轮未 commit：改动留在 main 工作树由 owner 审阅决定；`13a_provenance.md`、`14_revision_log.md` 为 untracked。

### 3.1 本轮没有核什么

- 未做 reviewer 级全文审读，也未做 LaTeX 编译或排版检查。
- 未重跑 Gate 2/3 统计，未改 T3/T4。
- 未核 `12_cover_letter.md` 的期刊适配度（只确认未动）。

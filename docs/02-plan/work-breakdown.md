# 工作分解（WBS）— 从 Phase 0 到投稿

- 版本：1.0（2026-11-28）
- 归属：`owner` 维护；状态同步 `docs/STATUS.md`
- 原则：每个工作项有**唯一产出物、唯一负责角色、可验收**；论文数字只能来自 `results/` 的 CSV。

## 0. 总览

| 阶段 | 目标 | 日历 | 门 |
|---|---|---|---|
| 已完成 | 审计、问题清单、计划 v3.3（审查收口）、协作机制 | — | — |
| P0 | 协议与基础设施（不训练） | 2–3 天 | Phase 0 验收 |
| G1 | 评估可信（经典方法） | 0.5 天 | Gate 1 |
| G2 | 主矩阵 + 训练/零样本评估 | 1 天机时 + 1 天分析 | Gate 2 |
| G3 | 边界、失败案例、消融 | 5–7 天 | Gate 3 |
| W | 论文与投稿 | 4–6 周 | 投稿 |
| E | 工程与运维 | 全程 | — |

关键路径：**P0 → G1 → G2 → G3 → W**。任何 Gate 不过，不进入下一阶段（见计划 §6）。

## 1. P0 协议与基础设施（`experimenter`，2–3 天）

| ID | 工作 | 产出 | 验收 | 依赖 |
|---|---|---|---|---|
| T-P0-01 | 开分支与目录骨架 | `feat/gate1-protocol`、`config/suites/`、`results/` 布局 | 分支可提交，脚本可跑 | — |
| T-P0-02 | 地图工厂 M1–M5 | `envs/maps/{random,structured,maze}.py`、`config/maps.yaml`、`docs/04-maps/*.png/.txt` | 5 图固定 seed 可复现；自由格数与连通性检查 | — |
| T-P0-03 | 检测层 | `envs/detection.py`、`continuous_env.py` 接线、`detection:` 配置 | deterministic 无虚警；sampled 的 Pd/Pfa 与配置一致；`events.csv` 行数可对账 | P0-01 |
| T-P0-04 | 信念更新 | `envs/info_map.py` odds 形式 + 精确更新 + coverage 模式 | `Σp=1`；确定性下 beliefs ≡ 1−coverage（自检） | P0-03 |
| T-P0-05 | 能量与预算 | 环境能量累计、`budget`、`max_steps=ceil(2×budget)`、censored 标记 | 能量与动作/碰撞可对账；超预算正确截断 | P0-03 |
| T-P0-06 | 观测配置 | `obs.mode: belief\|coverage`、488 维不变 | C0c/C3c 切换只改 probability patch | P0-04 |
| T-P0-07 | 基线补齐 | `online_lawnmower`、`info_gain` | 两者只用合法信息；回归测试通过 | P0-02 |
| T-P0-08 | 评估协议 | KM 中位 TTF、log-rank、Wilson、配对 CRN、`episodes.csv/summary.json/meta.json` | 同一 seed 重跑结果逐位一致 | P0-01 |
| T-P0-09 | 统一入口 | `scripts/run_suite.py --suite gate1`、`scripts/make_tables.py` | 一条命令跑完；表可从 CSV 重建 | P0-08 |
| T-P0-10 | 单测与回归 | `tests/`、旧 smoke | `pytest` 全绿；旧 5 图 smoke 不回归 | P0-02…09 |
| T-P0-11 | Phase 0 记录 | `协作/记录/experimenter-*.md` | 七项齐全 | 全部 |

**Phase 0 验收**：一条命令产出 `results/gate1/`；`beliefs ≡ 1−coverage` 自检通过；C0 vs C0c 差异在噪声内。

## 2. G1 评估可信（`experimenter` 跑，`owner` 判，0.5 天 + v3.5 返工 0.5–1 天）

| ID | 工作 | 产出 | 验收 |
|---|---|---|---|
| T-G1-01 | 6 经典方法 × 5 图 × 100 seeds（3000 回合） | `results/gate1_100_*/` | 无缺失 run；CSV 完整。**已完成** |
| T-G1-02 | 排名稳定性 + 覆盖基线可信 | 表 + 每图 `L_plan`/`L_cov` | 1a 分半 τ≥0.7；1b 检出限；2a 全覆盖；2b（v3.4 口径）。**已判：1a PASS、1b FAIL、2a PASS、2b FAIL** |
| T-G1-03 | Gate 1 判定 | `docs/STATUS.md` 一行 + decisions | 过 = 进 G2；不过 = 修协议（≤1 天）再判 |
| **T-G1-08** | `algorithms/coverage_greedy.py`（全图已知、每步 A* 去最近未覆盖格）+ 单测 | 新基线 + `tests` | 3×3 空图可清空、步数有上界；不读 target。**已完成** |
| **T-G1-09** | 地图工厂算 `L_ach` 写 `meta.json` | meta 字段 | 5 图都有。**已完成；v3.6 起只报不判** |
| **T-G1-10** | `check_gate1.py` v35：1b 剔除并列 + 字面口径作 sensitivity；2b 用 `L_ach`、两覆盖方法取 min | `gate1_verdict.json` | **已完成**（2b FAIL） |
| **T-G1-11** | 重跑 Gate 1 v3.5（3500 回合，新 tag） | `results/gate1_100b_*/` | **已完成**：1a PASS、1b 6/6 PASS、2a PASS、2b FAIL |
| **T-G1-12** | 新增 `algorithms/coverage_reference.py`（脚本化 lane 跟随、盲执行、不参与排名）+ 单测 | 独立参照 | **已完成**（`1f596f7`） |
| **T-G1-13** | 覆盖模式记录 `path@90/95/99/100` 与 `detour_vs_diameter`（`episodes.csv` 增列；每图 meta 记图直径） | 新列 | **已完成**（`e24cf62`） |
| **T-G1-14** | `check_gate1.py` v36：2b 改 `max(p95_o,p95_g) ≤ 1.15 × min(三者)`；`L_ach` 降级为描述；报 detour 诊断 | `gate1_verdict.json` | **已完成**（`49d0283`） |
| **T-G1-15** | 跑覆盖口径（1500 回合，新 tag）并出 v36 判定 | `results/gate1_cov_20261202/` | **已完成（PASS 5/5）**（`021ce57`） |
| **T-R1-01** | R1 判据变更审计（v3.4→v3.6 是否放水） | `协作/评审/review-*-gate1-and-phase0.md` §1 | **已完成**（判定“部分正当”） |
| **T-R1-02** | R1 Phase 0 代码/数值审计（A1–A8） | 同上 §2 | **已完成**（A1–A4/A6/A7 过，A5/A8 出 5 项必改） |
| **T-G1-16** | B1：所有算法脱困随机改 per-episode `RandomState(episode_seed)`，`run_suite` 兜底 `np.random.seed`；给出 grep 审计结果 | `results/<tag>/seed_audit.txt` | 两轮同协议 1b 胜率逐位一致；无残留全局 np.random |
| **T-G1-17** | B5：`info_gain` 确定性档用 FOV 内 `Pd≡1` 预演；B4：`online_lawnmower` docstring/注册描述改 `global-coverage-memory`；S7：`bayes_myopic` 不再改写 env 概率（改内部冷却计数） | 代码 diff | 单测加一条“确定性档 info_gain 预演 Pd=1” |
| **T-G1-18** | S1–S6、S8：`make_tables` 常量/docstring 更新、`tests/test_belief.py`（H4 断言）、suite tag 占位符、verdict 加 `commit/config_hash/criteria_version`、2b bootstrap CI + 1b 功效分析、`export_maps.py` 落 `docs/04-maps/` | verdict/表格/图 | `gate1_verdict.json` 含 provenance；`docs/04-maps/` 有五图 |
| **T-G1-19** | ✅ 重跑 Gate 1（搜索 3500 + 覆盖 1500，新 tag），`check_gate1` v37（双口径同报 + 2b CI + 贴线标注） | `results/gate1_r1fix_*/` | 1a/1b/2a/2b 四项数字 + 双口径表 |
| **T-R1b-02** | ✅  R1b 裁决 F1–F3（RMST 统计量 / 2b 对称性 / 1b 类别）+ 最小诚实修法清单 | `协作/评审/review-*-r1b.md` | reviewer 同会话，≤1 天 |
| **T-G1-21** | `check_gate1.py` v38：1a 双统计量输出（RMST 主 / KM 次，含每图 τ 与均值）、2b 输出两基线互恰 + 对称 sensitivity + ref 比值披露、1b 改诊断字段（删 `pass_both`） | `results/<tag>/gate1_verdict.json` | owner 逐项复算一致 | T-R1b-02 |
| **T-G1-22** | 用 v38 重算 `gate1_r1fix_20261203` 的 verdict（不重跑），产 `gate1_verdict_v38.json` + 判定表 | `results/gate1_r1fix_20261203/` | 与 decisions §22 数字一致 | T-G1-21 |
| **T-G1-23** | `seed_audit.txt` 证据更正：标 commit `b874fe6` 与“仅覆盖口径”，重跑一次 5 随机方法双跑 | `seed_audit.txt` | 双跑 diffs=0 且标 commit | — |
| **T-G1-24** | 表 3 补 `min/L_ach`；`BOOTSTRAP_SEED=11` 统一 `make_tables` 与 `check_gate1` | `paper/tables/`、两脚本 | 两表 CI 逐位一致 | — |
| **T-G1-25** | 改强 `coverage_greedy`（lane 方向优先 + 覆盖前沿推进），目标 M5 `path@95%` ≤120 | `algorithms/coverage_greedy.py` | 对称 2b 5/5 | v3.11 |
| **T-G1-26** | 重跑覆盖口径（1500 回合，新 tag），v38 输出三比值 + 对称判定 | `results/<tag>/` | 2b 5/5 或给出证据 | T-G1-25 |
| **T-G1-27** | v38 重算搜索口径 verdict：1a′ MDE（**300 seeds/图** 口径）+ 1a 双 τ + 1b 诊断 | `gate1_verdict_v38.json` | 与 decisions §23.3 表一致 | T-G1-21 |
| **T-G1-28** | `docs/02-plan/gate2-analysis-plan.md` 预注册（owner 写，带日期戳） | 文件 | 用户批 Gate 2 前冻结 | — |
| **T-R1b-01** | R1b 复核：5 项必改是否清 + 重跑数字是否仍过 | `协作/评审/review-*-r1b.md` | reviewer 同会话，≤0.5 天 |

## 3. G2 主矩阵（`experimenter` 跑，1 天机时 + 1 天分析）

| ID | 工作 | 产出 | 验收 |
|---|---|---|---|
| T-G2-01 | 训练 80 run（C0/C0c/C1/C2/C3/C3c 各 10 + C4 20；5 训练 seed） | `results/gate2/<cond>_s<seed>/` | 每 run 200k 步；seed 全报；best/final 双 checkpoint |
| T-G2-02 | 零样本评估（5 图 × 50 ep × 7 方法） | `results/gate2/eval/` | 评估与训练分离；固定评估 seed 集 |
| T-G2-03 | 统计 | 配对表 + paired Wilcoxon + Holm + bootstrap CI | 中位数差 CI 可复算 |
| T-G2-04 | Gate 2 判定 | decisions 一段 | 有边界 = 进 G3；无边界 = 转 benchmark/negative（决策点） |

## 4. G3 边界与失败分析（`experimenter` + `owner`，5–7 天）

| ID | 工作 | 产出 | 验收 |
|---|---|---|---|
| T-G3-01 | 边界热图 | Pd×Pfa×能量 的 RL−经典 差值热图 | 每格 ≥3 seed |
| T-G3-02 | 失败案例 3–5 个 | 回放图 + 机制解释 | 每个案例能指出失败原因（碰撞/虚警误导/探索不足） |
| T-G3-03 | 消融 | 奖励、obs、地图规模、声呐半径、Pd 曲线、成簇 Pfa | 每条消融 ≤6 run |
| T-G3-04 | Gate 3 判定 | decisions + STATUS | 有清晰边界 → 短稿；否则技术报告并停 |

## 5. 论文（`writer`，4–6 周）

| ID | 工作 | 产出 | 验收 |
|---|---|---|---|
| T-W-01 | 文献与定位 | related work 8–12 篇 + delta 陈述 | 每篇一句话差异；不与 TAOLUN/A 项目混用 |
| T-W-02 | 图表 | 框架图（topconf-figure）、地图、TTF 曲线、热图、主表 | 图可追溯到 sources/ 或 CSV |
| T-W-03 | 初稿 | IMRaD（Abstract/Intro/Related/Method/Exp/Conclusion） | 每个 claim 对应 results 文件 |
| T-W-04 | 内部评审 | `reviewer` D4 报告 | 必改项清零 |
| T-W-05 | 投稿包 | LaTeX（latex-academic-publisher）、cover letter、repro 说明 | 本地 latexmk 编译通过 |
| T-W-06 | 投稿 | 系统提交号 | — |

## 6. 工程与运维（`owner`，全程）

| ID | 工作 | 产出 | 验收 |
|---|---|---|---|
| T-E-01 | git/分支/发布 | `main` 干净、功能分支可追溯 | 每次合并有记录 |
| T-E-02 | 文档同步 | STATUS/README/CLAUDE/问题清单 | 事实源一致 |
| T-E-03 | 复现包 | `requirements-lock.txt`、一页复现说明 | 新机器按说明能跑 Gate 1 |
| T-E-04 | 数据/代码归档 | tag + 归档决策（Zenodo?） | 投稿前定 |
| T-E-05 | 机制迭代 | 角色记录 → 规则修订 | 每 2 周一次 |

## 7. 风险与备选

| 风险 | 触发 | 备选 |
|---|---|---|
| Gate 1 排名不稳 | CI 重叠、图间翻转 | 扩 seed / 改协议，1 天内重判 |
| Gate 2 无边界 | 条件间差异 < 噪声 | 转 benchmark/negative result 短稿（2 周） |
| 训练太慢 | 80 run > 2 天 | 按预注册 §7 用已完成 run 分析，不补跑 |
| 检测层实现偏差 | beliefs ≠ 1−coverage | 先修实现，不进 G1 |
| 写作与实验抢人 | 同一会话切角色 | 严格按记录/交接切换，不复用上下文 |

## 8. 现在需要做的（等审查收口后）

1. `owner`：把审查必改项并入计划 v3.3，更新 STATUS。
2. 开 `experimenter`：T-P0-01 → T-P0-11（Gate 1 及以内自主，不用逐项报批）。
3. 两个权限问题已定（2026-11-28）：`reviewer` 无否决权、必改项未修完不能过；`experimenter` Gate 2 起训练前报批。
| T-G1-29 ✅ | 撤销 T-G1-25 的 greedy 改动，diff 转 `协作/提案/`（stash 留证） | experimenter | `协作/提案/gate1-greedy-strengthen-20261203.md` | 工作区干净、提案含 M3 原因 | — |
| T-G1-30 ✅ | `check_gate1.py` v38：v3.12 四项判据 + 诊断，用现有 CSV 重算，产出 `gate1_verdict_v38.json` | experimenter | 判定文件 + 6 段 | 1a′/2a/2b-i/2b-ii 各 5/5 或 FAIL、provenance 完整、11/11 tests | T-G1-29 |
| T-R1c-01 ✅ | 构念效度审查：2b 改动是否有效、是否为让结果通过而改 | reviewer | `协作/评审/review-<日期>-criterion-validity.md` | 只审构念，不审数字；给必改/建议 | T-G1-30 |
| T-G1-31 | 把 v3.12 四项判据写进 `check_gate1.py` 顶部 docstring（判据只有一处定义） | experimenter | 代码注释 | 四项公式/阈值/数据 tag 齐全 | T-G1-30 |
| T-G1-32 | verdict 补 `criteria_commit` 字段（判据代码 commit，区别于数据 commit） | experimenter | `gate1_verdict_v38.json` 重生成 | 含 `criteria_commit`、`data_commit` 两个字段 | T-G1-30 |
| T-G2-00 ✅ | `gate2-analysis-plan.md` 冻结（2026-12-03 01:20；80 run/5 seeds/300 评估 seeds） | owner | 冻结版文档 | 冻结点早于训练 ≥24 h | T-R1c-01 |

| T-G3-05 | 案例重选：`wasted_steps/steps` 排序 + 每条件分层（C0/C1/C2/C3 各 1 DQN + 1 SAC）+ greedy 对照；旧图保留 | experimenter | `results/gate3_<date>/cases_v2/` | 规则先写 docstring；新图 ≥9 张 | T-G3-04 |
| T-F1-01 | F1 观测（`obs.mode: frontier_v1`，465 维）+ 前沿势 PBRS（β=1.0）；默认关闭，旧路径不变 | experimenter | 代码 + 冒烟 | obs 465、Gate 2 默认路径行为不变 | T-G2b-06 |
| T-F1-02 | F1 正式跑：F1a/F1b × DQN/SAC × seeds 0–2 = 12 run | experimenter | `results/f1_frontier_<date>/` | 12/12、3000 行、dirty=false | T-F1-01 |
| T-F1-03 | `f1_analyze.py`：gap_F1 vs gap_C0、配对 bootstrap、F1-C1/C2/C3（Holm） | experimenter | `f1_summary.json` | 三判据逐条判定 | T-F1-02 |

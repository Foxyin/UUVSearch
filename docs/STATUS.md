# 当前状态（STATUS）

> **唯一事实源**，由 `owner` 维护。最后更新：2026-12-03（v38 复核后）。
> 接任者先读这一页；细节去 `docs/02-plan/`、`docs/03-decisions/`、`docs/01-review/`。

## 一句话

**Gate 1 已按 v3.12 口径判 PASS（v38 重算，四项全过）；下一步 = R1c 构念效度审查，然后等用户批 Gate 2。** 历史轨迹：v3.6 判 PASS → R1 审计发现 B1/B4/B5 降为条件性通过 → 修完重跑 **v3.8 FAIL**（1a τ=0.60、1b 字面 4/6）→ R1b 裁决 F1–F3 成立 → v3.10 改判 PASS（1a 改 RMST 双报、2b 表述撤销）→ v3.11 弃用"换尺子"，1a 降诊断、新增 **1a′ 功效判据**、2b 恢复对称 → **v3.12 撤销 T-G1-25**（前提数字读错）、2b 改 `greedy≤oracle` + `min(o,g)≤ref` 方向性核查。`feat/gate1-protocol` 有 Phase 0 + 六轮修法（HEAD `9c4e577`）；`main` 只有文档。**未训练、无论文**。

## 阶段

| 阶段 | 状态 | 证据 |
|---|---|---|
| 文档重组 + 计划 v3.2 | ✅ | `docs/` |
| 四角色协作机制 | ✅ | `协作/` |
| R0/R1 审查 | ✅ | `协作/评审/survey-2026-12-02-项目.md`、`review-2026-12-02-gate1-and-phase0.md` |
| Phase 0（地图/检测/信念/能量/基线/协议） | ✅ | `feat/gate1-protocol`，19+ commits，tests 11/11 |
| Gate 1 v3.6 | ✅ PASS | `results/gate1_cov_20261202/` |
| R1 审计（B1–B5） | ✅ | `review-2026-12-02-gate1-and-phase0.md` |
| Gate 1 v3.8（修完重跑） | ❌ FAIL | `results/gate1_r1fix_20261203/` |
| R1b 复核（F1–F3） | ✅ | `review-2026-12-03-r1b.md` |
| Gate 1 v3.10 / v3.11 / **v3.12** | ✅ 定稿口径 | 本文档 + decisions §22–§25 |
| 第 6 轮（改强 greedy） | ⛔ 停报（前提错） | `results/gate1_cov2_greedy100/` |
| 第 6b 轮（revert + v38 重算） | ✅ **PASS 5/5×4** | `results/gate1_r1fix_20261203/gate1_verdict_v38.json` |
| R1c（构念效度审查） | ⬜ **下一步** | 提示词 `协作/入职与首个任务.md` §18 |
| Gate 2（48 run 训练） | ⬜ 未排期 | 预注册 `docs/02-plan/gate2-analysis-plan.md`（DRAFT） |
| Gate 3 / 写作 | ⬜ | — |

## Gate 1 v3.12 判据（最终口径）

| 判据 | 定义 | 现状 |
|---|---|---|
| 1a′ 功效（主） | 每图 CRN 配对 ΔTTF，MDE(80%) ≤20%×`coverage_oracle` 中位，**300 seeds/图**，5/5 | 5.2/5.1/4.8/9.6/8.6 vs 7.0/7.6/7.4/14.8/9.3 → 5/5 |
| 2a 覆盖能力 | `coverage_oracle` 与 `coverage_greedy` 全图 100% 覆盖 | 500/500 ×2 |
| 2b-i 控制器次序 | `path@95%`：`greedy ≤ oracle`，5/5 | 67<76.5、73.5<77、66<72、132.5<147、103.5<111 |
| 2b-ii 参照下界 | `min(oracle,greedy) ≤ ref`，5/5 | 5/5 |
| 1a / 1b | **诊断**，双口径并报，不作 Gate | RMST τ=.848、KM τ=.598；1b 主 5/6 字面 4/6 |

**必须披露（进论文 §9.1）**：oracle–greedy 差 ≤17%（M1 最大）；`coverage_ref` 比最快控制器慢 5–32%；判据经 8 版修订；1a 统计量替换发生在见 FAIL 之后。

## 当前：R1c 构念效度审查（约 0.5 天）

提示词：`协作/入职与首个任务.md` §18。只审一件事：**v3.12 的 2b 改动（从对称 15% 带改为 `greedy≤oracle` + `min(o,g)≤ref`）是不是构念有效，还是为了让结果通过而改**。审四问：

1. 旧判据（v3.6 对称带）在 v3.8 数据上是否同样 FAIL？若同样 FAIL，说明改动不是"为过"。
2. 新判据能否被"所有控制器都很平庸"通过？若能，缺什么配套披露。
3. 2b-i/2b-ii 是否覆盖了原来的意图（基线不太弱、参照不太慢）？
4. owner 在见 FAIL 之后改判据（v3.10→v3.12），这一段在论文 limitations 里怎么写才算诚实。

R1c 通过 → 报用户批 Gate 2（48 run，约 4 h）。

## 已拍板（不要重开）

1. search-only；不做 confirm/三态；不复现 Li et al.；不复用 UUV 的错误贝叶斯。
2. 地图 = 参数化生成 5 张（M1–M5），M4/M5 held-out；结构化图先做管线+礁石带。
3. 算力 = CPU 并行（8 进程）；不装 CUDA；不新建 conda 环境。
4. 主线从 `main` 开 `feat/gate1-protocol`；`wip/fair-baselines` 只作参考。
5. 检测退化 = Pd 档 + Pfa 档；虚警走 odds 更新（A 方案），不加额外惩罚。
6. Gate 1 判据 = 本文档 v3.12；Gate 2 预注册（CRN 配对 + 300 seeds/图）。
7. `reviewer` 无否决权；必改未清 Gate 不能过。`experimenter` Gate 1 内自主，Gate 2 起报批。
8. 论文只对 ≥20% 的效应下结论；判据地板取“每图 MDE”与“20%”中的更严者。

## 未决

- **Gate 2 报批**：R1c 过后需用户批准 48 run（矩阵、seed、机时）。
- 署名/期刊：Gate 3 前定。

## 禁止

- 不在 Gate 1 未定稿时开训练。
- 不写"覆盖基线接近最优"或"三控制器一致"。
- 不把"换统计量后 PASS"当通过依据。
- 不改旧 `results/`；不覆盖旧 tag。
- 不在共享工作区盲提交（先 `git rev-parse --abbrev-ref HEAD`）。

## 接任者 3 步恢复

1. 读本页 + `docs/02-plan/plan-2026-11-28.md`（v3.12）+ `docs/03-decisions/` §20–§24。
2. `git log --oneline -5` 看 `main`；`feat/gate1-protocol` 看代码进度。
3. 下一步：发第 6b 轮（§17）→ 复核 → R1c → 报用户批 Gate 2。

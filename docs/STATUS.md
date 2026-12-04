# 当前状态（STATUS）

> **唯一事实源**，由 `owner` 维护。最后更新：2026-12-03（v38 复核后）。
> 接任者先读这一页；细节去 `docs/02-plan/`、`docs/03-decisions/`、`docs/01-review/`。

## 一句话

**Gate 1 已关闭（v3.12，v38 四项 5/5，R1c 定性 post-hoc protocol validation）；Gate 2 已批准并冻结预注册（80 run / 5 训练 seed），等 24 h 冷却后开训（最早 2026-12-04 01:20）。** 历史轨迹：v3.6 判 PASS → R1 审计发现 B1/B4/B5 降为条件性通过 → 修完重跑 **v3.8 FAIL**（1a τ=0.60、1b 字面 4/6）→ R1b 裁决 F1–F3 成立 → v3.10 改判 PASS（1a 改 RMST 双报、2b 表述撤销）→ v3.11 弃用"换尺子"，1a 降诊断、新增 **1a′ 功效判据**、2b 恢复对称 → **v3.12 撤销 T-G1-25**（前提数字读错）、2b 改 `greedy≤oracle` + `min(o,g)≤ref` 方向性核查。`feat/gate1-protocol` 有 Phase 0 + 六轮修法（HEAD `9c4e577`）；`main` 只有文档。**未训练、无论文**。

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
| Gate 1 v3.10 / v3.11 / **v3.12** | ✅ 定稿口径（⚠ 冻结晚于数据） | 本文档 + decisions §22–§26 |
| 第 6 轮（改强 greedy） | ⛔ 停报（前提错） | `results/gate1_cov2_greedy100/` |
| 第 6b 轮（revert + v38 重算） | ✅ **PASS 5/5×4** | `results/gate1_r1fix_20261203/gate1_verdict_v38.json` |
| R1c（构念效度审查） | ✅ 构念有效、披露不足（3 必改已修） | `协作/评审/review-2026-12-03-criterion-validity.md` |
| Gate 2（80 run 训练） | 🟡 已批准，冻结点 12-03 01:08 | 预注册 `docs/02-plan/gate2-analysis-plan.md`（FROZEN） |
| Gate 3 / 写作 | ⬜ | — |

## Gate 1 v3.12 判据（最终口径）

| 判据 | 定义 | 现状 |
|---|---|---|
| 1a′ 功效（主） | 每图 CRN 配对 ΔTTF，MDE(80%) ≤20%×`coverage_oracle` 中位，**300 seeds/图**，5/5 | 5.2/5.1/4.8/9.6/8.6 vs 7.0/7.6/7.4/14.8/9.3 → 5/5 |
| 2a 覆盖能力 | `coverage_oracle` 与 `coverage_greedy` 全图 100% 覆盖 | 500/500 ×2 |
| 2b-i 控制器次序 | `path@95%`：`greedy ≤ oracle`，5/5 | 67<76.5、73.5<77、66<72、132.5<147、103.5<111 |
| 2b-ii 参照下界 | `min(oracle,greedy) ≤ ref`，5/5 | 5/5 |
| 1a / 1b | **诊断**，双口径并报，不作 Gate | RMST τ=.848、KM τ=.598；1b 主 5/6 字面 4/6 |

**必须披露（进论文 §9.1，R1c 后定稿）**：oracle–greedy 最大差 **14.18%**（M1）；`coverage_ref` 比 `min(o,g)` 慢 **9.09–32.37%**；判据经 8 版修订、**冻结晚于数据**（Gate 1 = post-hoc protocol validation，非预注册通过）；整套判据对“全体等比减速”不变（认证一致性，不认证绝对效率）。

## 当前：Gate 2 开训前状态

| 项 | 状态 |
|---|---|
| 前置准备 T-G1-31/32 | 已派给 experimenter（约 1 h） |
| 预注册 | ✅ FROZEN 2026-12-03 01:20（gate2-analysis-plan.md） |
| 训练批准 | ✅ 用户 m02653（5 seed、80 run、约 5.7 h） |
| 开训 | **2026-12-03 18:40 提前开跑**（用户指示，例外见 decisions §28；原定最早 12-04 01:08） |
| 开训前检查 | gate2-launch-checklist.md 全勾 |

开训提示词待写（§19）：入队前自查清单 + 80 run 分批（每批 10 run，8 进程）+ 中途汇报点（每 20 run）。

## 已拍板（不要重开）

1. search-only；不做 confirm/三态；不复现 Li et al.；不复用 UUV 的错误贝叶斯。
2. 地图 = 参数化生成 5 张（M1–M5），M4/M5 held-out；结构化图先做管线+礁石带。
3. 算力 = CPU 并行（8 进程）；不装 CUDA；不新建 conda 环境。
4. 主线从 `main` 开 `feat/gate1-protocol`；`wip/fair-baselines` 只作参考。
5. 检测退化 = Pd 档 + Pfa 档；虚警走 odds 更新（A 方案），不加额外惩罚。
6. Gate 1 判据 = 本文档 v3.12；Gate 2 预注册 = gate2-analysis-plan.md（FROZEN，80 run/5 seed/300 评估 seed）。
7. `reviewer` 无否决权；必改未清 Gate 不能过。`experimenter` Gate 1 内自主，Gate 2 起报批。
8. 论文只对 ≥20% 的效应下结论；判据地板取“每图 MDE”与“20%”中的更严者。

## 未决

- ~~Gate 2 报批~~ 已批（用户 m02653，5 训练 seed，80 run，约 5.7 h）。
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
3. 下一步：确认前置准备 → 检查 gate2-launch-checklist.md → 2026-12-04 01:08 后开训（§19）。


---

## 2026-12-04 更新（Gate 2 判定后）

- **Gate 2 已完成**（80/80，`results/gate2_20261203`）。结论：分布内打平（M1 Δ=0.0）、分布外崩塌（M4 +56/+26.5；**M5 的 +139/+146 是删失伪影**——DQN 在 M5 删失 233/300、greedy 0/300，不是 TTF 对 TTF）。详见 decisions §30.3、§31.2。
- **Gate 1**：post-hoc protocol validation，已关闭。
- **下一步**：第七轮（brief §20）= 预注册产物补入 → E1 训练进度诊断 → E2 多图训练（10 run，exploratory）→ R2 审查 → Gate 3 → 写作。
- **禁止**：把 E1/E2 写进 confirmatory 判据；用 E2 结果修改 Gate 2 结论；P5/M5 的 −69 步读作效率提升。

- **2026-12-04（晚）**：Gate 2b 完成（E1/E2，exploratory）。E2 未消除 OOD 差距（M4 的 TTF 113→97，但与 greedy 的差距 63→47 步，仍明显），分布内改善（M3 47.5→27.0）。见 decisions §31。下一步 = R2 → Gate 3。


## 2026-12-04 晚：Gate 3 完成，F1 启动

- Gate 3 ✅（`results/gate3_20261204/`，commit `bac6441`）：边界热图（P1 M5 = 14.95× 阈值）、失败模式表、7 个案例轨迹。
- 失败模式：`B_steps` / `D_other_fail` 在 80 组里**恒为 0**；只有 `A_energy`（M5 0.65–0.81）与 `C_slow_success`（0.07–0.21）。
- 机制：案例 373 步只过 43 格、重复 88.5%、窄带锯齿 → 局部即时覆盖奖励导致**条带锁死**。
- 案例选择口径已改：归一化 `wasted_steps/steps` + 每条件分层（T-G3-05，重选后旧图保留）。
- **F1 已获批**（用户 2026-12-04）：`docs/02-plan/f1-frontier-prereg.md`（全局访问图 7×7 + 前沿势 PBRS，465 维，12 run）。
- 论文定位：现包够 OCEANS/JMSE；F1 成功则冲 OE（"diagnosis + fix"）。
- 下一步：F1 实现与跑数（T-F1-01…03）。


## 2026-12-05：F1 关闭、论文骨架与图件就位

- **F1 判 FAIL 并关闭**（decisions §33）：`C0 dqn M4` 成功率 0.80 → `F1a` 0.483（SAC 0.84 → 0.583），M1 几乎不动；不追加 run、不再改观测。论文主张收敛为「本协议下学习型搜索没有超过覆盖规划器，问题不在奖励形状」。
- **Gate 3 已完成**（`results/gate3_20261204/`）：边界热图、失败模式表（`B_steps`/`D_other` 恒 0，只有 `A_energy` 与 `C_slow_success`）、9 个重选案例。
- **论文骨架**：`paper/outline.md` v1（6.8 KB）——一句话主张 + C1–C3、8 章字数预算、claim→evidence 映射、7 图 6 表、十条披露。
- **图件**：`paper/figures/fig1–fig7`（PDF+PNG）+ `manifest.json` + `scripts/paper_figures.py`，已并入 main。
- **材料**：`paper/materials/`（INDEX + 12 份），课程 docx 不入库。
- **待修**：fig4 三条虚线缺图例（T-FIG-02）；P5 附录图 Fig A1 待补。
- **下一步**：reviewer 结构预审 outline（只审叙事与 claim 强度）→ writer 写 Method/Protocol/Results → 修图 → R3 投稿预审。
- **禁止**：在正文写「F1 证明前沿势有害」（只是本设计下无效）；把 fig6 的 3-seed 数字当全 5 seed 结论；把课程材料写成实船验证。


## 2026-12-05 晚：结构预审完成、outline v2、图件补齐

- **reviewer 结构预审**：主线成立、证据基本匹配；必改 3（去因果化、补 C0 / 拆 C3、Fig.3 降 illustrative）已全部改入 `paper/outline.md` v2；两条建议（E1/E2 独立成节、判据台账进附录 T.A2）已采纳。
- **图件补齐**：`fig4` 三条阈值线加图例（MDE / 20% / actual，后两者五图重合，caption 说明不偏移）；新增 `figA1_p5_energy`（P5 Δ 与删失率并列）；其余 6 图字节未变；tests 11/11。
- **记录**：experimenter 已补图件轮记录；owner 记录 `owner-20261205-paper-skeleton.md`。
- **下一步**：writer 写 Method（§3）+ Protocol（§4）→ Results（§5.1–5.3）→ F1/Exploratory → Related/Intro/Discussion；写作前补 Fig.A2（E1 训练曲线）。
- **禁止**：在正文写因果归因句；把 Fig.3 当证据；把 P5 的 −69 读作效率。

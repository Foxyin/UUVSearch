# 论文骨架：UUVSearch 基准与负结果（outline v1）

> 状态：owner 草稿，待 reviewer 结构预审 → writer 执行。
> 目标刊物：OCEANS（会议）/ JMSE（期刊）。语言：英文。篇幅：8 页双栏（会议）或 12 页（期刊）。
> **所有数字只能来自 `results/` 与 `docs/` 判定文件；本文件不复制具体数值，只给指针。**

## 0. 一句话主张（全文只允许这一条主线）

> 在本协议下（确定性声呐、488 维局部观测、单图训练 200k 步），学习型搜索策略**在训练分布内与使用全图的覆盖规划器打平，在分布外显著更慢**；差距来自泛化而非奖励设计——加入全局记忆与前沿势的"最直接修复"反而更差。

对应三条可辩护的子主张：

- **C1**：分布内（M1）DQN/SAC 与 `coverage_greedy` 的 TTF 差为 0（等价，不是"更好"）。
- **C2**：换几何/规模（M2–M5）后差距单调扩大，M4/M5 超预注册阈值（P1 在 M5 为阈值 14.95 倍）。
- **C3**：失败几乎全部是能量耗尽或慢成功（B/D 类恒 0）；机制是局部即时覆盖奖励导致的条带锁死；F1 的全局记忆+前沿势未能修复且更差。

## 1. 章节结构与字数预算

| 节 | 内容 | 字数（会议） | 证据 |
|---|---|---|---|
| Abstract | 问题、协议、三条子主张、结论 | 200 | — |
| 1 Introduction | 为什么"RL vs 覆盖规划"的比较至今不可比；本文给协议+负结果 | 700 | — |
| 2 Related work | ①AUV 搜索规划 ②belief-space/信息驱动搜索 ③RL for coverage ④基准与可复现性 | 800 | `paper/materials/04_literature/NOTES.md` + 检索 |
| 3 Problem & simulator | 环境、观测、动作、检测、能量、信念 | 900 | §2.1–§2.6 of plan；T1 |
| 4 Protocol | 五图、七方法、指标（KM/删失）、Gate 1–3、预注册与判据台账 | 1000 | `gates.md`、`gate2-analysis-plan.md` |
| 5 Results | 5.1 主结果 5.2 边界 5.3 失败模式 5.4 探索性（E1/E2） | 1400 | T3、T4、fig4、fig5 |
| 6 Failed repair (F1) | 设计、判据、结果、机制解释 | 500 | T5、fig6 |
| 7 Discussion & limitations | 十条披露（见 §4） | 600 | — |
| 8 Conclusion | 不给"未来工作"清单式收尾，只给两条具体下一步 | 150 | — |

## 2. 每节的 claim → evidence 映射

### 5.1 主结果
- 主张：M1 打平；M2–M5 单调变慢。
- 证据：`gate2_summary.json` 的 P1/P2（`median_delta`、CI、p、n=7500）；fig4。
- 禁写：\"RL is worse than classical search\"（无条件下不成立）；\"RL is competitive\"（M1 之外不成立）。

### 5.2 边界
- 主张：差距随图规模/几何复杂度扩大，M4/M5 超阈值。
- 证据：`gate3_20261204/boundary.csv`（P1 M5 = 14.95× 阈值）。
- 禁写：\"scaling law\"（只有 5 个点，且 M1–M3 同尺寸）。

### 5.3 失败模式
- 主张：失败集中在能量耗尽与慢成功；B/D 恒 0。
- 证据：`failure_modes.csv`（85 行）；fig5；案例 `cases_v2/`。
- 必带：M5 的删失率（DQN 74.1%）与 +139 的删失解释（`decisions §30.3`）。

### 5.4 探索性
- E1（训练进度）、E2（多图训练）：只作描述，标 exploratory，不进 confirmatory 表。
- 禁写：\"training budget was insufficient\"（E1 只显示仍在降、斜率趋平）。

### 6 F1
- 主张：加全局访问图 + 前沿势后 M4 成功率从 0.80 掉到 0.483、删失翻倍；判据三条全 FAIL。
- 证据：`f1_summary.json`、`decisions §33`、fig6。
- 禁写：\"reward shaping is harmful in general\"（只能说本设计下有害）。

## 3. 图表清单（全部由脚本生成）

| 编号 | 内容 | 来源 | 状态 |
|---|---|---|---|
| Fig.1 | 协议示意（环境/观测/检测/能量/五图评估） | 配置 + YAML | ✅ `fig1_protocol.pdf` |
| Fig.2 | 五图面板（free cells、lanes） | `docs/04-maps/maps_meta.json` | ✅ |
| Fig.3 | M1/M4 轨迹：greedy vs DQN | `gate2_20261203/C0__dqn__s0` + 覆盖回放 | ✅ |
| Fig.4 | 森林图 P1/P2 | `gate2_summary.json` | ⚠ 需修：虚线无图例 |
| Fig.5 | 失败模式堆叠 | `failure_modes.csv` | ✅ |
| Fig.6 | C0 vs F1 成功率/删失 | Gate 2 + F1 `episodes.csv` | ✅（主口径=匹配 3 seed） |
| Fig.7 | MDE vs 20% 参照（附录） | `gate1_verdict_v38.json` | ✅ |
| Fig.A1 | P5/M5 删失伪影（附录） | `gate2_summary.json` | ⬜ 待补 |

| 表 | 内容 | 来源 |
|---|---|---|
| T1 | 环境/协议参数（分辨率、声呐、5 动作、能量口径、200k、488/465 维） | `config/` |
| T2 | 五图统计（size、free、obstacle、lanes、L_cov、L_ach、held-out） | `maps_meta.json` |
| T3 | 主结果（每图 KM 中位、删失率、成功率、Δ、CI、判决） | `gate2_summary.json` |
| T4 | Gate 2 六对比较 + Holm | 同上 |
| T5 | F1 三判据 | `f1_summary.json` |
| T6（附录） | E1/E2 描述性 | `expl_*` |

## 4. 必须披露的十条（一条都不能少）

1. **协议验证是 post-hoc**：Gate 1 判据修订 8 版、最终口径冻结晚于数据生成；只能写 "post-hoc protocol validation"。
2. **基线有特权**：`coverage_greedy/oracle/ref` 使用全图与已知自由空间；RL 只有 11×11 局部 patch（obstacle patch 亦是特权短程声呐）。
3. **M5 的 +139 是删失伪影**：删失回合以 `max_steps` 计，不能读作 TTF 对 TTF；M5 DQN 删失 233/300。
4. **参照控制器慢 9.09–32.37%**：`coverage_reference` 不是最优，2b 只证明"两基线互恰"。
5. **训练预算 200k 步、单图 M1**：E1 显示 200k 时仍在改善，不能声称收敛。
6. **消融未做 confirmatory**：E1/E2/F1 均为 exploratory 或独立块。
7. **虚警模型是假设**：回波 i.i.d.、真目标回波必成功、虚警不生成假目标、Pd 只依赖距离。
8. **运动学简化**：1 格/步、5 档航向、动作 1 步滞后；未建模动力学/海流（用 §3.1 的 3-DOF 对照说明差距）。
9. **无实体验证**：平台参数仅"1 m 级样机"量级对齐；照片与试验大纲不是实测数据。
10. **判据多次修订本身是发现**：应作为方法学结论写进 Discussion，而不是藏进附录。

## 5. 写作顺序（给 writer）

1. Method（§3）+ Protocol（§4）：先把"我们到底做了什么"写死，这两节不依赖结果。
2. Results（§5.1–5.3）：对着 T3/T4/fig4/fig5 写，每段先给数字再给解释。
3. F1（§6）+ Exploratory（§5.4）。
4. Related work（§2）：最后写，避免先入为主。
5. Intro/Abstract/Discussion：最后写，用已定的三条子主张反推。

## 6. 未定项（writer 不得自行决定）

- 目标会议/期刊与模板（OCEANS vs JMSE）→ owner + 用户定。
- 是否放 1 张实物照片 → 取决于用户版权与分辨率确认。
- 作者顺序与致谢 → 用户定。

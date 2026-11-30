# 2026-11-28 决策记录（技能、地图、算力、起点、Gate）

记录用户对 2026-11-28 确认清单的逐条答复，以及由此确定的工作口径。后续以此为准，不再重复询问已定事项。

## 1. 技能（已解决）

用户口径：文献检索不需要（在别的项目做）；**写作、实验、做图**三类有用。

项目现有 DSH 技能 7 个（`.dsh\skills\`，全部 `level=project-dsh`、`modelInvocable=True`）：

| 技能 | 角色 | 来源 |
|---|---|---|
| `karpathy-guidelines` | 写代码时的行为约束 | 本项目 `.claude` 迁移 |
| `experiment-design` | 实验规划（claim→证据→矩阵→预算） | night_owl_research_agent |
| `academic-plotting` | 数据图（matplotlib/seaborn）+ 架构图 | awesome-ai-research-writing |
| `topconf-figure` | TikZ 矢量主图（Figure 1/系统框图），不做数据图 | topconf-figure |
| `research-paper-writing` | 按节写作/改写、claim-support 对齐、投稿前自审 | paper-skills-dsh |
| `latex-academic-publisher` | Elsevier/IEEE/MDPI 模板、latexmk、.bib | latex-academic-publisher |
| `paper-reviewer` | 投稿前审稿 D1–D4，中英双语 | paper review/.claude |

未装：`paper-search`（用户不需要）、`scoop-check`、`paper-fig`（与 academic-plotting 重叠）、`paperfig`（paper-fig 上游快照）、`deep-research`/`sr-screener`（系统综述）、ResearchStudio 的 poster/reel/video 系列、`ocean-figure-refs` 与 `topconf-figure-gallery`（无 SKILL.md，仅参考图库）。

## 2. 地图（定：参数化对比）

在 SquareMap 基础上**参数化生成多张地图**做对比（尺寸 / 障碍率 / seed），其中至少 2 张作为 held-out。不手工画 5 张固定图。

待实现：`envs/maps/` 增加可配置生成入口（obstacle_ratio、尺寸、seed、可选结构化障碍），保证 `RandomState` 局部化不污染全局种子。

## 3. 算力（定：用 GPU）

用 GPU 训练。**2026-11-28 复核**：用户判断正确，机器上确实已有 CUDA 版 torch —— `cyclegan` env = torch 2.3.0+cu118、`py3.8` env = 2.2.2+cu118，均 `cuda.is_available()=True`；但 `UUVSearch` env 仍是 `2.4.1+cpu`，且上述两个 env 都没装 gymnasium。

实测（RTX 4060 Laptop 8GB，驱动 610.91；MLP 488→256→256→5，batch 64，1000 次 update）：CPU 12.18 ms/update、GPU 3.38 ms/update ≈ **3.6×**。

结论：给 `UUVSearch` env 装 `torch==2.4.1+cu118`（2.7 GB；C: 剩 51.8 GB）。pip 临时目录需改到项目 `.tmp`，否则沙箱拒绝写 `%TEMP%`（实测 `PermissionError`）。装好后先复测 micro-benchmark 再排训练。

## 4. WIP 分支（定：可作起点，但要改）

`wip/fair-baselines`（A* + 统一 benchmark harness）可以作为 Gate 1 的底座，但必须结合交接文档建议与已发现问题修改：

- 评估协议改为 5 maps × 5 seeds + 95% CI + per-episode CSV + held-out；
- 主指标改为**条件 time-to-find**（成功率已饱和），并报告删失；
- 检测层改为可配置 Pd/Pfa，与贝叶斯更新一致（当前 env 是确定性检测，信息图却按概率更新）；
- 能量约束（步数/功率三档）；
- baseline 补齐：lawnmower / greedy prob / info-gain / random + DQN/SAC 同 obs、action、budget。

## 5. 交接文档（定：复制进项目）

已复制：`docs\UUVSearch-交接-20261127.md`（290 行，来自 `C:\Users\17053\Desktop\TAOLUN\协作\交接\`）。TAOLUN 原件只读，不改。

## 6. 目标期刊（未定，候选）

Ocean Engineering / IEEE Journal of Oceanic Engineering / JMSE / Applied Ocean Research / OCEANS 会议。先做完 Gate，再按结果强度选刊。

## 7. 时间盒与 Gate（定：照执行）

- W1 Gate 1：评估可信 —— 5 maps × 5 seeds，排名稳定；不稳定先修协议。
- W2 Gate 2：检测退化 + 能量小网格 —— 若排名完全不变，说明 RQ 无信号，换 RQ 或停。
- W3 Gate 3：有清晰边界（RL 何时赢/输）才写 4–6 页短稿；否则出技术报告并停，不自动延长。

## 8. 下一步

先出**一页计划**给用户确认（实验矩阵、地图清单、指标定义、算力预算、时间表），确认后再动代码。

## 9. 交接文档 §10 未答项（2026-11-28 第二轮答复）

1. **开题口径**：不影响本项目的排期。
2. **与 A1 的顺序**：「不用管我安排让你干你就干」——按指令执行，**先把 UUVSearch 投出去再说**（UUVSearch 优先）。
3. **A 能否引用未发表结果**：未明确；按“先投这个”推进，投稿后再谈。
4. **署名/salami**：署名最后定；实验与 claim 与 A 分开。
5. **能否复用 A1 代码/数据**：可以，边界照交接文档（只复用 env/sonar，不共享实验与结果）。

## 10. 算力最终口径（2026-11-28 第三轮）

用户：「pytorch 现在能用 GPU 吗？哪个好用用哪个，CPU 好就用 CPU。」

- `UUVSearch` env 的 torch 是 `2.4.1+cpu`，**该环境当前用不了 GPU**；机器有 RTX 4060 Laptop 8GB，`cyclegan`/`py3.8` 有 cu118 版但缺 gymnasium。
- 按实测吞吐：CPU 8–10 进程并行 ≈800 步/s；GPU 单进程 ≈220 步/s（网络太小）。**结论：实验网格用 CPU 并行，暂不装 CUDA torch**；仅当单 run 交互调试/模型变大时再评估。

## 11. 第三轮答复（2026-11-28，分支/地图/曲线/计划性质）

1. **WIP 分支**：保留为分支，只作参考；**不整体合并**。主线要按接下来确认的最终计划重做——“它只是看 TAOLUN 之前的一次独立尝试，可以参考，但主线要有自己的思路和计划”。→ 主线从 `main` 开 `feat/gate1-protocol`。
2. **地图**：结构化障碍**要设计和加**（管线/礁石带/走廊），不只随机障碍。
3. **Pd 曲线**：两种都留成配置（linear 默认 + steep），不二选一。
4. **Gate 1 旧模型**：可作为协议校准，标注分布外、不作结论（认可）。
5. **计划性质**：计划是**活文档**——“计划后面可能会改，毕竟真做实验可能发现新的，或者有审计的时候”。→ 计划文件带版本号 + 变更日志；每次改动记录「改了什么/为什么/影响哪些 Gate」。

## 12. 第四轮答复（2026-11-28，计划 v3.1 §11 五个设计点）

1. **obs 对照**：**现在就把 C0c/C3c 加进 Gate 2**（多 12 run，约 1 h）。理由：这是 H4“信念观测何时有用”的直接证据，缺了会分不清“信念没用”还是“信念通道没接对”。
2. **训练图**：**先只用 M1**；记住后续（Gate 3 或 P1）要补 **M1–M3 轮换**的稳健性检查，不是这一轮做。
3. **结构化地图**：**先做一种：管线 + 礁石带**；走廊迷宫留待 Gate 1/3 视结果再补。
4. **论文写作**：**先不写**，等实验做完再说。Gate 3 的“短稿 or 技术报告”判据不变，只是写作排期后移。
5. **虚警语义**：**定 A（纯观测事件）**。用户 2026-11-28：「走a吧，确实虚警也得让他自己去学」。虚警只进 odds-Bayes、不终止、不加奖励惩罚；代价由步数/能量/机会成本自然承担，另在指标里记 `false_alarm_contacts` 与 `wasted_steps`。B（额外惩罚）只作为可选 2-run 小消融，不进主矩阵。

## 13. 第五轮答复（2026-11-28，四角色协作机制）

用户原话（要点）：「保持，到时候再说，我会让你做好交接。你可以建议。可以，他的评审，我们在讨论，最后确认下来以后再说。只审文档吧。不加5。」

1. **接任者 ID**：保持 `owner` 不变；“总讨论 2”是接任者，不是新角色。交接由 `owner` 在用户要求时做好（`协作/交接/owner-*` + 角色文档“历任”加一行）。
2. **新建/删除角色的权限**：`owner` **可以建议**；最终由用户确认。执行时改注册表 + 角色文档状态 + 变更日志一行。
3. **`reviewer` 是否可否决 Gate**：**暂不定**（用户在讨论，最后确认后记录）。过渡期按“不设否决权，但必改项未修完 Gate 不能过”执行。→ 已由 §14 定稿（不设否决权）。
4. **本轮审查范围**：**只审文档**（计划 v3.2 + 两份审查吸纳），代码等 Phase 0 写完再单独审。
5. **第五个角色（red-team）**：**不加**；Gate 2 有数据后再议。
6. **推进顺序**：先整理文档 → 用户新开 `reviewer` 会话做“计划覆盖审查” → 审查结果一起讨论收口 → 再开 `experimenter` 做 Phase 0。
7. **写边界**：见 `协作/协作规则.md` §3（完整路径表）与 §3.1（细则）；四个角色文档的 May/Must-not 已逐条对齐。默认规则：**表里没有的路径归 `owner`**，其他人要用走 `协作/提案/`。

## 14. 第六轮：两个悬决问题（2026-11-28，用户：“按你的设定来吧”）

1. **`reviewer` 否决权**：**不设否决权**；但“必改项”未修完 **Gate 不能过**。`owner` 必须逐条回应（已修 / 不修+理由），不修的理由写进 decisions。已写入 `协作/协作规则.md` §6。
2. **`experimenter` 自主预算**：**Gate 1 及以内自主**（Phase 0、经典方法评估、冒烟）；**Gate 2 起训练/重训练前必须 `owner` 批**（条件、seed、步数、预计机时）；任何 >2 小时的批量运行先报批。已写入 `协作/协作规则.md` §7。
3. 记录机制：每角色完成任务写 `协作/记录/<role>-*.md`（规则 §5.1），不写视为未完成。
4. 工作分解：`docs/02-plan/work-breakdown.md`（34 项，P0/G1/G2/G3/W/E），随计划升级同步改。

## 15. 第七轮：正式评审收口（2026-11-30，计划 v3.2 → v3.3）

评审文件：`协作/评审/review-2026-11-29-plan-coverage.md`（效力=正式）。覆盖矩阵 44 条：39 已吸纳、4 部分吸纳、1 冲突，无漏、无不当吸纳；结论“修完 4 必改可进 Phase 0”。

**4 条必改（全部已修，理由入档）**

1. **Gate 1 标准 2 数值不可达**：原判据 `coverage_oracle TTF ≤ 1.3 × oracle_TTF`。评审的推演成立——oracle_TTF 随图**线性**增长（≈2·rows/3），覆盖成本随**面积**增长（≈⌈rows/2R⌉·rows），比值结构性地从 ≈1.6–2.3（14×14）升到 ≈3（20×20），1.3× 永远打不到。**处置**：改为“vs 覆盖路径下界”：`success ≥99%` 且 `path_length ≤ 1.5 × L_cov`，`L_cov = free_cells/(2R) + 2·lanes`；`oracle_TTF` 比值只作描述、不设阈值。
2. **Pd 档语义冲突**（曲线 vs 标量）：**处置**：矩阵里的 Pd 定义为 `pd_max`，写死 `linear: pd(d)=pd_max(1−0.45d/R)`、`steep: pd_max(1−0.80(d/R)²)`；**Pfa=0 特判**：blip 时后验置该格点质量（不做 `Pd/Pfa`、不用 eps 近似）。
3. **Gate 1 未指定检测/能量档**：**处置**：固定 `deterministic` + `2.5×`（与 C0 对齐），否则无法与 Gate 2 对比。
4. **results 路径口径冲突**：**处置**：全项目统一 `results/<tag>/`（tag 自带日期），Phase 0 在 `run_suite.py` 里落成 `RESULT_ROOT` 常量。

**11 条建议的处置**

| # | 建议 | 处置 |
|---|---|---|
| 1 | 补 pure pursuit 说明 | 采纳（§4 注：A* + lookahead=2 前瞻纯追踪 + 1 步运动学预判） |
| 2 | “报全部 seed 均值”改“逐 seed 全报+均值” | 采纳 |
| 3 | 补 limitations（5 航向/无速度） | 采纳（§2.5） |
| 4 | 补 border 计 free 标注 | 采纳（§3） |
| 5 | §6 补 4–6 周写作排期 | 采纳（Gate 3 后，writer 启用） |
| 6 | Gate 3 补 Pd×能量交互 | 采纳（S1：Pd .5 × 1.5×，6 run） |
| 7 | 写明信念更新范围（FOV∩free，障碍恒 0） | 采纳（§2.2） |
| 8 | 明确检测默认值 | 采纳（默认 `deterministic`） |
| 9 | Gate 2 “显著改变排名”给统计程序 | 采纳（6 对预设比较 + log-rank + Holm + bootstrap CI + ≥20% 门槛） |
| 10 | Phase 0 工期统一 | 采纳（统一 2–3 天；STATUS/WBS/README 同步） |
| 11 | sampled 终止与信念更新顺序自洽（仅记录） | 不改，Phase 0 实现时保持“先判终止、后更新信念” |

**5 条可忽略**：不改（`max_steps` 冗余、20×20 自由格示意值、run_ablation 废止未明说、Pfa .05 未纳入、§6:159 措辞）——其中 §6:159 措辞顺手改为“旧 checkpoint ↔ 旧表对应关系”。

**评审的机制反馈（3 条）**：① 44 条×行号核对耗上下文 → 接受，但不要求清单里维护行号（会随修订漂移），改由评审每次重核；② 计划行号漂移 → 接受，v3.3 后旧评审的 `§:行` 引用仅作历史，不再刷新；③ 两个事实源口径不一致 → 接受，Phase 0 落地 `RESULT_ROOT` 常量，工期数字只在 STATUS 出现一次。

## 16. 第八轮：Phase 0 验收与 Gate 1 口径重定（2026-11-30，计划 v3.3 → v3.4）

**Phase 0 验收：通过。** `feat/gate1-protocol` 19 个 commit，T-P0-01…11 全交付；`docs/04-maps/` M1–M5 齐；`results/gate1_20261130_r2/` 150 回合；`tests/run_tests.py` 7/7；4 个真 bug 已修（地图跨回合状态污染、M4/M5 `map_length` 缩放、oracle 迷宫绕圈、表格 CI 格式）。工作树干净，`docs/`/`协作/`/`main` 未动。

**Gate 1 首轮：未通过（判据 2 PASS、判据 1 FAIL），experimenter 正确停止、未启动训练。**

**experimenter 提案处置（用户 2026-11-30 批准）**：采纳其“判据 1 不可达”的诊断，但**不完全照搬 P1**：

1. **规模取 P2**：100 seeds/图（3000 回合，8 进程 10–20 min）。理由：P1 在 n=25 时 k/n≥0.60 只有 15/25，单侧二项 p≈0.21，无功效；要 p<0.05 需 k≥18（72%），与其阈值自相矛盾。
2. **判据 1 重写为两条**：(1a) 分半复现（seeds 0–49 vs 50–99，Kendall τ≥0.7，每方法中位比值 ∈[0.8,1.25]）；(1b) 5 个“方法 vs random”成对 CRN 符号检验（k/n≥0.60、单侧 p<0.05、Holm 后 ≥4/5）。**废除跨图 τ**——它检验的是“不同几何图排序一致”这一经验假设，不是协议属性；M4/M5 是异族 held-out 图，排序翻转是真实信号。
3. **判据 2 重写为“执行质量”**：(2a) `coverage_oracle` 全覆盖 100%（终止判据改为覆盖完成，与是否撞见目标无关）；(2b) `path ≤ 1.15 × L_plan`（A* 沿 lane 段下界）。旧口径（成功率≥99% 且 path≤1.5×L_cov）作废：M5 实测犁式路径 187 格 vs L_cov 30.67 ≈6×，旧口径能过是因为“提前撞见目标”，测的是搜索效率。
4. **回合数口径确认**：25 回合/方法（=每 (map,seed) 1 回合，共 150）是正确解读，不重跑 3750。
5. **提案文件放 `协作/提案/` 可接受**，已采纳。
6. **连带决定**：Gate 2 评估规模上调为 **≥20 seeds/图（100 ep/run）**，并在 Gate 2 表中报 CI；写进计划 v3.4 §6。

## 17. 第九轮：Gate 1 正式跑的三项裁决（2026-12-01，计划 v3.4 → v3.5）

experimenter T-G1-04…07 交付：`results/gate1_100_20261130/`，6 方法 × 5 图 × 100 seeds = 3000 回合 + 500 回合覆盖口径；总判定 **FAIL（1a PASS、1b FAIL、2a PASS、2b FAIL）**。owner 复核了 `coverage_summary.json`、`meta.json`、`gate1_verdict.json`，数字与其汇报一致。三项裁决：

### 17.1 判据 1b：并列按 McNemar 口径剔除（判据 bug，改判据）

- 证据：`coverage_oracle` 380/500（剔除并列 0.839，n=453）、`online_lawnmower` 0.805（n=447）、`bayes_myopic` 0.829（n=455）、`info_gain` 0.631（n=387）、`greedy_prob` **0.576（n=370，p=2.1e-3）**；并列数 47/53/45/113/**130**。
- v3.4 写的“删失记 +∞”把“双方都删失”算作未胜。greedy 的 130 个并列（双方都在 `max_steps` 前未找到）确实不含方向信息；字面口径 3/5 FAIL，剔除并列 4/5 PASS，**同一个判据因并列定义翻转**——说明定义错，不是 greedy 的问题。
- **裁决**：1b 主口径 = 剔除并列（n = discordant），`k/n≥0.60` 门槛保留在 discordant 上，不降门槛；字面口径作 sensitivity 一并报。结果 **4/5 PASS**；`greedy_prob` 0.576 判“与 random 不可区分”，记为发现（M5 上 greedy/info_gain 对 random 的胜率仅 0.19/0.29，是短视概率贪心在迷宫上的真实失败）。

### 17.2 判据 2b：分母换成 `L_ach`，并新增 `coverage_greedy` 基线（真问题，改基线）

- 证据：M1 覆盖模式中位 **89 步**覆盖 178 格（≈2 格/步），`mean_wasted_steps=32`；`L_plan=72` 而 `L_cov=35.67`——**规划器自己的计划已是几何下界的 2 倍**，此前的 `path/L_plan=1.15` 是拿被测方法的输出当分母，循环论证。
- 换算：`L_ach(M1)=178/7+6+8≈39.4`，实测 83（覆盖口径中位 path）⇒ **≈2.1×L_ach**，即 `coverage_oracle` 的覆盖执行浪费约一半步数（段间摆渡 + 掉头）。
- **裁决**：不放宽阈值、不要求把开销压进 1.15；改为
  (2a) `coverage_oracle` 与 `coverage_greedy` 均需 100% 覆盖；
  (2b) `min(median_path)` ≤ **1.3 × L_ach**，`L_ach = free/(2R+1) + 2·lanes + 4·(lanes−1)`（地图工厂算、进 `meta.json`），分母不含任何被测方法输出。
- 新增 `coverage_greedy`（全图已知，每步 A* 去最近未覆盖格）：它是“会算覆盖但不会规划大范围蛇形”的执行者，用来区分“规划差”与“控制器差”。若两者都到不了 1.3×，则把 1 格/步 + 45° + 1 步滞后的物理开销**按实测标定**进 `L_ach` 并写 limitations——标定可以，猜不行。

### 17.3 是否带保留进 Gate 2：否

覆盖基线是全文的比较物；Gate 1 存在的意义就是把它验到位。带着 2× 偏差的覆盖基线训练 48 个 run，等于用错误的分母产出一篇不可辩护的论文。**Gate 1 不过就不开 Gate 2**；修正后重判 ≤1 天。

### 17.4 连带

- 计划 v3.5：7 方法、3500 回合；Gate 1 判据按 17.1/17.2 更新；变更日志加 v3.5 行。
- 流程修正：上一份 brief 说“本轮不写 `协作/记录/`”与规则 §3 冲突——**以规则为准**，每轮必须写记录；今后 brief 不再豁免。
- 重跑纪律：`--force` 覆盖同 tag 的中间产物不可接受；重跑必须用新 tag，旧 tag 不动。
- experimenter 另报两处边界（同一步“找到目标 + 超预算”被记 censored、`--force` 覆盖中间产物），均接受其说明；前者已在 `run_episode` 修为“成功优先”，该行不重跑，记入结果注记。

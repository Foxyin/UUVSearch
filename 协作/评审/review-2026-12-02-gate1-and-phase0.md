# R1 阶段审查：Gate 1 判据变更 + Phase 0 实现与数值

- 对象：Gate 1 判据 v3.3→v3.6 的三次变更（重点 2b）+ Phase 0 实现与数值（A1–A8）
- 任务：判据变更审计四问 + 代码/数值逐项审计；给必改/建议/可忽略
- 角色：reviewer（独立上下文；不以 owner 的 44 条清单与结论为框架）
- 是否借用：不借用；判据结论与全部数字由本审查独立复算（脚本 `.tmp/r1_recompute.py`、`.tmp/r1_ties.py`）
- 效力：正式

---

## §1 判据变更审计

### 1.0 事实链（全部有据）

| 版本 | 判据 2b（原文口径） | 数据（覆盖轮） | 结果 |
|---|---|---|---|
| v3.4 (11-30 23:44 成文, plan daa38f7) | coverage_oracle 中位 path ≤ 1.15×L_plan | 12-01 00:21 (commit 28cff38) | FAIL：1.153/1.173/1.258/1.331/1.059（4/5 超 1.15） |
| v3.5 (12-01 00:51 成文, plan ddddcdfd) | min(两覆盖方法中位 path) ≤ 1.3×L_ach | 12-02 20:46 (commit a8e315c) | FAIL：1.95/2.28/1.87/2.06/3.13（全超 1.3） |
| v3.6 (12-02 20:54 成文, plan d669c84) | max(p95_o,p95_g) ≤ 1.15×min(p95_o,p95_g,p95_ref) | 12-02 21:02 (commit 49d0283) | PASS：1.142/1.048/1.091/1.109/1.072 |

两轮 FAIL→改判据→重跑的间隔：v3.5 FAIL 记录 20:50 → v3.6 PASS 记录 21:03，全程 13 分钟（decisions §18/§19 + git log 时间戳）。三版判据均先于各自数据成文（成文时间如上，数据时间在判决前），但 v3.6 的提前量只有 8 分钟。

owner 的"分母不可测"理由（decisions §17/§18：实测 0.9–2.3 格/步，解析式假设 7 格/步）**部分成立、部分不成立**：
- 对 L_ach 成立：L_ach=free/(2R+1)+2·lanes+4·(lanes−1)（factory.py:119-130）假设"走一步覆盖 2R+1=7 个新格、掉头 4 步、无绕行"，是忽略遮挡/绕行/覆盖尾的宽松**下界**；实测比值 1.87–3.13 说明实际执行离这个下界远，不能反推"规划低效"。
- 对 L_plan 不成立：L_plan 是"用与 coverage_oracle 同款的犁式规划+A*+同一声呐模型**模拟行走**得到的实际格数"（factory.py:75-115 注释自述"执行下界"）。它不是解析假设，不存在"假设 7 格/步"的问题。v3.4 的 1.153–1.331 是控制器相对**自己规划器模拟长度**的真实冗余（6%–33%）。放弃 L_plan 作为分母，丢掉的是可解释性最好的效率参照。

### 1.1 四问逐答

**Q1：用 v3.4、v3.5 的分母在 v3.6 数据上重算，会不会也 FAIL？**

先给一个更硬的背景事实：我把 v3.5-tag 轮（a8e315c）与 v3.6 轮（49d0283）的 coverage_episodes.csv 逐 (map,seed) 比对，coverage_oracle 与 coverage_greedy 各 500 条，`steps/path_length/coverage_reached` **逐位相同，零差异**（`.tmp/r1_recompute.py` 输出）。中间只有 T-G1-12/13/14（新增 ref、里程碑记录、v36 检查），无控制器改动。即：**v3.6 轮的被测控制器轨迹完全是 v3.5 轮的旧数据，唯一新增证据是 coverage_ref 的 500 条轨迹**。再往前，v3.4 轮（28cff38）的 oracle 中位 83/88/83/157/161 与 v3.6 轮相同——三代覆盖轮 oracle 轨迹一致。

用 v3.6 数据（success 行 path_length 中位，独立复算）重算旧尺子：

| map | o_med | g_med | v3.4 尺 o/L_plan | v3.4 尺取 min | v3.5 尺 min/L_ach | v33 尺 o/L_cov |
|---|---|---|---|---|---|---|
| M1 | 83.0 | 77.0 | 1.153 ✗ | 1.069 ✓ | 1.953 ✗ | 2.327 ✗ |
| M2 | 88.0 | 87.0 | 1.173 ✗ | 1.160 ✗ | 2.281 ✗ | 2.576 ✗ |
| M3 | 83.0 | 71.5 | 1.258 ✗ | 1.083 ✓ | 1.868 ✗ | 2.417 ✗ |
| M4 | 157.0 | 147.0 | 1.331 ✗ | 1.246 ✗ | 2.058 ✗ | 2.309 ✗ |
| M5 | 161.0 | 110.0 | 1.059 ✓ | 0.724 ✓ | 3.130 ✗ | 5.250 ✗ |

- v3.4 尺：4/5 FAIL（仅 M5 过，贴线 1.059）
- v3.4 尺放宽为取 min（v3.5 风格）：3/5 FAIL（M2 1.160、M4 1.246）
- v3.5 尺：5/5 FAIL
- v33 尺：5/5 FAIL

**会 FAIL。v3.6 确实是换了把更容易过的尺子**——不是数据变好（轨迹三代一致），而是"绝对效率"这条性质被放弃、换成"方法间一致性"。这一点 owner 在 decisions §18 已明确承认并收紧表述（"2b 不升级为接近最优"），判据变更本身不构成欺骗；构成问题的是：三把绝对效率尺子连续 FAIL 的负结果目前只存在于 decisions 和 verdict 的 detail 字段里，没有任何计划级文件要求把它**带进论文**（见必改 B2）。

**Q2：新判据能否被"所有覆盖控制器都平庸且彼此接近"通过？**

能。独立复算确认（`.tmp/r1_recompute.py`）：
- 5 张图 `min(p95_o, p95_g, p95_ref)` 恒等于 p95_greedy——**参照控制器从未成为分母**，2b 实际是 oracle-vs-greedy 的两两一致；
- 两者共享 nav.py 的 A*/一步滞后运动学/碰撞判定、共享犁式 lane_segments/snake_waypoints；ref 也与 oracle 共享同一套犁式规划（只去掉覆盖反馈）。三个控制器的独立性来自"贪心策略不同"，不来自"实现组件不同"；
- 两个控制器若同步平庸（如共享的 A* 打分整体变差），比值不变、照样 PASS。detour_ratio 均值（oracle 4.88/4.92/5.21/6.85/2.77，greedy 4.60/4.84/4.59/6.50/1.88）说明绝对效率上它们离"接近最优"远得很。

**是否可接受**：作为"覆盖协议对被评估控制器不敏感"的稻草人检查（这正是 owner 现在的定位），**可接受**。但两个前提必须写进论文：(a) 2b 只证一致性、任何效率性表述禁止引用 2b；(b) 绝对效率表（Q1 中三把尺子的全部比值）作为协议验证的诚实披露强制报告。不必补新的 gate——再改判据本身就是最大的方法论风险；需要补的是**报告义务**，不是第四把尺子。

**Q3：path@95% 只对"达到 95%"的回合取中位，是否删掉对参照不利的回合？**

- bases（oracle/greedy）：2a 要求每图满覆盖（min coverage_reached≥1.0），独立复算确认 5 图×2 方法×100 回合全部达到 95%——零删失，不存在"排除回合"。
- ref：M2 有 2 回合未满覆盖，其中 1 回合 coverage_min=0.7278 未达 95%，p95 取 99 个达到回合的中位。这是右删失数据的条件中位，等价于 KM 中位（我验证：把未达回合记 +inf，中位不变，删失在尾部）；不是"删掉不利回合"。
- 支撑是否足够：M2 的 anchor 是 reach_frac=0.99 vs 阈值 0.90，裕量充足；M2 比值 1.048 远离 1.15，即使该回合被算入也不翻转。贴线的 M1(1.142) 恰好是 ref 100/100 无删失的图——**贴线处反而没有任何"排除回合"的嫌疑**。

结论：机制上成立。建议论文把 p95 明写为"达到 95% 回合的右删失条件中位"，并报告 reach_frac；否则审稿人会按本问的原话提问。

**Q4：三天改两次判据，论文怎么写才不算 selective reporting？**

1. 正文只用 v3.6 判据，并在 2b 处一句话定位："该判据只验证覆盖协议在三个控制器间的不变性，不度量覆盖效率"。
2. 附录放判据演进表（本审查 1.0 的表 + 每次变更的理由与 decisions 条目号），承认 2b 经历了三次迭代、前两次失败。
3. 附录放绝对效率表（Q1 的表），三把尺子全部比值照报，不做任何"通过/不通过"声明——这是 pilot 阶段的负结果，属于协议性质描述。
4. 1.15 阈值的出处必须补论证（当前 plan/decisions 无理由）。建议用 Gate 1 数据的 bootstrap CI 说明 1.15 与"控制器行为不可区分"的关系，或改报告比值 CI。
5. 有效前提：Gate 2 的判据在研究开始前冻结、变更必须开新 decisions 条目并重跑全套 pilot。Gate 2 判据（log-rank 6 预设对）恰好已经与 Gate 1 的成对符号检验脱钩，这是好事——Gate 1 的判据折腾不会直接传染 Gate 2。

**判定：部分正当。** 站得住的：变更发生在 pilot 阶段且每次有 decisions 记录；最终判据先于数据成文；owner 已主动收紧表述（"不升级为接近最优"）；新判据确实度量了"控制器不变性"这一真实协议属性。站不住的：绝对效率三条尺子全 FAIL 的事实被"换尺子"绕过而没有报告义务兜底；新尺子由两个共享实现的控制器互恰构成、参照控制器从不生效，证据力弱；1.15 与 0.90 两个阈值无论证出处；M1 贴线 1.142 仅 0.7% 裕量。若论文里不出现绝对效率表，即为 selective reporting。

### 1.2 附：1b 判据的并列政策（审计中发现的新问题）

v3.5 把 1b 从"并列算败"（字面口径）改为"剔除并列对"（McNemar 剔并列）作为主口径。我分解了两轮的并列构成（`.tmp/r1_ties.py`）：

| 方法（v3.5 轮） | ties | 其中双方都删失 | 双方都成功同 TTF |
|---|---|---|---|
| bayes_myopic | 47 | 0 | 47 |
| coverage_greedy | 47 | 0 | 47 |
| coverage_oracle | 46 | 0 | 46 |
| greedy_prob | 143 | **97** | 46 |
| info_gain | 117 | **66** | 51 |
| online_lawnmower | 50 | 2 | 48 |

剔并列政策对"强方法"（从不删失）删的是同 TTF 的真并列，对"弱方法"（greedy_prob 删失率 31.6%、info_gain 17.4%）删的 2/3 是**双方都没找到的回合**。这等价于只在"至少一方找到"的子集上算胜率——一个 informative 的剔除（删失与能力相关），系统性放大"能找到目标的方法"的胜率。于是 greedy_prob 从字面 0.434 变成剔并列 0.608，跨过 0.60 线；而字面口径 4/6 FAIL 的事实只作为 sensitivity 存在。

这不是"作伪"（口径变更在 plan v3.5/decisions §17 写明），但结论的表述必须匹配口径的实际含义："greedy_prob 在与 random 至少一方完成的回合中更快"，而不是"greedy_prob 优于 random"。论文若只写后者，审稿人用字面口径一算即翻案（见必改 B3）。Gate 2 已改用 log-rank（对删失正确处理），该问题不会传染主实验。

---

## §2 Phase 0 代码与数值审计（A1–A8）

**A1 检测层 —— 通过。**
证据：Pd 曲线 `envs/detection.py:69-72`（linear=pd_max·(1−0.45·d/R)，steep=pd_max·(1−0.80·(d/R)²)，clip[0,1]）；deterministic `:123` `detected = (target_cell in seen)`（FOV∩free 内即发现，无 Pd/Pfa）；sampled `:105-119`：真目标按 Bernoulli(Pd)、其它自由格按 Bernoulli(Pfa)、障碍格不回波，命中即终止、虚警不终止；pfa=0 特判在 `:77-79`（pfa_field 全 0 → 无虚警）；events.csv 只记命中/虚警事件（含 pd_used/pfa_used/distance）。CRN 用 `(seed,step,cell,salt)` 哈希（`:34-37` stable_uniform），不顺序消耗 RNG。
判读：与 plan §2.1 逐条一致；deterministic 档在 Gate 1/2 的 C0/C1/C2 中就是"进 FOV 即发现"，无残留旧式 `1-0.3d/R`（旧检测逻辑已不在观测路径上）。
影响：无。Gate 3 前需在 sampled 档跑一次 events 完整性测试（现有 tests 只覆盖 pfa=0 与 pd≡1 等价性）。

**A2 信念 —— 通过。**
证据：`envs/info_map.py:50-58` 更新集=FOV∩free（去重、障碍格跳过）；`:84-91` deterministic 把扫过格 log_odds 置 −inf（精确更新）；`:101-108` sampled 下 pfa=0 且 blip → 点质量（无 eps 近似）；`:113-120` 无 blip → odds×(1−Pd)/(1−Pfa)；`:125-142` 减 free 最大值再 exp 归一，全 −inf 回退均匀；障碍格概率恒 0（`:139`）。
判读：与 plan §2.2 逐条一致；确定性档推论"后验=未扫自由格均匀分布≡1−coverage"成立（H4 有据），C0/C0c 自检有效。
影响：无。遗留：文件头 docstring 引用 `tests/test_belief.py`——该文件在 feat 分支上不存在（tests/ 只有 run_tests.py 与 test_protocol.py），属文档漂移（建议 S2）。

**A3 CRN —— 环境侧通过。**
证据：`envs/continuous_env.py:96-115` reset 用 gym np_random 一次采完 target/start/ψ，episode 内 env RNG 仅碰撞扰动（`:144-148`）；检测回波按哈希（A1）；run_suite.py 对同一 (map,seed) 顺序跑全部方法、每回合 reset(seed)。tests/test_protocol.py 含"同 seed 重放逐位一致"与"DetectionModel 跨实例 CRN"，9/9 PASS。
判读：同 (map,seed) 下方法间环境随机性完全配对，方法间配对比较可信。
影响：无（方法间）。注意：算法侧的全局 np.random（见 A8/B1）破坏的是**跨运行**复现，不属于本项。

**A4 评估 —— 通过（独立复算一致）。**
证据：KM 右删失由 `utils/metrics.py` 实现（同 t 删失算在风险集）；我独立复算 v3.5 轮 3 个方法：bayes_myopic KM 中位 37.0/删失 0、greedy_prob 86.0/0.316、random 151.0/0.362，与 summary.json **完全一致**。能量记账 `continuous_env.py:159`（碰撞步计能量+罚分）、`:213-216`（正常步计能量、path_length+1）——path_length=成功移动步数（不含碰撞），detour_ratio=path_length/astar_len（evaluation.py 注释）。删失原因 energy/max_steps（`:270-286`）；覆盖口径下能量截断停用（`:275-277`），能量仍累计供报告。
判读：主指标管线（CSV→summary）可靠；主指标是 KM 中位+删失率，summary 里的 mean_ttf_found 有长度偏差但只是次要字段。
影响：无。遗留：`energy > budget` 用严格大于，边界 1 步之差无实际影响（可忽略）。

**A5 基线公平性 —— 有实质问题（必改 B4/B5）。**
证据（全部已核实行号）：
- `algorithms/online_lawnmower.py:72` `cov = self.env.info_map.coverage > 0`——直接读环境内部**全局**覆盖图构造"已知自由格"，而 RL 只有 4×11×11 patch（半径 5）。plan 行 142/150 称它为"公平的强覆盖基线""和 RL 同等信息的经典对手"，**与实现不符**：它拥有任意时刻的全局已知地形。
- `algorithms/info_gain.py:85` 读 `info.probability`（全局后验），`:109` 调 `self.env.detection.pd(d)` 用 Pd 曲线预演——**确定性档下真实检测是进 FOV 即发现（Pd≡1 within FOV），而预演用 sampled 档的 Pd(d)=1−0.45d/R**，模型失配；且它读全局信念。
- `algorithms/bayes_myopic.py:74` 读全局 probability，`:102` 直接改写 `env.info_map.probability`（卡住时把目标格概率×0.01）——agent 修改环境内部状态（只影响它自己的下一次读数，行为层面无泄漏，但属越界写法）。
- `algorithms/greedy_prob.py` 只读 obs patch，但选目标用 `map_obj.is_free` 查真图（局部特权）；plan 行 144 已标 privileged ✓。
- coverage_oracle/greedy/ref 标 oracle ✓（plan 行 138-143），这是设计（上界/协议验证用），不是问题。
判读：plan §4 的标注与实现不一致的有 online_lawnmower（未标且称"公平"）、info_gain（未标特权+模型失配）、bayes_myopic（未标）。greedy_prob 标注正确。
影响：Gate 2 的 6 个预设对若含 online_lawnmower 作"同等信息经典对手"，则"RL 不劣于经典"的结论不可信（对手开了全图挂）；info_gain 在 C1–C3（sampled 档）才名实相符，在 C0（确定性档）它是"按错误模型预演的贪心"。这两条**会让 Gate 2 白跑**。

**A6 地图工厂 —— 通过（独立重建一致）。**
证据：我在 worktree 用分支自己的工厂重建 M1–M5（export_maps.py → .tmp/maps/），meta 与 verdict 的 L_cov/L_ach/L_plan/astar_len **全部吻合**：M1 178 free/18 obs/3 lanes/72/39.43/17；M4 360 free/filled=1；M5 148 free/108 obs/L_plan=152/astar_len=56。test_protocol.py 有"M1 与旧 SquareMap 逐格一致"测试。连通性=8 邻接禁切角（与运动学一致）。
判读：分母数值与图结构可复现，v3.4/v3.5 判据的 FAIL 不是图或分母数值错了。
影响：无。遗留：docs/04-maps 只有 .gitkeep，ASCII/PNG 从未落库（建议 S6）。

**A7 v36 判据实现 —— 实现忠实，判据本身见 §1。**
证据：独立复算 2b：ratio=1.1418/1.0476/1.0909/1.1094/1.0725，与 verdict（1.142/1.048/1.091/1.109/1.072）一致；2a full_ok 5/5；anchor 判定（ref reach_frac≥0.90）与 check_gate1.py 文字一致；ref 的 p95 只取达到回合（M2 99/100）；detour_ratio 只在 CSV/诊断层，不参与任何 pass 判定 ✓；L_cov/L_plan/L_ach/astar_len 在 verdict 中为描述字段 ✓。
判读：代码实现没有把判据"放得更松"，§1 的问题在判据设计层不在实现层。
影响：无。

**A8 可复现 —— 统计管线可复现，实验数据不可复现（必改 B1）。**
证据：
- 统计管线：CSV→KM 中位/删失率（A4）、1b 全部数字（v3.5 greedy_prob 217/500=0.434、剔并列 217/357=0.608）、2b 全部数字，独立复算与官方一致。
- 实验数据：`scripts/run_suite.py` 全程无 `np.random.seed`；`algorithms/random_search.py:25`、`greedy_prob.py:72,81`、`info_gain.py:65,73,82`、`bayes_myopic.py:93,106,112,117,123`、`online_lawnmower.py:136,149,159,170` 用全局 np.random 做脱困随机。两轮同协议数据（v3.4→v3.5，新增第 6 个方法不影响 greedy_prob 的回合）漂移：greedy_prob 字面 0.426→0.434、剔并列 0.576→0.608（+3.2pp）；info_gain 0.488→0.472/0.630→0.616；online_lawnmower 0.720→0.726。漂移无法用协议变化解释，最可能是全局 RNG 状态不同（两轮进程顺序/方法数不同 → np.random 消耗序列不同）。
判读：**任何人重跑一遍 Gate 1，1b 的胜率表会再漂移几个百分点**；greedy_prob 的 0.608 贴 0.60 线（差 0.008），一次重跑就可能翻到线下。Gate 1 的 PASS 结论在统计上不可复现。
影响：直接威胁论文所有基于成对符号检验的基线结论；Gate 2 用 log-rank 仍依赖 random 参照的配对，random_search 的 np.random 同样不播——不修则 Gate 2 白跑。

---

## §3 必改（5 项，未清不开 Gate 2）

**B1【代码】全局 RNG 播种。**
问题：run_suite.py 不播 np.random；random_search 与 5 个基线的脱困随机全走全局 RNG（行号见 A8）。证据：同协议两轮 greedy_prob 剔并列胜率 0.576→0.608 漂移。
修法（二选一）：run_suite 每 task 入口 `np.random.seed(全局种子^task 哈希)`；或每个算法持 `np.random.RandomState(episode_seed)` 只用于脱困。
判过标准：修后连跑两轮 gate1_50 级 smoke，随机方法与各基线 1b 胜率逐位一致；或代码审查确认所有 np.random 使用点（grep 列表见 A8）全部改走 per-episode RNG。

**B2【文档/论文】覆盖协议绝对效率披露。**
问题：三把绝对效率尺子全 FAIL（L_plan 1.06–1.33、L_ach 1.87–3.13、L_cov 2.1–5.3）只存在于 decisions 与 verdict detail，无计划级文件要求进论文。
修法：plan/论文中新增"协议验证附录"条目：判据演进表 + 绝对效率表（§1 Q1 的表），并声明"2b 只证控制器不变性，不度量覆盖效率"。
判过标准：plan 的写作任务（W 阶段）里出现明确产出物；论文任何"覆盖协议高效/近最优"表述被禁止。

**B3【文档/论文】1b 双口径强制报告。**
问题：主口径剔并列（删掉的多为双方都删失回合，§1.2）与字面口径结论相反（6/6 PASS vs 4/6 FAIL），且 greedy_prob 0.608 贴 0.60 线。
修法：论文必须双口径同报，表述改为"在与 random 至少一方完成搜索的回合中 X 更快"；贴线方法（greedy_prob）标注口径敏感性。
判过标准：Gate 1 结果进论文的段落里两套数字并排出现；无"X 优于 random"的裸表述。

**B4【代码或文档】online_lawnmower 信息不对称。**
问题：`algorithms/online_lawnmower.py:72` 读全局 info_map.coverage 得"已知自由格"，与 RL 的 11×11 patch 信息量不对称，但 plan 行 142/150 称"公平/同等信息"。
修法（二选一）：改读 4×11×11 patch 拼合已知图（工作量大但保"公平"名分）；或降级标注为"全图覆盖基线"、删除"公平/同等信息"表述，Gate 2 预设对中若含它必须重新定位其参照意义。
判过标准：plan §4 表格与论文方法节对它的描述与实现一致；若保留在 Gate 2 预设对，其信息优势已在 limitation 写明。

**B5【代码或文档】info_gain 确定性档模型失配。**
问题：`algorithms/info_gain.py:109` 用 sampled 档 Pd 曲线（1−0.45d/R）预演，而确定性档真实检测是进 FOV 即发现；且读全局后验。
修法（二选一）：确定性档预演改为"FOV 内 Pd≡1 的确定性发现"模型；或声明 info_gain 仅 sampled 档（C1–C3）有效、C0 档移出预设对。
判过标准：C0 档运行 info_gain 时的假设与协议一致，或预设对不含它。

---

## §4 建议

- S1 `scripts/make_tables.py` 的 docstring 与常量 `ACH_RATIO_MAX=1.3` 仍写 v3.5 判据，v3.6 后未同步——更新，防止后续手滑生成旧口径表。
- S2 `envs/info_map.py` docstring 引用不存在的 `tests/test_belief.py`——补该测试（覆盖 H4 的"后验≡1−coverage"断言）或改 docstring。
- S3 `config/suites/gate1_100.yaml` 的 tag 默认值是 `gate1_100b_20261201`（历史值）——改为占位符，防止误覆盖旧 tag。
- S4 verdict json 补 commit/config_hash 字段（v3.4/v3.5 顶层只有 detail/verdict，审计要拼 git log）——审计友好。
- S5 Gate 2 前补 1b 的功效分析（6 预设对、log-rank、n=100×5 图下可检出效应）；2b 比值补 bootstrap CI（M1 1.142 贴线 1.15，点估计裕量 0.7% 无 CI 支撑）。
- S6 跑一次 `scripts/export_maps.py` 把 M1–M5 的 ASCII/PNG/meta 落库 docs/04-maps（owner 做）。
- S7 `algorithms/bayes_myopic.py:102` 改写 env 内部概率图——改为算法内部"冷却计数"，保持 env 状态不被 agent 修改。
- S8 plan §4 方法表统一标注特权级别：greedy_prob 已标 privileged，online_lawnmower/info_gain/bayes_myopic 的全局读取也要同表标注。

---

## §5 可忽略

- I1 check_gate1.py 保留 v33/v34 历史判据实现——只读历史，无害。
- I2 coverage_summary.json 无 maps_meta 段——verdict detail 已有 L_*，信息不缺失。
- I3 `energy > budget` 严格大于、censor 在预算边界 1 步之差——无实际影响。
- I4 里程碑 path_at_* 记录顺序——覆盖口径无能量截断，无歧义。
- I5 PASS 轮（gate1_cov_20261202）无 tables.md——表留给写作阶段生成，不为缺陷。

---

## §6 机制反馈

**有效的：**
1. R0 survey → R1 的顺序防锚定有效：判据变更这条线是 R0 独立发现的，R1 得以直接深挖。
2. "reviewer 只读 + 可跑 tests + 复算脚本只写 .tmp/"的权限边界清晰，worktree 只读方案可行。
3. decisions 记录链完整到能拼出 13 分钟的时间线（20:50 FAIL → 21:03 PASS），这是本次审计能落地的关键。

**碍事/缺的：**
1. **判据敏感性协议缺失**：v3.4 轮 1b 字面口径 FAIL（3/5）后，处置是"换口径"而非"双口径同报+重审"。协作规则应加一条：主口径 PASS 但任何 sensitivity 口径 FAIL 时，自动触发 reviewer 介入，不允许无声跨过。
2. **verdict 无溯源字段**（S4）——审计每次都要 git log 拼时间线，成本高且易错。
3. **tests 只在 feature 分支**——main 上跑不了 run_tests.py，reviewer 每次要开 worktree；建议 tests/ 合入 main。
4. **WBS 没给"协议验证"留迭代余量**：2b 两版判据 13 分钟内连改，本质是验证阶段的迭代被压缩。建议 Gate 2 判据冻结 ≥24h、变更必须开新 decisions 条目并重跑全套 pilot。
5. **44 条问题清单的盲区**：全部条目是"实现点"，没有"统计基础设施"类条目（全局 RNG 播种、口径敏感性协议、verdict 溯源）——这类跨项问题靠逐条清单扫不出来，建议 R1 后把此类条目补进清单。

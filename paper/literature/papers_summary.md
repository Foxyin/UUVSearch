# UUVSearch 补缺文献 — 内容摘要（2026-12-05）

> 面向 UUVSearch 论文：单 AUV + 有限探测距离声呐 + 未知障碍 + 静止目标 + 5 档航向 + POMDP 局部观测 + DQN/SAC vs 覆盖规划器 + Pd/Pfa 退化 + 能量预算 + KM 生存分析。
> 20 篇新增 PDF 全部在 `papers/`，均通过 `pdfinfo` 页数核对 + 首页 DOI/标题核对（A8 曾误下成同卷另一篇，已重下并复核）。
> 每篇末尾的「→」是**给论文用的落点建议**（节号按常见结构：§2 Related Work、§3 问题建模、§4 方法、§5 实验）。

## A 类：水下目标搜索 / MCM / 贝叶斯搜索

### A1 · Yan et al. 2023, JMSE 11(1):144 — A Multi-Objective Mission Planning Method for AUV Target Search
把 AUV 目标搜索的任务分配写成**带特定起终点的 TSP**，同时优化总航程与转向角两个不可公度目标（多目标进化求解），面向"水下潜在威胁布设区"的搜索。属"离线航路级"规划，不做在线信念更新。
→ 支撑 §2.1 的"任务级搜索规划"与 §3 的能量/转向代价建模；可作为"我们不做离线 TSP、而是逐档航向在线决策"的对照。

### A4 · Liu et al. 2020, JMSE 8(11):843 — Multi-AUVs Cooperative Target Search (ACOSLA)
建立多 AUV 分布式协同搜索框架（DMACS 式），用"自主协同搜索学习算法"在目标存在概率图上分配搜索区域，弱通信条件下保持覆盖一致性。多机、栅格概率图、无有限视距声呐建模。
→ §2.3 的多机协同搜索代表；说明"多机靠协同补覆盖"，而你的单机靠信念更新补覆盖 —— 定位差异清楚。

### A6 · Li et al. 2024, JMSE 12(7):1194 — Multi-AUV Cooperative Area Search in Unknown Environment Based on RL
未知环境下多 AUV 区域搜索的强化学习方法：以概率图/环境不确定度为状态，学习区域选择与搜索动作，强调未知环境下的探索效率。
→ **§2.3 最接近的 RL 搜索工作**之一；差异点写明：多机、观测无距离衰减、无 Pfa。

### A7 · Li et al. 2021, Machines 9(8):147 — Target Search Algorithm for AUV Based on Real-Time Perception Maps
非学习路线：构建"目标存在概率图 + 不确定度图 + 信息素图"及更新规则，配合吸引源图/搜索状态图，引导 AUV 优先搜索未知角区（corners）。
→ §2.3 的启发式对照基线；**它的三图更新规则可直接作为你 belief map 的工程参照**，但缺少学习型长期规划。

### A8 · Cai et al. 2023, JMSE 11(4):804 — Task Allocation for Multi-AUV SAR with Possible Target Area
用尖刺 Morse 分解把任务区按角度划分，变分变换求最优角度、回溯法确定 AUV 顺序，保证"可能的target区域"不被切开，同时均衡工作量。
→ §2.2 区域划分/任务分配；单机论文里可作为"多机扩展"一节的引子，或说明你的 5 档航向动作空间天然规避了划分问题。

## B 类：覆盖路径规划（lawnmower / 测线 / 侧扫声呐）

### B2 · Yordanova & Gatsios 2020, RA-L 5(3):4774–4780 — Coverage Path Planning With Track Spacing Adaptation for AUVs
针对 MCM 侧视声呐测海底：**自适应调整测线间距**，把覆盖重叠挪到传感器量程尾端（数据质量最差处），并用 3 次海上试验验证（含传感器量程被高估时的恢复）。
→ **§2.2 + §5 覆盖规划基线的首选**：它的"间距随检测质量变化"正是你 Pd(d) 退化的几何体现；也是"覆盖法不更新信念"的最佳例证。

### B3 · Kim 2025, JMSE 13(1):118 — Adaptive CPP for Underwater Sonar Scans with Changing Currents
拖曳 tow-fish 的声呐扫描：海流造成载体漂移，在线生成覆盖路径使整区恰好扫一遍（考虑声呐开角与覆盖带）。
→ §2.2 环境扰动下的覆盖规划；支撑"覆盖法在动态环境下需要重规划"的论述。

### B4 · Shi & Zhou 2020, Appl. Sci. 10(19):6688 — Data-Driven Intermittent Online CPP for AUV Bathymetric Mapping
多波束测深的**间歇式在线覆盖规划**：用已采集数据估计地形/质量，周期性重规划测线，而非一次性离线规划。
→ §2.2 在线重规划代表；可用于说明"覆盖法也能在线，但它优化的是测绘质量而非目标发现概率"。

### B5 · Mu & Gao 2025, Front. Mar. Sci. 11:1483122 — CPP for Multi-AUV Considering Ocean Currents and Sonar Performance
把海流能耗与**声呐性能（随距离/姿态变化的探测能力）**同时纳入多 AUV 覆盖规划，生成兼顾覆盖率与探测质量的路径。
→ **§2.2 与你 §3 声呐退化建模的桥梁**：证明"声呐性能驱动覆盖"已被做过，但仍是开环覆盖，没有 POMDP 信念更新。

### B7 · Cai et al. 2022, Remote Sens. 15(1):93 — Multi-Robot CPP for Maritime SAR Using Multiple AUVs
把多机 SAR 覆盖拆成"区域划分 + 各机覆盖"两子问题，目标是用侧扫声呐图像高效发现目标。
→ §2.2 SAR 覆盖基线；与 A8 同一课题组，可并列引用说明该组路线的边界。

## C 类：强化学习用于水下搜索 / 探索

### C1 · Cao, Sun & Yan 2019, IEEE Access 7:96549–96559 — Target Search Control of AUV with DRL
栅格化搜索环境 + 前沿探索（frontier exploration）与 DRL 结合，用 **A3C** 让 AUV 自主探索未知海域寻找目标。
→ **§5 的 DQN 基线首选**（单机、未知环境、局部栅格观测）；与你差异：A3C/离散栅格、无 Pd(d) 与能量约束、无 5 档航向约束。

### C2 · Wang et al. 2022, JMSE 10(12):2018 — AUV Path Planning of SAC Based on Game Training (GSAC)
未知环境避障（峡谷、礁石、鱼群、其他潜器）：博弈式训练的 SAC，提高自适应与避障可靠性。
→ §2.3 SAC 用于 AUV 规划的代表；给你"SAC vs DQN"对比提供实现与训练技巧参照（奖励设计、课程式训练）。

### C3 · Wang et al. 2023, JMSE 11(7):1257 — State Super Sampling SAC for Multi-AUV Hunting in 3D
多 AUV 三维围捕：用 GAN 式"状态超采样（SSIG）"预测下一状态，缓解 MARL 状态不稳定。
→ §2.3 SAC 改进与多机场景；可作"我们把 SAC 用在单机搜索而非围捕"的对照。

### C4 · Sethuraman et al. 2024, ICRA, 8348–8354 — Learning Which Side to Scan（arXiv:2402.01106）
侧扫声呐多视角主动感知：在"最小化测绘时间 + 最大化分类精度"之间选择最有信息的视角，做多视角自适应测绘与重捕获。
→ **§3 观测模型 / §4 信息增益**的直接支撑：说明"扫哪一侧"是一个可学习的主动感知决策，与你的 5 档航向离散动作天然同构。

### C5 · Liu, Shan & Xu 2024, JMSE 12(7):1158 — POS-DQN（Probability of Success-DQN）
海上搜救 USV 路径规划：先按改进任务分配划分搜索区，再用 DQN 以"成功概率"为回报优化搜索路径，替代固定搜索模式。
→ §2.3 + §5：它的"成功概率"回报可作为你 Pd/Pfa 奖励项的对照设计；注意是 USV（水面）而非 AUV。

### C6 · Xing et al. 2023, JMSE 11(3):645 — Complete Coverage Path Planning for USV Based on RL
栅格图预处理删除不可覆盖空白区，以状态矩阵为输入用 DRL 学全覆盖路径。
→ §5 "RL vs 覆盖规划器"这一组的另一半：说明 RL 也能做覆盖，你的主张应是"RL 在不确定性下的搜索效率"而不是"RL 能覆盖"。

### C7 · Hadi, Khosravi & Sarhadi 2022, Appl. Ocean Res. 129:103326 — DRL for Adaptive Path Planning and Control of an AUV
用 **TD3**（twin-delayed DDPG）类 actor-critic 做 AUV 自适应运动规划与避障，强调对完全未知系统的在线求解。
→ §2.3 / §4：连续动作 DRL 的代表，与你离散 5 档航向形成"动作空间设计"的讨论点。

## E 类：综述与基准

### E1 · Tan et al. 2026, Front. Mar. Sci. 13:2018441 — Search Methods for Underwater Targets: A Critical Review
**最新（2026-11）水下目标搜索批判性综述**：按传感、感知、自主搜索三层梳理，指出各方法的适用边界与开问题。是本题最贴的综述。
→ **§2 的骨架 + 空白点背书**：先读这篇，用它的话术界定"单 AUV + 有限探测 + 不确定检测"的开放问题。

### E2 · Qiao et al. 2026, JMSE 14(2):145 — AUVs for Seabed Surveying: Review of Side-Scan Sonar Target Detection
AUV 海底测绘与侧扫声呐目标检测综述：数据获取、成像、检测算法（含深度学习）与工程约束。
→ §2.4 / §3：Pd/Pfa 参数与侧扫成像特性的文献来源；也支撑"检测退化是真实工程问题"。

### E4 · Panda et al. 2020, Mach. Intell. Res. 17(3):321–352 — Review of Path Planning for AUVs
AUV 路径规划综述：按确定性/计算智能/学习型分类，讲清水下约束（通信、能量、感知）。
→ §2.2/§2.3 的分类框架，用于把"覆盖规划 vs 学习型搜索"摆进同一张谱系。

## 已有、无需重复下载的（来自本项目其他子项目）

**D 类（7 篇，`searches/taolun-r6-20261205/交付-20261205-R6/文件/`）**
- R6-01 Abraham & Lyons 2002（JOE 27(4):800–813）：K 分布混响的物理解释 → 虚警率 Pfa 的统计基础。
- R6-02 Geilhufe et al. 2015（OCEANS）：多套侧视声呐/频段的探雷性能评估参数 → Pd(d) 曲线标定。
- R6-03 Hammond et al. 2021（RS 13(21):4359）：贝叶斯网络评估现代探雷效能 → "检测概率如何传播到任务成功率"。
- R6-04 Maussang et al. 2007（EURASIP 2007:47039）：高阶统计量检测小目标 → 检测器设计与 Pfa 控制。
- R6-05 Maussang et al. 2007（JOE）：声呐图像均值-标准差表示做回波检测（SAS）→ 图像域检测特征。
- R6-06 Yoo et al. 2020（J. KIICE 24(8):1077）：侧扫声呐特性对 UUV 探雷效能的影响 → 平台-传感器-效能的定量链。
- R6-07 Coppens 1976（NPS 技术报告）：声呐方程 → 信噪比-距离-检测门限的推导起点。

**A 类已有（3 篇）**
- Stack, Smith & Hyland 2004（OCEANS'04, 3:1564–1569）：多 AUV 的**高效重捕获路径规划**（MCM）→ §2.1 的 MCM 搜索应用，有 PDF。
- Welling & Edwards 2005（ASME IMECE, 257–262）：水下爬行器的多机雷重捕获控制 → 同上，付费未下。
- Psaraftis & Perakis 1984（JASA 75(3):859–865）：水下声学探测的**序贯假设检验 + 最优停止** → 与你 KM 生存分析/停止准则最接近的经典理论，OA 但被 Cloudflare 拦。

## 未获取的 6 篇（摘要级信息，见 `download_links.md`）

- A2 Cai et al. 2022 IET RSN 16(7)：先验信息 + 侧扫声呐的 SAR 覆盖规划器（SAR-A*），显式建模非均匀检测能力 → 最该补上的一篇（CC-BY，Wiley 反爬）。
- A3 Yu et al. 2020 Scientific Programming：概率搜索的贝叶斯搜索决策框架。
- A5 Yordanova & Gatsios 2019 OCEANS：MCM 覆盖规划的航迹方向自适应。
- B1 Galceran & Carreras 2013 RAS：覆盖规划综述（必引起点）。
- B6 Paull et al. 2012 T-Mech：传感器驱动的 AUV 在线覆盖规划。
- E3 Yang et al. 2025 KDD：UP-Bench，HoloOcean 上的水下路径规划基准与统一评测。

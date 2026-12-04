# UUVSearch 水下搜索方向 — 候选清单（2026-12-05）

> 需求方：UUVSearch 论文（单 AUV、有限探测距离声呐、未知障碍、静止目标、5 档航向、POMDP 局部观测、DQN/SAC vs 覆盖规划器、Pd/Pfa 退化、能量预算、KM 生存分析）。
> 本文档按需求方给的 A–E 五类组织。**状态**：`已下载` = PDF 在 `papers/`；`已有` = 本项目其他子项目早已下载（不重复下载）；`未获取` = OA 但被出版商反爬拦住；`付费` = 闭源，需用户机构账号。
> **编号规则**：A1–A8 / B1–B7 / C1–C7 / E1–E4 为本轮新增；`已有` 条目沿用原项目编号（Stack 2004 = UUV 项目 S13，R6-xx = TAOLUN R6 交付包）。

## A. 水下目标搜索 / 探雷（MCM）：贝叶斯搜索、最优搜索理论、搜索路径规划

| 编号 | 文献 | 年份 | 出处（卷期页） | DOI | OA | 状态 |
|---|---|---|---|---|---|---|
| A1 | Yan Z. 等. A Multi-Objective Mission Planning Method for AUV Target Search | 2023 | J. Mar. Sci. Eng. 11(1):144 | 10.3390/jmse11010144 | 是 | 已下载 |
| A2 | Cai C. 等. A prior information-based coverage path planner for underwater search and rescue using AUV with side-scan sonar | 2022 | IET Radar Sonar Navig. 16(7):1225–1239 | 10.1049/rsn2.12256 | 是（CC-BY） | 未获取（Wiley 403） |
| A3 | Yu L. 等. Bayesian-Based Search Decision Framework and Search Strategy Analysis in Probabilistic Search | 2020 | Scientific Programming 2020:8865381, 1–15 | 10.1155/2020/8865381 | 是 | 未获取（Hindawi/Wiley 403） |
| A4 | Liu Y. 等. Multi-AUVs Cooperative Target Search Based on Autonomous Cooperative Search Learning Algorithm | 2020 | J. Mar. Sci. Eng. 8(11):843 | 10.3390/jmse8110843 | 是 | 已下载 |
| A5 | Yordanova V., Gatsios K. Coverage Path Planning for Mine Countermeasures: Adapting Track Orientation | 2019 | Proc. MTS/IEEE OCEANS 2019, 1–7 | 10.1109/OCEANSE.2019.8867065 | 否 | 付费 |
| A6 | Li Y. 等. A Method for Multi-AUV Cooperative Area Search in Unknown Environment Based on Reinforcement Learning | 2024 | J. Mar. Sci. Eng. 12(7):1194 | 10.3390/jmse12071194 | 是 | 已下载 |
| A7 | Li J. 等. Target Search Algorithm for AUV Based on Real-Time Perception Maps in Unknown Environment | 2021 | Machines 9(8):147 | 10.3390/machines9080147 | 是 | 已下载 |
| A8 | Cai C. 等. A Task Allocation Method for Multi-AUV Search and Rescue with Possible Target Area | 2023 | J. Mar. Sci. Eng. 11(4):804 | 10.3390/jmse11040804 | 是 | 已下载 |
| 已有 | Stack J. R., Smith C. M., Hyland J. C. Efficient Reacquisition Path Planning for Multiple AUVs | 2004 | Proc. OCEANS'04 MTS/IEEE, 3:1564–1569 | 10.1109/OCEANS.2004.1406355 | 否 | 已有 PDF |
| 已有 | Welling D. M., Edwards D. B. Multiple Autonomous Underwater Crawler Control for Mine Reacquisition | 2005 | Proc. ASME IMECE 2005, 257–262 | 10.1115/IMECE2005-81716 | 否 | 已有题录，无 PDF（付费） |
| 已有 | Psaraftis H. N., Perakis A. N. A Sequential Hypothesis Testing, Optimal Stopping Problem in Underwater Acoustic Detection | 1984 | J. Acoust. Soc. Am. 75(3):859–865 | 10.1121/1.390569 | 是 | 已有题录，Cloudflare 拦下载 |

**该类的相关性（写 Related Work 用）**
- A1：把"搜索时间 / 能耗 / 检测概率"做成多目标，是你能量预算一节现成的对照口径；但它用进化算法离线求解固定探测模型，不含在线 POMDP 决策 → 差异点写得出来。
- A2：**最像"覆盖规划器基线"的一篇**：SAR-A* 用先验检测能力图做非均匀覆盖，且明确考虑声呐检测能力随区域变化，可直接支撑 §2 的覆盖规划基线与 §3 的 Pd 非均匀性假设。
- A3：贝叶斯搜索决策框架，适合作为 §2.1 的"经典贝叶斯搜索"基线；不含运动学与有限视距。
- A4/A6/A7/A8：多 AUV 协同搜索/任务分配/未知环境感知图，全部为**多机或全局地图**设定，正好反证你"单机 + 有限探测 + POMDP"的空白。
- 已有 Stack 2004 / Welling 2005 / Psaraftis 1984：MCM 重捕获与序贯假设检验，属"经典/A 类应用"，可撑 §2.1 的历史脉络。

## B. 海洋航行器覆盖路径规划（boustrophedon / lawnmower / 侧扫声呐测线）

| 编号 | 文献 | 年份 | 出处 | DOI | OA | 状态 |
|---|---|---|---|---|---|---|
| B1 | Galceran E., Carreras M. A survey on coverage path planning for robotics | 2013 | Robot. Auton. Syst. 61(12):1258–1276 | 10.1016/j.robot.2013.09.004 | 否（作者仓库 dugi-doc 超时） | 未获取 |
| B2 | Yordanova V., Gatsios K. Coverage Path Planning With Track Spacing Adaptation for AUVs | 2020 | IEEE Robot. Autom. Lett. 5(3):4774–4780 | 10.1109/LRA.2020.3003886 | 是 | 已下载 |
| B3 | Kim J. Adaptive Coverage Path Planning for Underwater Sonar Scans in Environments with Changing Currents | 2025 | J. Mar. Sci. Eng. 13(1):118 | 10.3390/jmse13010118 | 是 | 已下载 |
| B4 | Shi J. 等. A Data-Driven Intermittent Online Coverage Path Planning Method for AUV-Based Bathymetric Mapping | 2020 | Appl. Sci. 10(19):6688 | 10.3390/app10196688 | 是 | 已下载 |
| B5 | Mu X. 等. Coverage path planning for multi-AUV considering ocean currents and sonar performance | 2025 | Front. Mar. Sci. 11:1483122 | 10.3389/fmars.2024.1483122 | 是 | 已下载 |
| B6 | Paull L. 等. Sensor-Driven Online Coverage Planning for Autonomous Underwater Vehicles | 2012 | IEEE/ASME Trans. Mechatron. 18(6):1827–1838 | 10.1109/TMECH.2012.2213607 | 否 | 付费 |
| B7 | Cai C. 等. A Multi-Robot Coverage Path Planning Method for Maritime Search and Rescue Using Multiple AUVs | 2022 | Remote Sens. 15(1):93 | 10.3390/rs15010093 | 是 | 已下载 |

**该类的相关性**
- B1：覆盖规划分类学（boustrophedon、代理单元分解）的**必引起点**；即使拿不到 PDF，引用与论述不受影响（题录已核验）。
- B2：给出 lawnmower 的**测线间距与检测概率**的定量关系，是 §5 覆盖规划基线的首选参数来源；其作者 A5 又是 MCM 覆盖，二者可互补。
- B5：唯一把"海流 + 声呐性能"同时写进覆盖规划的，直接对接 §3 的 Pd(d) 与能耗约束 → 用来证明"覆盖规划器也能处理声呐退化，但不做在线信念更新"。
- B3/B4/B7：海流自适应、在线间歇重规划、多机 SAR 覆盖，撑 §2.2 的"覆盖规划在动态环境下已很强"这一句，反衬 DQN 的增益不是靠对手弱。

## C. 强化学习用于水下搜索 / 探索 / 目标发现（DQN / SAC / POMDP，含 AUV 仿真）

| 编号 | 文献 | 年份 | 出处 | DOI | OA | 状态 |
|---|---|---|---|---|---|---|
| C1 | Cao X. 等. Target Search Control of AUV in Underwater Environment With Deep Reinforcement Learning | 2019 | IEEE Access 7:96549–96559 | 10.1109/ACCESS.2019.2929120 | 是 | 已下载 |
| C2 | Wang Z. 等. AUV Path Planning Method of Soft Actor–Critic Based on Game Training | 2022 | J. Mar. Sci. Eng. 10(12):2018 | 10.3390/jmse10122018 | 是 | 已下载 |
| C3 | Wang Z. 等. State Super Sampling Soft Actor–Critic Algorithm for Multi-AUV Hunting in 3D Underwater Environment | 2023 | J. Mar. Sci. Eng. 11(7):1257 | 10.3390/jmse11071257 | 是 | 已下载 |
| C4 | Sethuraman A. V. 等. Learning Which Side to Scan: Multi-View Informed Active Perception with Side Scan Sonar for AUVs | 2024 | Proc. IEEE ICRA 2024, 8348–8354 | 10.1109/ICRA57147.2024.10611077 | 是 | 已下载 |
| C5 | Liu L. 等. USVs Path Planning for Maritime Search and Rescue Based on POS-DQN | 2024 | J. Mar. Sci. Eng. 12(7):1158 | 10.3390/jmse12071158 | 是 | 已下载 |
| C6 | Xing B. 等. An Algorithm of Complete Coverage Path Planning for USV Based on Reinforcement Learning | 2023 | J. Mar. Sci. Eng. 11(3):645 | 10.3390/jmse11030645 | 是 | 已下载 |
| C7 | Hadi B. 等. Deep reinforcement learning for adaptive path planning and control of an AUV | 2022 | Appl. Ocean Res. 129:103326 | 10.1016/j.apor.2022.103326 | 是 | 已下载 |

**该类的相关性**
- C1：**与你最接近的单机设定**（AUV + 局部观测 + DRL 目标搜索），§2.3 与 §5 的 DQN 基线首选；注意其观测是栅格化局部图、未建 Pd(d) 退化。
- C2/C3/C7：SAC 及 SAC 改进用于 AUV 规划/围捕，支撑你"DQN vs SAC"这组消融的动机与实现细节（超参、奖励塑形）。
- C4：侧扫声呐的主动视角选择，可支撑 §3 观测模型（"扫哪一侧"= 信息增益）与 Pfa 的方位依赖。
- C5：DQN 直接优化"成功概率"，可作为你 Pd/Pfa 奖励设计与他指标的对照；C6：RL 做全覆盖，正好对上"RL vs 覆盖规划器"这一组对比的另一半。

## D. 声呐探测模型：探测概率随距离衰减、虚警率、侧扫/多波束性能建模

**无需补下载**：`searches/taolun-r6-20261205/交付-20261205-R6/文件/` 已有 7 篇，全部有 PDF：

| 编号 | 文献 | 出处 | DOI |
|---|---|---|---|
| R6-01 | Abraham D. A., Lyons A. P. Novel physical interpretations of K-distributed reverberation | IEEE J. Ocean. Eng. 27(4):800–813 (2002) | 10.1109/JOE.2002.804324 |
| R6-02 | Geilhufe M. 等. Assessment of mine hunting performance evaluation parameters across multiple side-looking sonar systems and frequencies | OCEANS 2015, 1–9 | 10.23919/OCEANS.2015.7404535 |
| R6-03 | Hammond 等. A Bayesian Network Approach to Evaluating the Effectiveness of Modern Mine Hunting | Remote Sens. 13(21):4359 (2021) | 10.3390/rs13214359 |
| R6-04 | Maussang F. 等. Higher-Order Statistics for the Detection of Small Objects in a Noisy Background: Application on Sonar Imaging | EURASIP J. Adv. Signal Process. 2007:47039 | 10.1155/2007/47039 |
| R6-05 | Maussang F. 等. Mean–Standard Deviation Representation of Sonar Images for Echo Detection: Application to SAS Images | IEEE J. Ocean. Eng. 32(4) (2007) | 10.1109/JOE.2007.907936 |
| R6-06 | Yoo T.-S. 等. Analysis of the Effectiveness of Autonomous UUV Mine Search Operation by Side Scan Sonar Characteristics | J. KIICE 24(8):1077 (2020) | 10.6109/jkiice.2020.24.8.1077 |
| R6-07 | Coppens A. B. An Introduction to the Sonar Equations with Applications | NPS 技术报告 NPS-61Sd76071 (1976), 128 页 | 无 DOI |

**相关性**：R6-02/R6-06 给"不同频率/侧扫特性下的检测性能"，是你 Pd(d) 曲线形状与参数标定的直接来源；R6-01 给混响统计（K 分布）→ 虚警率 Pfa 的物理依据；R6-03 给贝叶斯网络式的 MCM 效能评估，可当"检测退化如何传播到任务成功率"的方法论；R6-07 是声呐方程，支撑信噪比-距离的推导。

## E. 综述或基准

| 编号 | 文献 | 年份 | 出处 | DOI | OA | 状态 |
|---|---|---|---|---|---|---|
| E1 | Tan W. 等. Search methods for underwater targets: a critical review of sensing, perception, and autonomous search | 2026 | Front. Mar. Sci. 13:2018441 | 10.3389/fmars.2026.2018441 | 是 | 已下载 |
| E2 | Qiao J. 等. AUVs for Seabed Surveying: A Comprehensive Review of Side-Scan Sonar-Based Target Detection | 2026 | J. Mar. Sci. Eng. 14(2):145 | 10.3390/jmse14020145 | 是 | 已下载 |
| E3 | Yang D. 等. UP-Bench: A Benchmark for Underwater Path Planning Algorithms | 2025 | Proc. ACM SIGKDD 2025, 5854–5865 | 10.1145/3711896.3737424 | 是（ACM OA） | 未获取（ACM 403） |
| E4 | Panda M. 等. A Comprehensive Review of Path Planning Algorithms for AUVs | 2020 | Mach. Intell. Res. 17(3):321–352 | 10.1007/s11633-019-1204-9 | 是 | 已下载 |

**相关性**：E1 是最新（2026）的水下目标搜索批判性综述，直接给你 §2 的"空白点"背书——建议先读；E2 是侧扫声呐检测综述，给 Pd/Pfa 的文献支撑；E3 提供统一评测环境（HoloOcean），可作你 §5 实验协议的"可复现性"答辩材料；E4 是 AUV 路径规划综述，撑 §2.2/§2.3 的分类。

## 覆盖度自查（按需求方 3–5 篇/类）

| 类 | 已到手 PDF | 待用户/待补 | 达标 |
|---|---|---|---|
| A | 5（A1、A4、A6、A7、A8）+ 已有 1（Stack 2004） | A2、A3（OA 但反爬）、A5（付费） | 达标 |
| B | 5（B2、B3、B4、B5、B7） | B1（综述，作者仓库超时）、B6（付费） | 达标 |
| C | 7（C1–C7） | — | 超标 |
| D | 7（R6-01…R6-07，已在库） | — | 达标 |
| E | 3（E1、E2、E4） | E3（ACM 403） | 达标（E 类可选） |

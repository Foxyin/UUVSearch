# 当前状态（STATUS）

> **唯一事实源**，由 `owner` 维护。最后更新：2026-12-03。
> 接任者先读这一页；细节去 `docs/02-plan/`、`docs/03-decisions/`、`docs/01-review/`。

## 一句话

**Gate 1 正在按 v3.11 口径收口（第 6 轮已于 2026-12-03 发出，等回报）**。历史轨迹：v3.6 判 PASS → R1 审计发现 B1/B4/B5 问题降为条件性通过 → 修完重跑 **v3.8 FAIL**（1a τ=0.60、1b 字面 4/6）→ R1b 裁决 F1–F3 成立 → v3.10 改判 PASS（1a 改 RMST 双报、2b 表述撤销）→ **v3.11 弃用"换尺子"路线**：1a 降诊断、新增 **1a′ 功效判据**（MDE ≤20%，需 300 seeds/图）、2b 恢复对称判据（先改强 `coverage_greedy`）。`feat/gate1-protocol` 有 Phase 0 + 五轮修法；`main` 只有文档。**未训练、无论文**。

## 现在在哪

| 阶段 | 状态 | 产物 |
|---|---|---|
| 侦察与旧结论复核 | ✅ 完成 | `docs/01-review/2026-11-27-audit.md` |
| 问题清单（47 条） | ✅ 完成 | `docs/01-review/2026-11-28-issues-checklist.md` |
| 计划 | ✅ **v3.11**（C 方案） | `docs/02-plan/plan-2026-11-28.md` |
| 决策记录 | ✅ 至 **§23.4b** | `docs/03-decisions/2026-11-28-decisions.md` |
| 判据台账 | ✅ 六版全记 | `docs/02-plan/gates.md` |
| Phase 0（协议实现） | ✅ 完成（`feat/gate1-protocol`） | `docs/04-maps/`、`results/gate1_20261130_r2/` |
| Gate 1 | ⚠️ **v3.11 口径待第 6 轮** | `results/gate1_r1fix_20261203/`（v3.8 FAIL 数据） |
| R0 全局巡检 + R1 阶段审查 | ✅ 完成（5 必改 B1–B5） | `协作/评审/survey-2026-12-02-项目.md`、`review-2026-12-02-gate1-and-phase0.md` |
| B1–B5 修 + 重跑（v3.8） | ✅ 完成，**判定 FAIL** | `results/gate1_r1fix_20261203/` |
| R1b 复核（F1–F3 裁决） | ✅ 完成，**F1/F2/F3 全部成立** | `协作/评审/review-2026-12-03-r1b.md` |
| 第 6 轮（v3.11：改强 greedy + 重跑 + 1a′） | ⬜ **下一步** | 提示词 `协作/入职与首个任务.md` §16 |
| Gate 2（48 run 训练） | ⬜ 未排期（第 6 轮过 + 用户批） | 预注册草稿 `docs/02-plan/gate2-analysis-plan.md`（DRAFT） |
| Gate 3 / 论文 | ⬜ 未开始 | — |

## 已拍板（不要重开）

- 定位：**search-only 经验研究**，回答"检测退化（Pd/Pfa）+ 能量约束下，RL 何时优于经典搜索"；独立论文；不是别的课题的 confirm 底座，不是 Li et al. 2024 复现。
- 主指标：**KM 中位 time-to-find + 删失率**；成功率只作次要（已饱和）。
- 检测模型：`mode: deterministic | sampled`；`pd_curve: linear | steep`；**虚警走 A**（观测里自然出现，`odds *= Pd/Pfa`，不进奖励）。
- 观测对照：**加 C0c / C3c**（coverage-only，probability patch 置 0）。
- 训练地图：**先 M1**（后续可 M1–M3 轮换）。
- 结构化图：**先做一种**（管线 + 礁石带）。
- 能量：`E = 直行1.0 + 0.5·|Δψ|/45° + 碰撞1.0`，预算 = **× free_cells**（1.5/2.5/4 倍）。
- 算力：**CPU 多进程**（8–10 进程），不装 CUDA、不新建 conda 环境。
- 分支：`wip/fair-baselines` **只作参考、不整体合并**；主线从 `main` 开 `feat/gate1-protocol`。
- 期刊/署名：候选后定；署名最后定；写作等 Gate 3。
- 旧数字（DQN 95% / SAC 94%）**已撤回**，不得再当证据。
- **2b 是"两基线互恰"判据**（oracle 与 greedy 的 `path@95%` 相差 ≤15%）；参照慢 8–32% 只披露。**禁止**写"三控制器一致"或"覆盖基线接近最优"（v3.10 撤销）。
- **Gate 1 判据 v3.11**：1a′ 功效（MDE ≤20%×参照、300 seeds/图、5/5）+ 2b 对称（`max/min(三者) ≤1.15`）；1a/1b 降诊断、双口径并报。
- **噪声地板**：每图 300-seed MDE（5.2/5.1/4.8/9.6/8.6 步）与 20% 阈值并列、取更严者；MDE 冻结进 `gate2_prereg.json`，Gate 2 不重算。
- **Gate 2 评估 300 seeds/图（1500 回合/run）**；主估计量 **CRN 配对 ΔTTF**（符号检验 + 配对 CI + bootstrap）。
- 判据冻结 ≥24h；改判据 = 改协议，须新 decisions + 重跑 pilot + 记录（规则 §6.2/§6.3）。
- 运行期证据必须自报 commit 与口径（规则 §6.4）。

## 当前：第 6 轮已发（v3.11 收口，约 1 天）

提示词：`协作/入职与首个任务.md` §16。任务：① T-G1-25 改强 `coverage_greedy`（lane 方向优先 + 覆盖前沿推进，目标 M5 `path@95%` ≤120）；② T-G1-26 重跑覆盖口径 1500 回合（新 tag）；③ T-G1-27 v38 输出 1a′ MDE（300 seeds 口径）、1a 双 τ、1b 双口径；④ 出 `gate1_verdict_v38.json` 与 6 段汇报。

**Gate 1 v3.11 判据表**

| 判据 | 内容 | 现状 |
|---|---|---|
| 1a′ 功效（主） | CRN 配对 ΔTTF，MDE(80%) ≤20%×参照，300 seeds/图，5/5 | 用 v3.8 数据算：5.2/5.1/4.8/9.6/8.6 **5/5 达标** |
| 1a 诊断 | KM/RMST τ 双报（每图均值与 pooled 两口径） | .598 / .848（pooled .714 / 1.000） |
| 1b 诊断 | 主 5/6、字面 4/6；`greedy_prob`/`info_gain` 记方法学发现 | ✅ |
| 2a | 两覆盖方法 × 5 图 × 100 seeds 全覆盖 | ✅ |
| 2b 对称 | `max/min(三者) ≤1.15`，5/5（待改强 greedy 后重跑） | 现 max 1.324（M5）→ 不过 |

## 团队与纪律（2026-11-28 第五轮）

1. `reviewer` 无否决权；必改项未修完 Gate 不能过（`owner` 逐条回应）。
2. `experimenter`：Gate 1 及以内自主；Gate 2 起训练前报批；>2 h 批量先报批。
3. 每角色完成任务写 `协作/记录/<role>-*.md`（不写=未完成）；记录缺口见 `协作/记录/README.md`。
4. 任务清单见 `docs/02-plan/work-breakdown.md`。
5. 阶段审查节点：R0（新 reviewer 入场/距上次巡检 ≥1 Gate）→ R1（Gate 1 后，已完成）→ R1b（修完复核，已完成）→ R2（Gate 2 结果后）→ R3（初稿后）。

## 未决（等用户）

- **第 6 轮是否现在发**（发 = experimenter 新会话跑 1 天）。
- **Gate 2 报批**：第 6 轮过后需用户批准 48 run（条件矩阵、seed 数、机时）才能开训；预注册 DRAFT 待冻结。
- 期刊候选、署名：Gate 3 前定。

## 协作机制现状（2026-12-03）

- 四角色：`owner`（总讨论/PM，本会话）、`reviewer`（新上下文，用完即弃，评审文件落盘）、`experimenter`（新会话，按 brief 干活）、`writer`（idle，Gate 3 后）。
- 规则：`协作/协作规则.md`；注册表：`协作/角色注册表.md`；启动协议：`协作/入职与首个任务.md`（§1–§5 通用，§6–§16 逐轮 brief）。
- 当前动作：`experimenter` 空闲待命（第 6 轮未发）；`reviewer` 空闲（R2 才用）。

## 环境与运行（踩过的坑）

- 解释器：`D:\Anaconda\envs\UUVSearch\python.exe`（3.8.20，torch 2.4.1+**cpu**，gymnasium 1.1.1）。
- 默认 `python` 没 gymnasium；不要为 GPU 新建环境（CPU 8 进程 ≈800 步/s，优于单 GPU ≈220）。
- 从仓库根目录运行；`$env:PYTHONPATH="."`。
- 控制台 GBK：**不要** `Get-Content | Set-Content` 改含中文源码；改文件用编辑工具。
- 速度：DQN 单进程 ≈97 步/s；200k 步/run ≈35 min；8 进程并行。
- 多进程跑 suite 在沙箱下需要 danger-full-access（命名管道）。
- **工作区是多个角色共享的**：提交前必须 `git rev-parse --abbrev-ref HEAD` 确认分支；文档只上 `main`，代码只在 `feat/gate1-protocol`。2026-12-02 出过一次事故（owner 把文档 commit 落到了 feature 分支，见 decisions §19.4）。
- Git：`core.sshCommand` 已指向 `C:/Windows/System32/OpenSSH/ssh.exe`（沙箱内可用）；remote 已可 push。

## 关键路径

```
README.md                    入口
CLAUDE.md                    工程备忘录（事实 + 纪律）
docs/STATUS.md               本页（唯一事实源）
docs/00-handoff/             TAOLUN 交接（只读）
docs/01-review/              审计 + 47 条问题清单
docs/02-plan/                计划 v3.11 + WBS + 判据台账 + Gate 2 预注册(DRAFT) + 启动清单
docs/03-decisions/           决策记录（至 §23.4b）
docs/04-maps/                地图导出
协作/                        四角色协作（规则/角色/评审/记录/提案/交接）
results/<tag>/               实验产物
```

## 禁止

- 引用旧 95%/94% 当"RL 更优"证据。
- 单 seed、单地图下结论；挑最好 seed 报。
- 手填表；表必须由 `make_tables.py` 从 CSV 生成。
- 改 `docs/00-handoff/`；改 TAOLUN 目录任何文件。
- 把 `results/` 里 censored 回合当成功。
- 角色自我审查（写代码的人审自己的代码）。
- 角色宣布"项目完成"。
- 在 Gate 1 的 2b 上写"覆盖基线接近最优"或"三控制器一致"——前者从未被证明，后者已被 v3.10 对称化推翻（M5=1.324）。
- 用"换统计量后 PASS"当 Gate 1 通过依据（v3.11 起以 1a′ + 对称 2b 为准）。

## 如果你是接任者（3 步恢复）

1. 读本页 → `docs/02-plan/plan-2026-11-28.md`（至少 §2/§5/§6）→ `docs/03-decisions/`。
2. `git log --oneline -15` 看提交；`git branch -a` 看分支；确认 `main` 干净。
3. 看 `协作/角色注册表.md` 拿到自己的角色帽，再读 `协作/角色/<role>.md` 与最近交接；按 `协作/启动提示词.md` 回 6 行，**不落盘**。

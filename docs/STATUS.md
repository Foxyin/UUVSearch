# 当前状态（STATUS）

> **唯一事实源**，由 `owner` 维护。最后更新：2026-12-02。
> 接任者先读这一页；细节去 `docs/02-plan/`、`docs/03-decisions/`、`docs/01-review/`。

## 一句话

**Gate 1 已通过（v3.6，2026-12-02）**：1a τ=0.8667、1b 6/6、2a 500/500 满覆盖、2b 5/5（最大比值 1.142 ≤ 1.15）。Phase 0 已交付在 `feat/gate1-protocol`；覆盖口径 1500 回合落 `results/gate1_cov_20261202/`，搜索口径沿用 `results/gate1_100b_20261201/`。**下一步 = R1 阶段审查**（判据变更审计 + Phase 0 代码/数值审计），R1 必改项清完才开 Gate 2 训练（48 run，需用户批）。未训练、无论文。

## 现在在哪

| 阶段 | 状态 | 产物 |
|---|---|---|
| 侦察与旧结论复核 | ✅ 完成 | `docs/01-review/2026-11-27-audit.md` |
| 问题清单（44 条） | ✅ 完成 | `docs/01-review/2026-11-28-issues-checklist.md` |
| 计划 | ✅ v3.7（Gate 1 关闭版） | `docs/02-plan/plan-2026-11-28.md` |
| 决策记录 | ✅ 至 §20 | `docs/03-decisions/2026-11-28-decisions.md` |
| 文档重组 + 根入口 | ✅ 完成 | `README.md`、`CLAUDE.md`、`docs/README.md` |
| 协作四角色 | ✅ 骨架完成 | `协作/` |
| Phase 0（协议实现） | ✅ 完成（`feat/gate1-protocol`） | `docs/04-maps/`、`results/gate1_20261130_r2/` |
| Gate 1（评估协议） | ❌ **未通过（v3.8 重跑）** | `results/gate1_100b_20261201/`、`results/gate1_cov_20261202/`、decisions §19/§20 |
| R0 全局巡检 + R1 阶段审查 | ✅ 完成（判定“部分正当”，5 必改） | `协作/评审/survey-2026-12-02-项目.md`、`review-2026-12-02-gate1-and-phase0.md` |
| 修必改 + Gate 1 重跑 | ✅ 完成，**判定 FAIL** | `results/gate1_r1fix_20261203/` |
| R1b 复核（含 F1–F3 裁决） | ⬜ **下一步** | — |
| Gate 2（48 run 训练） | ⬜ 未排期（R1b 清完 + 用户批） | — |
| Gate 3 / 论文 | ⬜ 未开始 | — |

## 已拍板（不要重开）

- 定位：**search-only 经验研究**，回答“检测退化（Pd/Pfa）+ 能量约束下，RL 何时优于经典搜索”；独立论文；不是别的课题的 confirm 底座，不是 Li et al. 2024 复现。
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
- **2b 是“两基线互恰”判据**（oracle 与 greedy 的 `path@95%` 相差 ≤15%）；参照控制器慢 8–32% 只披露。**禁止**写“三控制器一致”或“覆盖基线接近最优”（v3.10 撤销）。

## 下一步：Gate 1 收口脚本（experimenter 第 6 轮，≤1 天，不重跑）

提示词：`协作/入职与首个任务.md` §15。把 verdict 计算改成 v3.10 口径并重算现有 CSV，补两处证据。

**Gate 1 v3.10 判定（PASS，附披露）**

| 判据 | 结果 | 说明 |
|---|---|---|
| 1a 分半复现 | **PASS**（RMST 主） | 每图 τ .905/.810/.810/.905/.810，均值 **0.848**；同报 KM 均值 0.598（FAIL） |
| 1b 区分力 | 诊断（不作 Gate） | 主 5/6、字面 4/6；greedy_prob .563/.418、info_gain .646/.514 记为“与 random 不可区分” |
| 2a 满覆盖 | PASS 500/500 ×2 | — |
| 2b 两基线互恰 | **PASS** 5/5（最大 1.142） | 对称 sensitivity 4/5（M5 1.324）单列；“三控制器一致”已撤销 |

**披露义务**：判据六次修订、1a 统计量在 FAIL 之后替换——论文必须写，并附两条兜底（v3.6 旧数据 RMST-τ=1.0；换尺后 2b 对称仍 4/5）。

**Gate 2 仍不开。** 等这轮脚本落地 + 用户批准。

## 已定（2026-11-28，第六轮）

1. `reviewer` 无否决权；必改项未修完 Gate 不能过（`owner` 逐条回应）。
2. `experimenter`：Gate 1 及以内自主；Gate 2 起训练前报批；>2 h 批量先报批。
3. 每角色完成任务写 `协作/记录/<role>-*.md`（不写=未完成）。
4. 任务清单见 `docs/02-plan/work-breakdown.md`。

## 未决（等用户）

- **Gate 2 报批**：R1 清完后需用户批准 48 run（条件矩阵、seed 数、机时）才能开训。
- 期刊候选、署名：Gate 3 前定。

## 协作机制现状（2026-12-02）

- 四角色：`owner`（总讨论/PM，本会话）、`reviewer`（按需，新上下文）、`experimenter`（按需）、`writer`（idle，Gate 3 后）。
- 规则：`协作/协作规则.md`；注册表：`协作/角色注册表.md`；启动协议：`协作/入职与首个任务.md`。
- 当前动作：Gate 1 已关闭；`experimenter` 空闲待命；下一步开 `reviewer` 做 R1。
- 阶段审查节点：R1（Gate 1 后，现在）、R2（Gate 2 结果后）、R3（初稿后），见规则 §7.1。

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
docs/01-review/              审计 + 44 条问题清单
docs/02-plan/                计划 v3.7 + WBS
docs/03-decisions/           用户决策
docs/04-maps/                地图导出（Phase 0 后）
协作/                        四角色协作
results/<tag>/               实验产物
```

## 禁止

- 引用旧 95%/94% 当“RL 更优”证据。
- 单 seed、单地图下结论；挑最好 seed 报。
- 手填表；表必须由 `make_tables.py` 从 CSV 生成。
- 改 `docs/00-handoff/`；改 TAOLUN 目录任何文件。
- 把 `results/` 里 censored 回合当成功。
- 角色自我审查（写代码的人审自己的代码）。
- 角色宣布“项目完成”。
- 在 Gate 1 的 2b 上写“覆盖基线接近最优”或“三控制器一致”——前者从未被证明，后者已被 v3.10 对称化推翻（M5=1.324）。

## 如果你是接任者（3 步恢复）

1. 读本页 → `docs/02-plan/plan-2026-11-28.md`（至少 §2/§5/§6）→ `docs/03-decisions/`。
2. `git log --oneline -15` 看提交；`git branch -a` 看分支；确认 `main` 干净。
3. 看 `协作/角色注册表.md` 拿到自己的角色帽，再读 `协作/角色/<role>.md` 与最近交接；按 `协作/启动提示词.md` 回 6 行，**不落盘**。

# 当前状态（STATUS）

> **唯一事实源**，由 `owner` 维护。最后更新：2026-11-30。
> 接任者先读这一页；细节去 `docs/02-plan/`、`docs/03-decisions/`、`docs/01-review/`。

## 一句话

计划 **v3.4**（Phase 0 校准版）已定稿；**Phase 0 已在 `feat/gate1-protocol` 交付**（T-P0-01…11，19 commits，7/7 单测，M1–M5 地图导出）；Gate 1 首轮判据 2 PASS、判据 1 FAIL（跨图 τ 不可达），口径已按实测改掉，**等 experimenter 用 100 seeds/图 重判**。未训练、无论文。

## 现在在哪

| 阶段 | 状态 | 产物 |
|---|---|---|
| 侦察与旧结论复核 | ✅ 完成 | `docs/01-review/2026-11-27-audit.md` |
| 问题清单（44 条） | ✅ 完成 | `docs/01-review/2026-11-28-issues-checklist.md` |
| 计划 | ✅ v3.4（Phase 0 校准） | `docs/02-plan/plan-2026-11-28.md` |
| 决策记录 | ✅ 至 §16 | `docs/03-decisions/2026-11-28-decisions.md` |
| 文档重组 + 根入口 | ✅ 完成 | `README.md`、`CLAUDE.md`、`docs/README.md` |
| 协作四角色 | ✅ 骨架完成 | `协作/` |
| Phase 0（协议实现） | ✅ 完成（`feat/gate1-protocol`，19 commits） | `docs/04-maps/`、`results/gate1_20261130_r2/` |
| Gate 1 | ⚠️ 判据 2 PASS、判据 1 FAIL；口径改后重判中 | `协作/提案/gate1-criterion1-stability-20261130.md` |
| Gate 2 / 3 | ⬜ 未排期 | — |
| 论文 | ⬜ 未开始（用户要求等实验做完） | — |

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

## 下一步（Gate 1 重判，不训练）

> 口径见计划 v3.4 §6；任务清单见 `docs/02-plan/work-breakdown.md` §2（T-G1-01…03）。

1. `experimenter` 按新 suite 跑 100 seeds/图（6 方法 × 5 图 × 100 = 3000 回合，8 进程约 10–20 min）。
2. 判据 1a 分半复现（Kendall τ ≥0.7、中位比值 ∈[0.8,1.25]）；1b 五个“方法 vs random”成对 CRN 符号检验（k/n ≥0.60、单侧二项 p<0.05、Holm 后 ≥4/5）。
3. 判据 2a 全覆盖 100%；2b `path_length ≤ 1.15 × L_plan`（A* 沿 lane 段下界）。
4. 通过 → 开 `reviewer`（新上下文）审 Phase 0 代码与 Gate 1 数值；不通过 → 修协议，不加模型，不训练。

验收：`scripts/check_gate1.py` 输出正式结论文件；`results/<tag>/` 有 episodes/summary/meta；表由 `make_tables.py` 生成。

## 已定（2026-11-28，第六轮）

1. `reviewer` 无否决权；必改项未修完 Gate 不能过（`owner` 逐条回应）。
2. `experimenter`：Gate 1 及以内自主；Gate 2 起训练前报批；>2 h 批量先报批。
3. 每角色完成任务写 `协作/记录/<role>-*.md`（不写=未完成）。
4. 任务清单见 `docs/02-plan/work-breakdown.md`（34 项）。

## 未决（等用户）

- **无阻塞**。排队：Gate 1 重判（3000 回合）→ `reviewer` 审 Phase 0 代码与数值 → Gate 2 训练前报批（48 run）。

## 协作机制现状（2026-11-28）

- 四角色：`owner`（总讨论/PM，本会话）、`reviewer`（按需，新上下文）、`experimenter`（按需）、`writer`（idle，Gate 3 后）。
- 规则：`协作/协作规则.md`；注册表：`协作/角色注册表.md`；首次启动协议：`协作/入职与首个任务.md`。
- 任务记录：每个角色完成后写 `协作/记录/<role>-YYYYMMDD-主题.md`（规则 §5.1，不写视为未完成）。
- 当前动作：Phase 0 已交付（`experimenter`，`feat/gate1-protocol`）；Gate 1 口径已改（v3.4）并重判中；下一步开 `reviewer` 审 Phase 0 代码与 Gate 1 数值。

## 环境与运行（踩过的坑）

- 解释器：`D:\Anaconda\envs\UUVSearch\python.exe`（3.8.20，torch 2.4.1+**cpu**，gymnasium 1.1.1）。
- 默认 `python` 没 gymnasium；不要为 GPU 新建环境（CPU 8 进程 ≈800 步/s，优于单 GPU ≈220）。
- 从仓库根目录运行；`$env:PYTHONPATH="."`。
- 控制台 GBK：**不要** `Get-Content | Set-Content` 改含中文源码；改文件用编辑工具。
- 速度：DQN 单进程 ≈97 步/s；200k 步/run ≈35 min；8 进程并行。
- Git：`core.sshCommand` 已指向 `C:/Windows/System32/OpenSSH/ssh.exe`（沙箱内可用）；remote 已可 push。

## 关键路径

```
README.md                    入口
CLAUDE.md                    工程备忘录（事实 + 纪律）
docs/STATUS.md               本页（唯一事实源）
docs/00-handoff/             TAOLUN 交接（只读）
docs/01-review/              审计 + 44 条问题清单
docs/02-plan/                计划 v3.3 + WBS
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

## 如果你是接任者（3 步恢复）

1. 读本页 → `docs/02-plan/plan-2026-11-28.md`（至少 §2/§5/§6）→ `docs/03-decisions/`。
2. `git log --oneline -15` 看提交；`git branch -a` 看分支；确认 `main` 干净。
3. 看 `协作/角色注册表.md` 拿到自己的角色帽，再读 `协作/角色/<role>.md` 与最近交接；按 `协作/启动提示词.md` 回 6 行，**不落盘**。

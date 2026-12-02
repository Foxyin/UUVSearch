# Gate 判据台账（criteria ledger）

> 为什么单独一页：R1 抓到的最贵教训是“判据在拿到数据之后改了三版”。规则 §6.2 要求判据先冻结、后跑数据；本页是**冻结记录**，任何变更都必须新增一行并注明“旧尺子在新数据上的结果”。
>
> 维护者：`owner`。写入门槛：**冻结时间早于该 Gate 数据开始时间 ≥24 h**（§6.2）；不满足的轮次标 `⚠ 未冻结`，其结论不得进入论文。

## Gate 1（评估协议，不训练）

| 版本 | 冻结时间 | 判据原文（摘要） | 数据 tag | 结果 | 备注 |
|---|---|---|---|---|---|
| v3.3 | 2026-11-28 22:xx | 2b: `coverage_oracle TTF ≤ 1.3 × oracle_TTF` | — | 未跑 | 被证不可达（覆盖成本 ∝ 面积、oracle 成本 ∝ 线性） |
| v3.4 | 2026-11-30 23:44 | 1a 符号 ≥4/5；1b 删失记 +∞；2b `path ≤ 1.15×L_plan` | `gate1_100_20261130` | 1a PASS / 1b FAIL / 2a PASS / 2b FAIL | 1b 并列未处理；2b 分母是规划器自输出 |
| v3.5 | 2026-12-01 00:51 | 1b 剔并列 McNemar；2b `L_ach` 解析式；新增 coverage_greedy | `gate1_100b_20261201` | 1a PASS / 1b PASS / 2a PASS / 2b FAIL | `L_ach` 假设 7 格/步，实测 0.9–2.3 |
| v3.6 | 2026-12-02 20:54 | 2b 三控制器 `path@95%` 相互 ≤1.15× | `gate1_cov_20261202` | 1a PASS / 1b 6/6 / 2a PASS / 2b 5/5 | **R1 判“部分正当”**：2b 分母恒为 greedy；旧尺子在新数据上仍 FAIL |
| v3.7 | 2026-12-02 21:0x | （仅表述收口，无判据变更） | 同上 | — | 2b 只许写“相对一致性 ≤15%” |
| v3.8 | 2026-12-02 22:1x | 五项必改修完 + 重跑；1b 双口径；2b 加 CI；任一 sensitivity FAIL → overall=false | `gate1_r1fix_20261203` | 1a **0.60 FAIL** / 1b 主 5-6（字面 4/6）/ 2a PASS / 2b 点估计 PASS | 修复后重跑；F1–F3 待裁决 |
| v3.10 ⚠ | 2026-12-03 | 1a RMST 分半（主）/ KM 同报；1b 降诊断；2b 两基线互恰 | 同上（重算不重跑） | **PASS（附披露）** | 1a .848；2b 5/5；对称 sensitivity 4/5 |
| v3.11 ⚠ | 2026-12-03 | 1a′ 功效（MDE ≤20%×参照，**300** seeds/图）为 Gate；1a/1b 诊断；2b 对称 ≤1.15（先改强 greedy） | 同上（预注册，不重跑） | 1a′ 5/5；2b 对称 2/5 | 2b 前提错（把 ref 137 当成 greedy）+ 结构不可达 |
| **v3.12 ⚠** | 2026-12-03 00:0x | 1a′（300 seeds，5/5）+ 2a + **2b-i `greedy≤oracle` 5/5** + **2b-ii `min(o,g)≤ref` 5/5**；oracle–greedy ≤17%、ref 慢 5–32% 只披露 | `gate1_r1fix_20261203`（现算） | 待 v38 重算 | **最终口径**；第 8 次修订；冻结前 R1c 审构念效度 |

**⚠ = 冻结晚于数据（R1c-M1）。** v3.10/v3.11/v3.12 均在 `results/gate1_r1fix_20261203/` 产出之后定稿，属“只重判不重跑”。按规则 §6.2b 例外处理：Gate 1 结论定性为 **post-hoc protocol validation**，不得表述为“预注册通过”；论文用 §9.1-6/7/8 三句披露。Gate 2 不适用此例外。

## Gate 2（训练矩阵）

**已冻结：2026-12-03 01:08（HKT，commit 6e79c07）**，见 `docs/02-plan/gate2-analysis-plan.md`。矩阵 **80 run**（C0/C0c/C1/C2/C3/C3c 各 10 + C4 20；5 训练 seed），每 run 200k 步，主指标 CRN 配对 ΔTTF + 符号检验/Wilcoxon，6 对 + Holm，|Δ|≥20% 与每图 MDE 取更严者，评估 300 seeds/图（1000–1299）。**最早开训 2026-12-04 01:08**；冻结后改动 = 重跑 Gate 1 + 新 decisions。

## 记录格式（复制用）

```
| vX.Y | YYYY-MM-DD HH:MM | <判据逐条> | results/<tag> | 1a ?/1b ?/2a ?/2b ? | <备注> |
```

## 溯源字段定义（2026-12-03，对所有 verdict / summary 生效）

| 字段 | 含义 | 唯一来源 | 禁止 |
|---|---|---|---|
| criteria_commit | 生成该 verdict 时的 HEAD（工作区脏则加 -dirty） | check_gate1._provenance() 自动取 | 手填 |
| data_commit | **跑数时**的 HEAD（数据与代码的对应关系） | 
esults/<tag>/meta.json 的 git_commit（兼容 commit） | 用“收口 commit”冒充；事后补写 |
| data_commit_source | 上面那个值取自 meta 的哪个键 | 自动 | — |
| git_dirty | 生成时工作区是否有未提交改动 | 自动 | — |

规则：**文档里不硬编码 commit hash**，只写“见 meta.json:git_commit”或指向本表；硬编码必然过期（2026-12-03 的 check_gate1.py docstring 就出现过 data_commit = c5ca613 的过期值，实测为 bbc60c）。

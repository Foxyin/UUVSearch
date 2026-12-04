# 记录 · owner · 2026-12-05 · 论文骨架与图件口径

## 1. 任务与对象
- 对象：experimenter 的图件交付（T-FIG-01）、临时资料对话的材料产出、writer 入职；产出 `paper/outline.md`。
- 用户原话（m03217）：「他做完了，你看看他的产出……然后输出一下接下来任务。检查完然后写这个吧：（章节结构 + claim 映射 + 图表清单 + 披露清单 paper/outline.md），你写的这个骨架要不要让审查看一眼」。

## 2. 做了什么
- 核图：读 `paper/figures/manifest.json` 结构与 `paper/figures/fig4_forest.png`、`fig6_f1_vs_c0.png`；比对 fig4 的 Δ 与 Gate 2 复算值（0/11.5/20/56/139）。
- 定三项口径（fig6 匹配 3 seed、fig4 删失注记、P5 进附录 Fig A1），写入 decisions §34.1。
- 写 `paper/outline.md`（6.8 KB）：一句话主张、C1–C3、8 章字数预算、claim→evidence 映射与禁写句、7 图 6 表清单、十条披露、写作顺序、未定项。
- 修 git：`.tmp/owner-wt` worktree 损坏导致 docs 提交落到 `feat/gate1-protocol`；`git worktree prune` + `switch main` + `cherry-pick` 收回，outline 从被忽略目录复制回 `paper/`。

## 3. 证据
- `paper/figures/manifest.json`（7 图，来源 CSV/JSON + 行数断言）。
- fig4：M1 0 / M2 11.5 / M3 20 / M4 56 / M5 139；M5 删失注记在图内右下。
- `git log --oneline`：main 收到材料与图件两个 cherry-pick；`feat/gate1-protocol` 回退到图片提交。

## 4. 结论
- 图件可用，一处必修（fig4 三条虚线无图例），一处待补（P5 附录图）。
- 骨架可交结构预审；预审只审叙事与 claim 强度，不审数字。

## 5. 卡点
- `.tmp/owner-wt` 是坏 worktree，不能再用；后续文档提交必须在仓库根执行并先 `git rev-parse --show-toplevel`。
- 课程材料 docx 有版权风险，不入库（已加 `.gitignore`）。

## 6. 机制反馈
- 「记录」规则对 experimenter 本轮未生效：图件轮没有记录文件，说明 brief 里“写记录”的措辞不够硬，或角色把“产物”理解成代码与图。建议在 brief 模板里把记录列为交付物第 1 项。
- 共享工作区里做 owner 文档提交，风险高于收益；owner 应固定用 `git -C <repo> switch main` 后在主仓库根操作。

## 7. 下一步
- reviewer 结构预审 outline（1 页）→ writer 写 Method/Protocol/Results。
- experimenter 修 fig4 图例 + 补 Fig A1 + 补本轮记录。

# writer 记录 — 2026-12-05 水下文献接入（R16）

## 触发

owner 指令 m01967：把已核实 DOI 的 `paper/refs_underwater.bib`（20 条，键名固定）合并进 `paper/latex/references.bib`；按给定映射在 §2 / §3.2 / §8.2 插入 `\cite`；§2.3 末尾与 §8.2 各加一句 Li et al. (2024) 非复现声明；删 `02_related.tex` 的 `uw-drl-search` / `uw-coverage` 注释占位；更新 draft 与 `15_p1p2_log.md`；重编译报页数与新增引用数。硬约束：不引入 owner 未给文献、不改结果值、不改 K 标签、不改既有主张、不新增文献不支撑的断言。

## 做了什么

- **bib 合并**：`paper/latex/references.bib` 追加 `paper/refs_underwater.bib` 20 条（键名不变；总 34 条，原有 14 条未动，`paper/refs.bib` 未动）。
- **§2 引用**（每条 ≤2 句、挂具体主张后）：
  - §2.1 最优搜索与信念：tan2026（综述分类 sensing/perception/autonomous search）、yan2023（多目标任务规划）。
  - §2.2 覆盖规划：yordanova2020（按声呐足迹调 track spacing）、kim2025（洋流下自适应覆盖）、mu2025（多 AUV + 洋流/声呐性能）、cai2022（多机器人海上搜救覆盖）、shi2020（AUV 测深数据驱动间歇在线覆盖）、panda2020（AUV 路径规划综述）。
  - §2.3 学习型搜索：cao2019（单 AUV 目标搜索 DRL）、li2021map（实时感知图搜索）、liu2020（多 AUV 协同搜索学习）、cai2023（多 AUV 搜救任务分配）、wang2022（SAC 路径规划/博弈训练）、wang2023（状态超采样 SAC 多 AUV 追捕）、hadi2022（自适应路径规划与控制）、liu2024（USV 搜救 POS-DQN）、xing2023（USV 强化学习全覆盖）；liu2020/li2024multi 的协同背景与 Li 句衔接。
  - §2 gap 段（映射称“§2.4 空白与定位”，稿件中为 §2 末尾未编号段）：qiao2026（侧扫声呐性能综述）、sethuraman2024（“扫哪一侧”主动感知）。
  - §3.2：同一对文献支撑“侧扫声呐的检测依赖距离与扫描侧”的建模取舍，并明确本文圆形 FOV 不建模方位依赖。
  - §8.2：Li et al. (2024) 非复现句 + `\cite{li2024multi}`。
- **必加句**：§2.3 末尾（`02_related.tex:15`）与 §8.2 末尾（`08_discussion.tex:18`）各一处，保留 “is not a reproduction of that work”，两处均带 `\cite{li2024multi}`。
- **删占位**：`02_related.tex` 旧 16–20 行 `% TODO` + uw 两键整块删除；全文无保留 cite 键。
- **同步**：`paper/draft/02_related.md`（全部引用改 `[[CIT:...]]` + Li 句）、`03_method.md:9`、`08_discussion.md:11`。
- **记账**：`paper/draft/15_p1p2_log.md` 增 §G（bib/占位/20 条映射/编译计数）；`paper/latex/BUILD.md` 更新 26 页、34 条、引文说明与未决项重排。

## 验证

- 编译：`latexmk -g -pdf -interaction=nonstopmode main.tex`（PATH 前置 TeX Live tlperl）→ exit 0；`main.pdf` **26 页**、689,417 B；`^! `=0、`LaTeX Warning:`=0、Overfull=0、Underfull=51、`undefined`=0。
- 引用：34 条全部被 `\cite`；新增 20 条全部出现（li2024multi / qiao2026 / sethuraman2024 各 2 次，其余 1 次）；PDF 中 "Li et al. (2024)" 2 处、无 `??`、无裸占位符。
- 数值与标签：未改任何结果表/图数值，未改 K 标签；新增文字均为归属/建模取舍句，无新结论。

## 机制反馈

- 有用：owner 直接给“键→节”映射 + 每条文献的用途，省掉了在 20 条文献里猜归属的工作量；“最多两句、挂具体主张后”的约束有效防止了堆砌。
- 碍事：映射里写的“§2.4 空白与定位”与稿件实际编号（§2.4 是 Evaluation rigor，gap 段未编号）不一致，只能按语义把 qiao2026/sethuraman2024 放进 gap 段并在 log 注明；建议以后映射用段落标题而非编号。
- 缺：bib 合并后没有自动“新键全部被引”的检查脚本；本轮临时写 `.tmp/citecheck.py` 才确认 20 条全被引、无未定义 cite。建议把该检查加进 BUILD 流程。

## 产物

- 修改：`paper/latex/references.bib`、`paper/latex/sections/{02_related,03_method,08_discussion}.tex`、`paper/draft/{02_related,03_method,08_discussion}.md`、`paper/draft/15_p1p2_log.md`、`paper/latex/BUILD.md`、`paper/latex/main.pdf`。
- 记录：本文件；索引见 `协作/记录/README.md` 第 61 行。

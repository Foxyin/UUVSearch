# 未获取 / 付费清单 — UUVSearch 水下搜索方向

> 只列"确实拿不到"的 6 篇。**不绕付费墙**：给 DOI 与直达链接，请用机构账号下载后放进 `papers/`。
> 已获取 20 篇均为开放获取（OA），无需你操作。

## 一、OA 但被出版商反爬拦住（4 篇）

| 编号 | 文献 | 链接 | 拦截表现 |
|---|---|---|---|
| A2 | Cai C. et al. 2022. A prior information-based coverage path planner for underwater search and rescue using AUV with side-scan sonar. *IET Radar Sonar Navig.* 16(7):1225–1239. | https://doi.org/10.1049/rsn2.12256 | Wiley/Cloudflare 403（正文页 `doi/full` 可读，PDF 需浏览器） |
| A3 | Yu L. et al. 2020. Bayesian-Based Search Decision Framework and Search Strategy Analysis in Probabilistic Search. *Scientific Programming* 2020:8865381. | https://doi.org/10.1155/2020/8865381 | Hindawi→Wiley，403；浏览器打开后点 "PDF" 即可 |
| B1 | Galceran E., Carreras M. 2013. A survey on coverage path planning for robotics. *Robot. Auton. Syst.* 61(12):1258–1276. | https://doi.org/10.1016/j.robot.2013.09.004 | Elsevier 付费；作者仓库 `dugi-doc.udg.edu` 本机连不上（超时）。**必引起点，建议优先补** |
| E3 | Yang D. et al. 2025. UP-Bench: A Benchmark for Underwater Path Planning Algorithms. *Proc. ACM SIGKDD 2025*, 5854–5865. | https://doi.org/10.1145/3711896.3737424 · 代码 https://github.com/IoET-y/UP-bench | ACM DL Cloudflare 403 |

**A2 的价值提示**：这是目前唯一"先验信息 + 侧扫声呐 + 非均匀检测能力"的 SAR 覆盖规划器（SAR-A*），与你 §2 的覆盖基线、§3 的 Pd 非均匀性直接对应，建议最优先补。

**A2 可点开的链接（三选一，浏览器里点）**：
- 直达 PDF：<https://ietresearch.onlinelibrary.wiley.com/doi/pdfdirect/10.1049/rsn2.12256>
- 正文页（页内有 PDF 按钮）：<https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/rsn2.12256>
- DOI 跳转：<https://doi.org/10.1049/rsn2.12256>

后四个（A3/B1/E3/A5/B6）同样用 DOI 链接即可；A2 下完告诉我，我立刻做 `pdfinfo` + 首页 DOI 校验并改名入 `papers/`。

## 二、闭源付费（2 篇）

| 编号 | 文献 | 来源 | 链接 |
|---|---|---|---|
| A5 | Yordanova V., Gatsios K. 2019. Coverage Path Planning for Mine Countermeasures: Adapting Track Orientation. *Proc. MTS/IEEE OCEANS 2019*, 1–7. | IEEE Xplore | https://doi.org/10.1109/OCEANSE.2019.8867065 |
| B6 | Paull L. et al. 2012. Sensor-Driven Online Coverage Planning for AUVs. *IEEE/ASME Trans. Mechatron.* 18(6):1827–1838. | IEEE Xplore | https://doi.org/10.1109/TMECH.2012.2213607 |

## 三、已有但同样未获取（历史遗留，非本轮）

| 文献 | 说明 |
|---|---|
| Welling D. M., Edwards D. B. 2005. Multiple Autonomous Underwater Crawler Control for Mine Reacquisition. *ASME IMECE 2005*, 257–262. | ASME 付费，DOI 10.1115/IMECE2005-81716 |
| Psaraftis H. N., Perakis A. N. 1984. A Sequential Hypothesis Testing, Optimal Stopping Problem in Underwater Acoustic Detection. *JASA* 75(3):859–865. | OA（Deep Blue 仓库）但 Cloudflare 拦；DOI 10.1121/1.390569 |

## 下载后的落位

放进 `searches/uuvsearch-underwater-search/papers/`，命名沿用现有规则：`A2_Cai-2022-<短标题>.pdf`。下完告诉我，我会做 `pdfinfo` + 首页 DOI 校验并补进 `candidates.md` 与索引。

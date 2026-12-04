# Provenance note: internal tags removed from the manuscript

This note keeps the audit trail that was removed from the manuscript prose during the owner-ruling revision (decisions §40). Nothing here is part of the paper. The manuscript now cites reader-facing artifacts only; this file records each removed internal tag, the sentence it appeared in, and where its information lives now.

## 1. Reader-facing artifacts that replaced the internal references

| Manuscript citation | Artifact |
|---|---|
| Table 3 | `paper/tables/T3_results.md` (per-map results) |
| Table 4 | `paper/tables/T4_comparisons.md` (pooled comparisons) |
| Table A2 | `docs/02-plan/gates.md` (Gate 1 criteria ledger) |
| Fig. 3 | `paper/figures/fig3_trajectories.pdf` (illustrative single-seed trajectories) |
| Fig. 4 | `paper/figures/fig4_forest.pdf` (P1/P2 forest plot) |
| Fig. 5 | `paper/figures/fig5_failure_modes.pdf` (failure-mode composition) |
| Fig. 6 | `paper/figures/fig6_f1_vs_c0.pdf` (C0 versus F1) |
| Fig. 7 | `paper/figures/fig7_mde.pdf` (MDE versus the 20 percent margin) |
| Fig. A1 | `paper/figures/figA1_p5_energy.pdf` (P5/M5 censoring artifact) |
| Fig. A2 | `paper/figures/figA2_e1_progress.pdf` (E1 training progress) |

## 2. Removed tags, sentence by sentence

| # | Location (at 13_consistency) | Original sentence fragment | Disposition |
|---|---|---|---|
| 1 | 05_results.md:3 | "Source tags are used throughout: Table 3 and Table 4 are the generated tables in `paper/tables/` (Table 3 per map, Table 4 pooled); `boundary.csv`, `failure_modes.csv`, and `cases_v2.csv` are files in `results/gate3_20261204/`." | Paragraph replaced; numbers now point to Tables 3/4 and Figs. 4/5; the file mapping is the table above. |
| 2 | 05_results.md:19 | "for P2 they are 0.00, 0.66, 1.08, 1.79, and 15.70 (boundary.csv)" | `boundary.csv` -> Table 3. |
| 3 | 05_results.md:19 | "the ratio is not an artifact of a near-zero denominator (Table 3, boundary.csv)" | `boundary.csv` -> Table 3. |
| 4 | 05_results.md:19 | "even though both confidence intervals exclude zero (boundary.csv)" | `boundary.csv` -> Table 3. |
| 5 | 05_results.md:21 | "is not a matched ratio of mean finding times (boundary.csv; Table 3)" | `boundary.csv` -> Table 3. |
| 6 | 05_results.md:21 | "and 68.6 percent censoring (boundary.csv; Table 3)" | `boundary.csv` -> Table 3. |
| 7 | 05_results.md:23 | "the largest absolute value being -4.0 steps on M5 (boundary.csv)" | `boundary.csv` -> Table 3. |
| 8 | 05_results.md:23 | "that the tight budget speeds finding (boundary.csv; Appendix Fig. A1)" | `boundary.csv` -> Table 3; "Appendix Fig. A1" -> "Fig. A1". |
| 9 | 05_results.md:27 | Four parentheticals `(failure_modes.csv)`, `(failure_modes.csv; Table 3)`, `(failure_modes.csv)`, `(failure_modes.csv; Fig. 5)` | All -> Fig. 5 (and Table 3 where paired). |
| 10 | 05_results.md:29 | Three parentheticals `(cases_v2.csv)` | First two -> Fig. 3; third deleted, the sentence itself states the selection rule. |
| 11 | 05_results.md:35-39 | Claim-check artifacts "Table 3, boundary.csv" and "failure_modes.csv; Table 3" | -> "Table 3" and "Fig. 5; Table 3". |
| 12 | 06_exploratory.md:7 | "(Fig. A2; manifest `figA2`)" | `manifest` tag removed; Fig. A2 kept. |
| 13 | 06_exploratory.md:9 | "(Fig. A2; manifest `figA2`)" and "(manifest `figA2`)" | Same. |
| 14 | 06_exploratory.md:15 | "and -7.0 steps for SAC (decisions 31)" | `decisions 31` removed; E2 numbers stay in the body, provenance is the Gate 2b preregistration and result files. |
| 15 | 06_exploratory.md:17 | "only the paired one is reported here (decisions 31)" | Tag removed. |
| 16 | 06_exploratory.md:25 | "(Fig. A2; manifest `figA2`)" | Same as 12. |
| 17 | 06_exploratory.md:26 | "does not close the held-out M4 gap in this design (decisions 31)" | -> "(Section 6.2)". |
| 18 | 07_f1.md:7 | "(Fig. 1; manifest `fig1`)" | `manifest` tag removed; Fig. 1 kept. |
| 19 | 07_f1.md:7 | "(F1 preregistration, observation and reward specification)" | Tag removed; design sentence itself remains. |
| 20 | 07_f1.md:9 | "collision handling are unchanged (F1 preregistration)" | Tag removed. |
| 21 | 07_f1.md:11 | "(F1 preregistration, criteria)" and "(decisions 32)" | Tags removed; freeze/freeze-to-launch sentence remains. |
| 22 | 07_f1.md:15 | "the all-three rule fails the block (F1 preregistration; f1_summary.json)" | Tags removed; `f1_summary.json` is the source for Table 5 (now a figure/body statement only). |
| 23 | 07_f1.md:17 | "and SAC moves from 0.84 to 0.583 (Fig. 6; decisions 33)" | `decisions 33` removed; Fig. 6 kept. |
| 24 | 07_f1.md:25-27 | "(Fig. 6; decisions 33)" twice | `decisions 33` removed; Fig. 6 kept. |
| 25 | 03_method.md:35-39 | "## Change log (round 2)" with three `decisions 36.2-*` items | Block deleted; the three facts are design disclosures already in the body (obstacle patch privilege, steep/clustered tiers defined but unused, no sonar-limited variant). See 14_revision_log.md, row R10. |
| 26 | 04_protocol.md:37-40 | "## Change log (round 2)" with two `decisions 36.2-*` items | Block deleted; both facts are in the body (online lawnmower accumulates within the episode; P5 varies detection and budget jointly). See 14_revision_log.md, row R10. |
| 27 | 08_discussion.md:51-54 | "## Change log (round 2)" with two bullets | Block deleted; both facts are in the body (online lawnmower memory wording; nine revisions/eight criterion changes). See 14_revision_log.md, row R10. |
| 28 | 11_appendix_b_ledger.md:14 | v3.11 note "same as v3.8 (preregistered, no rerun)" | -> "same as v3.8 (analysis plan documented before recomputation; data already collected (⚠), no rerun)"; the ⚠ now agrees with the note. |

## 3. Tags deliberately kept

`preregistration` remains as an ordinary word where it states a fact ("the preregistration was frozen before training", "appears in no preregistration"); no file path, decision number, or manifest key remains in the manuscript prose. Placeholders `[[CIT:...]]`, `[[CIT-TODO:...]]`, `[[AUTHORS]]`, `[[AFFILIATIONS]]`, `[[CORRESPONDING-AUTHOR]]`, `[[JOURNAL]]`, and `[[EDITOR]]` are submission-time placeholders and were not touched.

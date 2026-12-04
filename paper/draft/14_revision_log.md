# 14 Revision log — owner ruling on `13_consistency.md`

**Baseline.** `13_consistency.md` was produced at main `b4091a3`; this revision was applied on main `0140154`. Files: the 12 manuscript files `00_frontmatter.md`–`11_appendix_b_ledger.md`, plus `paper/outline.md` (owned by owner; synced because the ruling requires it). `12_cover_letter.md` is submission correspondence and was not touched. No result value was changed and no new number was introduced; the manuscript diff is prose only (12 drafts plus `paper/outline.md` = 13 files, 99 insertions, 115 deletions; with the record index row the working tree is 14 files, 100 insertions, 115 deletions), plus the untracked `13a_provenance.md` and this file.

**Reading the rows.** "file:line" is the line in the `13_consistency.md` report (pre-revision); in-place replacements keep their line unless noted. Each row maps to one of the 14 rows of `13_consistency.md` §1 (13C-1 … 13C-14). Rows marked *retained* are deliberate non-changes.

## 1. Change rows

| # | 13C row | file:line | 原文 (as reported) | 新文 | 依据 |
|---|---|---|---|---|---|
| R1.1 | 13C-1 | 01_intro.md:3 | "but are slower on held-out maps" | "but on the four held-out maps DQN is slower on all four and SAC on three of them (its M2 difference is indistinguishable)" | 05:11 P2 M2 = 0.66× threshold; decisions §40.1 |
| R1.2 | 13C-1 | 01_intro.md:17 | held-out sentence without map split | "on the held-out maps DQN is slower on M2-M5 and SAC on M3-M5 (its M2 difference is indistinguishable)" | same; P2 M2 indistinguishable |
| R1.3 | 13C-1 | 09_conclusion.md:5 | "on held-out maps they are slower" | "on the four held-out maps DQN is slower on all four and SAC on three of them, with the SAC difference on M2 indistinguishable" | same; owner ruling §40.1 |
| R2.1 | 13C-2 | 05_results.md:3 | "7,500 paired episodes per pooled comparison" | "7,500 paired episodes unless noted (P5 uses 15,000)" | Table 4 P5 n = 15,000; §40.1 |
| R3.1 | 13C-3 | 01_intro.md:17 | "(C0) … (C1 and C2) … (C3)" | sentence "The findings are labelled K0–K3b; experimental conditions are labelled C0–C4 and are cited with their tier suffix." + "(K0) … (K1 and K2) … (K3), with K3a the observed failure profile and K3b the interpretation" | §40.1; collision with condition labels |
| R3.2 | 13C-3 | 09_conclusion.md:9 | "The claims are … (C0) … (C1) … (C2) … (C3a) … (C3b)" | same list with K0, K1, K2, K3a, K3b | §40.1 |
| R3.3 | 13C-3 | claim checks of 00, 02, 03, 04, 05, 07, 08, 10, 11 | "Supports C0 to C3", "C0/C1+C2/C3", "C1 only definitionally", "C3a/C3b", etc. | K labels throughout; every claim-check line kept at five | §40.1; condition labels untouched |
| R3.4 | 13C-3 | paper/outline.md | claim labels C0–C3b in §0, claim list, section table, §2 map | K0–K3b | §40.2; outline sync required |
| R3.5 | 13C-3 | 01:17, 02:21, 03:21, 04:27, 09:9, 10:30 and all claim checks | label collision | script counts: 01 C=5/K=14, 02 C=0/K=9, 03 C=2/K=5, 04 C=19/K=7, 05 C=11/K=4, 06 C=2/K=0, 07 C=11/K=3, 08 C=0/K=5, 09 C=0/K=10, 10 C=0/K=5, 11 C=1/K=1, 00 C=0/K=2; all remaining C occurrences are conditions (C0–C4, C0c, C3c) | verification: no condition was relabelled |
| R4.1 | 13C-4 | 01_intro.md:3 | "does not help: it reduces success on the held-out maps" | "does not help: it reduces success on M4 and on the M5 arms that degrade" | decisions §33: F1b improves M2/M3 descriptively; M5 close to C0; §40.1 |
| R4.2 | 13C-4 | 07_f1.md:19 | "on the held-out maps it made the result worse rather than better" | "on M4 and on the M5 arms that degrade it made the result worse rather than better" | same; pattern named as hypothesis not mechanism |
| R4.3 | 13C-4 | 09_conclusion.md:7 | "on held-out maps it made success worse and censoring higher" | "on M4 and on the M5 arms that degrade it made success worse and censoring higher" | same |
| R4.4 | 13C-4 | 07_f1.md:19 | "The most direct repair therefore did not work" | retained verbatim | ruling requires keeping the sentence |
| R5.1 | 13C-5 | 04_protocol.md:13 | "a blind lane follower, without coverage feedback, supplies the independent reference" | "a blind lane follower, denoted coverage_reference (the blind reference), without coverage feedback supplies the independent reference" | §40.2: one name, alias once |
| R5.2 | 13C-5 | 04_protocol.md:33 | "the two full-information controllers and the blind reference" | "the two full-information controllers and coverage_reference" | same |
| R5.3 | 13C-5 | 04_protocol.md:35 | "coverage_ref" | "coverage_reference" (two occurrences) | alias removed |
| R5.4 | 13C-5 | 08_discussion.md:11, :31 | "coverage_ref"/"a blind reference" | "coverage_reference" | same |
| R6.1 | 13C-6 | 04_protocol.md:29 | "C4 uses pd_max 0.7 without false alarms at the tight and loose budgets." | "…; we write the tight-budget run as C4_1.5 and the loose-budget run as C4_4.0." | §40.2 |
| R6.2 | 13C-6 | 11_appendix_b_ledger.md:17 | (no glossary) | glossary sentence: "The budget-tier suffixes C4_1.5 and C4_4.0 denote the tight and loose budget runs of C4 used by P5." | §40.2 |
| R7.1 | 13C-7 | 11_appendix_b_ledger.md:17 | (no glossary) | added glossary paragraph defining 1a, 1b, 2a, 2b, 1a-prime, RMST, oracle_TTF, L_plan, L_ach (plus C4 suffix sentence) | §40.2 |
| R7.2 | 13C-7 | 11_appendix_b_ledger.md:14 | v3.11 note "same as v3.8 (preregistered, no rerun)" | "same as v3.8 (analysis plan documented before recomputation; data already collected (⚠), no rerun)" | ⚠ must agree with the note; §40.2 |
| R7.3 | 13C-7 | 11_appendix_b_ledger.md:15 | "oracle to greedy at most 17 percent and reference slowdown 5 to 32 percent" | "oracle to greedy difference at most 17 percent (criterion, not observation; observed 14.18 percent) and reference slowdown 9.09 to 32.37 percent disclosed only" | observed values in 04:35; §40.2 |
| R8.1 | 13C-8 | 04_protocol.md:3 | "Table 1 (simulator parameters) and Table 2 (map statistics)" | "Table T1 … Table T2" | T1/T2 supplied by experimenter as `paper/tables/T1_simulator.md`, `T2_maps.md`; files pending merge; §40.2/§40.3 |
| R8.2 | 13C-8 | 04_protocol.md:7 | "Table 2" | "Table T2" | same |
| R9.1 | 13C-9 | 05_results.md:13 | "(Table 4)" | "(Table 4, whose caption defines the pooling rule; Fig. 4)" | Fig. 4 now cited in §5.1 per §40.2 |
| R9.2 | 13C-9 | 04_protocol.md:23 | MDE sentence without figure | added "(Fig. 7)" | Fig. 7 now cited in §4.3 per §40.2 |
| R9.3 | 13C-9 | paper/outline.md | Table 5/Table 6 rows in Fig./Table list | rows deleted; the drafts never cited Table 5 or Table 6 | §40.2: delete references |
| R9.4 | 13C-9 | paper/outline.md | Fig. 4/Fig. 7 listed without placement | Fig. 4 marked §5.1, Fig. 7 marked §4.3 | §40.2 |
| R10.1 | 13C-10 | 05_results.md:3 and parentheticals at :19, :21, :23, :27, :35-39 | "Source tags are used throughout … `boundary.csv`, `failure_modes.csv`, `cases_v2.csv` are files in `results/gate3_20261204/`", plus CSV filenames | source paragraph and all CSV filenames replaced by Table 3 / Fig. 3 / Fig. 5 citations; provenance recorded in `13a_provenance.md` §2 (rows 1-11) | §40.2: internal tags out of prose |
| R10.2 | 13C-10 | 06_exploratory.md:7, :9, :25 | "manifest `figA2`" (four occurrences) | removed; Fig. A2 kept | same, `13a_provenance.md` rows 12-13, 16 |
| R10.3 | 13C-10 | 06_exploratory.md:15, :17, :26 | "decisions 31" (three occurrences) | removed; :26 becomes "(Section 6.2)" | `13a_provenance.md` rows 14-15, 17 |
| R10.4 | 13C-10 | 07_f1.md:7, :9, :11, :15, :17, :25-27 | "manifest `fig1`", "F1 preregistration" (×3), "f1_summary.json", "decisions 32/33" | removed; Fig. 1 and Fig. 6 citations kept | `13a_provenance.md` rows 18-24 |
| R10.5 | 13C-10 | 03_method.md:35, 04_protocol.md:37, 08_discussion.md:51 | "## Change log (round 2)" blocks with `decisions 36.2-*` / decisions bullets | blocks deleted; the disclosed facts remain in the body (obstacle-patch privilege and unused detection tiers in §3; online-lawnmower memory and P5 joint variation in §4; nine-revision count in §8) | `13a_provenance.md` rows 25-27; 14 rows R10.6 |
| R10.6 | 13C-10 | new file | — | created `paper/draft/13a_provenance.md`: §1 artifact map, §2 28 removed-tag rows (sentence → disposition), §3 kept items | §40.2 |
| R11.1 | 13C-11 | 01_intro.md:7 | "the sonar misses targets and reports false contacts" | "the sonar can miss targets, and in C3 it also reports false contacts" | 04:27: Pfa = 0 for C1/C2 |
| R12.1 | 13C-12 | 08_discussion.md:7 | "nine recorded revisions (v3.3–v3.12)" without ledger note | "nine recorded revisions (v3.3–v3.12; the ledger has no v3.9 row)" | §40.2; ledger has nine rows |
| R12.2 | 13C-12 | 08_discussion.md:7, outline:88, :92 | "eight revisions"/"8 版" | "nine recorded revisions"; "nine-revision count with eight criterion changes"; outline: "9 版（v3.3–v3.12，其中 8 版改了判据、v3.7 仅措辞）" | same; v3.7 wording-only fact kept |
| R12.3 | 13C-12 | 04:35, 08:54, 11:24 | already "nine recorded revisions … eight changed a criterion" | retained | internally consistent; no change |
| R13.1 | 13C-13 | 07_f1.md:25 | claim 1 added "energy exhaustion", not stated in §7.2 | "F1 failures on M4 and M5 are consistent with the energy-dominated failure profile of Section 5.3, with success halved and censoring more than doubled on M4 and the M5 arms in the same low-success, high-censoring regime (Fig. 6)." | §40.4: claim text now matches §7.2 |
| R13.2 | 13C-13 | 03_method.md:35 | claim 3 "Supports C2 in part: the detection tiers … are the conditions under which the cross-map comparison is made" | "Supports K2 only definitionally: the maps, budget tiers, and detection tiers implemented here are the conditions varied across the five-map comparison and the degradation analyses; this section contains no cross-map outcome." | claim-evidence alignment |
| R13.3 | 13C-13 | 05_results.md:13 | "P3 to P5 are indistinguishable under the same rule, as is P6" | "P3 to P5 … as is the exploratory P6 comparison (Table 4)" | P6 is exploratory; §40.4 |
| R13.4 | 13C-13 | 05_results.md:27 | "reaches 0.741 … (0.686 …, 0.807 …)" (largest value outside the verb) | "A is nonzero in 80 of 85 rows and reaches 74.1 percent for C0/DQN on M5 (68.6 percent for C0/SAC, 80.7 percent for C4_1.5/DQN)" | verb now governs the largest value |
| R14.1 | 13C-14 | 05_results.md:11 | "139.0 steps" | "139 steps" | one convention per item |
| R14.2 | 13C-14 | 05_results.md:27 | 0.741/0.686/0.807; 0.24/0.097/0.126 | 74.1/68.6/80.7 percent; 24/9.7/12.6 percent | same |
| R14.3 | 13C-14 | 06_exploratory.md, 07_f1.md:9, 08_discussion.md:15, :39, outline:82, :94 | "200k", "20k", "60k", "100k", "40k", "180k" | "200,000", "20,000", "60,000", "100,000", "40,000", "180,000" | same |
| R14.4 | 13C-14 | 05_results.md:3, Table 4 header, outline | "7500"/"7,500" mixed | "7,500" | same |
| R14.5 | 13C-14 | 05_results.md:7, :21 | "coverage-greedy" | "coverage_greedy" | same |
| R14.6 | 13C-14 | 04_protocol.md:3, 08_discussion.md:7 | "Appendix Table A2" | "Table A2" | owner §40.2 (supersedes the report's suggestion to keep "Appendix Table A2"); one convention |
| R14.7 | 13C-14 | 01_intro.md:15, 04:3, 06:3, 06:7, 08:11 | mixed number/term forms | normalized in place (no value changed) | same |

## 2. Retained, deviations, and open items

- **Retained:** "The most direct repair therefore did not work" (07:19); placeholder inventory untouched (`[[CIT:...]]` ×16, `[[CIT-TODO:...]]` ×2, author/journal placeholders, no `[[TODO:...]]`); `12_cover_letter.md` untouched; `13_consistency.md` kept as the read-only report it is.
- **Deviations from the report's suggestions:** (a) Table 5/6 were not cited in the manuscript, so the fix was to delete them from `paper/outline.md` rather than add citations (owner §40.2); (b) `Appendix Table A2` was not kept as the report suggested; the owner ruling requires `Table A2`, so all occurrences use `Table A2`; (c) Table 1/2 are now `Table T1`/`Table T2` and their `.md` files will be delivered by the experimenter, not generated by the writer; (d) the label rename goes beyond the three files named by the report: it was applied to every claim reference in 00-11 and the outline, while condition labels were left untouched.
- **Open items:** `paper/tables/T1_simulator.md` and `T2_maps.md` are on `feat/gate1-protocol` and not yet merged to main; the manuscript cites `Table T1`/`T2` and will resolve once they land. The 16 `[[CIT:...]]` and 2 `[[CIT-TODO:...]]` placeholders remain for the style pass. `13a_provenance.md` and this log are untracked; no commit was made by the writer.

## 3. Verification evidence

- **Condition-label preservation:** script count over `paper/draft/00-11` after the change (C occurrences → K occurrences): 00 0→2, 01 5→14, 02 0→9, 03 2→5, 04 22→7, 05 13→4, 06 2→0, 07 11→3, 08 0→5, 09 0→10, 10 0→5, 11 3→1. Every remaining C occurrence was listed and inspected: all are condition tokens (`C0`, `C0c`, `C1`, `C2`, `C3`, `C3c`, `C4`, `C4_1.5`, `C4_4.0`, or the new "C0–C4" definition sentence), plus the three `F1-C1/C2/C3` criterion sub-labels in Section 7, which are names of F1 criteria and not claim labels; no claim survives as C.
- **Internal-tag scan:** zero hits in 00-11 for `decisions [0-9]`, `manifest`, `.csv`, `paper/tables/`, `f1_summary`, `gate2_summary`, `results/`, `Appendix Table`; the only remaining `preregistration` uses are ordinary-word statements of fact.
- **Citation/placement:** `Fig. 4` appears in 05, `Fig. 7` in 04, `Fig. 1`/`Fig. 6` in 07, `Fig. A2` in 06; no `Table 5`/`Table 6` reference remains anywhere; `Table 3`/`Table 4` are cited in 05.
- **Style:** banned-word scan zero (delve, furthermore, moreover, novel, state-of-the-art, SOTA, significant); no em dash in prose; each claim check still exactly five lines.
- **Diff:** `git diff --stat` = 14 files changed, 100 insertions, 115 deletions (13 manuscript files, 99 insertions + `协作/记录/README.md` index row); no deletion of a result sentence, no new number; `git status` shows `M paper/draft/00-11`, `M paper/outline.md`, `M 协作/记录/README.md`, and the three untracked notes/records.

## 4. R3 P0 rows (2026-12-05)

Baseline: R3 review `协作/评审/review-2026-12-05-full-draft.md` on `paper/latex/` at main `6275d68`. Only the four P0 items were changed (the Data section is new for P0-4); no result value, K label, citation, or other wording was touched. Line numbers refer to the LaTeX files after the change.

| # | 问题 | file:line | 原文 | 新文 | 依据 |
|---|---|---|---|---|---|
| R15.1 | P0-1 | sections/04_protocol.tex:39 | "We report the Kaplan--Meier median TTF, the censoring rate, and a log-rank test." | "We report the Kaplan--Meier median TTF, the censoring rate, and paired sign and Wilcoxon tests on the common-random-number differences with stratified bootstrap confidence intervals."; the following sentence now says conditional mean TTF "is not used as a primary statistic" | R3 P0-1: log-rank appears in no analyzer, summary field, or Table 4 column; conditional mean has no reported row |
| R15.2 | P0-2 | sections/01_intro.tex:13 | "reducing the DQN success rate on the hardest map from 0.80 to 0.483" | "on M4 it reduces the DQN success rate from 0.739 to 0.506 over the three matched training seeds (Fig.~\ref{fig:f1}), and on M5 the learned arms remain in the low-success, high-censoring regime" | R3 P0-2; `paper/figures/manifest.json` fig6 3-seed M4 DQN 0.7389→0.5056; 07_f1.tex:17; Abstract/§7 already say "on M4" |
| R15.3 | P0-3 | sections/04_protocol.tex:55 | "no threshold was changed after data collection" | "for the six per-map comparisons no threshold was changed after data collection; the pooled threshold is derived at analysis time (Section 8.1)" | R3 P0-3; Table 4 note and §8.1 state the pooled threshold is not part of the frozen pre-registration |
| R15.4 | P0-4 | main.tex:65; new sections/10_data_availability.tex | no Data Availability section; main.tex:79-81 back-matter TODO only | new "Data and Code Availability" section: repository URL, `main` commit and `feat/gate1-protocol` branch, map factory + `maps_meta.json`, frozen plan + `gate2_prereg.json`, criteria ledger, `results/gate2_20261203/` 80 runs, seeds 1000–1299, coverage-arm dirs, regeneration commands (`run_gate2.py`, `paper_tables.py`) | R3 P0-4 (JMSE mandates the statement; executable paths instead of "upon request") |
| R15.5 | retained | sections/02_related.tex:23 | "survival analysis provides Kaplan--Meier medians and log-rank tests for this case" | retained | generic method citation, not a claim that this paper reports log-rank; all other log-rank occurrences checked; Table 4 note has no log-rank mention |

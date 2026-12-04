# Consistency check (read-only)

**Scope.** The 12 manuscript files in `paper/draft/` (`00_frontmatter.md` through `11_appendix_b_ledger.md`) at main `b4091a3`. `12_cover_letter.md` is submission correspondence and is excluded; it was spot-checked only. No text or number was edited. Line numbers refer to the current files.

**Method.** One full read per file plus scripted scans for (i) number strings, (ii) claim/condition/controller labels, (iii) Section/Table/Figure/Appendix references, (iv) claim-check line counts and content, (v) banned words and AI-tone markers, (vi) placeholders. Cross-references were compared with the outline v2 figure/table list and with `paper/tables/` and `paper/figures/manifest.json`. Citation keys were matched against `paper/refs.bib`.

## 1. Problem table

| file:line | type | current | suggested fix | severity |
|---|---|---|---|---|
| 01_intro.md:3, 01_intro.md:17, 09_conclusion.md:5 | claim–evidence | "slower on held-out maps" / "on held-out maps they are slower"; but 05_results.md:11 states P2 on M2 is 0.66x its threshold and indistinguishable under the frozen rule | qualify to M3–M5 (and M4–M5 for both agents); state the M2/SAC exception once in §1 and once in §9 | **P0** |
| 05_results.md:3 | number | "7,500 paired episodes per pooled comparison", while Table 4 (P5) uses n = 15,000 | "7,500 unless noted (P5: 15,000)" or "up to 15,000" | **P0** |
| 01_intro.md:17; 03_method.md:21; 04_protocol.md:27; 09_conclusion.md:9 | terminology | claim labels C0–C3 (with C3a/C3b) and condition labels C0–C4 (with C0c/C3c) share the C0–C3 names; C3a/C3b first appear at 09:9 and in claim checks without a definition | add one sentence in §1: "claims are C0–C3b; experimental conditions are C0–C4 and are cited with their tier suffix"; define C3a/C3b where first used | **P0** |
| 01_intro.md:3; 07_f1.md:19 | claim–evidence | F1 "makes success worse on the held-out maps" / "on the held-out maps it made the result worse"; decisions §33 records F1b improving M2/M3 descriptively and M5 close to C0 (e.g. F1b DQN M5 0.2689 vs C0 0.2644) | restrict to M4 (and the F1a/F1b arms that degrade on M5); keep "the most direct repair did not help" | **P0** |
| 04_protocol.md:13, 04_protocol.md:33, 08_discussion.md:11 | terminology | one controller has three names: "blind lane follower", "blind reference", "coverage_reference"; the formal name appears only in §8.2, and "coverage_ref" is never used | define `coverage_reference` in §4.2, note the alias on first use, and use it thereafter | P1 |
| 04_protocol.md:29; 05_results.md:23, 05_results.md:27 | terminology | C4_1.5 and C4_4.0 are used from the P5 disclosure onward, but §4.4 only says C4 has tight and loose budgets | define "C4_1.5 (tight budget) and C4_4.0 (loose budget)" at first use | P1 |
| 11_appendix_b_ledger.md:7–15 | terminology/consistency | undefined internal labels: 1a, 1b, 2a, 2b, 2b-i/ii, 1a-prime, RMST, oracle_TTF, L_plan, L_ach, coverage_ref; v3.11 note "preregistered, no rerun" conflicts with its ⚠ ("frozen after data"); v3.12 cell says "reference slowdown 5 to 32 percent" and "oracle to greedy at most 17 percent", while 04_protocol.md:35 reports the observed 9.09–32.37 and 14.18 percent | add a two-line glossary under the caption; rewrite the v3.11 note as "analysis plan documented before recomputation; data already collected (⚠)"; use 9.09–32.37 and 14.18 with the 17 percent labeled as the criterion, not the observation | P1 |
| 04_protocol.md:3, 04_protocol.md:7 | cross-ref | Table 1 (simulator parameters) and Table 2 (map statistics) are cited; `paper/tables/` contains only T3 and T4 | generate T1/T2 or insert explicit `[[TABLE:T1]]`/`[[TABLE:T2]]` placeholders | P1 |
| 05_results.md:7; 04_protocol.md:3, 04_protocol.md:33 | cross-ref | Fig. 4, Fig. 7, Table 5, and Table 6 are in the outline list but never cited in the manuscript | cite Fig. 4 in §5.1, Fig. 7 in §4.3/§8.1, Table 5 in §7, Table 6 in §6 | P1 |
| 05_results.md:3; 06_exploratory.md:7, 06_exploratory.md:9, 06_exploratory.md:15, 06_exploratory.md:25; 07_f1.md:7, 07_f1.md:9, 07_f1.md:11, 07_f1.md:15, 07_f1.md:17 | internal refs | manuscript prose cites "decisions 31/32/33", "manifest `figA2`", `f1_summary.json`, CSV filenames, and `paper/tables/` paths | replace with Table/Figure/Appendix references before submission; keep the provenance tags in a draft note | P1 |
| 01_intro.md:7 | factual | "in the sampled-detection configurations (C1–C3) the sonar misses targets and reports false contacts"; 04_protocol.md:27 has Pfa = 0 for C1 and C2 | "in C1–C3 the sonar misses targets; in C3 it also reports false contacts" | P1 |
| 08_discussion.md:7 vs 11_appendix_b_ledger.md:7–15 | consistency | "nine recorded revisions (v3.3–v3.12)" while the ledger has nine rows with no v3.9 entry; outline v2 (lines 88 and 92) still says eight revisions | add "(the ledger has no v3.9 row)" in §8.1 or the appendix; sync the outline disclosure list to nine/eight | P2 |
| 07_f1.md:25; 03_method.md:35; 05_results.md:13; 05_results.md:27 | claim check drift | 07 claim 1 adds "energy exhaustion", a reading §7.2 does not state; 03 claim 3 maps C2 (cross-map slowdown) to the detection-tier definition; 05:13 places exploratory P6 under the same decision rule; 05:27 "reaches 0.741 ... (0.686 ..., 0.807 ...)" puts the largest value outside the verb | reword the four claim-check/body sentences; label P6 exploratory in 05:13 | P2 |
| 05_results.md:7, 05_results.md:21, 05_results.md:23, 05_results.md:27; 01_intro.md:15; 04_protocol.md:3; 06_exploratory.md:3, 06_exploratory.md:7; 08_discussion.md:11 | style/number format | 139.0 vs 139; 74.1 percent vs 0.741; 200k vs 200,000; 7,500 vs 7500 (Table 4); coverage-greedy vs coverage_greedy; "Appendix Table A2" vs "Table A2" | unify to one convention per item: 139 steps, 74.1 percent, 200,000 steps, 7,500, coverage_greedy, "Appendix Table A2" | P2 |

P0 count: 4 (limit 5).

## 2. Placeholder inventory

| location | placeholder | count | action |
|---|---|---|---|
| 00_frontmatter.md:17, :19, :21 | `[[AUTHORS]]`, `[[AFFILIATIONS]]`, `[[CORRESPONDING-AUTHOR]]` | 1 each | fill after the author list is frozen |
| 01_intro.md:9, :11 | `[[CIT:kaelbling1998]]`; `[[CIT:stone1975]]`, `[[CIT:choset2001]]`, `[[CIT:galceran2013]]`, `[[CIT:mnih2015]]`, `[[CIT:haarnoja2018]]` | 6 | all six keys exist in `refs.bib`; resolve at style pass |
| 02_related.md:7, :11, :15, :19 | 10 `[[CIT:...]]` (stone1975, stone2016, kaelbling1998, choset2000, choset2001, galceran2013, mnih2015, haarnoja2018, christodoulou2019, fossen2011, henderson2018, agarwal2021, pineau2021, kaplan1958) | 10 | same; 14 unique keys total, all present in `refs.bib` |
| 02_related.md:15 | `[[CIT-TODO:underwater-search-review]]`, `[[CIT-TODO:multi-uuv-ccpp]]` | 2 | source selection + .bib entry still open |
| 12_cover_letter.md:4, :9, :5, :20 | `[[JOURNAL]]`, `[[JOURNAL]]`, `[[EDITOR]]`, `[[AUTHORS]]` | 4 | journal/editor decision pending |
| all drafts | `[[TODO:...]]` | 0 | — |

Totals: 16 `[[CIT:...]]`, 2 `[[CIT-TODO:...]]`, 0 `[[TODO:...]]`, 2 `[[AUTHORS]]`, 1 `[[AFFILIATIONS]]`, 1 `[[CORRESPONDING-AUTHOR]]`, 2 `[[JOURNAL]]`, 1 `[[EDITOR]]`.

## 3. Checked and consistent (no change needed)

- **14.95x** has one wording in all four places (01:3, 05:21, 08:19; 01:17 as 14.95), always "times the frozen threshold", never "14.95 percent".
- **74.1 percent** is used in 01:3, 05:21, and 08:19; **1,111 of 1,500** appears in 05:21 and 08:19 with the same denominator; **0.741** at 05:27 is the same censoring value expressed as a fraction (see style row).
- **Nine recorded revisions / eight criterion changes** is internally consistent in 04:35, 08:7, 08:31, 08:54, and 11:24; the only stale source is the outline (P2 above).
- **M1 tie** is stated as a tie, not a near-tie, in 01:3, 05:9, 05:35, and 09:5.
- **Claim checks:** every one of the 13 draft files (00–12) ends with exactly five claim lines; all claim checks cite a claim or state "no claim" explicitly.
- **Banned words / AI tone:** zero hits for delve, furthermore, moreover, novel, state-of-the-art, SOTA, significant; no three-part prose list beyond the deliberate C0/C1+C2/C3 claim structure; em dashes appear only as the two "—" table placeholders in 11, not in prose.
- **Citations:** 14 unique keys in text, all 14 in `refs.bib`; no bare key outside `[[CIT:...]]`.
- **Numbers from data:** T3/T4 values match the recomputed CSVs; no "8,100 word" claim exists in any draft (the manuscript files 00–11 total 8,960 words before the claim-check separator); all 7,500/15,000 counts match Table 4.
- **Section references:** every "Section X.Y" target exists in the current file set; no dangling section reference. Only figure/table references are missing (P1 above).

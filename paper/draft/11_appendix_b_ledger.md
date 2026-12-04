# Appendix B Gate 1 criteria ledger (Table A2)

Table A2 reproduces the nine rows of the internal Gate 1 criteria ledger, translated into English. Dates are freeze dates; "xx" marks a time that the ledger records only approximately. The ⚠ mark is used as in the source: it flags the three rows (v3.10 to v3.12) whose criteria were frozen after the validation data had been collected.

| Version | Freeze date | Criterion (summary) | Data tag | Outcome | Note |
|---|---|---|---|---|---|
| v3.3 | 2026-11-28 22:xx | 2b: coverage_oracle TTF at most 1.3 times oracle_TTF | — | not run | shown to be unattainable (coverage cost scales with area, oracle cost with path length) |
| v3.4 | 2026-11-30 23:44 | 1a sign test at least 4 of 5; 1b censored episodes as infinite; 2b path at most 1.15 times L_plan | gate1_100_20261130 | 1a PASS / 1b FAIL / 2a PASS / 2b FAIL | ties unhandled in 1b; 2b denominator was the planner's own output |
| v3.5 | 2026-12-01 00:51 | 1b McNemar after dropping ties; 2b analytic L_ach; coverage_greedy added | gate1_100b_20261201 | 1a PASS / 1b PASS / 2a PASS / 2b FAIL | L_ach assumed seven cells per step; measured 0.9 to 2.3 |
| v3.6 | 2026-12-02 20:54 | 2b: three controllers mutually within 1.15 times on path at 95 percent | gate1_cov_20261202 | 1a PASS / 1b 6 of 6 / 2a PASS / 2b 5 of 5 | R1 judged the rule partly justified; 2b denominator always greedy; the old ruler still failed on the new data |
| v3.7 | 2026-12-02 21:0x | wording only; no criterion change | same as v3.6 | — | 2b may only claim relative consistency within 15 percent |
| v3.8 | 2026-12-02 22:1x | five mandatory fixes and rerun; 1b dual reporting; 2b confidence intervals; any sensitivity failure makes the overall verdict false | gate1_r1fix_20261203 | 1a 0.60 FAIL / 1b 5 to 6 (literal 4 of 6) / 2a PASS / 2b point estimate PASS | rerun after fixes; findings F1 to F3 pending |
| v3.10 ⚠ | 2026-12-03 | 1a RMST split-half (primary), KM also reported; 1b diagnostic; 2b two-baseline mutual consistency | same as v3.8 (recomputation, no rerun) | PASS with disclosures | 1a .848; 2b 5 of 5; symmetric sensitivity 4 of 5 |
| v3.11 ⚠ | 2026-12-03 | 1a-prime power criterion (MDE at most 20 percent of reference, 300 seeds per map) as the gate; 1a and 1b diagnostic; 2b symmetric within 1.15 after strengthening greedy | same as v3.8 (analysis plan documented before recomputation; data already collected (⚠), no rerun) | 1a-prime 5 of 5; 2b symmetric 2 of 5 | 2b premise wrong (reference 137 treated as greedy) and structurally unattainable |
| v3.12 ⚠ | 2026-12-03 00:0x | 1a-prime (300 seeds, 5 of 5) plus 2a plus 2b-i greedy no slower than oracle (5 of 5) plus 2b-ii min(oracle, greedy) no faster than reference (5 of 5); oracle to greedy difference at most 17 percent (criterion, not observation; observed 14.18 percent) and reference slowdown 9.09 to 32.37 percent disclosed only | gate1_r1fix_20261203 (recomputed) | pending at freeze; later closed as post-hoc PASS with disclosures (Section 4.5) | final ruler; eighth criterion revision; construct validity reviewed before freeze |

Glossary of the ledger's abbreviations. 1a: split-half rank correlation over Kaplan-Meier medians together with the median ratio; 1b: head-to-head success-rate comparison against a 0.60 criterion; 2a: full coverage within budget; 2b: path at the 95 percent coverage milestone, a consistency check among coverage controllers; 1a-prime: minimum detectable effect at most 20 percent of the reference median with 300 seeds per map; RMST: restricted mean survival time; oracle_TTF: known-target shortest-path lower bound; L_plan and L_ach: planned and achieved coverage path length. The budget-tier suffixes C4_1.5 and C4_4.0 denote the tight and loose budget runs of C4 used by P5.

All nine rows are retained, including the criteria that failed or were superseded, because the revision path is itself reported evidence: each row fixes what was believed at freeze time and what the same or newly generated data showed under that ruler. The ⚠ mark flags v3.10 to v3.12, whose criteria were frozen after the validation data had been produced; those rows are recomputations over an already examined dataset, not preregistered passes, which is why Gate 1 is described as post-hoc protocol validation. Section 8.1 summarizes the same history, identifies the two substantive revisions in detail, and states that the final criteria certify measurement resolvability and controller consistency rather than baseline near-optimality.

---

**Claim check (Appendix B)**

1. Supports K0: the table makes the protocol's own validation history auditable and ties each verdict to a dated criterion and data tag.
2. Supports Section 8.1: the row-level history and the warning marks are the evidence behind the "nine recorded revisions, eight criterion changes" statement.
3. Unsupported here: no new statistic is computed; outcomes are transcribed from the ledger and Section 4.5.
4. Unsupported here: the table does not support any claim that the coverage baselines are near-optimal or that any criterion was preregistered.
5. Boundary: freeze times marked "xx" are approximate in the source and are not used as evidence of a 24-hour separation.

# BUILD — paper/latex

LaTeX build record for the UUVSearch manuscript, converted from
`paper/draft/00–11` (typography only; numbers, claim wording, and references
are taken verbatim from the drafts).

## Build command

The TeX Live 2026 `latexmk` wrapper must use TeX Live's bundled Perl; the
default Git Perl fails with `couldn't create signal pipe, Win32 error 5`.
From `paper/latex`:

```powershell
$env:PATH = 'C:\texlive\2026\tlpkg\tlperl\bin;' + $env:PATH
latexmk -pdf -interaction=nonstopmode main.tex
```

`latexmk` also runs BibTeX. A manual fallback is
`pdflatex main; bibtex main; pdflatex main; pdflatex main`.

## Result (2026-12-05)

| Item | Value |
|---|---|
| Build status | success, `latexmk` exit 0 |
| Output | `main.pdf`, 692 KB |
| Pages | 26 |
| LaTeX errors (`^! `) | 0 |
| LaTeX warnings | 0 |
| Undefined references/citations | 0 |
| Overfull boxes | 0 |
| Underfull boxes | 48 (cosmetic; narrow `p{}` columns in Tables 1, A1, A2, plus long paths) |
| Bibliography entries | 35 (`references.bib`: 14 prior + 21 merged from `paper/refs_underwater.bib`) |
| Approximate body words | 10,400 (sections 01–11 + appendices) |

Revision note (2026-12-05, R3 P0 corrections): the four P0 items from
`协作/评审/review-2026-12-05-full-draft.md` were applied to the text only
(Section 4.4 statistics sentence, Section 4.4 per-map threshold sentence,
Introduction M4 three-seed numbers with Fig. 6, and the new Data and Code
Availability section). No result value, claim label, or citation changed.
The rebuild after these edits reports 24 pages, 0 errors, 0 warnings, and
0 overfull boxes; the underfull count is now 51. Line numbers for the
change log are in `paper/draft/14_revision_log.md` §4.

Revision note (2026-12-05, P0-5 + R3 P1/P2 pass): the Data and Code
Availability section now references the submission tag (`v1.0-submission`),
states that the untracked run directories are regenerated from
`config/suites/gate2.yaml` by `scripts/run_gate2.py`, states the
private-during-review / public-on-acceptance status, and carries a
`[[DATA-DOI]]` placeholder for the CSV deposit. Appendix B gains Table A3
with the best-checkpoint pooled comparisons (values taken only from
`gate2_summary.json`'s `appendix_best` field); the v3.4 ledger row's 1a
summary is corrected to the split-half criterion; Section 2 carries the
two reserved citation keys in comments; Section 6 separates the E1 seed-0
caveat from the E2 precision fix; Table 4's note no longer calls 38.0 a
"steady-state coverage time". Rebuild: same 24 pages, 0 errors, 0
warnings, 0 overfull, 51 underfull. Details in
`paper/draft/15_p1p2_log.md`.

Revision note (2026-12-05, underwater literature pass): twenty verified
underwater-search references (`paper/refs_underwater.bib`, DOI-checked by the
owner) were merged into `references.bib` with their keys unchanged. Section 2
now attaches them to specific claims in the four literature paragraphs (search
theory and belief space, coverage planning, learned underwater search, and the
gap paragraph), Section 3.2 cites the side-scan sonar review for the range
dependence and the active-perception study for orientation dependence, and
Section 8.2 places the closest multi-vehicle study explicitly outside this
paper's scope. The two reserved `uw-drl-search`/`uw-coverage` comment keys in
Section 2 were removed. Rebuild: 26 pages (two more from the bibliography),
0 errors, 0 warnings, 0 overfull, 51 underfull, 34 entries in `references.bib`,
all cited. The merge and support sentences are recorded in
`paper/draft/15_p1p2_log.md` §G.

Revision note (2026-12-05, citation-classification pass): three non-learning
works were moved out of §2.3 and reattached to the subsections they belong to:
ACOSLA (`liu2020`, belief-map assignment) and the probability/uncertainty/
pheromone-map planner (`li2021map`) now sit in §2.1, and the Morse-partitioning
task-allocation work (`cai2023`) joins its companion coverage work (`cai2022`)
in §2.2. §2.2 also gains one prior-information coverage reference
(`cai2022prior`) as the open-loop contrast immediately before the
`coverage_oracle`/`coverage_greedy` description. §2.3 now lists only learned
controllers. `references.bib` gains the single new entry (35 total, all
cited). Rebuild: 26 pages, 0 errors, 0 warnings, 0 overfull, 51 underfull;
details in `paper/draft/15_p1p2_log.md` §H.

Revision note (2026-12-05, one-sentence attribution fix + submission form): the
§2.2 sentence on multi-vehicle coverage no longer reads cai2023 then cai2022 as
a partition-then-cover pipeline; it now says that multi-robot coverage is split
into region partitioning and per-vehicle coverage (cai2022) and that a related
allocation method optimizes the partitioning for task assignment (cai2023),
removing the earlier ordering implication. The Data and Code Availability
statement is rewritten to the final wording (repository private during review,
public on acceptance; `results/` regenerated on `feat/gate1-protocol` and not
tracked; tag `v1.0-submission` and `[[DATA-DOI]]`). A new MDPI back-matter file
`sections/11_back_matter.tex` adds Author Contributions (CRediT template with
`[[AUTHORS]]`), Funding (`[[FUNDING]]` plus the no-funding default),
Conflicts of Interest, and an alphabetical Abbreviations list; it is venue-
specific and is deleted if the paper moves to an OCEANS format. The title-block
metadata placeholders are now in `[[...]]` form as well. Rebuild: 26 pages,
692,390 B, 0 errors, 0 warnings, 0 overfull, 48 underfull, 35/35/0
entries/cited/orphans. Venue comparison and submission checklist are in
`paper/submission/README.md`.

## Layout

```
main.tex                     metadata, title block, order, appendices, bibliography
preamble.tex                 packages, \code, \textwarning, graphicspath
Definitions/mdpi.cls         compatibility shim (see Unresolved items)
sections/01_intro.tex        §1 Introduction (incl. Abstract)
sections/02_related.tex      §2 Related work
sections/03_method.tex       §3 Method
sections/04_protocol.tex     §4 Protocol
sections/05_results.tex      §5 Results
sections/06_exploratory.tex  §6 Exploratory studies
sections/07_f1.tex           §7 F1 failed repair
sections/08_discussion.tex   §8 Discussion and limitations
sections/09_conclusion.tex   §9 Conclusion
sections/10_data_availability.tex  Data and Code Availability (unnumbered back matter)
sections/11_back_matter.tex  MDPI back matter (Author Contributions, Funding, Conflicts, Abbreviations; delete for OCEANS)
appendix_a.tex               Appendix A platform and test facilities (Table A1)
appendix_b.tex               Appendix B Gate 1 criteria ledger (Table A2, Table A3, Fig. A1, Fig. A2)
tables/T1_simulator.tex      Table 1 (longtable)
tables/T2_maps.tex           Table 2
tables/T3_main_results.tex   Table 3 (transposed; values unchanged)
tables/T4_comparisons.tex    Table 4
references.bib               paper/refs.bib (14) + paper/refs_underwater.bib (20), merged
```

Figures are read from `../figures/` via `\graphicspath`: `fig1_protocol.pdf`,
`fig2_maps.pdf`, `fig3_trajectories.pdf`, `fig4_forest.pdf`,
`fig5_failure_modes.pdf`, `fig6_f1_vs_c0.pdf`, `fig7_mde.pdf`,
`figA1_p5_energy.pdf`, `figA2_training_progress.pdf`.

Section, figure, and table numbers match the drafts: figures 1–7 and A1–A2;
tables 1–4 and A1–A3. Every `\ref`/`\cite` resolves; all 35 bibliography
entries are cited, and no entry is an orphan. The MDPI back matter
(Section 11 file) is unnumbered and sits between Data and Code Availability and
Appendix A; all author-side items remain `[[...]]` placeholders. The submission
package (checklist and JMSE/OCEANS differences) is `paper/submission/`.

## Deviations from the draft (typography layer only)

- **Official MDPI class unavailable offline.** The `.dsh` template examples
  reference `mdpi.cls`, but no copy exists in the TeX installation, the user
  profile, or the repository, and network access is blocked from the build
  environment (the MDPI web page returns 403). `Definitions/mdpi.cls` is an
  article-class shim that keeps the MDPI macro interface used by `main.tex`
  (`\Title`, `\Author`, `\Affiliations`, `\Abstract`, `\Keywords`,
  `\Received/\Accepted/\Published`, back-matter macros, `\maketitle`). The
  page format is A4 with MDPI-like margins, not the official layout.
  **TODO: replace with the official `mdpi.cls` and `mdpi.bst` before
  submission.** The class file header says the same.
- **Bibliography style** is `unsrt` because `mdpi.bst` is unavailable; switch
  to `mdpi.bst` together with the official class.
- **Table 1 / Table 2**: the draft `Source` column is folded into each table
  note, as requested. Values are unchanged.
- **Table 2** is set with `\resizebox` to the text width because its ten
  columns overfull the page by ~60 pt at `\footnotesize`.
- **Table 3** is the transpose of the draft's wide 11-column table (metric rows
  by map). Every value, interval, threshold, censoring rate, and outcome is
  unchanged; the note keeps the M1-tie explanation.
- **Table 4**: column widths were adjusted to fit; the draft's internal pointer
  ("decisions 37") is rewritten as the reader-facing sentence already present
  in the draft note. Values unchanged. The note's "38.0 steps" is now described
  as the median of the per-map frozen reference medians (P2-1).
- **Table A3** is added to Appendix B for the best-checkpoint pooled results
  (R3 P1-1). Both rows are copied from `gate2_summary.json`'s
  `appendix_best` field (P1 35.0 [30.0, 40.0], P2 19.0 [17.0, 22.0], n=7,500,
  threshold 7.6); the final checkpoint remains primary.
- **Section 10 (Data and Code Availability)** is a LaTeX-only back-matter
  section; the drafts are 00–11 and have no corresponding section. It carries
  the `[[DATA-DOI]]` placeholder for the CSV deposit (owner to fill).
- **References**: `references.bib` is a copy of `paper/refs.bib` with `%`
  comments stripped because BibTeX cannot parse them (`You're missing a field
  name`), plus the twenty entries of `paper/refs_underwater.bib` appended with
  keys unchanged (2026-12-05). Only comments were affected on the original
  copy; `paper/refs.bib` itself was not modified.
- Figure A2 uses the on-disk file name `figA2_training_progress.pdf`; the
  manifest title calls it the E1 training-progress figure.
- Captions for the 10 figures and 6 tables are newly written at the layout
  layer (from the manifest titles and the surrounding draft text). They
  contain no new results; they need owner review.

## Unresolved items

1. Replace `Definitions/mdpi.cls` with the official MDPI class and
   `references.bib` style with `mdpi.bst`; rebuild and re-check page count.
2. Fill the `[[...]]` placeholders: `[[AUTHORS]]`, `[[AFFILIATIONS]]`,
   `[[AFFILIATIONS]]`-level dates (`[[RECEIVED-DATE]]`, `[[ACCEPTED-DATE]]`,
   `[[PUBLISHED-DATE]]`), `[[FUNDING]]`, `[[DATA-DOI]]`, and the title-page and
   cover-letter entries in `paper/submission/`. The CRediT statement in
   `sections/11_back_matter.tex` is a template and needs the authors' input.
3. The venue is not decided: the JMSE back matter and MDPI layout are the
   current build; if the manuscript becomes an OCEANS paper, delete
   `sections/11_back_matter.tex` and follow `paper/submission/README.md`.
4. The `[[DATA-DOI]]` placeholder in the Data and Code Availability section
   must be replaced with the deposit DOI before submission.
5. Review the newly written captions and the table layout (`\resizebox` in
   Tables 2 and 3, Table A3) against the journal's production rules.
6. Page count (26) and layout are for the shim class only.
7. 48 underfull boxes come from narrow numbered/version columns in
   Tables 1, A1, A2; harmless, but they will change with the official class.
8. Owner decisions still open (see `paper/draft/15_p1p2_log.md`): the title's
   emphasis (P2-3), submission metadata (P2-4), and the STATUS.md update
   (P2-6).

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
| Output | `main.pdf`, 679 KB |
| Pages | 24 |
| LaTeX errors (`^! `) | 0 |
| LaTeX warnings | 0 |
| Undefined references/citations | 0 |
| Overfull boxes | 0 |
| Underfull boxes | 51 (cosmetic; narrow `p{}` columns in Tables 1, A1, A2, plus the Data Availability paths) |
| Bibliography entries | 14 (`references.bib`) |
| Approximate body words | 10,050 (sections 01–10 + appendices) |

Revision note (2026-12-05, R3 P0 corrections): the four P0 items from
`协作/评审/review-2026-12-05-full-draft.md` were applied to the text only
(Section 4.4 statistics sentence, Section 4.4 per-map threshold sentence,
Introduction M4 three-seed numbers with Fig. 6, and the new Data and Code
Availability section). No result value, claim label, or citation changed.
The rebuild after these edits reports 24 pages, 0 errors, 0 warnings, and
0 overfull boxes; the underfull count is now 51. Line numbers for the
change log are in `paper/draft/14_revision_log.md` §4.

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
appendix_a.tex               Appendix A platform and test facilities (Table A1)
appendix_b.tex               Appendix B Gate 1 criteria ledger (Table A2, Fig. A1, Fig. A2)
tables/T1_simulator.tex      Table 1 (longtable)
tables/T2_maps.tex           Table 2
tables/T3_main_results.tex   Table 3 (transposed; values unchanged)
tables/T4_comparisons.tex    Table 4
references.bib               copy of paper/refs.bib, comments stripped (see below)
```

Figures are read from `../figures/` via `\graphicspath`: `fig1_protocol.pdf`,
`fig2_maps.pdf`, `fig3_trajectories.pdf`, `fig4_forest.pdf`,
`fig5_failure_modes.pdf`, `fig6_f1_vs_c0.pdf`, `fig7_mde.pdf`,
`figA1_p5_energy.pdf`, `figA2_training_progress.pdf`.

Section, figure, and table numbers match the drafts: figures 1–7 and A1–A2;
tables 1–4 and A1–A2. Every `\ref`/`\cite` resolves; the two draft
`[[CIT-TODO]]` items are kept as `% TODO` comments in
`sections/02_related.tex` (no bare placeholders in the body).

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
  in the draft note. Values unchanged.
- **References**: `references.bib` is a copy of `paper/refs.bib` with `%`
  comments stripped because BibTeX cannot parse them (`You're missing a field
  name`). Only comments were affected; every field and key is unchanged, and
  `paper/refs.bib` itself was not modified.
- Figure A2 uses the on-disk file name `figA2_training_progress.pdf`; the
  manifest title calls it the E1 training-progress figure.
- Captions for the 10 figures and 6 tables are newly written at the layout
  layer (from the manifest titles and the surrounding draft text). They
  contain no new results; they need owner review.

## Unresolved items

1. Replace `Definitions/mdpi.cls` with the official MDPI class and
   `references.bib` style with `mdpi.bst`; rebuild and re-check page count.
2. Fill metadata placeholders: authors, affiliations, corresponding author,
   journal, received/accepted/published dates, funding, author contributions,
   conflicts of interest, sample availability (`% TODO` in `main.tex`).
3. Two related-work citations are genuinely missing in the draft
   (`underwater-search-review`, `multi-uuv-ccpp`); `% TODO` comments mark them.
4. Review the newly written captions and the table layout (`\resizebox` in
   Tables 2 and 3) against the journal's production rules.
5. Page count (23) and layout are for the shim class only.
6. 48 underfull boxes come from narrow numbered/version columns in
   Tables 1, A1, A2; harmless, but they will change with the official class.

# Submission package — UUVSearch

Status: manuscript draft in `paper/latex/main.pdf` (26 pages; 0 LaTeX errors,
0 warnings, 0 undefined references; 35 bibliography entries, all cited).
Every author-side item is still a `[[...]]` placeholder; nothing in this
directory is filled in on the authors' behalf.

## Checklist (JMSE version)

- [ ] Replace `paper/latex/Definitions/mdpi.cls` with the official `mdpi.cls`
      and `unsrt` with `mdpi.bst`; rebuild and re-check the page count.
- [ ] Fill `[[AUTHORS]]`, `[[AFFILIATIONS]]`, `[[CORRESPONDING-AUTHOR]]`,
      `[[EMAIL]]`, `[[ORCID]]`, `[[FUNDING]]`, `[[DATA-DOI]]`, `[[JOURNAL]]`,
      `[[EDITOR]]` (see `title_page.md`).
- [ ] Confirm the Author Contributions (CRediT) statement and the abbreviation
      list in `paper/latex/sections/11_back_matter.tex`.
- [ ] Data Availability: repository private during review, public on
      acceptance; tag `v1.0-submission`; DOI deposit (`[[DATA-DOI]]`).
- [ ] Highlights: 3–5 items, each at most 85 characters (`highlights.md`).
- [ ] Title page (`title_page.md`), cover letter (`cover_letter_jmse.md`),
      manuscript PDF.
- [ ] Re-check figure/table captions and the reference style against the
      journal's production rules.
- [ ] Confirm no `[[...]]` placeholder remains anywhere before submission.

## JMSE version vs OCEANS version

| Item | JMSE (current, MDPI) | OCEANS conference (not decided) |
|---|---|---|
| Layout | A4, single column, MDPI class | IEEE conference, two-column (`IEEEtran`) |
| Page count | 26 pages including references and appendices; no strict limit applied in the draft | Proceedings limit not yet checked: `[[TODO: confirm the OCEANS author-kit page limit before planning the cut]]` |
| Back matter | Required: Author Contributions, Funding, Conflicts of Interest, Abbreviations, Data Availability | Delete `paper/latex/sections/11_back_matter.tex` and its `\input` line; fold a short data statement into the text as the venue requires |
| Highlights | 3–5 bullet points, at most 85 characters each | Usually not required |
| Cover letter | `cover_letter_jmse.md` | Rewrite with the conference name and chairs |
| References | MDPI style (`mdpi.bst`) | IEEE style |
| Appendices | Kept as lettered appendices | Fit within the page limit or move to supplementary material |

The venue is not decided here: the manuscript is prepared for the JMSE/MDPI
format because that is the current LaTeX build, and the OCEANS column exists
only to mark what would change. The `[[JOURNAL]]` placeholders stay in the
drafts until the owner decides.

# Cover letter

To the Editor
Journal of Marine Science and Engineering
[[EDITOR]]

Dear Editor,

Please consider our manuscript, "When Learned Search Does Not Beat Coverage: A Controlled Study of Detection and Energy," for publication in Journal of Marine Science and Engineering.

The manuscript is a controlled comparison rather than a proposal for a new search algorithm. It evaluates two learned policies and seven scripted controllers under one fixed budget, observation model, information tier, and evaluation protocol; it reports a negative result (the learned agents tie a full-information coverage planner on the training map and are slower on the four held-out maps); and it documents the protocol's validation, including its post-hoc revisions, in a criteria ledger.

Two things make the study useful to the field. The protocol is reusable: its maps, information tiers, common random numbers, censoring-aware time-to-find, per-map power requirements, and frozen analysis plan are specified closely enough for another group to reproduce the comparison or extend it to new controllers and environments. The failure analysis is actionable: failures concentrate in energy exhaustion rather than step caps, the case evidence locates the gap in long-range planning and memory rather than in reward shape, and a directly motivated repair is reported as a failure, which spares readers a costly repetition.

We confirm that the manuscript is not under consideration elsewhere and has not been published previously. Data and code needed to reproduce the reported results are available from the authors on request and will be deposited in a public repository if the journal requires it.

Thank you for your consideration.

Sincerely,
[[AUTHORS]] on behalf of all authors

<!-- TODO: the data sentence above predates the final Data and Code Availability
section (repository private during review, public on acceptance, tag
v1.0-submission, DOI deposit); align it before sending the letter. -->

---

**Claim check (cover letter)**

1. Supports no scientific claim: this document is submission correspondence, not part of the manuscript's evidence.
2. Paragraphs (a), (b), and (c) map to the comparison and protocol, the publication rationale, and the originality and data-availability statements; no further claims are made.
3. Unsupported here: no claim of priority or of venue fit beyond those three points; the manuscript's own limitations section remains the binding statement.
4. Unsupported here: the editor, author identities, and repository URL are placeholders; the data statement says "on request" and must be revised if the journal requires a public deposit.
5. Boundary: the letter does not cite figures or tables; all numbers asserted here are supported by the manuscript, and the negative result is stated as the protocol's outcome, not as a general claim about learned search.

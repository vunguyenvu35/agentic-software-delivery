---
id: DOC-TESTCASES-NNN     # example: DOC-TESTCASES-RESET
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: Tester
sources: SRS (REQ-, RULE-), domain expert, ISO/IEC/IEEE 29119-3
links: DOC-TESTPLAN-NNN, REQ-031, RULE-004
---

<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: define test cases traceable to REQ/RULE; they are the "contract" the Engineer must turn green (ch.7).
Owner (writes): Tester (+ domain expert for golden). Approver: PM. Reviewers (C): BA, Engineer (comments only, never edits expected).
Save at: docs/05-quality/test-cases/<group>.md (one table file per feature group) or test-cases/TC-<ID>.md for a complex case.
Create when: after the SRS is approved, before coding (ch.7.3). Update when: a REQ changes; add new cases at the end, never renumber issued TC- IDs; never edit expected to turn tests green.
Gate: "tests before code" (ch.7.3), gate 3 relies on tests that already exist; every case has a Ref.
Standard: ISO/IEC/IEEE 29119-3 (test case specification: objective, inputs, expected results, preconditions).
Inputs: approved SRS, RULE table, test plan. Length: a table, no cap; each case <= 1 row.
Anti-patterns: (1) a case with no Ref; (2) vague expected ("displays correctly"); (3) several behaviours in one case; (4) expected derived from the code instead of the spec.
Figures: none required (the document is a table).
-->

# Test case specification - <feature group>

| TC | Title | Ref (REQ/RULE) | Preconditions | Steps / input | Expected result | Level | Automated |
|----|-------|----------------|---------------|---------------|-----------------|-------|-----------|
| TC-101 | Unregistered email | REQ-031 | On Forgot password screen | Enter x@y.z, Send | Generic message shown, does not reveal whether the email exists | Functional | Yes |

## Column definitions
| Column | Meaning | Allowed values |
|--------|---------|----------------|
| TC | Test case ID, unique, never reused | `TC-` + number, increasing |
| Title | The behaviour checked, 3-8 words | short text |
| Ref | Traceability to a requirement | one or more `REQ-`/`RULE-`/`NFR-` (mandatory) |
| Preconditions | System/data state before running | measurable text; or "None" |
| Steps / input | Action or input data, enough for someone else to run | text, concrete values |
| Expected result | Observable result per the spec | concrete value/message, never "correct" or "fine" |
| Level | Test level (ch.7.2) | Golden / Unit / Property / Fuzz / Performance / Matrix / Functional / Differential |
| Automated | Runs automatically in CI | Yes / No (if No, give the reason in a note) |

## Figures
<!-- [Optional] Add only if a state diagram helps understand the cases; otherwise write "Not applicable". Each figure: a repo file (SVG/PNG/Mermaid), captioned, referenced in the text, readable at A4, screenshots free of sensitive data. -->
![Figure 15.1. State diagram illustrating the cases](img/testcases-flow.svg)
- Source: docs/<group>/img/testcases-flow.svg (or .mmd)   Alt: <text description of the figure>

## Definition of Done
- [ ] Every case has a unique TC- and a non-empty Ref column.
- [ ] Every REQ/RULE in the test plan scope has at least one case (checked by script or coverage table).
- [ ] Expected is an observable value with no vague words.
- [ ] Each case checks one behaviour.
- [ ] Non-automated cases have a reason.
- [ ] Expected values derive from the spec/domain expert, with the source in `sources`.
- [ ] Cases whose spec is unconfirmed carry a Q- and are marked "hypothesis".
- [ ] Figures exist as files, each has a caption, is referenced in the text, readable at A4, no sensitive data in screenshots.

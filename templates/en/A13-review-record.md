---
id: DOC-REVIEW-E3-07-r1   # DOC-REVIEW-<task ID>-r<N>
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: Reviewer
sources: diff of commit <hash>, SRS, SAD, ADR-, SDP-NNN
links: SDP-NNN, E3-07, DOC-HANDOFF-E3-07-r1, ADR-012
---

<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: record remaining code-quality points for the Engineer to fix before the work goes to the Tester.
Owner (writes): Reviewer (an agent other than the Engineer, sharing no context). Approver: PM (receives the verdict). Reviewers (C): TA when a point concerns an ADR.
Save at: docs/08-implementation/reports/YYYY-MM-DD-review-<topic>-r<N>.md.
Create when: large systems or whenever the process level requires review, after handoff and before/alongside the Tester. Update when: each fix round is a new r file.
Gate: "Review (large systems)" in E.1: Reviewer differs from the Engineer; 0 "blocking" points. This is step 3.5 (ch.10.3).
Standard: none (criteria from ch.4.7 and Appendix A.13).
Inputs: handoff report, diff, SRS, ADR, SDP. Length: 1 page.
Anti-patterns: (1) "LGTM" with no scope reviewed; (2) points without file:line location; (3) mixing personal taste into "blocking"; (4) verdict PASSED while blocking points remain.
Note: a review verdict of PASSED is not a test PASS; only the Tester concludes PASS.
Figures: none required (the record is text/table).
-->

# Review - <ID> r<N>   Commit: <hash>   Author: <Engineer>   Reviewer: <agent/role>

## 1. Verdict: PASSED / CHANGES NEEDED (blocking points remain)
<!-- [Required] Choose one. PASSED only when section 3 has 0 blocking points. Reminder: this is not a test PASS. -->
Verdict: <PASSED | CHANGES NEEDED>. Blocking: <n>. Should fix: <n>. Suggestions: <n>.

## 2. Scope reviewed (files, modules)
<!-- [Required] List files/modules read; state clearly what was NOT reviewed and why. -->
- Reviewed: auth/reset.py, tests/test_reset.py
- Not reviewed: <part, reason>

## 3. Points - one per line: level (blocking / should fix / suggestion), location, issue, proposal
<!-- [Required] One row per point; blocking = violates spec/ADR, vulnerability, data loss; should fix = latent bug, missing test; suggestion = improvement. -->
Criteria: matches spec · error handling · security · performance · readability, maintainability · test coverage · logs/metrics · backward compatibility

| # | Level | Location (file:line) | Criterion | Issue | Proposal | Ref |
|---|-------|----------------------|-----------|-------|----------|-----|
| 1 | blocking | auth/reset.py:42 | security | Example: token compared with `==`, contrary to ADR-012 | Use constant-time comparison | ADR-012 |

## 4. Points fixed since the previous round
<!-- [Required from r2; "Not applicable" in r1] Each earlier point: fixed in which commit; the Reviewer re-confirms. -->
| Point (round, #) | Fixing commit | Reviewer confirmed |
|------------------|---------------|--------------------|

## Figures
<!-- [Optional] Add only if a diagram clarifies a blocking point; otherwise write "Not applicable". Each figure: a repo file (SVG/PNG/Mermaid), captioned, referenced in the text, readable at A4, screenshots free of sensitive data. -->
![Figure 13.1. Diagram clarifying a review point](img/review-figure.svg)
- Source: docs/<group>/img/review-figure.svg (or .mmd)   Alt: <text description of the figure>

## Definition of Done
- [ ] The Reviewer differs from the Engineer and shares no context.
- [ ] Section 2 states both what was reviewed and what was not.
- [ ] Every point has a level, file:line location, issue and proposal.
- [ ] Verdict PASSED only with 0 blocking points.
- [ ] "PASS" is not written as a test conclusion.
- [ ] From r2: every blocking point of the previous round has a status in section 4.
- [ ] Points needing a business decision are raised as CD-, not decided.
- [ ] Figures exist as files, each has a caption, is referenced in the text, readable at A4, no sensitive data in screenshots.

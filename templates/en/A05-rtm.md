---
id: DOC-RTM
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: BA
sources: SRS, CR-, test cases, backlog
links: DOC-SRS, DOC-DOMAIN-RULES
---
<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: show that every requirement is covered by a design element, a test and a task, and expose gaps before release.
Owner (writes): BA (BA updates the REQ/CR/RULE columns; Tester updates Test cases and status; PM updates Task).
Approver (signs off): PM. Reviewers (C): Tester, Engineer.
Save at: docs/01-business-analysis/rtm.md (one file per product).
Create when: the SRS reaches `review`. Update when: any REQ, test case, task or test result changes; at least at each gate 4 and 5.
Gate: (1) BA -> TA/Engineer needs REQs listed; (4) Tester -> PM needs status column current; (5) PM -> main needs no Must row empty.
Standard: ISO/IEC/IEEE 29148 (traceability, bidirectional).
Inputs: SRS, domain-rules.md, test cases, backlog. Length: one row per REQ.
Anti-patterns: rows filled from memory instead of the source files; PASS with no round and no report link; orphan
test cases or tasks with no REQ; a Must REQ with an empty Test cases cell.
Figures: none required, the matrix is itself a table; a diagram would duplicate it.
-->
# Traceability matrix

| REQ | CR | Domain rule | Spec/screen | Test cases | Task | Verification status |
|-----|----|-------------|-------------|------------|------|---------------------|
| REQ-031 | CR-014 | – | screens/reset.md | TC-101..106 | E3-07 | PASS r2 |

## Column definitions

| Column | Meaning | Allowed values |
|---|---|---|
| REQ | Requirement ID in the SRS (one row each, include NFR-) | `REQ-NNN`, `NFR-NNN` |
| CR | Change request it came from | `CR-NNN` or `–` |
| Domain rule | Rules the REQ depends on | `RULE-NNN` list or `–` |
| Spec/screen | Screen spec, ICD or spec file | path relative to docs/ or `–` |
| Test cases | Cases that verify the REQ | `TC-NNN`, range `TC-101..106`, never empty for Must |
| Task | Backlog task that implements it | `E<n>-NN` list |
| Verification status | Latest result and round | `NOT RUN`, `PASS rN`, `FAIL rN`, `HYPOTHESIS`, `WAIVED (CD-NNN)` |

Check script: every `Must` REQ has at least one test case and one task; every TC- and task points back to a REQ.

## Figures
<!-- [Optional] Diagrams are files in the repo (SVG or Mermaid source + rendered), checked before commit. One slot per figure; delete unused slots. -->
None required: the document is a table.

## Definition of Done
- [ ] Every REQ and NFR of the approved SRS has exactly one row
- [ ] Every Must REQ has at least one TC- and one task
- [ ] No test case or task exists that points to no REQ
- [ ] Verification status matches the latest test report (cites the round)
- [ ] `WAIVED` rows cite a CD- decision
- [ ] The check script ran with 0 gaps on the date in front-matter
- [ ] Any figures used exist as files (SVG or Mermaid source + rendered), each has a caption, is referenced in the text, and is readable at A4

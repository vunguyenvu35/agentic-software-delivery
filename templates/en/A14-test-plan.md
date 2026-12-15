---
id: DOC-TESTPLAN-NNN      # example: DOC-TESTPLAN-M1
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: Tester
sources: SRS (REQ-, RULE-, NFR-), SAD, ADR-, master plan, ISO/IEC/IEEE 29119-3
links: REQ-031, RULE-004, NFR-1, R1, E3-07
version: 0.1
---

<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: fix what is tested, how, and when to stop/exit, so "PASS" has a verifiable definition.
Owner (writes): Tester. Approver: PM (recorded in section 7). Reviewers (C): BA (REQ coverage), Engineer (environment), domain expert (golden tables).
Save at: docs/05-quality/test-plan-<milestone|feature>.md (for example test-plan-m1.md).
Create when: a milestone or feature with at least one new REQ starts, before the Engineer writes code (ch.7.3). Update when: REQ/NFR or environment changes, or after a postmortem; bump version.
Gate: "tests before code" (ch.7.3) and gate 4 (E.1); must be `approved` before the Engineer starts.
Standard: ISO/IEC/IEEE 29119-3 (Test plan: context, test items, features to be tested/not tested, approach, pass/fail criteria, suspension/resumption, deliverables, environment, staffing, schedule, risks).
Inputs: approved SRS, NFR table (ch.7.5), SAD, risk list. Length: 2-3 pages.
Anti-patterns: (1) vague exit criteria ("good enough") instead of numbers; (2) NFRs without threshold and measurement method; (3) not stating what is NOT tested and why; (4) copying REQ text instead of referencing IDs.
Figures (required): test pyramid / coverage by level, or an environment matrix diagram. Diagrams are repo files (SVG/PNG/Mermaid), rendered and checked before commit.
-->

# Test plan - <milestone/feature>   version: 0.1

## 1. Test items and scope: features tested, features not tested (why)
<!-- [Required] Test items (29119-3): specific builds/modules. Features not tested need a reason and a risk owner. -->
| Item | Tested? | Reason (if not) |
|------|---------|-----------------|
| Example: password reset by email | Yes | - |
| Example: SSO login | No | Outside CR-014 |

## 2. Requirements covered: REQ, RULE, NFR
<!-- [Required] One row per ID; Level uses the values of section 3. A REQ with no row is a coverage gap. -->
| ID | Test level | Test cases (TC-) | Threshold / measurement (for NFR) |
|----|------------|------------------|------------------------------------|
| REQ-031 | Golden | TC-101..TC-105 | - |
| NFR-1 | Performance | TC-201 | p99 < 100 µs, benchmark |

## 3. Strategy and levels: golden, unit, property, fuzz, performance, security, environment matrix, regression
<!-- [Required] Per level: used or not, who writes, tool, concrete criteria (ch.7.2). A level not used says "No" plus reason. -->
| Level | Used? | Written by | Tool / command | Scope |
|-------|-------|-----------|----------------|-------|
| Golden (table) | Yes | Tester + domain expert | `<command>` | REQ-031..035 |

## 4. Environment and test data
<!-- [Required] Environment: OS/runtime/versions/config; data: source, anonymisation, how to recreate. No real sensitive data. -->
- Environment: <...>   Data: <source, how to rebuild>

## 5. Entry criteria, exit criteria, suspension and resumption criteria
<!-- [Required] Each criterion verifiable by command or number. Exit must match gate 4: 0 blocker/major. -->
- Entry: handoff report with all evidence fields (A12); tests of section 2 committed on the feature branch.
- Exit: 100% golden cases green; 0 open blocker/major defects; every NFR meets its threshold; <other figures>.
- Suspension: <for example: build does not run, more than N blocker defects>. Resume when: <condition>.

## 6. Deliverables: test cases, reports, defect reports
<!-- [Required] List files and paths: A15 test-cases, A16 test-report, A17 defect-report. -->
- docs/05-quality/test-cases/, docs/05-quality/reports/ (test-report, DEF-NNN)

## 7. Schedule, assignments, plan approver
<!-- [Required] Table; the approver is the PM; no "TBD". -->
| Task | Person/role | Due |
|------|-------------|-----|
| Approve plan | PM | YYYY-MM-DD |

## 8. Test risks and mitigations
<!-- [Required] One row per risk, ID R-n or R1, with owner and action. -->
| ID | Risk | Level | Mitigation | Owner |
|----|------|-------|-----------|-------|

## Figures
<!-- [Required] Each figure: a repo file (SVG/PNG/Mermaid), captioned, referenced in the text, readable at A4, screenshots free of sensitive data. -->
![Figure 14.1. Test pyramid / coverage by level](img/testplan-pyramid.svg)
- Source: docs/<group>/img/testplan-pyramid.svg (or .mmd)   Alt: <text description of the figure>
![Figure 14.2. Environment matrix](img/testplan-matrix.svg)
- Source: docs/<group>/img/testplan-matrix.svg (or .mmd)   Alt: <text description of the figure>

## Definition of Done
- [ ] Every REQ/RULE/NFR in scope appears in section 2 with at least one TC- or a reason.
- [ ] Every NFR has a threshold and a measurement method.
- [ ] Exit criteria are numeric, verifiable and match gate 4.
- [ ] The "not tested" part has reasons.
- [ ] Section 4 is enough to rebuild the environment.
- [ ] No "TBD" left; open items are Q- IDs.
- [ ] PM approved, status `approved`, `version` bumped on each change.
- [ ] Figures exist as files, each has a caption, is referenced in the text, readable at A4, no sensitive data in screenshots.

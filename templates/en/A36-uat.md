---
id: DOC-UAT
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: BA
sources: SRS (approved), test report <DOC-ID>, CR-NNN
links: DOC-SRS, DOC-RTM, TC-NNN, CR-NNN
version: 0.1
---
<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: define how stakeholders accept the product against the requirements, and record who signed what.
Owner (writes): BA (plan); PM (sign-off record). Approver (signs off): Stakeholder (product owner), per row of section 6.
Reviewers (C): Tester, Domain expert, PM.
Save at: docs/01-business-analysis/uat.md (one per release or per feature; name uat-<release>.md for several).
Create when: the SRS is approved and system tests are planned. Update when: scenarios change, and after each UAT run (results, sign-off).
Gate: (6) PM -> Stakeholder; acceptance requires Tester PASS (gate 4) first, then UAT exit criteria met and sign-off recorded.
Standard: ISO/IEC/IEEE 29148 (validation); IEEE 829 / 29119-3 for test documentation.
Inputs: approved SRS, rtm.md, test report, test environment notes. Length: 2-4 pages.
Anti-patterns: scenarios not traced to REQ; signatures without a result; UAT run by the Engineer who built it; accepting with open
blocker defects; agent signing for the stakeholder.
Figures (required): scenario flow diagram (order of UAT scenarios, entry, exit, sign-off). Mermaid/SVG file.
-->
# UAT: <release/feature>   version: 0.1

## 1. Scope and objectives
<!-- [Required] Which REQs are accepted in this run, and what is out. -->
- Release / build: <tag or commit>     - Environment: <name, data>
- REQs in scope: <REQ-NNN list>     - Out of scope: <list>

## 2. Roles and responsibilities
<!-- [Required] People run UAT; agents prepare. -->
| Role | Name | Task |
|---|---|---|
| Stakeholder / product owner | <name> | Runs scenarios, accepts or rejects |
| BA | | Prepares scenarios, explains REQ |
| Tester (agent) | | Prepares environment and data, logs defects (DEF-) |
| PM | | Schedules, records sign-off |

## 3. Entry criteria
<!-- [Required] Checkable. -->
- [ ] SRS `approved`; system test report PASS (gate 4), 0 open blocker/major DEF-
- [ ] Environment and test data ready; build tag recorded

## 4. Scenarios
<!-- [Required] One row per scenario, in business language, each traced to at least one REQ. Use TC- IDs (type UAT). -->
| ID | Scenario (Given/When/Then) | REQ | Run by | Expected result | Result (PASS / FAIL / BLOCKED) | DEF- |
|---|---|---|---|---|---|---|
| TC-301 | Given a registered user, when they request a password reset, then they receive a link and can set a new password | REQ-031 | Stakeholder | Login works with the new password | | |

## 5. Exit criteria
<!-- [Required] Acceptance rule. -->
- All Must scenarios PASS; 0 open blocker/major DEF-; each Should failure has a CD- decision
- Minor defects logged in the backlog with IDs

## 6. Sign-off record
<!-- [Required] Filled by humans only. An agent never signs for a stakeholder. -->
| Stakeholder | Role | Scope accepted (REQ-) | Decision (Accepted / Accepted with conditions / Rejected) | Conditions (CD-/DEF-) | Date | Signature / evidence |
|---|---|---|---|---|---|---|

## Figures
<!-- [Required] Diagrams are files in the repo (SVG or Mermaid source + rendered), checked before commit. One slot per figure; delete unused slots. -->

![Figure 5.1. UAT scenario flow](img/uat-flow.svg)
- Source file: docs/img/uat-flow.mmd or .svg
- Alt text: Entry check, scenarios in order, exit check, sign-off

## Definition of Done
- [ ] Every in-scope REQ has at least one scenario, and every scenario cites a REQ
- [ ] Entry and exit criteria are checkable, not opinions
- [ ] Each scenario has an owner who is not the Engineer of the feature
- [ ] Results recorded for every scenario; failures have a DEF- ID
- [ ] Sign-off table filled by named stakeholders, with date and decision
- [ ] rtm.md updated with UAT results
- [ ] No "TBD"; open items are Q- or CD- IDs
- [ ] Required figures exist as files (SVG or Mermaid source + rendered), each has a caption, is referenced in the text, and is readable at A4

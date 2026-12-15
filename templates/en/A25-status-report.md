---
id: status-report-YYYY-MM-DD
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: PM
sources: <backlog, test report, CI, risk register, schedule-change log>
links: <milestone, pending CD-, changed R-, finished E->
---
<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: tells the stakeholder in 2 minutes the overall status, what they must decide, and the risks, without opening each file.
Owner (writes, R/A): PM. Recipient (I): stakeholder. Reviewers (C): Tester (section 6), Engineer (section 2).
Save at: docs/06-governance/reports/YYYY-MM-DD-status-report-<period>.md (e.g. 2026-12-11-status-report-week-50.md).
Create when: at the end of each week or milestone, and after each flow completes. Update when: never after sending; issue a new report if wrong.
Gate: gate 6 (E.1) "PM → Stakeholder": what was done, test results, open items, decisions needed; step 6 of the seven steps.
Standard: project status reporting (PMBOK).
Inputs: backlog.md, risk-register.md, the latest test report, the master plan and schedule-change log, CI.
Length: one page, 30-60 lines.
Figures (required): status board with a milestone timeline: plan versus forecast, marked Green/Amber/Red. Diagrams are repo files (SVG or Mermaid source plus rendered output), checked before commit; never images pasted from chat.
Anti-patterns: (1) Green status despite a slipping milestone or overdue CD; (2) listing activities ("meetings, writing docs") instead of results; (3) quality figures with no source or from memory; (4) burying the decisions needed at the end.
-->
# Status report - <week/milestone>   Overall status: Green / Amber / Red
<!-- [Required] One colour. Green: on plan. Amber: slipping but inside the buffer, or a CD falls due next period. Red: a milestone will slip beyond the buffer, a blocker/major defect is open, or an overdue CD is blocking work. Give the reason for the colour in one sentence. -->
Example: Amber, because CD-08 is 3 days overdue and blocks E3-09.

## 1. Done (tasks, PRs)
<!-- [Required] Table; only work that passed gates 4 and 5. -->
| ID | Result | PR/commit | Test report |
|---|---|---|---|
| E3-07 | Password reset by email | #42 | test-report r2 PASS |

## 2. In progress (flows, current step)
<!-- [Required] Taken from the running-flows table in the backlog. -->
| ID | Current step | Round | Blocked by |
|---|---|---|---|
| E3-09 | 1. Analysis | – | CD-08 |

## 3. Stakeholder decisions needed (CD-, deadline)
<!-- [Required] Keep it where it is read early; write "none" if empty. -->
| CD | Question | Deadline | Blocked work |
|---|---|---|---|
| CD-08 | Which columns does the CSV need? | 2026-12-20 | E3-09 |

## 4. New or changed risks
<!-- [Required] Only risks new or changed in level this period; point to the R-ID in the risk register. -->
- R4 (new): <risk>; Level High; mitigation: <...>; owner: <role>

## 5. Progress against plan (milestone, slippage)
<!-- [Required] One row per milestone; slippage in days with a reason; if the schedule changed, point to the schedule-change log line. -->
| Milestone | Planned | Forecast | Slip (days) | Reason |
|---|---|---|---|---|
| M2 | 2027-01-15 | 2027-01-19 | +4 | CD-08 late |

## 6. Quality (tests, open defects by severity, incidents)
<!-- [Required] Figures come from the test report and CI, with the report named. -->
- Tests: <passed>/<total> green (source: <report>). Open defects: blocker <n>, major <n>, minor <n>, trivial <n>. Incidents: <DEF-/postmortem or "none">.

## 7. Next period
<!-- [Required] 3-7 items, each with a backlog ID. -->
- E3-09: continue once CD-08 is answered.

## Figures
<!-- [Required] Status board with a milestone timeline: plan versus forecast, marked Green/Amber/Red. Each figure: a source file in the repo, a caption, alt text, and a reference in the text.  -->
![Figure N.x. <caption: what the figure shows>](img/status-timeline.svg)
- Source: `docs/<group>/img/status-timeline.svg` (or `status-timeline.mmd` with rendered output)
- Alt text: <one-sentence description for readers who cannot see the figure>

## Definition of Done
- [ ] Overall status is one colour with a one-sentence reason matching the colour rule.
- [ ] Section 3 lists every pending CD with its deadline; no overdue CD under a Green status.
- [ ] Section 1 contains only work that passed gates 4 and 5, each with a test report reference.
- [ ] Section 5 gives the slip in days per milestone; a schedule change has a line in the schedule-change log.
- [ ] Section 6 figures cite a report or CI as source.
- [ ] Every ID (E-, CD-, R-, DEF-) exists in its source document.
- [ ] No "TBD" remains; unclear items are Q- or CD- IDs.
- [ ] Length is one page.
- [ ] Figures exist as files (SVG or Mermaid source plus rendered output), each has a caption, is referenced in the text, is readable at A4, and no text-only screenshot stands in for a diagram.

---
id: DOC-MASTER-PLAN
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: PM
sources: <DOC-CONTEXT, CR-, SRS, stakeholder decisions CD-, estimates basis>
links: <DOC-CONTEXT, docs/04-planning/backlog.md, R1.., CD-, DOC-PROCESS>
version: 0.1
---

<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: let the stakeholder approve what will be delivered, when, by whom and at what cost, and let the PM control scope changes against a written baseline.
Owner (writes): PM. Approver (signs off): stakeholder with decision rights. Reviewers (C): BA, TA, Tester, Engineer.
Save at: docs/04-planning/master-plan.md (one file; bump `version` on each approved change).
Create when: after DOC-CONTEXT is approved and before the first milestone starts. Update when: scope, milestone dates, budget or cut order change; always add a row to section 2 first. Review every milestone.
Gate: required before items are "Selected" (section 3.2); milestone completion criteria are checked at gate 5 (PM to main). Needs status approved.
Figures (required): milestone timeline (Gantt) showing buffer and cut points + dependency graph of milestones/work packages. Diagrams are SVG or Mermaid files in the repo, rendered and checked before commit.
Standard: PMBOK (schedule, scope, resource and risk management).
Inputs: docs/00-overview/context.md, process.md, CRs, SRS if it exists, past token and time figures. Length: 70-110 lines; backlog detail lives in backlog.md, not here.
Anti-patterns: (1) A single-point estimate with no buffer or assumptions. (2) Milestones with "done when it is ready" instead of a measurable criterion. (3) Changing dates without a row in the schedule change log. (4) No "never cut" list or no Won't items.
-->

# Master plan - <project name>   version: 0.1

## 1. Vision and measurable success criteria
<!-- [Required] Copy the goal in one sentence and link SC- IDs from DOC-CONTEXT; do not invent new targets. -->

## 2. Schedule change log
<!-- [Required] Newest row first. No schedule change without a row. -->
| Date | Change | Reason |
|---|---|---|
| YYYY-MM-DD | Baseline created | Approved by <name> |

## 3. Scope by commitment (MoSCoW)
<!-- [Required] Every item points to REQ- or CR-. Won't items need a reason. -->
| Level | Item | REQ/CR | Reason or note |
|---|---|---|---|
| Must | Password reset by email | REQ-032 | No release without it |
| Won't | Reset by SMS | CR-015 | Out of scope for 1.0; Q-03 |

## 4. Milestones and completion criteria
<!-- [Required] Each milestone has a date range, a measurable "done when" and the gate that checks it. -->
| MS | Name | Target date | Done when (measurable) | Depends on |
|---|---|---|---|---|
| M1 | Core flow | YYYY-MM-DD | All Must REQs of group A have PASS test report | none |

## 5. Work breakdown structure (WBS) and dependencies
<!-- [Required] Epics to work packages, each with an owner role. Task-level rows live in backlog.md (E1-05 format). -->
| WBS | Work package | Role | Milestone | Depends on |
|---|---|---|---|---|
| 1.1 | Analysis of reset flow (SRS section 3) | BA | M1 | CD-02 |

## 6. Estimates and buffer
<!-- [Required] Three-point per milestone; commitment = base + buffer. State assumptions. -->
| MS | Optimistic | Base | Pessimistic | Buffer | Estimate risk |
|---|---|---|---|---|---|
| M1 | 3 weeks | 4 | 6 | 1 | Unclear special cases |

Assumptions: <Example: 1 developer about 30 hours/week; agents draft specs and tests, the developer reviews.>

## 7. Resource and role plan
<!-- [Required] Which roles are active, who supervises, and from which milestone. Link the RACI from process.md. -->
| Role | Agent/person | Active from | Load | Notes |
|---|---|---|---|---|
| Engineer | agent + reviewer <name> | M1 | high | Branch per item |

## 8. Budget of tokens and time
<!-- [Required] Budget per level (section 4.11): about twice the median of past items; before data exists mark "hypothesis" with a Q- ID. -->
| Item | Budget | Basis | Actual (update weekly) |
|---|---|---|---|
| Level 0 item, tokens | <number> | hypothesis, Q-05 | |
| Level 2 feature, tokens | <number> | | |
| Human review time per milestone | <hours> | | |

## 9. Quality strategy, NFRs and release gate
<!-- [Required] Link NFR- IDs, DoR and DoD (section 7.4), and the release gate that applies. -->

## 10. Cut order and never-cut list
<!-- [Required] Order agreed now, not under pressure. -->
1. Should items move to the next release. 2. <next cut>. Never cut: tests, security, mandatory legal steps.

## 11. Risks
<!-- [Required] Pointer only: docs/04-planning/risk-register.md (R1, R2...). List the top 3 here by ID. -->

## 12. Open questions and stakeholder decisions
<!-- [Required] Q- and CD- IDs with deadline and the milestone each blocks. -->

## Figures
<!-- [Required] Source file in the repo (SVG or Mermaid), rendered image, caption, referenced in the text, readable at A4. -->
![Figure 1. milestone timeline with buffer, and a dependency graph](img/milestone-timeline.svg)
- Source file: img/milestone-timeline.mmd (or .svg)
- Alt text: <one sentence describing what the figure shows>

## Definition of Done
- [ ] Every Must item points to a REQ- or CR- ID; Won't items have reasons.
- [ ] Every milestone has a measurable "done when" and a target date.
- [ ] Estimates are three-point with a buffer and written assumptions.
- [ ] Dependencies are listed and contain no cycles.
- [ ] Token and time budgets exist; unmeasured values are hypotheses with a Q- ID.
- [ ] Cut order and never-cut list are written.
- [ ] The risk register is linked and the schedule change log has a baseline row.
- [ ] Stakeholder approved it (status approved); no "TBD" remains.
- [ ] Figures exist as files (SVG or Mermaid source + rendered), each has a caption, is referenced in the text, and is readable at A4.

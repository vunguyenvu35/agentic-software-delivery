---
id: risk-register
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: PM
sources: <master plan, retro, test report, incident, expert opinion (name the role)>
links: <master-plan, backlog, related ADR-, CD->
---
<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: records what could derail the plan, each with an owner and a mitigation, so it is handled before it becomes a problem.
Owner (writes, R/A): PM. Approver (signs off): project owner. Reviewers (C): TA, Security, SRE, Engineer, Tester.
Save at: docs/04-planning/risk-register.md (one file; rows are never deleted, closed risks change status).
Create when: the master plan is drafted. Update when: a new risk appears, a risk changes level, an incident happens, at every milestone or status report.
Gate: master plan section 7 (risk register); status report section 4 draws from here.
Standard: risk management (PMBOK).
Inputs: master-plan.md, backlog.md, the latest test report and retro.
Length: one line per risk; typically 5-20 lines.
Figures (required): risk heat map 3x3: Probability x Impact axes, each cell listing R IDs. Diagrams are repo files (SVG or Mermaid source plus rendered output), checked before commit; never images pasted from chat.
Anti-patterns: (1) a generic risk ("schedule slips") with no cause; (2) a mitigation of "monitor" with no action; (3) no owner, or the owner is "the whole team"; (4) an agent scoring Probability/Impact with no basis.
-->
# Risk register
<!-- [Required] One table; IDs are R1, R2... never reused. -->

| R | Risk | Cause | Probability | Impact | Level | Mitigation | Early warning | Owner | Status | Updated |
|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Reset links are abused to probe which accounts exist | Responses differ between existing and unknown emails | Medium | High | High | Identical responses; rate limiting (ADR-012); threat model TM-005 | Sudden rise in reset requests from one IP | Security | In progress | YYYY-MM-DD |

## Column definitions
| Column | Meaning | Allowed values |
|---|---|---|
| R | Risk ID | `R<number>` |
| Risk | What could happen, one "if... then..." sentence | specific, not generic |
| Cause | Why it could happen | one sentence, sourced, or "hypothesis" with a Q-NN |
| Probability | Likelihood | Low / Medium / High |
| Impact | Consequence for scope, schedule, quality, legal | Low / Medium / High |
| Level | Derived from Probability and Impact | High if one is High and the other at least Medium; Low if both Low; otherwise Medium (reference rule; record in process.md if changed) |
| Mitigation | Action to reduce or accept | concrete action; point to E-NN, ADR-, CD- where relevant |
| Early warning | Something observable before the risk occurs | measurable or visible |
| Owner | One role accountable | one role from the RACI |
| Status | Current state | Open / In progress / Occurred / Closed (with reason) |
| Updated | Date the row was last changed | YYYY-MM-DD |

## Figures
<!-- [Required] Risk heat map 3x3: Probability x Impact axes, each cell listing R IDs. Each figure: a source file in the repo, a caption, alt text, and a reference in the text.  -->
![Figure N.x. <caption: what the figure shows>](img/risk-heatmap.svg)
- Source: `docs/<group>/img/risk-heatmap.svg` (or `risk-heatmap.mmd` with rendered output)
- Alt text: <one-sentence description for readers who cannot see the figure>

## Definition of Done
- [ ] Each risk has a unique R ID and is written as "if... then...".
- [ ] Probability and Impact are each Low/Medium/High; Level matches the rule.
- [ ] Each risk has exactly one Owner who is a role.
- [ ] Each mitigation is a concrete action, not just "monitor".
- [ ] Each High risk has an Early warning and a mitigation tied to a backlog item or ADR.
- [ ] Closed risks stay in the table with the closing reason.
- [ ] The Updated date is no older than the latest milestone.
- [ ] No "TBD" remains; unconfirmed items are "hypothesis" with a Q-NN.
- [ ] Figures exist as files (SVG or Mermaid source plus rendered output), each has a caption, is referenced in the text, is readable at A4, and no text-only screenshot stands in for a diagram.

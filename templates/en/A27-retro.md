---
id: retro-<milestone>
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: PM
sources: <test reports, handoff reports, review records, backlog, cost report, schedule-change log>
links: <milestone, finished E-, DEF-, R-, ADR- or the process.md section proposed for change>
---
<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: turns a milestone/sprint's figures and incidents into process changes that have an owner.
Owner (writes, R/A): PM. Reviewers (C): every participating role (Engineer, Tester, BA, TA, Reviewer). Approver of process changes: the stakeholder, if gates, roles or scope change.
Save at: docs/06-governance/retro-<milestone>.md (e.g. retro-M1.md) or docs/06-governance/retro/YYYY-MM-DD-retro-<milestone>.md; record the choice in process.md.
Create when: at the end of each milestone or sprint, and after a major incident. Update when: the stakeholder decides the proposals in section 4.
Gate: none of its own; proposed process changes go to stakeholder approval and then into process.md.
Standard: none (retrospective as in Agile practice; figures per section 4.11 of the book).
Inputs: the period's test and handoff reports, backlog (Tokens column), schedule-change log, the previous retro.
Length: 30-60 lines.
Figures (required): trend chart of the section 1 metrics across periods (line or bar). Optional if this is the first retro (no previous period). Diagrams are repo files (SVG or Mermaid source plus rendered output), checked before commit; never images pasted from chat.
Anti-patterns: (1) approximate figures with no source; (2) "what got stuck" stating feelings, not events; (3) proposals with no owner or deadline; (4) an agent applying a process change before it is approved.
-->
# Retro - <milestone/sprint>
<!-- [Required] State the period's dates and the items it covers (from E-NN to E-NN). -->

## 1. Figures: average FAIL rounds, spec gaps, escaped defects, schedule slippage
<!-- [Required] Every number has a source and is compared to the previous period; if missing, write "not measured" and create an item to measure it. -->
| Metric | This period | Previous | Source |
|---|---|---|---|
| Average FAIL rounds per item | 1.4 | 2.0 | test reports r1..r3 |
| Spec gaps raised | 3 | 5 | handoff reports |
| Defects escaped after PASS | 0 | 1 | DEF-… |
| Schedule slip (days) | +4 | 0 | schedule-change log |
| Average tokens per item by level | level 0: 20k; level 2: 180k | – | Tokens column in backlog |

## 2. What went well
<!-- [Required] 2-5 entries, each an event with an ID or a figure, not a general remark. -->
- Tests written first caught 3 spec gaps early (E3-07).

## 3. What got stuck
<!-- [Required] 2-5 entries, each stating the event, the consequence, and the known root cause (or "hypothesis" with a Q-NN). -->
- CD-08 was answered 6 days late and E3-09 waited (cause: no deputy when the stakeholder was away).

## 4. Proposed process changes (owner, needs stakeholder approval?)
<!-- [Required] Each proposal has a concrete action, an owner, a deadline and an approval flag. Changing gates, roles or scope needs stakeholder approval. Once approved, update process.md or write an ADR. -->
| # | Proposal | Basis (sections 1-3) | Owner | Deadline | Needs stakeholder approval | Status |
|---|---|---|---|---|---|---|
| 1 | Name a deputy decision maker for absences | section 3 | PM | YYYY-MM-DD | yes | pending |

## Figures
<!-- [Required] Trend chart of the section 1 metrics across periods (line or bar). Each figure: a source file in the repo, a caption, alt text, and a reference in the text.  -->
![Figure N.x. <caption: what the figure shows>](img/metrics-trend.svg)
- Source: `docs/<group>/img/metrics-trend.svg` (or `metrics-trend.mmd` with rendered output)
- Alt text: <one-sentence description for readers who cannot see the figure>

## Definition of Done
- [ ] Every figure in section 1 has a source and a previous-period column (or "not measured" with a measuring item).
- [ ] Sections 2 and 3 each cite a concrete event or ID per entry.
- [ ] Every proposal in section 4 has an owner, a deadline and a basis.
- [ ] A proposal that changes gates, roles or scope is flagged "needs stakeholder approval = yes".
- [ ] No proposal has been applied before approval.
- [ ] Approved proposals are in process.md or an ADR, and their work is in the backlog.
- [ ] No "TBD" remains; the TEMPLATE GUIDE block is deleted.
- [ ] Figures exist as files (SVG or Mermaid source plus rendered output), each has a caption, is referenced in the text, is readable at A4, and no text-only screenshot stands in for a diagram.

---
id: backlog
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: PM
sources: <CR-, master plan, planning meeting, test report>
links: <master-plan, risk-register, blocking CD- items>
version: 0.1
---
<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: the single place for all work, so everyone knows each item's state and which items may start.
Owner (writes, R/A): PM. Approver (signs off): whoever sets priority in the operating model (PO, team lead, project owner). Reviewers (C): BA, TA, Tester.
Save at: docs/04-planning/backlog.md (one file; split by epic). The PM is the only one who edits it; exceptions are listed in process.md.
Create when: the project starts or the master plan exists. Update when: a new CR arrives, state changes, a task finishes, the schedule changes, at the end of every flow.
Gate: the PM changes state per the lifecycle in section 3.2; agents start only items in "Selected"; gate 5 (E.1) requires the backlog updated before merge.
Standard: none (sections 3.2, 8.5, 4.11 of the book).
Inputs: master-plan.md, approved change requests, srs.md, risk-register.md.
Length: one line per item; the file grows with the item count.
Figures (required): state board: columns are the lifecycle states of section 3.2, cards are backlog items, generated from the table in section 2. Diagrams are repo files (SVG or Mermaid source plus rendered output), checked before commit; never images pasted from chat.
Anti-patterns: (1) "Acceptance criteria" cell says "works well"; (2) an item with no REQ, or a REQ with no item (empty coverage); (3) an agent setting state to "Selected" itself; (4) an item larger than L left unsplit.
-->
# Backlog
<!-- [Required] The running-flows table at the top (section 10.4), then the epics. -->

## 1. Running flows
| ID | Feature | Requester | Current step | Round | Blocked by | Branch |
|---|---|---|---|---|---|---|
| E3-07 | Password reset | PO | 4. Testing | r2 | – | `feat/E3-07-reset-password` |

## 2. Items by epic
<!-- [Required] One heading `### E<n> - <name>` per epic; one line per item. ID = E<epic>-<number>, never reused. -->
| ID | Description | Type | Level | REQ | Requester | Role | MS/Sprint | MoSCoW | Size | Acceptance criteria | Depends on | State | Tokens | Review min |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3-07 | Users reset their password by email | feature | 2 | REQ-031…034 | PO | EN | S5 | Must | L | Cases TC-031..034 green; link expires after 30 minutes | E3-06 | Awaiting test | 180k | 25 |

## 3. Column definitions
| Column | Meaning | Allowed values |
|---|---|---|
| ID | Item code, used in branches, reports, CRs | `E<epic>-<number>`, e.g. E1-05 |
| Description | One sentence stating the outcome | up to 120 characters |
| Type | Classification | feature / change / defect / technical debt |
| Level | Process level (section 4.8) | 0 / 1 / 2; for level 2 with the full team write `2, full team: <reason>` |
| REQ | Related requirements | `REQ-NNN`; "–" for governance work |
| Requester / Role | Who asked; main role doing it | roles from the RACI |
| MS/Sprint | Milestone or sprint | M1, S5; per operating model |
| MoSCoW | Commitment level | Must / Should / Could / Won't (Won't needs a reason) |
| Size | Estimate | S ≤ 0.5 day / M ≤ 2 days / L ≤ 5 days; larger must be split |
| Acceptance criteria | Verifiable done condition | measurable; point to TC- or a command |
| Depends on | Items that must finish first | item ID, `CD-NNN`, `ADR-NNN`; a code task depends on its test task |
| State | Lifecycle of section 3.2 | New / Triaged / Ready / Selected / In progress / Awaiting test / Done; side: Blocked (with reason), Cancelled (with reason), Split (with smaller-item IDs), Deferred (with the weekly limit's reset date, section 4.14) |
| Tokens | Tokens spent (section 4.11) | number from the tool's cost report; optional |
| Review min | Time people spend reading and approving the item's decision requests, spec, ADRs and diff (section 4.11) | minutes, logged by the reviewer; optional |

## 4. Requirement coverage
<!-- [Required] Every REQ has at least one item; check with a script. -->
| REQ | Item (ID) | Covered |
|---|---|---|
| REQ-031 | E3-07 | yes |

## 5. Stakeholder items
<!-- [Required if any] Ordered by priority; each has a deadline and a reason. -->
| CD | Question | Deadline | Blocked work | Why |
|---|---|---|---|---|
| CD-08 | Which columns does the CSV need? | 2026-12-20 | E3-09 | BA cannot continue analysis |

## Figures
<!-- [Required] State board: columns are the lifecycle states of section 3.2, cards are backlog items, generated from the table in section 2. Each figure: a source file in the repo, a caption, alt text, and a reference in the text.  -->
![Figure N.x. <caption: what the figure shows>](img/backlog-board.svg)
- Source: `docs/<group>/img/backlog-board.svg` (or `backlog-board.mmd` with rendered output)
- Alt text: <one-sentence description for readers who cannot see the figure>

## Definition of Done
- [ ] Every item has a unique ID, Type, Level, Size and a valid State.
- [ ] Every item has measurable Acceptance criteria; none says "works well".
- [ ] Every REQ has at least one item; the coverage table matches.
- [ ] Each code task depends on its corresponding test task.
- [ ] "Blocked" and "Cancelled" items have a reason; Won't items have a reason.
- [ ] No item larger than size L remains unsplit.
- [ ] Every "In progress" item was once "Selected" (someone chose it).
- [ ] No "TBD" remains; open questions are Q- or CD- IDs.
- [ ] Figures exist as files (SVG or Mermaid source plus rendered output), each has a caption, is referenced in the text, is readable at A4, and no text-only screenshot stands in for a diagram.

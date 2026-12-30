---
id: DOC-PROCESS
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: PM
sources: <process agreed by the stakeholder on date, chapters 3, 4, 5 of the book, ISO/IEC/IEEE 29148 etc.>
links: <DOC-CONTEXT, DOC-MASTER-PLAN, ADR-NNN for added roles>
version: 0.1
---

<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: fix how this project runs (model, levels, gates, folders, IDs, roles) so agents never guess the process and the PM can see what is missing.
Owner (writes): PM. Approver (signs off): stakeholder with decision rights. Reviewers (C): BA, TA, Tester, Engineer.
Save at: docs/00-overview/process.md (one file; bump `version` on each approved change).
Create when: before the first request, together with AGENTS.md. Update when: the model, a gate, a level condition, a folder, an ID prefix or a role changes; the gaps table every milestone.
Gate: required before any item is "Selected"; every gate in E.1 checks against the rules written here. Needs status approved.
Figures (required): (1) process flow of the default path and the seven steps with roles and gates, (2) level decision diagram (escalation conditions to level 0/1/2, fast lane, default path or full team). Diagrams are SVG or Mermaid files in the repo, rendered and checked before commit.
Standard: PMBOK (process tailoring); gap table per section 5.7.
Inputs: AGENTS.md, docs/00-overview/context.md, chapters 2-5 and E.1 of the book. Length: 90-125 lines; adapt, do not rewrite the book.
Anti-patterns: (1) Copying the book without adapting role names, gates and paths. (2) A gap table that lists everything as "Current" with no file named. (3) Roles added with no entry in section 8. (4) Gates described by opinion ("looks good") instead of a checkable condition.
-->

# Process - <project name>   version: 0.1

## 1. Operating model
<!-- [Required] Fill every line; the PM must not guess these (section 3.2). -->
- Development: <Scrum 2-week sprints | Kanban WIP=3 | milestones>; priority set by <PO/project owner>.
- Bugs and operations: <Kanban/SLA>; blockers inserted immediately, notify <person>.
- New requests: PM triages, BA analyses, backlog state "New"; only work on items in state "Selected".
- Inserting work mid-cycle: <never | blockers only | via PM + project owner>.
- Cadence: <planning/review/retro or weekly report on day X>.

## 2. Process levels
<!-- [Required] Keep the three levels and the escalation list; adapt numbers (minutes, lines, files) to the project. -->
| Level | Examples | Conditions | Flow | Documents |
|---|---|---|---|---|
| 0 Quick fix | Typo, config with no behaviour change | Under 30 minutes; no behaviour, security, data or API impact | Engineer, Tester, PM merges | A28 ticket + 1 backlog line |
| 1 Small task | Minor bug, small tweak | Half a day; behaviour in 1-3 sentences | PM criteria, Engineer test-first, Tester, PM merges | A28 ticket |
| 2 Feature, default path | Everything else | Size M or L, or any escalation condition | One agent writes, one agent checks with a clean context (section 4.9) | A24 decision requests, short spec, A12 handoff, A16 test report |
| 2 Feature, full team | Changing the payment flow, retyping a column in use | Any full-team condition below | Seven steps (section 4.1) | Full set by role |

Escalation to level 2: authentication, authorisation, payments, personal data or secrets; schema, migration, API, ABI or stored format; user-visible default or stakeholder decision; criteria not writable in 1-3 sentences; estimate exceeds level or second FAIL of a level 0–1 item.
The full team is needed when (section 4.8): authentication, authorisation, payments, personal data or secrets are touched; a schema, API, ABI or stored format changes in a way that breaks compatibility or is hard to reverse; audit evidence is needed; the project has several people, a long life and its own business conventions; the score is 9 or more (if the score table is used). Changes that only add (a nullable column, a new endpoint) take the default path. The PM records why the full team was chosen in the backlog.
Repeated FAILs (section 4.5): on the second, escalate (level 0–1) or split into 2-3 items and classify each again (level 2); on the third, go back to the latest `good/<ID>` tag on a new branch and ask <decision owner>. The PM tags after each merge once the full suite is green.
Fast lane (level 0): <allowed paths, max lines and files, allowlist of file types>. Score table (section 4.12): <used / not used>.

## 3. Steps and gates
<!-- [Required] One row per step; each gate is a condition a script or reviewer can check. Adapt from sections 4.1, 4.9 and E.1. -->
Default path (section 4.9):
| # | Who | Produces | Gate to next step (checkable) |
|---|---|---|---|
| 1 | Writing agent | Decision requests, short spec | Requests answered; spec `approved`, with acceptance criteria |
| 2 | Checking agent, session 1 | Acceptance tests on the feature branch | Tests fail in the right places, committed before the code |
| 3 | Writing agent | Code, unit tests, handoff report | Tests green locally; acceptance tests' expected values unchanged |
| 4 | Checking agent, new session | Test report | PASS: 0 blocker/major, report saved |
| 5 | PM (main session) | Merge, `good/<ID>` tag | CI green; full suite green on main |

Full team, seven steps (section 4.1):
| # | Role | Produces | Gate to next step (checkable) |
|---|---|---|---|
| 1 | BA | SRS, user stories, RTM | SRS `approved`; every REQ has acceptance criteria |
| 4 | Tester | Test report | PASS: 0 blocker/major, report saved |

Rules: every change on a branch; only the PM merges; main always green; reports in `docs/<group>/reports/` named `YYYY-MM-DD-<type>-<topic>.md`. Exceptions to branch rule: <decision requests answered by the stakeholder; backlog updates by the PM>.
Builds (section 4.13): every build and heavy job runs through `tools/build-once.sh`, one at a time on the machine; the Engineer runs `build` at handoff, the Tester `get`, the PM `build` after merging (reused if the source is unchanged). Build command and outputs: `build-once.conf`. Maximum wait: <30 minutes>.
Weekly ceiling (section 4.14): <80%> of the account's weekly limit for all projects, enforced by `usage-guard.py`; from <75%> no work is handed to new or existing agents except to finish work in progress; from <80%> running agents wrap up and stop. Blocked items become Deferred in the backlog. Only <decision owner> reopens and approves the order after the reset. Real figure read by the script; checked against the app by: <person, weekly>.

## 4. Folder map
<!-- [Required] One fixed place per document type; record renamed or added folders (e.g. 07-<custom>). -->
| Folder | Main documents | Owning role | Templates |
|---|---|---|---|
| `docs/00-overview/` | context.md, process.md, glossary | PM | A30, A32 |
| `docs/04-planning/` | master-plan.md, backlog.md, risk register | PM | A22, A23, A31 |

## 5. ID prefixes
<!-- [Required] Keep the book's prefixes; do not add new ones without a recorded decision (ADR or dated entry). -->
| Prefix | Meaning | Example |
|---|---|---|
| REQ- / RULE- / NFR- | Requirement / domain rule / non-functional requirement | REQ-032 |
| CR- / CD- / ADR- | Change request / stakeholder decision / architecture decision | CD-02 |
| DEF- / TC- / Q- / R / E1-05 | Defect / test case / question / risk / backlog task | Q-03 |
| US- / SDP- / TM- / MIG- / RB- / DOC- | Story / screen spec / threat model / migration / runbook / other doc | DOC-PROCESS |

## 6. Roles and RACI
<!-- [Required] Active roles only; every row has exactly one A. -->
| Item | PM | BA | Domain | Engineer | Tester |
|---|---|---|---|---|---|
| Requirements to spec | A | R | C | I | I |

## 7. Gaps against the standard
<!-- [Required] One row per standard document. "Current" names a real file or "To create" (also added to the backlog). PM reviews every milestone. -->
| Standard document | Current | Gap | Backlog item |
|---|---|---|---|
| SRS (29148) | spec/requirements.md | Not numbered; no REQ IDs | E0-03 |
| Traceability matrix | To create | Missing REQ to test direction | E0-04 |

## 8. Added roles log
<!-- [Required if any role was added; otherwise write "none". One row per role, link the A29 file. -->
| Date | Role | Decision (ADR-) | Definition file | Verdict at retro |
|---|---|---|---|---|
| YYYY-MM-DD | Compliance | ADR-012 | .claude/agents/compliance.md | keep |

## Figures
<!-- [Required] Two figures: default-path and seven-step flow with gates, and level/escalation decision. Source file in the repo (SVG or Mermaid), rendered, captioned, referenced in text, readable at A4. -->
![Figure 1. Default path and seven steps, roles and gates](img/process-flow.svg)
- Source file: img/process-flow.mmd (or .svg)
- Alt text: <one sentence describing what the figure shows>

![Figure 2. Choosing the process level and the fast lane](img/level-decision.svg)
- Source file: img/level-decision.mmd (or .svg)
- Alt text: <one sentence describing what the figure shows>

## Definition of Done
- [ ] Operating model, priority owner and mid-cycle insertion rule are written.
- [ ] Levels 0/1/2 have conditions and the escalation list is adapted to the project.
- [ ] Every gate is a checkable condition, not an opinion.
- [ ] Folder map and ID prefixes match what exists in the repo.
- [ ] RACI has exactly one A per row.
- [ ] The gaps table names a real file or "To create" with a backlog item for every standard document.
- [ ] Added roles are logged, or "none" is written.
- [ ] Figures exist as files (SVG or Mermaid source + rendered), each has a caption, is referenced in the text, and is readable at A4.
- [ ] The stakeholder approved it (status approved); no "TBD" remains.

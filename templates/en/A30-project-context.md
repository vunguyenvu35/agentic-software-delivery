---
id: DOC-CONTEXT
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: PM
sources: <stakeholder brief, CR-, contract, meeting date, existing documents>
links: <CR-, DOC-PROCESS, DOC-MASTER-PLAN, glossary file>
---

<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: give every agent a one-page project brief (charter) so it can start with a minimal context pack instead of reading all of docs/.
Owner (writes): PM. Approver (signs off): stakeholder with decision rights. Reviewers (C): BA, TA.
Save at: docs/00-overview/context.md (one file per project, fixed name).
Create when: before the first request is taken in (chapter 3). Update when: goal, scope, stakeholders, constraints or success criteria change; review at every milestone.
Gate: required before step 1 (BA analysis); the master plan and SRS cite it. Needs status approved.
Figures (required): context diagram (project/product in the centre, stakeholders and external systems around it, arrows labelled with what flows). Diagrams are SVG or Mermaid files in the repo, rendered and checked before commit.
Standard: PMBOK (project charter).
Inputs: the stakeholder's brief, AGENTS.md, any contract or existing documents. Length: 1 page, 40-70 lines; link instead of copying.
Anti-patterns: (1) Invented goals or stakeholders not found in the brief. (2) Scope with no "out" list. (3) Success criteria with no number or check ("users are happy"). (4) Growing past one page by pasting the SRS or glossary.
-->

# Project context - <project name>

## 1. Summary and goal
<!-- [Required] What the project is, for whom, and the problem it solves, in 3-5 sentences, no solution detail. Cite the source. -->
Example: A web app that lets customers reset their own password, so support receives fewer reset tickets. Source: CR-014.

## 2. Scope
<!-- [Required] Two lists. Every "out" item gets a reason; unclear items become Q- IDs, not guesses. -->
| In scope | Out of scope | Reason for out |
|---|---|---|
| Password reset by email | Reset by SMS | Not requested; Q-03 asks whether wanted later |

## 3. Stakeholders
<!-- [Required] Real people or roles only. State who holds decision rights. -->
| Name or role | Interest | Decision rights | Contact or channel |
|---|---|---|---|
| Product owner | Sets priority, answers CD- items | Scope, price, defaults | <channel> |

## 4. Constraints
<!-- [Required] Deadline, budget, legal, licensing, technology, team size, languages. One row each; write "none known" explicitly. -->
| Type | Constraint | Source |
|---|---|---|
| Deadline | Release by 2027-03-01 | CR-014 |
| Legal | Personal data stays in the EU | Contract clause 4 |

## 5. Success criteria
<!-- [Required] Measurable, each with how it is checked. Example: reset tickets drop from 200/month to 50/month, measured by the support tool after 30 days. -->
| ID | Criterion | Target | How measured |
|---|---|---|---|
| SC-1 | <measure> | <number> | <source of data> |

## 6. Operating model and conventions
<!-- [Required] One line each, link to docs/00-overview/process.md for detail. -->
- Operating model (section 3.2): <phased / Scrum / Kanban / milestones / fixed cycles / SLA>
- Documentation language: <language>; identifiers, file names, commits: <language>
- Root instruction file: <AGENTS.md or equivalent>

## 7. Glossary
<!-- [Required] Pointer only; do not copy terms here. -->
See <docs/00-overview/glossary.md>. Terms the glossary lacks are raised as Q- IDs.

## 8. Key documents
<!-- [Optional] Links to process.md, master-plan.md, srs.md, sad.md, backlog.md. Max 8 lines. -->

## 9. Open questions
<!-- [Optional] Items awaiting the stakeholder, each with Q- or CD- ID and a deadline. -->

## Figures
<!-- [Required] Source file in the repo (SVG or Mermaid), rendered image, caption, referenced in the text, readable at A4. -->
![Figure 1. system context: users, stakeholders and external systems](img/context-diagram.svg)
- Source file: img/context-diagram.mmd (or .svg)
- Alt text: <one sentence describing what the figure shows>

## Definition of Done
- [ ] Goal, scope (in and out), stakeholders, constraints and success criteria are all filled.
- [ ] Every fact has a source in `sources` or in its row.
- [ ] Every success criterion has a number and a way to measure it.
- [ ] Decision rights are named for at least one stakeholder.
- [ ] Hypotheses are marked and each has a Q- ID.
- [ ] The glossary is linked, not copied.
- [ ] The file is at most one page (about 70 lines) after the guide block is removed.
- [ ] The stakeholder with decision rights approved it (status approved).
- [ ] Figures exist as files (SVG or Mermaid source + rendered), each has a caption, is referenced in the text, and is readable at A4.

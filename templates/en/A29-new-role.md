---
id: DOC-ROLE-<NAME>       # e.g. DOC-ROLE-COMPLIANCE
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: PM
sources: <stakeholder request, ADR-NNN or dated entry in process.md, domain standard, observation>
links: <ADR-NNN, DOC-PROCESS, templates added>
---

<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: decide whether a specialist role is worth adding and, if so, define it so an agent can play it without guessing.
Owner (writes): PM drafts. Approver (signs off): stakeholder with decision rights. Reviewers (C): BA, TA, Tester (RACI and gates).
Save at: the agent definition at <agents folder>/<role>.md (e.g. .claude/agents/compliance.md) plus a dated entry in docs/00-overview/process.md (or an ADR in docs/02-architecture/adr/).
Create when: the three checks in section 2.5 all have an answer. Update when: the role's documents, gates, permissions or limits change; at the trial retro.
Gate: none in E.1; this is the "add a role" procedure of section 2.5 (steps 1-4). Role is active only when status approved and recorded in process.md.
Figures (optional): none required: the five-part definition is text; add a step-placement diagram only if the role joins several steps. Diagrams are SVG or Mermaid files in the repo, rendered and checked before commit.
Standard: none (RACI from PMBOK).
Inputs: chapter 2 (roles, RACI), docs/00-overview/process.md, the existing RACI table. Length: 40-60 lines.
Anti-patterns: (1) A role with no owned document: it is a checklist item of an existing role. (2) "Limits" left empty or generic. (3) Role allowed to decide business questions. (4) No trial work or retro date.
-->

# Role: <role name>   Date added: YYYY-MM-DD   ADR/decision: ADR-NNN
<!-- [Required] Example: "Role: Compliance   Date added: 2026-12-11   ADR/decision: ADR-012" -->

## Check before adding
<!-- [Required] All three answers needed. If one cannot be answered, stop: use a checklist item on an existing role instead. -->
| Question | Answer |
|---|---|
| Documents it owns that no existing role owns | Example: regulation mapping table, compliance evidence file |
| Gate it blocks (name the gate in E.1) | Example: SRS cannot become `approved` before regulations are mapped |
| Different permissions (allowed / forbidden) | Example: allowed to read audit data; forbidden to edit code |

## Definition (five parts)
<!-- [Required] Each part concrete enough that another agent could check it. One line or short bullet list each. -->
- Goal (one sentence): <Example: Map each REQ to applicable regulations and flag gaps.>
- Documents to read first: <root instruction file, process.md, the role's templates, ...>
- Required outputs (file, template, location): <Example: regulation-map.md, template <ID>, docs/01-business-analysis/>
- Limits (must not): <Example: must not decide how to interpret a regulation; raise a CD- instead; must not write code>
- Allowed tools: <read / write docs / run scripts; list what is forbidden, e.g. no edit rights on src/>

## Attach to the process
<!-- [Required] Fill every line; write "none" where it does not apply. -->
- Joins step: <1-6 of the seven steps, before or after which role>
- Gates it approves: <Example: gate 1, BA to TA/Engineer, for regulated REQs>
- RACI column added: <yes/no; list the rows where it is R, A or C>
- Templates added: <file names added to docs/templates/>
- Escalation conditions added: <Example: touches patient data means level 2>

## Trial and review
<!-- [Required] Trial on a real item; verdict written at the retro, not before. -->
- Trial work: <backlog item IDs, e.g. E2-04>
- Retro review date: YYYY-MM-DD
- Verdict: keep / change / drop     Reason: <after the retro>

## Figures
<!-- [Optional] Reason: none required: the five-part definition is text; add a step-placement diagram only if the role joins several steps. Source file in the repo (SVG or Mermaid), rendered image, caption, referenced in the text, readable at A4. -->
![Figure 1. the seven-step flow with the new role and the gates it approves](img/role-placement.svg)
- Source file: img/role-placement.mmd (or .svg)
- Alt text: <one sentence describing what the figure shows>

## Definition of Done
- [ ] All three "Check before adding" questions have concrete answers.
- [ ] The five definition parts are filled; "Limits" has at least one real prohibition.
- [ ] The role owns at least one named document and blocks at least one named gate.
- [ ] RACI column and the role's templates are added, and process.md has a dated entry.
- [ ] Escalation conditions are added, or "none" is written with a reason.
- [ ] A trial item and a retro date exist.
- [ ] The stakeholder with decision rights approved it (status approved).
- [ ] No "TBD" remains; open items are Q- IDs.
- [ ] Figures exist as files (SVG or Mermaid source + rendered), each has a caption, is referenced in the text, and is readable at A4 (if any are included).

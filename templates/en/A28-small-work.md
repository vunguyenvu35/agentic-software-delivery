---
id: E1-05                 # the backlog item ID this ticket belongs to
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: PM           # PM opens it; Engineer and Tester fill their sections
sources: <backlog item, CR-, bug report, review comment>
links: <REQ-, DEF-, CR-, related E- items>
---

<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: record request, criteria, change and independent confirmation of a level 0 or level 1 item in one file, so small work has a trail without an SRS.
Owner (writes): PM (sections 1-3), Engineer (section 4), Tester (section 5). Approver (signs off): Tester confirms PASS; PM merges. Reviewers (C): none.
Save at: the PR description; if no PRs, docs/08-implementation/reports/YYYY-MM-DD-small-<ID>.md (e.g. 2026-12-11-small-E1-05.md).
Create when: PM assigns level 0 or 1 at intake (section 4.8). Update when: Engineer finishes, Tester confirms, or an escalation condition appears.
Gate: "Levels 0-1 (small work)" in E.1: no escalation condition, existing tests green, a different agent confirms, ticket filled in. Needs status approved before merge.
Figures (optional): none required: the ticket is 15-30 lines and a diagram adds nothing. Diagrams are SVG or Mermaid files in the repo, rendered and checked before commit.
Standard: none.
Inputs: backlog item, docs/00-overview/process.md (level table, escalation list), docs/00-overview/context.md. Length: 15-30 lines.
Anti-patterns: (1) Engineer writes "PASS" in section 5. (2) Criteria that cannot be checked ("works well"). (3) Skipping the escalation check because the change "looks small". (4) Pasting the whole spec or diff instead of commands and results.
-->

# E1-05 - <title>   Level: 0 Quick fix / 1 Small task   Lane: fast / normal
<!-- [Required] Keep one line per field; delete the unused option. Example: "E1-05 - Fix typo on reset page   Level: 0   Lane: fast" -->

| Field | Value |
|---|---|
| Requester | <role or person> |
| Type | minor defect / small tweak / maintenance |
| Branch | <branch name> |
| Tokens | <from the tool's cost report; blank until done> |
| Score (if used, section 4.12) | <0-12 and Fibonacci step, or "not used"> |
| Stakeholder chose one agent | yes / no; if yes: who, date, risk accepted |

## 1. Problem (1-3 sentences) - PM
<!-- [Required] What is wrong or wanted, no solution. Max 3 sentences. Example: The reset email says "Reset you password"; it should read "Reset your password". -->

## 2. Acceptance criteria (1-3 lines, verifiable) - PM (level 1)
<!-- [Required for level 1; optional for level 0] Each line testable by a command or an observation. Example: Given the reset email, when rendered, then the subject reads "Reset your password". -->

## 3. Escalation check: security / data / API / defaults / stakeholder decision needed?
<!-- [Required] Tick each; any "yes" means stop, tell the PM, go to level 2. -->
- [ ] Touches authentication, authorisation, payments, personal data or secrets: No
- [ ] Changes schema, migration, API, ABI or stored format: No
- [ ] Changes user-visible default behaviour or needs a stakeholder decision: No
- [ ] Acceptance criteria fit in 1-3 sentences and estimate is within the level: Yes

## 4. Done: change, tests added, commands run, results - Engineer
<!-- [Required] Max 15 lines. Commands and their results only; do not copy the spec. Do not write PASS. Example: Changed `mail/reset.txt`. Added test `test_reset_subject`. `make test` -> 212 passed. -->

## 5. Confirmation: PASS / FAIL, notes - Tester
<!-- [Required] A different agent from the Engineer. Fast lane: CI green plus weekly sampling; the Tester fills this in when reviewing the batch. Example: PASS. Reran `make test` (212 passed), read the diff (1 file, 2 lines). -->

## Figures
<!-- [Optional] Reason: none required: the ticket is 15-30 lines and a diagram adds nothing. Source file in the repo (SVG or Mermaid), rendered image, caption, referenced in the text, readable at A4. -->
![Figure 1. flow of the ticket if the item was escalated](img/small-work-flow.svg)
- Source file: img/small-work-flow.mmd (or .svg)
- Alt text: <one sentence describing what the figure shows>

## Definition of Done
- [ ] Level (0 or 1) is stated and no escalation condition is ticked "yes".
- [ ] Section 2 has criteria a command or observation can verify (level 1).
- [ ] The branch name is recorded and the author did not merge their own work.
- [ ] Section 4 lists commands run and results, with no claim of PASS.
- [ ] Section 5 is filled by a different agent, or by CI plus sampling in the fast lane.
- [ ] The backlog line and the commit both reference the ID (Conventional Commit).
- [ ] The Tokens field is filled at closing.
- [ ] No "TBD" remains; open items are Q- IDs.
- [ ] Figures exist as files (SVG or Mermaid source + rendered), each has a caption, is referenced in the text, and is readable at A4 (if any are included).

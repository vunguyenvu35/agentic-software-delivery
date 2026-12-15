---
id: SDP-NNN               # example: SDP-014
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: Engineer
sources: SRS (REQ-, RULE-), SAD, ADR-, codebase survey notes
links: E3-07, REQ-031, RULE-004, ADR-012, SCR-xx
---

<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: fix the approach and order of work before writing code, so the PM/Reviewer can stop a wrong direction early.
Owner (writes): Engineer. Approver: PM. Reviewers (C): TA (if architecture is touched), Tester (new tests).
Save at: docs/08-implementation/implementation-plan-<task ID>.md (for example implementation-plan-E3-07.md); one file per task.
Create when: the task is "Selected" and meets the Definition of Ready. Update when: scope, approach or an ADR changes (record it in section 3 or 6, never rewrite silently).
Gate: step 3 (ch.4); must be approved before coding; gate 2 (ADR Accepted) must pass first if API/ABI/schema changes.
Standard: none (follow the work-breakdown structure of ch.4.10 and 8.5).
Inputs: approved SRS, SAD, related ADRs, tests written first (ch.7.3), backlog.
Length: 1-2 pages.
Anti-patterns: (1) "will do well" lines without a concrete module/file; (2) adding work outside the selected REQs; (3) skipping tests or editing expected values; (4) deciding a business question instead of raising a CD-.
Figures (required): (1) module/dependency diagram of what changes (modules touched, dependency direction); (2) sequence diagram of the new flow. Diagrams are repo files (SVG/PNG/Mermaid), rendered and checked before commit.
-->

# SDP-NNN - <feature>   Task: E-   Branch: <feature/...>

## 1. Scope: related REQs, RULEs, ADRs, screens
<!-- [Required] Table; one row per REQ/RULE in scope; add an "Out of scope" row if needed. -->
| ID | Type | In scope? | Note |
|----|------|-----------|------|
| REQ-031 | REQ | Yes | Example: send password reset link |
| ADR-012 | ADR | Follows | Example: constant-time token comparison |

## 2. Technical approach: modules touched, API/ABI/schema changes
<!-- [Required] One row per module/file; state public changes (API/ABI/schema) and whether the version bumps. A new technical decision goes in an ADR, not here. -->
| Module / file | Change | Public? | Version |
|---------------|--------|---------|---------|
| Example: auth/reset.py | Add token generation function | No | - |

## 3. Work breakdown: order, estimates, dependencies
<!-- [Required] Each step <= half a day; test step before code step (TDD); three-point estimate if risk is high. -->
| # | Work | Depends on | Estimate | Ref |
|---|------|------------|----------|-----|
| 1 | Run existing tests, confirm red in the right places | - | 0.5h | REQ-031 |

## 4. Test strategy: existing cases to run, new tests needing Tester approval
<!-- [Required] List existing TC- and the run command; mark new tests "awaiting Tester approval". Never edit expected values of existing cases. -->
- Existing cases: TC-101..TC-110. Command: `<run command>`
- New tests (awaiting Tester approval): <description> -> Ref REQ-

## 5. Observability: logs, metrics, traces to add
<!-- [Required] One line each: type, name, when emitted, forbidden sensitive fields. Write "None" with a reason if nothing is added. -->
- Example: log `reset_requested` (no raw email), metric `reset_email_sent_total`.

## 6. Risks, points needing a spike, migration or flag needed?
<!-- [Required] One row per risk with ID R-n or a link to R1; name the spike, migration (MIG-), feature flag. -->
| ID | Risk / uncertainty | Handling (spike / flag / MIG-) | Related Q-/CD- |
|----|--------------------|--------------------------------|----------------|

## 7. Handoff conditions
<!-- [Required] Copy the gate 3 conditions and add task-specific ones. -->
- Separate branch, tests green locally, format/lint clean, complete handoff report (A12).
- Task-specific: <...>

## Figures
<!-- [Required] Each figure: a repo file (SVG/PNG/Mermaid), captioned, referenced in the text, readable at A4, screenshots free of sensitive data. -->
![Figure 11.1. Module/dependency diagram of the change](img/sdp-modules.svg)
- Source: docs/<group>/img/sdp-modules.svg (or .mmd)   Alt: <text description of the figure>
![Figure 11.2. Sequence diagram of the new flow](img/sdp-sequence.svg)
- Source: docs/<group>/img/sdp-sequence.svg (or .mmd)   Alt: <text description of the figure>

## Definition of Done
- [ ] Every REQ/RULE in scope has a real ID and at least one step in section 3.
- [ ] Section 3 puts test steps before code steps.
- [ ] Every API/ABI/schema change has an `Accepted` ADR or states "no change".
- [ ] No "TBD" left; open items are Q- or CD- IDs.
- [ ] No work item falls outside the selected scope.
- [ ] Observability is stated, or the reason it is not needed.
- [ ] Front-matter has all 5 fields; status moved to `approved` by the PM.
- [ ] Figures exist as files, each has a caption, is referenced in the text, readable at A4, no sensitive data in screenshots.

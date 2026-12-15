---
id: RB-NNN                # e.g. RB-007
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: SRE
sources: <alert, SLO, SAD section 8, incident PM-YYYY-MM-DD, drill>
links: <SLO, PM-, MIG-, ADR-, alert ID>
---

<!-- TEMPLATE GUIDE (delete when done)
Purpose: let the on-call person carry out one operational task or handle one alert, even at 3 a.m., without guessing.
Owner (writes): SRE (agent drafts). Approver: SRE (human, runbook owner). Reviewers (C): Engineer, TA, Data/DBA.
Save at: docs/10-operations/runbooks/RB-NNN-<task-name>.md.
Create when: a new alert exists (each alert points to a runbook, ch.15.3) or a repeated procedure exists (restart, scale, restore, key rotation) (ch.15.5).
Update when: after every incident that used it, when infrastructure or commands change, or when a drill finds an error; update "Last tested".
Gate: "Production" gate (E.1) and ch.15 checklist: no new alert ships without a runbook; the runbook must be approved and tested.
Standard: SRE practice (Google SRE Book/Workbook, on-call and playbook chapters).
Inputs: the alert or task to document, SAD sections 7-8, SLO, related postmortems.
Figures (required): decision flowchart of the handling steps (section 3), including escalation points.
Length: 45-90 lines.
Anti-patterns: (1) invented or never-run commands; (2) steps with no expected result, so nobody knows if it worked; (3) no way back; (4) production actions left for the agent to run during an incident (a human decides and runs or approves each command).
-->

# RB-NNN: <task or alert>   Owner: <human name>   Last tested: YYYY-MM-DD

## 1. When to use
<!-- [Required] Alert name/ID, user-visible symptoms, affected SLO, usual severity (SEV1/2/3). -->
- Alert: <name, ID>. Symptom: <symptom>. Related SLO: <SLI>. Usual severity: SEV2.
- Do not use when: <cases needing another runbook, RB-NNN>.

## 2. Pre-checks
<!-- [Required] Copy-pasteable commands with expected output; confirm the right situation and enough access. -->
| # | Command | Expected result | If different |
|---|---|---|---|
| 1 | `<command>` | Example: `status: unhealthy` | Stop, go to section 5 |

## 3. Remediation steps
<!-- [Required] Numbered; each step has one copy-pasteable command, an expected result and a maximum wait. Mitigate first (rollback, disable flag, shift traffic), find the cause later. Write operations on production say "needs human approval". -->
| # | Action | Command | Expected result | Max wait |
|---|---|---|---|---|
| 1 | Example: disable feature flag `password_reset_v2` | `<command>` | Error rate drops below 1% | 5 min |

## 4. How to roll back
<!-- [Required] Return the system to its state before section 3; command and expected result. -->
| # | Command | Expected result |
|---|---|---|
| 1 | `<command>` | <initial state> |

## 5. When to escalate, whom to call
<!-- [Required] Concrete conditions (minutes, SEV level), contacts by role and channel; never put personal phone numbers in the repo. -->
| Condition | Call (role) | Channel |
|---|---|---|
| Symptom persists after 15 minutes | Incident commander | <on-call channel> |
| Suspected data loss | Data/DBA, raise to SEV1 | <channel> |

## Figures
<!-- [Required] Figure 1: decision flowchart; each node matches a step number in section 3; "unexpected result" branches lead to rollback (section 4) or escalation (section 5). The source is a file in the repo, rendered and checked before commit. -->
![Figure 3.1. Handling flowchart of RB-NNN](img/rb-NNN-flow.svg)
- Source file: `docs/10-operations/runbooks/img/rb-NNN-flow.mmd`. Alt text: <main decision branches and escalation points>.

## Definition of Done
- [ ] A named human owner and a "Last tested" date within 90 days.
- [ ] Section 1 names the alert/ID and the related SLO.
- [ ] Every command is copy-pasteable and has an expected result.
- [ ] A tested way back exists.
- [ ] Escalation conditions are concrete numbers, not "if needed".
- [ ] Steps that write to production name the approver.
- [ ] No secrets, passwords or customer data included.
- [ ] No "TBD" left; open items are Q- IDs.
- [ ] Figures exist as files (SVG/PNG, or Mermaid source plus rendered output), each has a caption, is referenced in the text, is readable at A4, and shows no secrets.

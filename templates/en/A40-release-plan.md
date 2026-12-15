---
id: DOC-RELEASE-<version>   # e.g. DOC-RELEASE-1.2.0
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: PM
sources: <master plan milestone, test report, migration plan MIG-, SLOs, stakeholder decision CD->
links: <DOC-MASTER-PLAN, test report, MIG-, RB-, release notes, ADR-, R1..>
version: 0.1
---

<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: let the human approver decide go or no-go for one release, and let anyone execute the rollout and rollback without improvising.
Owner (writes): PM. Approver (signs off): stakeholder with decision rights (human approval for production). Reviewers (C): Tester, Engineer, SRE, Data/DBA if a migration is involved.
Save at: docs/06-governance/release-plan.md (one release at a time) or docs/06-governance/release-plan-<version>.md when releases overlap.
Create when: a milestone nears completion and a production release is planned. Update when: scope, checklist results, rollout schedule or owners change; freeze the file after the release and add the outcome.
Gate: "Production" in E.1 (human approval, canary, automatic SLO-based rollback) and gate 5 (PM to main); needs status approved before deployment. The Migration gate applies if section 1 lists a MIG-.
Figures (required): rollout flow (stages, percentages, observation windows, go/no-go points) with the rollback path. Diagrams are SVG or Mermaid files in the repo, rendered and checked before commit.
Standard: SemVer 2.0.0 for the version; PMBOK (release management); chapter 19.
Inputs: master plan, latest test report, release notes draft, migration plan and runbooks, SLO document. Length: 60-90 lines.
Anti-patterns: (1) Checklist items ticked with no evidence link. (2) Rollback written as "revert if needed" with no trigger, command or time limit. (3) A migration with no rehearsed rollback. (4) Owners named as "team" instead of a role or person.
-->

# Release plan - <product> <version>   version: 0.1

## 1. Scope
<!-- [Required] What ships and what does not; every item points to an ID. Include the SemVer number and flags. -->
| Item | ID (REQ-/CR-/DEF-) | Flag | Migration (MIG-) | Breaking? |
|---|---|---|---|---|
| Password reset by email | REQ-032 | reset_email_v2 | MIG-009 | no |

Excluded from this release: <items and reason>. Planned release window: <date, time, timezone>.

## 2. Go/no-go checklist
<!-- [Required] Each row has evidence (link or file) and a result; a row without evidence counts as not done. Any "no-go" blocks the release unless the approver waives it in writing. -->
| # | Condition | Evidence | Result (go/no-go) | Checked by |
|---|---|---|---|---|
| 1 | Test report PASS, 0 blocker/major | docs/05-quality/reports/<file> | go | Tester |
| 2 | CI green on main; full suite green | <CI run link> | go | PM |
| 3 | Migration rehearsed on staging with rollback | MIG-009 | go | Data/DBA |
| 4 | Security checks clean; threat model exists if sensitive | TM-004 | go | Security |
| 5 | Release notes drafted; breaking changes have a migration guide | <link> | go | PM |
| 6 | Runbook, alerts and SLO dashboards ready | RB-003 | go | SRE |
| 7 | Rollback tested in staging | section 4 | go | SRE |
| 8 | Human approval recorded | <name, date> | go | Stakeholder |

## 3. Rollout
<!-- [Required] Stages with percentage, observation window and the metric that stops progress. Agents have no direct write access to production; a human runs or approves each production step. -->
| Stage | Audience / percent | Start | Observation window | Proceed if (SLO/metric) | Executed by |
|---|---|---|---|---|---|
| 1 Staging | internal | YYYY-MM-DD | 1 day | smoke + regression pass | CI |
| 2 Canary | 5% | YYYY-MM-DD hh:mm | 60 min | error rate < 1%, p95 < 500 ms | <person> |
| 3 Progressive | 25%, 100% | YYYY-MM-DD | 24 h each | same thresholds | <person> |

## 4. Rollback
<!-- [Required] Trigger, steps, time limit, data handling. First step is switching the feature flag off when one exists. -->
| Item | Content |
|---|---|
| Trigger | Any threshold in section 3 breached for 5 min, or a blocker defect (DEF-) reported |
| Decision maker | <role/person>; automatic SLO-based rollback where configured |
| Steps | 1. Flag off. 2. Redeploy previous version <tag>. 3. Run rollback of MIG-009 if schema changed. 4. Verify with smoke test |
| Time limit | Complete within <minutes> |
| Data | <what happens to data written during the release> |

## 5. Communications
<!-- [Required] Who is told what, when, through which channel. -->
| When | Audience | Message | Channel | Sender |
|---|---|---|---|---|
| 24 h before | Users, support | Planned release, expected impact | <channel> | PM |
| On rollback | Stakeholder, support | What happened, status, next update time | <channel> | PM |

## 6. Owners and contacts
<!-- [Required] A named role or person for each duty, including who is on call during the window. -->
| Duty | Role/person | Contact |
|---|---|---|
| Release manager (go/no-go) | PM | <contact> |
| Deployment | Engineer or SRE | <contact> |
| On call during window | SRE | <contact> |
| Final approval | Stakeholder | <contact> |

## 7. Outcome
<!-- [Optional] Filled after the release: actual times, incidents, follow-up backlog items. -->

## Figures
<!-- [Required] Rollout flow with go/no-go points and rollback path. Source file in the repo (SVG or Mermaid), rendered, captioned, referenced in the text, readable at A4. -->
![Figure 1. Rollout stages, go/no-go points and rollback path](img/release-rollout.svg)
- Source file: img/release-rollout.mmd (or .svg)
- Alt text: <one sentence describing what the figure shows>

## Definition of Done
- [ ] Scope lists every shipped item with an ID and states what is excluded.
- [ ] Every go/no-go row has an evidence link and a result; none is blank.
- [ ] Rollout stages have percentages, windows and numeric proceed thresholds.
- [ ] Rollback has a trigger, steps, time limit and data handling, and was rehearsed.
- [ ] Communications cover the normal release and the rollback case.
- [ ] Every duty has a named role or person, and an on-call owner exists for the window.
- [ ] Figures exist as files (SVG or Mermaid source + rendered), each has a caption, is referenced in the text, and is readable at A4.
- [ ] Human approval is recorded (status approved); no "TBD" remains, open items are Q- IDs.

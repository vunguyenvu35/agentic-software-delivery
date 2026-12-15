---
id: DOC-SLO               # or DOC-SLO-<service> if one file per service
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: SRE
sources: <NFR-NNN, current measurements from dashboards, stakeholder decision CD-NNN, SAD section 11>
links: <NFR-, CD-, RB-, PM-, ADR->
version: 0.1
---

<!-- TEMPLATE GUIDE (delete when done)
Purpose: fix measurable reliability targets for a service and the rules to follow when the error budget runs out.
Owner (writes): SRE (proposes, with the cost to achieve). Approver: stakeholder (an SLO is a business decision, ch.15.2). Reviewers (C): PM, TA, Engineer.
Save at: docs/10-operations/slo.md (several services: one section per service in slo.md).
Create when: before releasing a service to real users. Update when: architecture changes, customer expectations change, after each review period or when the error budget runs dry repeatedly; bump version.
Gate: "Production" gate (E.1) and ch.15 checklist: each service has a stakeholder-approved SLO (status approved) before release.
Standard: SRE practice (SLI/SLO/error budget, burn-rate alerts), RED/USE.
Inputs: NFRs in the SRS, 30 days of real measurements (if any), SAD, customer contract/SLA.
Figures (required): error-budget burn chart over the window, or an alert-to-SLI/SLO map diagram.
Length: 50-90 lines.
Anti-patterns: (1) a 100% target or a "nice" number with no measurement behind it; (2) an SLI that measures a cause (CPU) instead of what users see; (3) the agent fixing the SLO in place of the stakeholder; (4) alerts that do not point to a runbook.
-->

# SLO: <service>   version: 0.1

## 1. Scope and users
<!-- [Required] The service, critical user journeys, out of scope (announced maintenance, ...). -->
Example: password-reset API; journey "request link -> set password".

## 2. SLIs (measures)
<!-- [Required] Each SLI: good/total formula, where measured, RED for services. Measure as close to the user as possible (load balancer, client). -->
| SLI | Formula (good events / valid events) | Measured at | Type |
|---|---|---|---|
| Availability | requests with non-5xx status / total requests | LB log | Errors |
| Latency | requests completed under 300 ms / total requests | API metric | Duration |

## 3. SLO targets and window
<!-- [Required] Targets must be grounded in current measurements and NFRs; state the cost to reach them. Rolling 28 or 30-day window. -->
| SLI | SLO | Window | Current value | Source | Cost/difficulty to reach |
|---|---|---|---|---|---|
| Availability | 99.9% | 30-day rolling | <measured> | dashboard | <estimate> |

## 4. Error budget and policy
<!-- [Required] Budget = 100% - SLO. State thresholds and actions when it is spent. -->
- Budget: 0.1% = about 43 minutes of errors per 30 days.
| Budget consumed | Action | Decided by |
|---|---|---|
| < 50% | Release as normal | PM |
| 50-100% | Reduce high-risk releases, prioritize stability fixes | PM |
| > 100% | Freeze new features, ship only reliability fixes until recovered | Stakeholder |

## 5. Alerts mapped to the SLO
<!-- [Required] Alerts fire on user-visible symptoms and burn rate; each alert has a runbook (RB-). -->
| Alert | Condition | Level | Runbook | Channel |
|---|---|---|---|---|
| Fast burn | 14x burn over 1 hour and 5 minutes | Page on-call | RB-NNN | <channel> |
| Slow burn | 1x burn over 3 days | Open ticket | RB-NNN | <channel> |

## 6. Owner and review
| Item | Value |
|---|---|
| SLO owner (human) | <name> |
| Approver (stakeholder) | <name>, CD-NNN, date |
| Review cadence | quarterly or after a SEV1 incident |
| Accepted exclusions | <maintenance, external partners> |

## Figures
<!-- [Required] Figure 1: remaining error budget over time (or burn rate) with the policy thresholds from section 4. Figure 2 (if no data yet): diagram alert -> SLI -> SLO -> runbook. The source is a file in the repo, rendered and checked before commit. -->
![Figure 4.1. Remaining error budget over the 30-day window](img/slo-burn.svg)
- Source file: `docs/10-operations/img/slo-burn.mmd` (or the `.csv`/script that generates the chart). Alt text: <remaining budget, policy thresholds, fast-burn points>.

## Definition of Done
- [ ] Each SLI has a good/total formula and a concrete measurement source.
- [ ] Each SLO has a window and a sourced current value (or is marked "hypothesis" with a Q- ID).
- [ ] The error budget is expressed in minutes or request counts.
- [ ] The error budget policy has thresholds, actions and a decider.
- [ ] Every alert points to a runbook RB-.
- [ ] The stakeholder approved, with CD- and date; the agent did not fix the targets.
- [ ] A named human SLO owner and a review cadence exist.
- [ ] No "TBD" left; open items are Q- or CD- IDs.
- [ ] Figures exist as files (SVG/PNG, or Mermaid source plus rendered output), each has a caption, is referenced in the text, is readable at A4, and shows no secrets.

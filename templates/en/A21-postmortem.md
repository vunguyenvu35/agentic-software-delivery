---
id: PM-YYYY-MM-DD         # incident start date, e.g. PM-2026-12-15
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: SRE
sources: <logs, dashboards, alerts, incident channel, related commits/deploys, on-call accounts>
links: <RB-, SLO, DEF-, ADR-, action task IDs E1-NN>
---

<!-- TEMPLATE GUIDE (delete when done)
Purpose: turn an incident into a recorded lesson and dated actions, without blaming individuals.
Owner (writes): SRE (agent builds the timeline and draft; incident commander confirms). Approver: PM. Reviewers (C): Engineer, TA, on-call person, Tester.
Save at: docs/10-operations/postmortems/PM-YYYY-MM-DD-<short-summary>.md.
Create when: every SEV1 and SEV2 incident; SEV3 when there is a lesson worth recording (ch.15.4). Finish within 5 working days of resolution.
Update when: an action changes status or a further cause is found.
Gate: step 6 of the incident process (ch.15.4); status approved and every action is in the backlog with an owner and a due date.
Standard: SRE practice (blameless postmortem, Google SRE Book).
Inputs: logs and dashboards for the incident window, incident channel timeline, runbooks used, SLO.
Figures (required): incident timeline diagram and impact graph (error rate/SLI, error budget consumed).
Length: 50-100 lines.
Anti-patterns: (1) naming a person as the cause ("X forgot...") instead of the missing mechanism; (2) stopping at "human error" or "misconfiguration" without asking why the system allowed it; (3) inventing timestamps that are not in the logs; (4) vague actions ("improve monitoring") with no ID, owner or due date.
-->

# PM-YYYY-MM-DD: <incident summary>

- Severity: SEV1 / SEV2 / SEV3   Started: <time>   Detected: <time>   Resolved: <time>   Incident commander: <human name>
- Impact: users <n>, subscribers <n>, data <lost/none>, SLO <name> consumed <x>% of error budget
- Time to detect (TTD): <min>   Time to resolve (TTR): <min>

## 1. Summary
<!-- [Required] Exactly 3 sentences: what happened, what the impact was, how it was resolved. -->

## 2. Timeline
<!-- [Required] Times in one stated time zone; each entry has a source (log, channel, alert). Write only what has evidence. -->
| Time (UTC+7) | Event | Source |
|---|---|---|
| 14:02 | Example: v1.8 deployed to production | pipeline log |
| 14:09 | Alert: error rate > 5% | alert ALR-NNN |

## 3. How it was detected; could it have been detected sooner
<!-- [Required] Alert or customer report; if late, which alert/SLI was missing. -->

## 4. Root cause and contributing factors
<!-- [Required] Ask "why" at least 3 levels deep; describe mechanisms and systems, not individual mistakes. If not proven, mark "hypothesis" with a Q- ID. -->
- Root cause: <mechanism>.
- Contributing factors: <missing test, missing alert, slow rollback...>.

## 5. What went well, what did not
<!-- [Required] At least 2 items per column; include where luck helped. -->
| Went well | Did not go well |
|---|---|
| Example: flag rollback in 4 minutes | Runbook RB-NNN lacks a result check step |

## 6. Corrective actions
<!-- [Required] Each action is a backlog task; type: Detect / Mitigate / Prevent. -->
| Task ID | Action | Type | Owner | Due | Status |
|---|---|---|---|---|---|
| E1-NN | Add error-budget burn-rate alert | Detect | <name> | YYYY-MM-DD | New |

## Figures
<!-- [Required] Figure 1: incident timeline matching the table in section 2. Figure 2: SLI or error-rate graph over time, marking detection/resolution and the error budget consumed. Export from the dashboard; no customer data. The source is a file in the repo, rendered and checked before commit. -->
![Figure 2.1. Incident timeline](img/pm-YYYY-MM-DD-timeline.svg)

![Figure 2.2. Impact on SLO and error budget](img/pm-YYYY-MM-DD-impact.svg)
- Source files: `docs/10-operations/postmortems/img/pm-YYYY-MM-DD-timeline.mmd` and `-impact.csv` or a dashboard export. Alt text: <key milestones, error peak, budget consumed>.

## Definition of Done
- [ ] Severity, start/detect/resolve times, incident commander and impact are filled in.
- [ ] Every timeline entry has a source.
- [ ] Root cause describes a mechanism and names no person as the cause.
- [ ] Unproven hypotheses carry a Q- ID.
- [ ] Every action has a backlog task ID, an owner and a due date.
- [ ] At least one action is about detection or prevention.
- [ ] Error budget consumed is updated in the SLO doc.
- [ ] Finished within 5 working days; no "TBD" left.
- [ ] Figures exist as files (SVG/PNG, or Mermaid source plus rendered output), each has a caption, is referenced in the text, is readable at A4, and shows no secrets.

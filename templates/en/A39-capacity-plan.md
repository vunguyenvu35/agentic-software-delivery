---
id: DOC-CAPACITY          # or DOC-CAPACITY-<service>
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: SRE
sources: <load measurements from dashboards, SLO, business forecast CD-NNN, load test results TC-/report>
links: <SLO, NFR-, ADR-, RB-, R1>
---

<!-- TEMPLATE GUIDE (delete when done)
Purpose: know when the system hits its limits and what must be done before then, so scaling is planned rather than firefought.
Owner (writes): SRE. Approver: PM (budget and schedule) and TA (architectural limits). Reviewers (C): Engineer, Data/DBA, stakeholder (growth forecast).
Save at: docs/10-operations/capacity-plan.md.
Create when: before the first production release (together with the SLO). Update when: on the review cadence in section 7, before a campaign/event that raises load, when headroom falls below threshold, after an incident caused by lack of capacity.
Gate: "Production" gate (E.1) and section 18.3 of the book: a capacity plan and load test exist before release; status approved.
Standard: SRE practice (capacity planning), USE for resources, load testing per 29119.
Inputs: SLO, 90 days of USE metrics, load test results, stakeholder forecast, SAD section 8.
Figures (required): load vs capacity over time chart with a headroom line (see Figures section).
Length: 50-90 lines.
Anti-patterns: (1) growth assumptions with no source; (2) limits copied from vendor docs without a load test; (3) ignoring non-CPU bottlenecks (DB connections, queues, external API quotas); (4) a plan with no trigger thresholds for actions.
-->

# Capacity plan: <service>

## 1. Current load
<!-- [Required] Measured figures, peak and average, with source and time range. -->
| Metric | Average | Peak | Range measured | Source |
|---|---|---|---|---|
| Requests/sec | 120 | 410 | 90 days | RED dashboard |
| API node CPU (USE) | 35% | 71% | 90 days | USE dashboard |

## 2. Growth assumptions
<!-- [Required] Each assumption has a rate, a source (stakeholder, history) and an ID; if unconfirmed, "hypothesis" with a Q- ID. -->
| ID | Assumption | Rate / date | Source | Status |
|---|---|---|---|---|
| G1 | User count grows monthly | +8%/month | CD-NNN | Hypothesis, Q-NNN |

## 3. Headroom
<!-- [Required] Headroom = (capacity - peak load) / capacity. State the minimum target (e.g. 30%) and the computed result. -->
| Resource | Capacity | Peak load | Headroom | Minimum target |
|---|---|---|---|---|
| API (req/s) | 800 | 410 | 49% | 30% |

## 4. Limits
<!-- [Required] Hard (vendor quotas, DB connections, table size) and soft; source: load test or documentation. -->
| Limit | Value | Type | Source | What it looks like when hit |
|---|---|---|---|---|
| Max DB connections | 500 | Hard | load test TC-NNN | 503 errors, long queues |

## 5. Scaling actions
<!-- [Required] Each action has a trigger threshold, lead time, estimated cost, owner and task ID. -->
| Trigger threshold | Action | Lead time | Cost | Owner | Task |
|---|---|---|---|---|---|
| API headroom < 30% | Add 2 API nodes | 2 days | <estimate> | SRE | E1-NN |

## 6. Forecast of when limits are reached
<!-- [Required] From sections 1-4: the month each resource crosses its headroom threshold; show the formula. -->
| Resource | Crosses headroom threshold on | Reaches limit on | Action due before |
|---|---|---|---|

## 7. Review cadence
Review every <quarter/month>; owner: <name>; last review: YYYY-MM-DD.

## Figures
<!-- [Required] Figure 1: load vs capacity over time (measured + forecast), with the headroom line and hard limits. The source is a file in the repo, already rendered. -->
![Figure 10.1. Load vs capacity with headroom line](img/capacity-load-vs-capacity.svg)
- Source file: `docs/10-operations/img/capacity-load-vs-capacity.mmd` (or the `.py`/`.csv` that generates the chart). Alt text: <one sentence: in which month peak load reaches the headroom line>.

## Definition of Done
- [ ] Current load consists of measured figures with source and time range.
- [ ] Every growth assumption has an ID and a source or a Q- ID.
- [ ] Headroom is computed by formula and has a minimum target.
- [ ] Hard limits are verified by load test or marked "hypothesis".
- [ ] Every scaling action has a threshold, lead time, owner and task.
- [ ] A forecast of limit dates and a review cadence exist.
- [ ] Figures exist as files (SVG/PNG, or Mermaid source plus rendered output), each has a caption, is referenced in the text, is readable at A4, and shows no secrets.
- [ ] No "TBD" left; open items are Q- or CD- IDs.

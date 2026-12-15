---
id: DOC-NNN
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: TA
sources: SRS (docs/01-business-analysis/srs.md), NFR-, ADR-, observation of the existing system
links: DOC-NNN (SRS), ADR-NNN, DOC-NNN (ICD), NFR-NNN
version: 0.1
---

<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: fix the overall architecture so Engineers implement consistently and Testers know what to measure.
Owner (R): TA. Approver (A): PM, with the stakeholder confirming quality goals. Reviewers (C): BA, Engineer, Security, Data, SRE, Designer.
Save at: docs/02-architecture/sad.md (one file per system; large systems split into sad-<component>.md).
Create when: SRS is in review, before the source folder is opened. Update when: a new ADR is Accepted, module boundaries change, environments change. Gate: step 2 Architecture (ch.4); gate 2 needs the SAD consistent with Accepted ADRs and at status review or higher.
Standard: arc42 (12 sections plus glossary), ISO/IEC/IEEE 42010 (stakeholders, concerns, views, viewpoints).
Inputs: SRS, NFR-, ADR list, ch.6 and ch.18 of the book. Length: 150-400 lines, 5-30 lines per section.
Anti-patterns: (1) diagrams without module responsibilities; (2) vague quality goals ("fast", "secure") instead of measures; (3) copying the SRS; (4) recording decisions in the SAD instead of an ADR.
Figures (required): context diagram, building-block (container/component) diagram, runtime sequence diagram for the main flow and the error flow, deployment diagram (all four required). Rule: diagrams are files in the repo, rendered and checked before commit.
-->

# SAD - <system>

## 1. Introduction and quality goals
<!-- [Required] 2-4 sentences describing the system + a table of 3-5 prioritised quality goals, each with an NFR-. -->
| Priority | Quality goal | Short description | NFR |
|---|---|---|---|
| 1 | Security | Password reset tokens are single-use | NFR-004 |

## 2. Stakeholders and concerns
<!-- [Required] Per ISO 42010: each stakeholder is tied to concerns and to the view (sections 6-8) that answers them. -->
| Stakeholder (role) | Concern | Answering view | Section |
|---|---|---|---|
| SRE | Deployment, rollback | Deployment | 8 |

## 3. Constraints
<!-- [Required] Table; each constraint has a source (law, standard, stakeholder decision). If none, write "None", never leave blank. -->
| Type (technical/organisational/legal) | Constraint | Source |
|---|---|---|

## 4. Context and scope
<!-- [Required] Context diagram (mermaid) + table of external systems; each interface points to an ICD. -->
| External system / user | Data in | Data out | ICD |
|---|---|---|---|

## 5. Solution strategy
<!-- [Required] 5-10 bullets: the key decisions that shape the architecture, each pointing to an ADR-. -->
Example: Core written in language X for memory safety (ADR-002).

## 6. Building block view
<!-- [Required] One row per module: responsibility, dependencies (arrow direction), contract. No circular dependencies. -->
| Module | Responsibility | Depends on | Contract (ICD) | Owner (role) |
|---|---|---|---|---|

## 7. Runtime view
<!-- [Required] 2-5 main flows + at least 1 error flow; each as a mermaid sequence diagram or step list. -->
Example: "Password reset" flow: user submits email, service creates token, sends mail; error: mail failure queues a retry.

## 8. Deployment view
<!-- [Required] Table of environments (dev/staging/production), infrastructure, how to build and distribute. -->
| Environment | Infrastructure | Data | Agent write access |
|---|---|---|---|

## 9. Cross-cutting concepts
<!-- [Required] One short paragraph per concept, written as a rule the Engineer applies: security, configuration, logging, i18n, privacy, error handling, timeout/retry (ch.18.2). -->
- Errors: every outbound call has a timeout; retries use backoff and only for idempotent operations.

## 10. Architecture decisions
<!-- [Required] ADR table; status is copied from the ADR file itself, never changed here. -->
| ADR | Decision | Status | Condition to revisit |
|---|---|---|---|

## 11. Quality scenarios
<!-- [Required] Each goal in section 1 has >=1 measurable scenario. -->
| # | Stimulus | Response | Measure | NFR |
|---|---|---|---|---|
| 1 | 500 requests/s at peak | Keep latency | p95 < 300 ms | NFR-002 |

## 12. Risks and technical debt
<!-- [Required] Each row: description, impact, handling condition, backlog item or risk-register ID. -->
| ID | Risk / debt | Impact | Handling | Backlog |
|---|---|---|---|---|

## 13. Glossary
<!-- [Required] One term per row; must match docs/00-overview/glossary. -->
| Term | Definition |
|---|---|

## Figures
<!-- [Required] Each figure is a file in the repo (SVG/PNG, or Mermaid source plus rendered output), has a caption, is referenced in the text; text in the image readable at A4; labels match the glossary and IDs. One block per figure. -->
![Figure <n>.1. Context diagram](img/context.svg)
- Source: `docs/02-architecture/img/context.mmd` (or generator script)
- Alt text: <1-2 sentences describing the figure>

![Figure <n>.2. Building-block diagram](img/building-blocks.svg)
- Source: `docs/02-architecture/img/building-blocks.mmd` (or generator script)
- Alt text: <1-2 sentences describing the figure>

![Figure <n>.3. Runtime sequence diagram, main and error flow](img/runtime-main-error.svg)
- Source: `docs/02-architecture/img/runtime-main-error.mmd` (or generator script)
- Alt text: <1-2 sentences describing the figure>

![Figure <n>.4. Deployment diagram](img/deployment.svg)
- Source: `docs/02-architecture/img/deployment.mmd` (or generator script)
- Alt text: <1-2 sentences describing the figure>

## Definition of Done
- [ ] All 13 sections present, no "TBD"; open points are Q- or CD- IDs.
- [ ] Each quality goal has an NFR- and a scenario in section 11.
- [ ] Each stakeholder in section 2 has an answering view.
- [ ] Each interface in sections 4 and 6 points to an ICD.
- [ ] Every key decision points to an ADR-; no decision lives only in the SAD.
- [ ] Diagrams render and have been reviewed.
- [ ] Front-matter has all five fields plus version.
- [ ] Figures exist as files (SVG/PNG or Mermaid source plus rendered output), each has a caption, is referenced in the text, text in the image is readable at A4, labels match the glossary and IDs.

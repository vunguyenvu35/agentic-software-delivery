---
id: DOC-SRS
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: BA
sources: CR-NNN, stakeholder meeting <date>, observation <E-ID>, standard <name>
links: CR-NNN, RULE-NNN, ADR-NNN
version: 0.1
---
<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: fix what the system must do in verifiable statements, so TA, Engineer and Tester work without asking the BA.
Owner (writes): BA. Approver (signs off): Stakeholder (product owner). Reviewers (C): Domain expert, TA, Designer, Tester.
Save at: docs/01-business-analysis/srs.md (one SRS per product or subsystem; subsystem: srs-<subsystem>.md).
Create when: a CR is approved and needs analysis (step 1). Update when: a CR changes scope; bump version, never edit silently.
Gate: (1) BA -> TA/Engineer; needs status approved, every REQ with verifiable acceptance criteria and an ID.
Standard: ISO/IEC/IEEE 29148 (SRS content; requirement quality: necessary, unambiguous, verifiable, singular, consistent, feasible, complete).
Inputs: CR-, domain-rules.md, glossary, prior SRS version, observation logs. Length: 1 page per 5-8 REQs; whole SRS under 25 pages.
Anti-patterns: compound requirements ("and/or"); vague words (fast, easy, appropriate, etc.) with no number; invented facts
with no source; design or code in a requirement; business decisions made by the agent instead of a CD-.
Figures (required): (1) context diagram (product, users, external systems); (2) use-case diagram or main-flow diagram; (3) state diagram for each entity with a lifecycle. Mermaid/SVG files.
-->
# SRS: <product/subsystem>   version: 0.1

## 1. Introduction
<!-- [Required] 29148 clause "Introduction". Subsections 1.1-1.4, one short paragraph each, no marketing prose. -->
- 1.1 Purpose: <why this SRS exists, who reads it>
- 1.2 Scope: in scope / out of scope (two bullet lists)
- 1.3 Definitions: table `Term | Definition | Source` (or link to docs/00-overview/glossary.md)
- 1.4 References: CR-, standards, other docs, each with version/date

## 2. Overall description
<!-- [Required] Context, not requirements. No "shall" in this section. -->
- 2.1 Product context, related systems: <1 diagram or list; Example: "Login service calls the Email service to send reset links">
- 2.2 Stakeholders and user groups:

| Stakeholder / user group | Characteristics | Needs (stakeholder requirement) | Source |
|---|---|---|---|
| Registered user | Non-technical, mobile | Recover access without support | CR-014 |

- 2.3 Constraints, assumptions, dependencies: table `ID | Type (constraint/assumption/dependency) | Statement | Source | Status`. Every assumption not confirmed is a hypothesis with a Q- ID.

## 3. Functional requirements
<!-- [Required] One block per requirement (system or software requirement, 29148). Group by feature. Copy the block for each REQ.
Statement starts with "The system shall", has one subject, one verb, a measurable condition. Max 3 lines. -->
### REQ-NNN <short name>
- Statement: The system shall <behaviour> when <condition>. (Example: The system shall send a reset link within 60 s of a valid request.)
- Rationale / source: <why needed; CR-, RULE-, meeting, observation>
- Priority (MoSCoW): Must / Should / Could / Won't
- Acceptance criteria: Given <context>, when <action>, then <result>. (at least one; testable by the Tester)
- Verification method: test / demonstration / analysis / inspection
- Status: hypothesis / confirmed (by whom, date)     - Q- ID if hypothesis
- Links: CR-, RULE-, US-, NFR-

## 4. Non-functional requirements
<!-- [Required] Each NFR has a number, threshold, measurement method. No threshold = not a requirement. -->

| ID | Category (performance, security, usability, reliability...) | Statement (shall) | Threshold | Measurement method | Priority | Source |
|---|---|---|---|---|---|---|
| NFR-001 | Performance | The system shall answer reset requests | p95 < 500 ms at 100 req/s | Load test | Must | CR-014 |

## 5. External interfaces
<!-- [Required] One line per interface; details go to ICD (A.9) or screen specs (A.10). -->
- User interfaces: <points to docs/03-design/>
- System interfaces: <name, direction, protocol, link to ICD>
- Hardware interfaces: <or "none">

## 6. Data
<!-- [Required] Entities at business level only; physical schema belongs to A.35. -->
| Entity | Key attributes | Personal data? (Y/N) | Retention | Source |
|---|---|---|---|---|

## 7. Traceability matrix
<!-- [Required] Link to docs/01-business-analysis/rtm.md (A.5), or embed the table. Every Must REQ is listed. -->

## 8. Open questions and decisions needed
<!-- [Required] Anything unconfirmed. Agents raise a CD-, never decide business questions. -->
| ID | Question / decision | Raised by | Owner | Needed by | Affects (REQ-) |
|---|---|---|---|---|---|
| Q-001 | Does the reset link expire after 15 or 60 minutes? | BA | Stakeholder | <date> | REQ-031 |

## Figures
<!-- [Required] Diagrams are files in the repo (SVG or Mermaid source + rendered), checked before commit. One slot per figure; delete unused slots. -->

![Figure 1.1. Context diagram of <product>](img/srs-context.svg)
- Source file: docs/img/srs-context.mmd or .svg
- Alt text: Product in the centre, users and external systems around it

![Figure 1.2. Use cases / main flow](img/srs-usecases.svg)
- Source file: docs/img/srs-usecases.mmd or .svg
- Alt text: Actors and their use cases, or the main flow in steps

![Figure 1.3. States of <entity>](img/srs-state-<entity>.svg)
- Source file: docs/img/srs-state-<entity>.mmd or .svg
- Alt text: Lifecycle states and transitions of the entity (skip if no entity has a lifecycle, say why)

## Definition of Done
- [ ] Front-matter complete, version set, status `review` or `approved` set by the right role
- [ ] Every REQ has one statement ("shall"), priority, acceptance criteria and verification method
- [ ] Every REQ and NFR passes the checks: necessary, unambiguous, verifiable, singular, consistent
- [ ] No vague word without a number; no "and/or" compound statements
- [ ] Every fact has a source; unconfirmed items are marked hypothesis with a Q- ID
- [ ] Every Must REQ appears in the traceability matrix
- [ ] No "TBD" left; open items are Q- or CD- IDs
- [ ] No design, code or technology choice in requirements (those go to ADR)
- [ ] Required figures exist as files (SVG or Mermaid source + rendered), each has a caption, is referenced in the text, and is readable at A4

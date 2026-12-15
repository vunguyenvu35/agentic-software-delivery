---
id: DOC-NNN
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: TA
sources: ADR-, SAD sections 4 and 6, source definition files (OpenAPI, protobuf, header, event schema)
links: ADR-NNN, REQ-, NFR-, SAD
version: 0.1              # SemVer of the contract
---

<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: fix the contract between provider and consumer so both sides can build and test independently.
Owner (R): TA. Approver (A): PM; provider and consumer (Engineer) confirm. Reviewers (C): Security, Tester, SRE.
Save at: docs/02-architecture/icd-<name>.md (one file per API, ABI or event stream).
Create when: a boundary exists between two modules/services/external systems. Update when: anything observable across the boundary changes; every change bumps the SemVer version and a breaking change needs an ADR.
Gate: gate 2 TA to Engineer: API/ABI changes are recorded and versioned; ICD at review or higher before implementation.
Standard: ISO/IEC/IEEE 42010 (interface description), SemVer, OpenAPI/AsyncAPI where applicable.
Inputs: SAD sections 4 and 6, related ADRs, ch.18.1-18.2 of the book. Length: 60-150 lines; the full definition lives in the source file, do not copy it.
Anti-patterns: (1) copying the schema instead of linking the source file, so the two drift; (2) omitting semantics (idempotency, ordering, timeout); (3) error codes without handling; (4) changing the contract without bumping the version.
Figures (required): sequence diagram of the call flow. Rule: diagrams are files in the repo, rendered and checked before commit.
-->

# ICD - <API/ABI/event>   version: <SemVer>

## 1. Provider, consumers
<!-- [Required] Table; each party has an owner (role) and the REQ- that depend on this contract. -->
| Party | Role in contract | Owner | Related REQ |
|---|---|---|---|
| auth-service | Provider | TA | REQ-031 |

## 2. Definition
<!-- [Required] Link the source file (OpenAPI, protobuf, C header, event schema) and commit; do not copy. Add 1-2 request/response examples. -->
- Source file: `<path>` @ `<commit>`

## 3. Semantics
<!-- [Required] One row per operation; give numbers, not "reasonable". -->
| Operation | Idempotent? (key) | Ordering | Timeout | Rate limit |
|---|---|---|---|---|
| POST /reset-requests | Yes (Idempotency-Key) | Not needed | 5 s | 5 per hour per account |

## 4. Error codes and handling
<!-- [Required] Each error code has a cause and the consumer's action. -->
| Code | Cause | Retry? | What the consumer does |
|---|---|---|---|
| 429 | Rate limit exceeded | Yes, with backoff | Wait per Retry-After |

## 5. Authentication, authorisation
<!-- [Required] Mechanism, permission scope (scope/role), personal data crossing this interface (link docs/02-architecture/data-model.md). -->

## 6. Backward compatibility, deprecation policy
<!-- [Required] SemVer rules applied, notice period before removal, how affected consumers are detected. -->

## 7. Change history
<!-- [Required] Newest first. -->
| Version | Date | Change | Breaking? | ADR |
|---|---|---|---|---|
| 0.1 | YYYY-MM-DD | First version | – | ADR-NNN |

## Figures
<!-- [Required] Each figure is a file in the repo (SVG/PNG, or Mermaid source plus rendered output), has a caption, is referenced in the text; text in the image readable at A4; labels match the glossary and IDs. One block per figure. -->
![Figure <n>.1. Sequence diagram of the call flow](img/icd-call-flow.svg)
- Source: `docs/02-architecture/img/icd-call-flow.mmd` (or generator script)
- Alt text: <1-2 sentences describing the figure>

## Definition of Done
- [ ] Section 2 links the source file with a commit; schema not copied.
- [ ] Each operation has idempotency, timeout and rate limit as numbers.
- [ ] Each error code has a consumer action.
- [ ] Authentication and authorisation are complete; personal data is marked.
- [ ] Version follows SemVer and matches the first row of the change history.
- [ ] Breaking changes have an ADR.
- [ ] Consumer has confirmed (name, date recorded).
- [ ] Figures exist as files (SVG/PNG or Mermaid source plus rendered output), each has a caption, is referenced in the text, text in the image is readable at A4, labels match the glossary and IDs.

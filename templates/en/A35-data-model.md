---
id: DOC-NNN
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: Data
sources: SRS, RULE-, storage ADRs, applicable data-protection law, existing system
links: REQ-, RULE-, NFR-, ADR-NNN, MIG-NNN, TM-NNN
---

<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: fix entities, keys, relations, personal-data classification and retention so every migration and API rests on one model.
Owner (R): Data/DBA. Approver (A): PM; Security approves the personal-data parts. Reviewers (C): TA, Engineer, SRE, BA.
Save at: docs/02-architecture/data-model.md (large systems split by domain: data-model-<domain>.md).
Create when: the data-storage ADR is Accepted, before the first migration. Update when: entities, attributes or relations change; each change has a matching MIG-. Gate: Migration (E.1): a MIG- plan is approved only if it matches the model.
Standard: ISO/IEC 27701 and applicable data-protection law for classification; ISO/IEC/IEEE 29148 for REQ- traceability.
Inputs: SRS, RULE-, storage ADR, SAD section 9 (privacy), ch.16.4 and ch.18.1. Length: 80-200 lines.
Anti-patterns: (1) attributes without type and constraints; (2) skipping classification or retention as "unknown" instead of raising a CD-; (3) ERD and tables out of sync; (4) ignoring the tenant in a multi-tenant system.
Figures (required): ERD; mermaid source plus rendered image. Rule: diagrams are files in the repo, rendered and checked before commit.
-->

# Data model - <system>

## 1. Scope and conventions
<!-- [Required] Data stores, naming conventions, key style (UUID/sequential), tenant column if multi-tenant, time zone. -->

## 2. Entities
<!-- [Required] One row per entity; REQ- is the source. -->
| Entity | Description | Primary key | REQ | Data owner (role) |
|---|---|---|---|---|
| password_reset_token | Single-use password reset token | id | REQ-031 | Engineer |

## 3. Attributes
<!-- [Required] One attribute table per entity; personal classification: None / Personal / Sensitive. -->
| Entity | Attribute | Type | Null? | Key / constraint | Classification | Note |
|---|---|---|---|---|---|---|
| password_reset_token | user_id | UUID | No | FK user.id | Personal (indirect identifier) | |
| password_reset_token | token_hash | char(64) | No | UNIQUE | Sensitive | Hash only |

## 4. Relations
| From | To | Cardinality | On delete | Note |
|---|---|---|---|---|
| user | password_reset_token | 1..n | CASCADE | |

## 5. Personal data classification and retention
<!-- [Required] Each personal/sensitive attribute group: purpose, basis, retention, deletion method. Retention unknown: raise a CD-, do not guess. -->
| Entity.attribute | Classification | Purpose | Retention | Deletion/anonymisation | Source (law/CD-) |
|---|---|---|---|---|---|
| user.email | Personal | Sign-in, mail | Until account deletion + 30 days | Hard delete | CD-07 |

## 6. Migration traceability
<!-- [Required] Each model change points to a MIG-. -->
| Change | MIG | Model version | ADR |
|---|---|---|---|
| Add password_reset_token | MIG-009 | 0.2 | ADR-012 |

## Figures
<!-- [Required] Each figure is a file in the repo (SVG/PNG, or Mermaid source plus rendered output), has a caption, is referenced in the text; text in the image readable at A4; labels match the glossary and IDs. One block per figure. -->
![Figure <n>.1. Entity relationship diagram (ERD)](img/erd.svg)
- Source: `docs/02-architecture/img/erd.mmd` (or generator script)
- Alt text: <1-2 sentences describing the figure>

## Definition of Done
- [ ] Every entity in the ERD is in the section 2 table and vice versa.
- [ ] Every attribute has type, null, constraint and classification.
- [ ] Every personal/sensitive attribute has purpose, retention and deletion; unknowns are CD- items.
- [ ] Each entity points to its source REQ-.
- [ ] Each change has a matching MIG-.
- [ ] No "TBD"; open points are Q- or CD- IDs.
- [ ] Figures exist as files (SVG/PNG or Mermaid source plus rendered output), each has a caption, is referenced in the text, text in the image is readable at A4, labels match the glossary and IDs.

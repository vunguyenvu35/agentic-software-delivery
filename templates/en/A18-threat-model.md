---
id: TM-NNN                # e.g. TM-001
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: Security
sources: <CR-NNN, SRS REQ-NNN, SAD sections 4 and 8, OWASP, STRIDE, observation>
links: <CR-, REQ-, NFR-, ADR-, TC-, R1>
---

<!-- TEMPLATE GUIDE (delete when done)
Purpose: list the threats to one feature/system and tie each to a mitigation and a test, so that risk can be treated or accepted knowingly.
Owner (writes): Security. Approver: TA (technical) and stakeholder (accepted risks). Reviewers (C): BA, Engineer, SRE, Data/DBA.
Save at: docs/02-architecture/threat-models/TM-NNN-<topic>.md (one file per feature/system).
Create when: a feature touches authentication, authorization, personal data, payments or external integration (ch.16.1), at step 1 together with BA.
Update when: data flow changes, an integration is added, a new sensitive data type appears, after a security incident.
Gate: "Security" gate (E.1): threat model exists for sensitive features, status approved before Engineer starts step 3.
Standard: STRIDE (Microsoft); OWASP Threat Modeling; OWASP Top 10:2025 for naming weakness classes.
Inputs: SRS (sections 3, 5, 6), SAD (sections 4, 8, 9), related ICDs, personal-data table.
Figures (required): data-flow diagram (DFD) with trust boundaries, exported as a file.
Length: 60-110 lines; one table row per threat.
Anti-patterns: (1) inventing components or flows that are not in the SAD; (2) generic threats ("a hacker attacks") not tied to a component; (3) threats with no mitigation or test; (4) the agent writing "accepted risk" in place of the stakeholder.
-->

# TM-NNN: <feature/system>

## 1. Scope, data-flow diagram, trust boundaries
<!-- [Required] In/out of scope; DFD in Mermaid; trust-boundary table. Every component must exist in the SAD. -->
- In scope: <components>. Out of scope: <components, reason>.

```mermaid
flowchart LR
  U[User] -->|F1 HTTPS| W[Web app]
  subgraph TB1[Trust boundary: our system]
    W -->|F2 internal call| A[API]
    A -->|F3 SQL| D[(Database)]
  end
  A -->|F4 HTTPS| M[External email service]
```

| Flow | From -> To | Data | Protocol | Boundary crossed |
|---|---|---|---|---|
| F1 | User -> Web app | email, new password | HTTPS | Internet -> system |

## 2. Assets to protect and sensitivity
<!-- [Required] One row per asset. Level: Public / Internal / Sensitive / Highly sensitive. -->
| Asset | Stored at / passes through | Sensitivity | CIA needs (confidentiality, integrity, availability) |
|---|---|---|---|
| Example: password hash | Database, F3 | Highly sensitive | C high, I high |

## 3. Threats (STRIDE)
<!-- [Required] Walk every flow and component from section 1 against all 6 categories S, T, R, I, D, E; write "not applicable" with a reason if skipped. Likelihood and impact: Low/Medium/High. Risk level = likelihood x impact. -->
| ID | Component/Flow | STRIDE | Threat description | Likelihood | Impact | Risk level |
|---|---|---|---|---|---|---|
| TM-NNN-01 | F1 | S | Example: attacker guesses the password-reset token | Medium | High | High |

<!-- S spoofing, T tampering, R repudiation, I information disclosure, D denial of service, E elevation of privilege. -->

## 4. Mitigations, matching tests, REQ/NFR produced
<!-- [Required] Every threat of Medium risk or higher has at least one mitigation, one TC-, and one REQ-/NFR- (or ADR-). -->
| Threat | Mitigation | Test case (TC-) | REQ/NFR/ADR produced | Status |
|---|---|---|---|---|
| TM-NNN-01 | 128-bit random token, expires in 15 min, single use | TC-NNN | NFR-NNN | New / Implemented / Verified |

## 5. Accepted risks
<!-- [Required, may be empty] Only the person with authority to accept (stakeholder) writes name and date. The agent only proposes and opens a CD-. -->
| Threat | Reason for acceptance | Accepted by | Date | Review by | CD- |
|---|---|---|---|---|---|

## Figures
<!-- [Required] Figure 1: DFD with trust boundaries and flow labels F1..Fn matching the table in section 1. The Mermaid source in section 1 must be saved as a file with a rendered copy. The source is a file in the repo, rendered and checked before commit. -->
![Figure 1.1. Data-flow diagram and trust boundaries of TM-NNN](img/tm-NNN-dfd.svg)
- Source file: `docs/02-architecture/threat-models/img/tm-NNN-dfd.mmd`. Alt text: <describe components, flows and trust boundaries>.

## Definition of Done
- [ ] The DFD shows all components, flows (F1...) and trust boundaries, and matches the SAD.
- [ ] Every asset has a sensitivity level.
- [ ] Every flow is checked against all 6 STRIDE categories or marked "not applicable" with a reason.
- [ ] Every threat of Medium risk or higher has a mitigation, a TC- and a REQ-/NFR-/ADR-.
- [ ] Accepted risks carry a person's name and a date; none were decided by an agent.
- [ ] Unverified assumptions are marked "hypothesis" with a Q- ID.
- [ ] No "TBD" left; open items are Q- or CD- IDs.
- [ ] `status: approved` with an approver before step 3 starts.
- [ ] Figures exist as files (SVG/PNG, or Mermaid source plus rendered output), each has a caption, is referenced in the text, is readable at A4, and shows no secrets.

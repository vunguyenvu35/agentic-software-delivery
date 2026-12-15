---
id: DOC-SECREVIEW-YYYY-MM-DD   # e.g. DOC-SECREVIEW-2026-12-15
status: draft                  # draft / review / approved
date: YYYY-MM-DD
author-role: Security
sources: <diff/PR/commit, TM-NNN, SRS, CI scan results, OWASP ASVS, OWASP Top 10:2025>
links: <TM-, CR-, REQ-, NFR-, E1-NN, DEF-, ADR->
---

<!-- TEMPLATE GUIDE (delete when done)
Purpose: record the result of a security check on one specific change and conclude pass or fail before it goes to Tester/merge.
Owner (writes): Security (a different agent from the Engineer who wrote the code). Approver: TA; PM for accepted risks (with the stakeholder). Reviewers (C): Engineer, Reviewer, Tester.
Save at: docs/05-quality/reports/YYYY-MM-DD-security-review-<topic>.md.
Create when: a change touches authentication, authorization, personal data, payments, external integration, or adds a new dependency; at step 3.5 after Engineer, before Tester (ch.14.2, 16.2).
Update when: Engineer fixes findings and resubmits (add an r2 section in the same file, or a new file that states the round).
Gate: "Security" gate (E.1): threat model exists for sensitive features; CI scan clean; no Critical/High finding left unfixed or unaccepted.
Standard: OWASP ASVS, OWASP Top 10:2025, STRIDE (cross-check against TM-).
Inputs: the diff, related TM-, security SRS/NFRs, CI scan reports (dependencies, secrets, SAST).
Figures: the DFD from the TM- (required reference); findings-by-severity chart (optional).
Length: 55-100 lines.
Anti-patterns: (1) ticking "pass" with no evidence (command, file:line, scan result); (2) review scope without a commit, so nobody knows what was checked; (3) findings with no severity or suggested fix; (4) the agent writing an accepted risk in place of the authorized person.
-->

# Security review: <topic>   Commit: <hash>   Code author: <role/session>   Reviewer: Security

## 1. Scope
<!-- [Required] Commit/PR, files, modules reviewed; what was not reviewed and why; related TM-. -->
- Change: <PR/commit>. Reviewed: <files, modules>. Not reviewed: <part, reason>. Threat model: TM-NNN.

## 2. Checks by OWASP
<!-- [Required] Cover all 10 Top 10:2025 categories, plus the relevant ASVS chapter. Result: Pass / Finding / Not applicable (reason). Evidence is a command, file:line or scan report. -->
| Category | ASVS chapter | Result | Evidence | Finding |
|---|---|---|---|---|
| A01 Broken Access Control | V8 | Pass | server-side authorization check `file.php:42` | |
| A02 Security Misconfiguration | V13 | | | |
| A03 Software Supply Chain Failures | V15 | | CI dependency scan | |
| A04 Cryptographic Failures | V11 | | | |
| A05 Injection | V1 | | | |
| A06 Insecure Design | V2 | | cross-check TM-NNN | |
| A07 Authentication Failures | V6, V7 | | | |
| A08 Software or Data Integrity Failures | V15 | | | |
| A09 Security Logging and Alerting Failures | V16 | | | |
| A10 Mishandling of Exceptional Conditions | V16 | | | |

<!-- Write ASVS chapter numbers for the version in use; record the ASVS version here: <5.0>. -->

## 3. Findings
<!-- [Required, may be empty] Severity: Critical / High / Medium / Low / Info. Each finding has location, description, impact, suggested fix. -->
| ID | Severity | OWASP category | Location | Description and impact | Suggested fix | Status |
|---|---|---|---|---|---|---|
| SEC-01 | High | A05 | `file.php:87` | Example: parameter `id` concatenated into SQL | Use parameterized queries | Open / Fixed r2 / Accepted |

## 4. Verdict
<!-- [Required] PASS / PASS WITH CONDITIONS / FAIL, with a one-sentence reason. FAIL if any Critical/High remains unfixed or unaccepted. -->
Verdict: <...>. Reason: <...>.

## 5. Accepted risks
<!-- [Required, may be empty] Only the authorized person writes name and date; the agent only proposes and opens a CD-. -->
| Finding | Reason | Accepted by | Date | Review by | CD- |
|---|---|---|---|---|---|

## Figures
<!-- [Required] Figure 1: reference the DFD from TM-NNN (do not redraw it differently from the original). [Optional] Figure 2: findings by severity. -->
![Figure 5.1. DFD of TM-NNN used as the basis of the review](../../02-architecture/threat-models/img/tm-NNN-dfd.svg)
- Source file: `docs/02-architecture/threat-models/img/tm-NNN-dfd.mmd`. Alt text: <describe flows and trust boundaries>.
- (Optional) `![Figure 5.2. Findings by severity](img/YYYY-MM-DD-sec-findings.svg)`, source: <file>.

## Definition of Done
- [ ] Scope names a specific commit/PR and what was not reviewed.
- [ ] All 10 Top 10:2025 categories have a result with evidence or a "not applicable" reason.
- [ ] Every finding has severity, location, suggested fix and status.
- [ ] The verdict is one of the three values and matches the open findings.
- [ ] Accepted risks carry a person's name and a date; none were decided by an agent.
- [ ] Cross-checked against the TM-: every threat of Medium risk or higher has an implemented mitigation.
- [ ] Figures exist as files (SVG/PNG, or Mermaid source plus rendered output), each has a caption, is referenced in the text, is readable at A4, and shows no secrets.
- [ ] No "TBD" left; open items are Q- or CD- IDs; no secrets or real data included.

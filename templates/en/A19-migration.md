---
id: MIG-NNN               # e.g. MIG-003
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: Data/DBA
sources: <REQ-NNN, ADR-NNN, table figures from a data copy, DBMS DDL documentation>
links: <REQ-, ADR-, SDP-, RB-, R1>
---

<!-- TEMPLATE GUIDE (delete when done)
Purpose: give the approver and the operator enough information to change a schema/data safely, with a rollback that has been tested.
Owner (writes): Data/DBA (agent drafts). Approver: Data/DBA (human) and SRE. Reviewers (C): TA, Engineer, Tester.
Save at: docs/02-architecture/migrations/MIG-NNN-<topic>.md.
Create when: any schema or data change (add/change/drop column, table, index, backfill) (ch.17).
Update when: the phasing changes, estimates change after a trial on a copy, after each real run (record results in sections 5 and 6).
Gate: "Migration" gate (E.1): plan has a tested rollback; Data/DBA and SRE approve (status approved) before any production run. A human runs the production migration, or approves the pipeline that runs it.
Standard: expand-contract pattern (ch.17.1); online DDL documentation of the DBMS in use.
Inputs: SAD (sections 6, 8), related ADRs, SDP, real table figures (anonymized).
Figures (required): expand / migrate / contract timeline diagram by code version.
Length: 55-100 lines.
Anti-patterns: (1) invented time estimates not measured on a copy; (2) rollback written but never run; (3) merging expand, migrate and contract into one release; (4) putting real customer data in the doc or the prompt.
-->

# MIG-NNN: <schema/data change>

## 1. Purpose, related REQ/ADR
<!-- [Required] 2-4 sentences: what changes and why; list REQ-/ADR-. Do not describe the how here. -->
Example: split column `users.full_name` into `first_name` and `last_name` (REQ-NNN, ADR-NNN).

## 2. Impact: tables, row counts, size, write rate
<!-- [Required] Measured figures, with source and date of measurement. -->
| Table | Rows | Size | Writes/sec (peak) | Dependent queries/code | Figure source |
|---|---|---|---|---|---|
| users | 12 million | 8 GB | 40 | login, profile | measured on copy, YYYY-MM-DD |

## 3. Expand / migrate / contract phasing and code versions
<!-- [Required] One release per phase; in each phase both old and new code must run. Contract only after one safe cycle. -->
| Phase | Change | Code version | Condition to move on |
|---|---|---|---|
| Expand | Add new column (nullable); code writes both old and new | v1.4 | 100% dual writes, no errors for 7 days |
| Migrate | Move old data in batches, stoppable and resumable | v1.4 | Row mismatch = 0 |
| Contract | Code uses only the new column; drop the old one | v1.6 | After 1 safe release cycle |

## 4. Commands, time estimate, temporary space
<!-- [Required] Copy-pasteable commands, prefer online DDL; time and space measured on a copy of real data. -->
```sql
-- Example (MySQL/MariaDB)
ALTER TABLE users ADD COLUMN first_name VARCHAR(100) NULL, ALGORITHM=INPLACE, LOCK=NONE;
```
- Batch size: <N rows>, pause <ms> between batches. Estimated time: <hours>. Temporary space: <GB>. Source: <trial run>.

## 5. Monitoring while running
<!-- [Required] Metrics, stop thresholds, who watches. -->
| Metric | Stop threshold | Where to look | Action |
|---|---|---|---|
| Replication lag | > 5 seconds | dashboard <name> | Pause batches |

## 6. Rollback
<!-- [Required] Rollback command per phase; where it was tested and the result. If untested, status must not be approved. -->
| Phase | Rollback command | Tested on | Date | Result |
|---|---|---|---|---|
| Expand | `ALTER TABLE users DROP COLUMN first_name` | staging (copy) | YYYY-MM-DD | Pass, took 3 min |

- Point of no return (if any) and how it is mitigated: <...>. Backup taken before run: <ID/location>, RPO/RTO: <...>.

## 7. Approvers, time window, operator
| Role | Name (human) | Approval/run date |
|---|---|---|
| Data/DBA approves | | |
| SRE approves | | |
| Production operator | | |

Run window: <date and time, outside peak hours>.

## Figures
<!-- [Required] Figure 1: timeline of the three phases, axis is release version; show old/new writes per phase and any point of no return. The source is a file in the repo, rendered and checked before commit. -->
![Figure 3.1. Expand, migrate, contract timeline of MIG-NNN](img/mig-NNN-timeline.svg)
- Source file: `docs/02-architecture/migrations/img/mig-NNN-timeline.mmd`. Alt text: <three phases, code versions and transition conditions>.

## Definition of Done
- [ ] Expand, migrate and contract each have a matching code version.
- [ ] Row counts, size and write rate are measured figures with source and date.
- [ ] Run time and temporary space were measured on a copy of real (anonymized) data.
- [ ] Rollback for each phase was run, with date and result.
- [ ] Stop thresholds and monitoring metrics are defined.
- [ ] A backup exists and RPO/RTO are recorded.
- [ ] Data/DBA and SRE approved; the operator is a named human.
- [ ] No "TBD" left; open items are Q- or CD- IDs.
- [ ] Figures exist as files (SVG/PNG, or Mermaid source plus rendered output), each has a caption, is referenced in the text, is readable at A4, and shows no secrets.

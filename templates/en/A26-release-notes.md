---
id: release-notes-<version>
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: PM
sources: <backlog (Done items), PASS test report, migration.md, API diff>
links: <finished E-, REQ-, CR-, ADR-, MIG-, RB->
version: <release version, e.g. 1.4.0>
---
<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: tells users and operators what this release changes, what breaks, and what to do when upgrading.
Owner (writes, R/A): PM. Reviewers (C): Engineer (breaking changes, configuration), SRE (operational notes), Data/DBA (migration). Approver: the stakeholder for the release.
Save at: docs/06-governance/release-notes.md (new section at the top, newest first) or docs/06-governance/release-notes/<version>.md if one file per release; record the choice in process.md.
Create when: preparing a release, after the release's items are Done. Update when: a patch release ships; never rewrite a released entry.
Gate: gate 5 (E.1) needs release notes updated before merge; the Production gate (E.1) needs an approver and a rollback.
Standard: none (Keep a Changelog is a reasonable model).
Inputs: backlog (Done items of the release), test report, migration.md, interface contract diff.
Length: 20-80 lines; one line per entry.
Figures (optional): upgrade order diagram (migration, flag, deployment). Optional: needed only when there is a migration or a multi-step breaking change; otherwise write "no figures". Diagrams are repo files (SVG or Mermaid source plus rendered output), checked before commit; never images pasted from chat.
Anti-patterns: (1) listing commits instead of user-visible changes; (2) omitting breaking changes or giving no migration path; (3) mentioning features that have not passed the PASS gate; (4) missing IDs for traceability.
-->
# <Product> <version> - YYYY-MM-DD
<!-- [Required] Version per project convention (e.g. SemVer). A breaking API change raises the major version. -->

## New
<!-- [Required, write "none" if empty] Each line: what users can now do, with an ID. No function or file names. -->
- Users can reset their own password by email (E3-07, REQ-031…034).

## Changed
<!-- [Required, write "none" if empty] Old behaviour → new behaviour. -->
- Email confirmation links expire after 30 minutes (previously 24 hours) (CD-07).

## Fixed
<!-- [Required, write "none" if empty] Each line: the symptom users saw, with DEF-NNN. -->
- Fixed sign-in failing for passwords containing Unicode characters (DEF-012).

## Breaking changes and how to migrate
<!-- [Required] Each breaking change states who is affected, what to do, and from which version. Write "none" only if truly none. -->
| Change | Who is affected | How to migrate | ID |
|---|---|---|---|
| API field `token` renamed to `reset_token` | Apps calling API v1 | Rename the field before upgrading | ICD-… / ADR-013 |

## Operational notes (migrations, flags, configuration)
<!-- [Required] Migrations (MIG-), feature flags (name, owner, removal date), new configuration variables, deployment order, rollback (RB-). -->
- Migration MIG-004 adds table `password_reset`; roll back with RB-004. Flag `reset_password`, owner: PM, remove after 2 stable weeks.

## Figures
<!-- [Optional] Upgrade order diagram (migration, flag, deployment). Each figure: a source file in the repo, a caption, alt text, and a reference in the text. Optional: needed only when there is a migration or a multi-step breaking change; otherwise write "no figures". -->
![Figure N.x. <caption: what the figure shows>](img/upgrade-order.svg)
- Source: `docs/<group>/img/upgrade-order.svg` (or `upgrade-order.mmd` with rendered output)
- Alt text: <one-sentence description for readers who cannot see the figure>

## Definition of Done
- [ ] Every "New", "Changed" and "Fixed" entry references a backlog ID, REQ- or DEF-.
- [ ] Only work that passed the Tester's PASS gate is listed.
- [ ] Each breaking change names who is affected and a concrete migration path.
- [ ] Operational notes list migration, flag, configuration, rollback, or state "none".
- [ ] Written in user language, with no pasted commits or internal names.
- [ ] Empty sections say "none" and are not left blank.
- [ ] A release approver (stakeholder) signed off before status becomes `approved`.
- [ ] No "TBD" remains; the TEMPLATE GUIDE block is deleted.
- [ ] Figures exist as files (SVG or Mermaid source plus rendered output), each has a caption, is referenced in the text, is readable at A4, and no text-only screenshot stands in for a diagram.

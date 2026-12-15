---
id: ADR-NNN
status: draft             # document: draft / review / approved; the decision's own status is on the "Status" line below
date: YYYY-MM-DD
author-role: TA
sources: SRS section <…>, NFR-, spike, public documentation of the tool/library
links: REQ-, NFR-, SAD, ADR-XXX
---

<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: record one architecture decision, its reasons, how it is verified and when to revisit it, so nobody has to guess later.
Owner (R): TA/Engineer proposes. Approver (A): the stakeholder moves Proposed to Accepted (PM coordinates). Reviewers (C): Engineer, Security, Data, SRE.
Save at: docs/02-architecture/adr/ADR-NNN.md (NNN increasing, never reused); master copy 000-template.md; add one row to adr/README.md (table in ch.6.3).
Create when: choosing language/framework, splitting modules, platform integration, data storage, licence, distribution channel, or changing a contract between modules (API, ABI, schema). Update when: spike results arrive or a revisit condition is met; never edit an Accepted ADR, write a new one and mark the old Superseded.
Gate: gate 2 TA to Engineer needs the foundation ADRs Accepted before the source folder is opened (ch.6.6).
Standard: Michael Nygard's ADR (Context, Decision, Consequences, Status), extended with Validation and Conditions for revisiting.
Inputs: SRS, NFR-, SAD sections 3 and 5, ch.6 of the book. Length: 40-100 lines.
Anti-patterns: (1) only one option; (2) reasons like "popular" or "modern" without a measure; (3) empty Validation or Conditions for revisiting; (4) writing "ran" for something only read in documentation.
Figures (optional): diagram of the chosen option. Rule: diagrams are files in the repo, rendered and checked before commit.
-->

# ADR-NNN: <the decision, as a short sentence>
- Status: Proposed | Accepted | Deprecated | Superseded by ADR-XXX
- Date:   Proposed by (role):   Decided by:   Links: REQ-, NFR-

## Context
<!-- [Required] Problem, forces, constraints (technical, legal, time); 5-15 lines, every fact has a source. -->
Example: Password reset tokens must expire after 30 minutes and be single-use (REQ-031, NFR-004).

## Options
<!-- [Required] At least 2 options, including "do nothing" when reasonable. -->
| Option | Pros | Cons | Cost |
|---|---|---|---|
| A. Token stored in the database | Revocable | One more table | 2 days |
| B. Self-signed token (JWT) | No table | Hard to revoke | 1 day |

## Decision
<!-- [Required] Exactly one sentence: "We choose <option> because <main reason>." -->

## Consequences
<!-- [Required] Four bullets. -->
- Good:
- Bad:
- Follow-up work (backlog items E-):
- Remaining risks:

## Validation
<!-- [Required] The spike, test or measurement that shows the decision is right. Record results in the ch.6.4 format. If not yet run, write "not run" and create a task. -->
- Environment: operating system, tool versions, hardware.
- Results by item:

| Item tried | Worked? | Measure / evidence |
|---|---|---|
| Example: create and verify 10,000 tokens | Yes | 12 ms/token, log at <path> |
| Example (bad, do not use): "Integration works fine" | – | – |

- One-sentence conclusion: keep or revisit the decision.
- Remaining work:

## Honesty note
<!-- [Required if anything is unverified; write "None" if everything was verified]. Ch.6.5. -->
- Only synthesised from public documentation, not run: <list>.
- Needs manual trial (real device, paid account, UI): <one task E- per item>.

## Conditions for revisiting
<!-- [Required] Concrete, checkable conditions; must match the "Condition to revisit" column in adr/README.md. -->
Example: If bulk token revocation becomes a new requirement (NFR-), reopen the decision.

## Figures
<!-- [Optional] Each figure is a file in the repo (SVG/PNG, or Mermaid source plus rendered output), has a caption, is referenced in the text; text in the image readable at A4; labels match the glossary and IDs. One block per figure. -->
![Figure <n>.1. Diagram of the chosen option](img/adr-NNN-option.svg)
- Source: `docs/02-architecture/img/adr-NNN-option.mmd` (or generator script)
- Alt text: <1-2 sentences describing the figure>

## Definition of Done
- [ ] At least 2 options with pros, cons and cost.
- [ ] Decision is one sentence and states the reason.
- [ ] Validation has environment, item table and conclusion; or says not run, with a task.
- [ ] Unverified parts are under "Honesty note" and have tasks.
- [ ] Conditions for revisiting are concrete and listed in adr/README.md.
- [ ] Every fact has a source; unconfirmed assumptions have a Q- ID.
- [ ] Accepted is set only by the stakeholder, with name and date.
- [ ] Figures exist as files (SVG/PNG or Mermaid source plus rendered output), each has a caption, is referenced in the text, text in the image is readable at A4, labels match the glossary and IDs.

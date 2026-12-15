---
id: DOC-DOMAIN-RULES
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: Domain expert
sources: law/regulation <name, clause>, industry standard <name>, expert interview <date>, observation <E-ID>
links: REQ-NNN, DOC-SRS, TC-NNN
---
<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: record business rules once, with source and examples, so SRS, code and tests all point to one ID.
Owner (writes): Domain expert (BA drafts if there is none). Approver (signs off): Stakeholder. Reviewers (C): BA, Tester.
Save at: spec/domain-rules.md (code reads it); linked from docs/01-business-analysis/srs.md. Do not copy rules into the SRS.
Create when: analysis finds a rule that is not a user-visible behaviour (calculation, limit, legal, format). Update when: the rule or its source changes.
Gate: (1) BA -> TA/Engineer; rules referenced by a Must REQ must be `confirmed` or the REQ is a hypothesis.
Standard: ISO/IEC/IEEE 29148 (requirement attributes: source, rationale, status). Clean-room: sources are described in words, never copied code.
Inputs: CR-, SRS draft, glossary. Length: 5-8 lines per rule.
Anti-patterns: rule with no source; examples missing; several rules in one block; "confirmed" with no name and date;
copying text or code from licensed sources.
Figures: none required. Optional: decision table or state diagram when a rule has more than 3 branches or states.
-->
# Domain rules

<!-- [Required] One block per rule. Copy for each RULE-. -->
### RULE-NNN <rule name>
- Statement: <the rule in one sentence; Example: A reset token is valid for 15 minutes and works once.>
- Applies to: <entities, features, REQ- scope>
- Source: <law, standard, expert (name/role), observation (E-ID)>
- Valid example: <input and expected result>
- Invalid example: <input and expected result>
- Exceptions: <list or "none">
- Status: hypothesis / confirmed (by whom, date)   <!-- hypothesis needs a Q- ID -->
- Related REQs: <REQ-NNN>
- Test cases: <TC-NNN, or "to be written">

## Index

| ID | Name | Status | Source | Related REQs | Test cases |
|---|---|---|---|---|---|
| RULE-001 | Reset token lifetime | confirmed | Security policy v2, J. Doe 2026-01-10 | REQ-031 | TC-101 |

## Figures
<!-- [Optional] Diagrams are files in the repo (SVG or Mermaid source + rendered), checked before commit. One slot per figure; delete unused slots. -->
Optional: simple rules are clear in words.

![Figure 3.1. Decision/state view of RULE-NNN](img/rule-NNN.svg)
- Source file: docs/img/rule-NNN.mmd or .svg
- Alt text: Branches or states of the rule

## Definition of Done
- [ ] Every rule has one statement (one rule, one sentence), a source and a status
- [ ] Every rule has at least one valid and one invalid example
- [ ] Every `confirmed` rule names who confirmed and the date
- [ ] Every `hypothesis` rule has a Q- ID
- [ ] Every rule is referenced by at least one REQ, and the REQ links back
- [ ] Each rule has test cases or a note "to be written" with the owner
- [ ] No text or code copied from a licensed source (clean-room, section 3.6)
- [ ] Any figures used exist as files (SVG or Mermaid source + rendered), each has a caption, is referenced in the text, and is readable at A4

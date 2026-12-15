---
id: US-NNN
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: BA
sources: CR-NNN, interview <date>, SRS section 2.2
links: REQ-NNN, CR-NNN, docs/03-design/screens/<screen>.md
---
<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: state one user need and its acceptance conditions so the Tester can write cases and the Designer can design the screen.
Owner (writes): BA. Approver (signs off): Stakeholder (product owner). Reviewers (C): Designer, Tester, Engineer.
Save at: docs/01-business-analysis/user-stories.md (many stories, one heading each) or inside the SRS; one file per story only if large.
Create when: a REQ has a user-facing flow (step 1). Update when: the linked REQ or acceptance criteria change.
Gate: (1) BA -> TA/Engineer; the story must be consistent with the approved SRS and linked to at least one REQ.
Standard: INVEST (independent, negotiable, valuable, estimable, small, testable); 29148 stakeholder requirement.
Inputs: CR-, SRS section 2.2 (user groups), related RULE-. Length: 6-15 lines per story.
Anti-patterns: story is a task ("As a developer"); no value clause; acceptance criteria that cannot fail;
story with no REQ link; several actions in one story.
Figures: none required for a single-step story. Optional: flow or screen sketch when the story has 4+ steps or branches.
-->
# US-NNN <short title>
<!-- [Required] Format: As a <user role from SRS 2.2>, I want <one action> so that <value>. Example: As a registered user, I want to reset my password by email so that I can regain access without calling support. -->
As a <user role>, I want <action> so that <value>.

- Related REQs: <REQ-NNN, ...>   <!-- [Required] at least one -->
- Priority: Must / Should / Could / Won't   <!-- [Required] same scale as SRS -->
- Status: hypothesis / confirmed (by whom, date)   <!-- [Required] -->

## Acceptance criteria
<!-- [Required] 2-6 numbered items; each in Given/When/Then, each observable and with a pass/fail answer. Include at least one error or boundary case. -->
1. Given <context>, when <action>, then <result>.
   Example: Given a registered email, when the user requests a reset, then an email with a one-time link is sent within 60 s.
2. Given an unregistered email, when the user requests a reset, then the same confirmation message is shown and no email is sent.

## Out of scope
<!-- [Required] At least one line, or "none". Prevents scope creep. -->

## Design notes
<!-- [Optional] Link to screens in docs/03-design/ and rules in RULE-; no visual design here. -->

## Figures
<!-- [Optional] Diagrams are files in the repo (SVG or Mermaid source + rendered), checked before commit. One slot per figure; delete unused slots. -->
Optional: a one-step story gains nothing from a diagram.

![Figure 2.1. Flow for US-NNN](img/us-NNN-flow.svg)
- Source file: docs/img/us-NNN-flow.mmd or .svg
- Alt text: Steps and branches of the story

## Definition of Done
- [ ] Follows the "As a / I want / so that" format with a named user role from the SRS
- [ ] Linked to at least one REQ, and the REQ lists this US- in its Links
- [ ] At least 2 acceptance criteria in Given/When/Then, one covering an error or boundary case
- [ ] Each criterion can be checked pass/fail without opinion
- [ ] Out of scope is stated
- [ ] No "TBD"; open items are Q- IDs
- [ ] Any figures used exist as files (SVG or Mermaid source + rendered), each has a caption, is referenced in the text, and is readable at A4

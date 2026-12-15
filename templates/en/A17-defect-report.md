---
id: DEF-NNN               # example: DEF-051
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: Tester
sources: failing test case (TC-), run logs, violated REQ-/RULE-
links: TC-120, REQ-032, DOC-TESTREPORT-E3-07-r1, E3-07
---

<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: let the Engineer reproduce and fix the defect without asking questions.
Owner (writes): Tester. Approver: PM (sets Priority P1-P4). Reviewers (C): Engineer (receives), BA (if the cause is the spec).
Save at: docs/05-quality/reports/YYYY-MM-DD-DEF-NNN-<summary>.md (for example 2026-12-10-DEF-051-reset-link-reuse.md).
Create when: the Tester sees a reproducible deviation from a REQ/RULE. Update when: Status changes (new / in progress / fixed / re-tested / closed); only the Tester moves it to "re-tested" and "closed".
Gate: 4 (E.1): FAIL must come with reproducible defect reports; PASS needs 0 open blocker/major (ch.4.5).
Standard: ISO/IEC/IEEE 29119-3 (test incident report).
Inputs: failing test case, logs, spec. Length: 0.5-1 page.
Anti-patterns: (1) reproduction steps missing configuration/data; (2) stating a cause as fact without verification; (3) bundling several defects into one DEF; (4) logs/screenshots containing sensitive data.
Figures (required for UI defects): screenshot or log capture of the actual result. Non-UI defects: a log is enough, figure optional. Figures are repo files (PNG/SVG), checked before commit.
-->

# DEF-NNN - <summary: symptom + condition>
- Severity: <blocker / major / minor / trivial>     - Priority (set by PM): <P1-P4>
- Version/commit: <hash>   Environment: <OS, runtime, config>   Frequency: <always / sometimes (x/10) / once>
- Found in: <round r<N>, TC->   Owner: <Engineer>   Status: <new / in progress / fixed / re-tested / closed>
<!-- Severity (ch.4.5): blocker = unusable, data loss, security failure; major = core function broken, hard workaround; minor = secondary function broken, easy workaround; trivial = cosmetic, wording. -->

## 1. Steps to reproduce (complete, including configuration and data)
<!-- [Required] Numbered; someone else can follow them from a clean state; name concrete data and configuration. -->
Example: 1. Create account a@x.test. 2. Request a password reset, take the link. 3. Open the link in two tabs. 4. Press "Set password" in both tabs almost at the same time.

## 2. Expected result (per which REQ/RULE)
<!-- [Required] Quote the ID and text of the requirement; do not infer from code. -->
Example: REQ-032, only one reset succeeds.

## 3. Actual result (with logs, screenshots, no sensitive data)
<!-- [Required] Describe what was observed; attach logs/screenshots (see Figures). Mask passwords, tokens, real emails. -->
Example: both submissions return 200; the token is still usable.

## 4. Failing test case / case to add
<!-- [Required] The TC- that failed; if no case catches the defect, propose a new one with a Ref. -->
- Failing: TC-120   To add: concurrency case for REQ-032

## 5. Notes on cause (optional)
<!-- [Optional] Only hypotheses marked "hypothesis"; the Engineer determines the cause. -->

## Figures
<!-- [Required] Required for UI defects; otherwise write "Not applicable: non-UI defect, log in section 3". Each figure: a repo file (PNG/SVG), captioned, referenced in the text, readable at A4, screenshots free of sensitive data. -->
![Figure 17.1. Screenshot/log of the actual result](img/def-actual.svg)
- Source: docs/05-quality/reports/img/def-actual.png   Alt: <text description of the figure>

## Definition of Done
- [ ] Reproduction steps run from a clean state, with configuration and data.
- [ ] Expected quotes a specific REQ-/RULE-.
- [ ] Actual result has a log or screenshot with no sensitive data.
- [ ] Severity and frequency recorded; Priority set by the PM, not the Tester.
- [ ] One defect per DEF; a failing TC- or a proposed case exists.
- [ ] Unverified causes are marked "hypothesis".
- [ ] Figures exist as files, each has a caption, is referenced in the text, readable at A4, no sensitive data in screenshots.

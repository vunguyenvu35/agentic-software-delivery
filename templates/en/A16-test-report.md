---
id: DOC-TESTREPORT-E3-07-r1   # DOC-TESTREPORT-<ID>-r<N>
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: Tester
sources: runs performed by the Tester (log files), DOC-TESTPLAN-NNN, DOC-HANDOFF-<ID>-r<N>
links: DOC-TESTPLAN-NNN, DOC-HANDOFF-E3-07-r1, E3-07, REQ-031, DEF-051
---

<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: record the independent PASS/FAIL verdict and evidence so the PM can decide on merging.
Owner (writes): Tester (only the Tester may conclude PASS). Approver: PM (receives it to merge). Reviewers (C): Engineer (reads DEFs), BA (REQ coverage).
Save at: docs/05-quality/reports/YYYY-MM-DD-test-report-<topic>-r<N>.md (for example 2026-12-11-test-report-login-r2.md).
Create when: after each handoff round (r1, r2...). Update when: never edit an old report; a new round is a new file.
Gate: 4, Tester -> PM/Engineer (E.1): PASS = all cases green, 0 blocker/major, report saved; FAIL = reproducible defect reports. The release gate (ch.7.6) adds the environment matrix and NFRs.
Standard: ISO/IEC/IEEE 29119-3 (test status/completion report).
Inputs: handoff report, test plan, test cases. Length: 1-2 pages.
Anti-patterns: (1) copying the Engineer's numbers instead of re-running; (2) PASS while blocker/major defects are open; (3) a verdict without command, commit and environment; (4) hiding cases that were not run.
Figures (required): result chart (pass/fail by group) and defect-by-severity chart. Repo files (SVG/PNG) generated from the figures in sections 2-3, rendered and checked before commit.
-->

# Test report - <ID> r<N>
- Build tested (commit): <full hash>   Date: YYYY-MM-DD   Environment: <OS, runtime, config>   Plan: DOC-TESTPLAN-NNN
- Build: key <key> fetched with `tools/build-once.sh get`; matches the handoff report: <yes / no>

## 1. Verdict: PASS / FAIL (one-sentence reason)
<!-- [Required] PASS only when the test plan exit criteria are met: 0 open blocker/major, all cases green. One sentence with figures. -->
Verdict: <PASS | FAIL>. Reason: <example: 118/120 cases passed, DEF-051 (major) still open>.

## 2. Figures: run / passed / failed / skipped by group
<!-- [Required] Numbers from the Tester's own runs, with command and log file; never copied from the handoff report. -->
| Group | Run | Passed | Failed | Skipped | Command / log file |
|-------|-----|--------|--------|---------|--------------------|
| Golden | 100 | 100 | 0 | 0 | `<command>` / reports/logs/golden-r1.txt |

## 3. New defects, closed defects, open defects (by severity)
<!-- [Required] One row per DEF-, linked to its defect report (A17). Severity: blocker / major / minor / trivial. -->
| DEF | Severity | Status (new / closed / open) | Related case |
|-----|----------|-------------------------------|--------------|
| DEF-051 | major | new | TC-120 |

## 4. Beyond the suite: extra cases, fuzzing, performance, matrix
<!-- [Required] Write "None" if none; otherwise give command, duration, result. -->
- Fuzzing: <duration, result>   Performance: <NFR-n, measurement>   Matrix: <environments>

## 5. Deviations from the plan (cases not run, why)
<!-- [Required] Write "None" if none. Each case not run: TC- and reason. -->
| TC / item | Reason not run | Impact |
|-----------|----------------|--------|

## 6. Traceability: REQ/RULE covered, not covered
<!-- [Required] One row per REQ/RULE in the plan; "not covered" needs a reason. -->
| REQ/RULE | Cases run | Result | Covered? |
|----------|-----------|--------|----------|
| REQ-031 | TC-101..105 | passed | Yes |

## 7. Residual risks and recommendations
<!-- [Required] Each risk: ID R-n, recommendation to the PM; business decisions -> CD-. -->
- <risk> -> recommendation: <...>

## Figures
<!-- [Required] Each figure: a repo file (SVG/PNG/Mermaid), captioned, referenced in the text, readable at A4, screenshots free of sensitive data. -->
![Figure 16.1. Pass/fail results by group](img/report-results.svg)
- Source: docs/<group>/img/report-results.svg (or .mmd)   Alt: <text description of the figure>
![Figure 16.2. Defects by severity](img/report-defects.svg)
- Source: docs/<group>/img/report-defects.svg (or .mmd)   Alt: <text description of the figure>

## Definition of Done
- [ ] Numbers in section 2 come from the Tester's own runs, with command and log file.
- [ ] The verdict matches the plan exit criteria: PASS only with 0 open blocker/major.
- [ ] Commit, date and environment are fully recorded.
- [ ] Tested on the Engineer's build, key matching the handoff report; not rebuilt.
- [ ] Every DEF- in section 3 has a defect report file.
- [ ] Cases not run and REQ/RULE not covered each have a reason.
- [ ] No "TBD" left; uncertain points are Q- IDs.
- [ ] Figures exist as files, each has a caption, is referenced in the text, readable at A4, no sensitive data in screenshots.

---
id: DOC-HANDOFF-E3-07-r1  # DOC-HANDOFF-<task ID>-r<N>
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: Engineer
sources: SDP-NNN, command output in sections 2-3 (log file paths), commit <hash>
links: SDP-NNN, E3-07, REQ-031, DEF-051 (fix round)
---

<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: give the Tester enough evidence and copy-pasteable commands to re-check independently; the Engineer does NOT declare the work passed.
Owner (writes): Engineer. Approver: none (the Tester is the checker, not an approver of this report). Reviewers (C): Reviewer, PM.
Save at: docs/08-implementation/reports/YYYY-MM-DD-handoff-<topic>-r<N>.md (for example 2026-12-11-handoff-reset-password-r1.md).
Create when: at the end of each implementation round (r1, r2...). Update when: never edit an old report; a new round is a new file.
Gate: 3, Engineer -> Tester (ch.4.1, 4.4, E.1): separate branch, tests green locally, lint clean, report with all evidence fields.
Standard: none.
Inputs: SDP-NNN, the test suite, DEFs from the previous round (if any). Length: 1-2 pages.
Anti-patterns: (1) writing "PASS", "done", "passed" (only the Tester concludes PASS); (2) saying "tests green" without command, exit code and log path; (3) editing expected values to turn tests green instead of logging in section 4; (4) leaving section 5 empty or hiding limitations.
Figures: none required, but UI changes must include evidence screenshots/logs (before/after, no sensitive data).
-->

# Handoff - <ID> r<N>
- Branch: <feature/...>   Commit: <full hash>   SDP: SDP-NNN   Environment run on: <OS, runtime, versions, config>
- Build: key <key>   SHA-256 <...>   (copied from `tools/build-once.sh build`; the Tester reuses this exact build)
- Statement: this document describes work done and self-check evidence. It is not a PASS conclusion; only the Tester concludes PASS/FAIL.

## 1. Done (by REQ/task)
<!-- [Required] One row per REQ/task in the SDP; status values only: implemented / partly implemented / not implemented. -->
| REQ / task | Status | Main file / commit | Note |
|------------|--------|--------------------|------|
| REQ-031 | implemented | auth/reset.py, a1b2c3d | Example |

## 2. How to build, run and check (copy-pasteable commands)
<!-- [Required] From a clean machine: one command per line in a code block, runnable verbatim, no unstated environment variables. -->
```
<install command>
tools/build-once.sh build
tools/build-once.sh run <test command>
<lint/format command>
```

## 3. Self-check results: tests, lint, benchmarks - not a PASS confirmation
<!-- [Required] One evidence row per command in section 2. Copy raw numbers, no interpretation; if not run, write "not run" and why. -->
| Command | Exit code | Raw result (run/passed/failed/skipped) | Log file | Time |
|---------|-----------|-----------------------------------------|----------|------|
| `<test command>` | 0 | 120 / 120 / 0 / 0 | reports/logs/r1-test.txt | YYYY-MM-DD hh:mm |

## 4. Spec gaps, contradictions (expected values not changed)
<!-- [Required] Write "None" if none. Each point: related case/REQ, what contradicts, proposal; never change expected, raise a Q- or CD-. -->
| Ref | Contradiction / gap | Proposal | Q-/CD- |
|-----|---------------------|----------|--------|

## 5. Not done, known limitations, risks, points for the Tester to watch
<!-- [Required] List everything unfinished or uncertain; never empty. Each line states impact and how to check. -->
- Not done: <REQ/task and reason>
- Known limitations: <...>
- Tester should try: <boundary conditions, concurrency, configuration>

## 6. Fix round: DEFs fixed and how to re-check them
<!-- [Optional for r1; Required from r2] Each DEF-: short cause, fixing commit, re-check command/case. Never close a DEF; the Tester does. -->
| DEF | Fixed by (commit) | How to re-check (command/TC) |
|-----|-------------------|-------------------------------|
| DEF-051 | b2c3d4e | `<command>` / TC-120 |

## Figures
<!-- [Optional] Optional if there is no UI change; write "Not applicable: no UI change". Each figure: a repo file (SVG/PNG/Mermaid), captioned, referenced in the text, readable at A4, screenshots free of sensitive data. -->
![Figure 12.1. Evidence screenshots of the UI change (before/after)](img/handoff-evidence.svg)
- Source: docs/<group>/img/handoff-evidence.svg (or .mmd)   Alt: <text description of the figure>

## Definition of Done
- [ ] Header lists branch, full commit, SDP and environment.
- [ ] The branch is up to date with main; the build is stored and its key is in the header.
- [ ] The code map (docs/02-architecture/code-map.md) matches the public parts changed, or "no change" is written.
- [ ] The word "PASS" or "done" as a conclusion appears nowhere.
- [ ] Every command in section 2 runs verbatim from a clean machine.
- [ ] Every result in section 3 has command, exit code, raw numbers and log path.
- [ ] No expected value was edited; contradictions are in section 4 with Q-/CD-.
- [ ] Section 5 is not empty.
- [ ] From r2: every DEF- of the previous round appears in section 6 with a re-check method.
- [ ] Figures exist as files, each has a caption, is referenced in the text, readable at A4, no sensitive data in screenshots.

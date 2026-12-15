---
id: DOC-NNN
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: BA            # or Designer
sources: SRS, screen specifications (docs/03-design/screens/), a build that passed, test reports
links: REQ-, US-, TC-, DOC-NNN (screen specification)
---

<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: help end users complete each of their tasks without asking anyone.
Owner (R): BA or Designer. Approver (A): PM. Reviewers (C): Tester (re-runs every step), Engineer, Designer.
Save at: docs/09-user-guide/user-guide.md (large products: one file per task group, user-guide-<group>.md).
Create when: a feature is releasable (PASS at step 4). Update when: UI or behaviour changes; every release. Gate: 5 PM to main branch (documents updated); every step re-run by the Tester on the build.
Standard: none; task-oriented writing, with labels exactly as on screen.
Inputs: SRS, screen specifications, glossary, test reports. Length: 15-40 lines per task.
Anti-patterns: (1) describing features instead of what the user does; (2) steps copied from the SRS without running them, labels differing from the UI; (3) omitting common errors; (4) internal terms missing from the glossary.
Figures (required): one annotated screenshot per task step where a UI exists; none required for non-UI tasks (state the reason). Rule: diagrams are files in the repo, rendered and checked before commit.
-->

# User guide - <product>

## 1. Introduction
<!-- [Required] Who it is for, what is needed to start (account, version), how to read it. 3-6 lines. -->

## 2. Common tasks
<!-- [Required] One sub-section 2.x per task in the exact layout below; task names start with a verb. -->

### 2.1 <Verb + object> (example: Reset your password)
- **Goal:** one sentence, the outcome the user wants.
- **Prerequisites:** account, permissions, data needed.
- **Steps:** (one action per step, UI labels in bold exactly as shown)
  1. Open the **Sign in** screen and choose **Forgot password**.
  2. Enter your **Email address** and choose **Send**.
- **Result:** what the user sees on success.
- **Errors:**

| Symptom | Cause | What to do |
|---|---|---|
| "Invalid email" | Wrong format | Re-enter in the correct format |

## 3. Glossary
<!-- [Required] Must match the Use / Do not use table. -->
| Term | Meaning |
|---|---|

## 4. Getting help
<!-- [Required] Support channel, what to include in a report. Keep sensitive data out of screenshots. -->

## Figures
<!-- [Required] Each figure is a file in the repo (SVG/PNG, or Mermaid source plus rendered output), has a caption, is referenced in the text; text in the image readable at A4; labels match the glossary and IDs. One block per figure. -->
![Figure <n>.1. Annotated screenshot of the step](img/task-<n>-step-<m>.svg)
- Source: `docs/09-user-guide/img/task-<n>-step-<m>.mmd` (or generator script)
- Alt text: <1-2 sentences describing the figure>

## Definition of Done
- [ ] Every task has goal, prerequisites, steps, result and errors.
- [ ] Every task maps to at least one REQ/US.
- [ ] Every step was run by the Tester on the build; labels match the UI.
- [ ] Glossary matches the Use / Do not use table.
- [ ] No "TBD"; anything unverified is stated and has a task.
- [ ] Screenshots contain no real personal data.
- [ ] Figures exist as files (SVG/PNG or Mermaid source plus rendered output), each has a caption, is referenced in the text, text in the image is readable at A4, labels match the glossary and IDs.

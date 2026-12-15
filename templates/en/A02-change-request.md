---
id: CR-NNN                # e.g. CR-014; increasing number, never reused
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: Stakeholder
sources: <conversation, email, data, user observation; record date and speaker>
links: <related REQ-, E-, CD-; fill in after PM triage>
---
<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: lets a stakeholder state a problem or opportunity clearly enough for the BA to analyse and for the decision maker to approve, reject or defer.
Owner (writes): Stakeholder (sections 1-4); BA and PM fill section 5; decision maker fills section 6. Approver (signs off): the decision maker named in the header. Reviewers (C): BA, PM, domain expert.
Save at: docs/01-business-analysis/requests/CR-NNN.md (one file per CR; file name = ID).
Create when: a new request, scope change, defect needing prioritisation, or technical debt item arises. Update when: sections 5 and 6 get results; the CR scope changes (open a new CR for a large change).
Gate: step 0 of chapter 4 ("CR clear enough for BA to analyse"); status must be `review` before the BA accepts it, `approved` once section 6 says "Approve".
Standard: change control (PMBOK).
Inputs: AGENTS.md, docs/00-overview/context.md, docs/04-planning/backlog.md (avoid duplicates).
Length: 30-60 lines.
Figures (optional): context or before/after diagram of the user situation. Optional: the problem is usually clear in words; draw only for multi-step flows or several parties. Diagrams are repo files (SVG or Mermaid source plus rendered output), checked before commit; never images pasted from chat.
Anti-patterns: (1) writing a solution instead of a problem ("add button X"); (2) vague success criteria ("faster", "easier"); (3) an agent inventing users or figures without a source; (4) an agent filling section 6 itself (only the decision maker may).
-->
# CR-NNN - <request name>
<!-- [Required] Short name stating the desired outcome, not the solution. Example: CR-014 - Users reset their own password -->
- Requester (role): <role>   Decision maker: <role/name>   Date: YYYY-MM-DD   Suggested priority: High / Medium / Low
<!-- [Required] The decision maker is whoever can approve scope (see the operating model in AGENTS.md). Priority is a suggestion; the PM sets the real priority. -->

## 1. Problem or opportunity description (no solution)
<!-- [Required] 3-8 sentences: what is happening, who is affected, the consequence of doing nothing. Every fact has a source. -->
Example: About 40 users a week forget their password and ask support for help (source: support report, week 48). Each case costs 15 minutes of staff time.

## 2. Users and situations
<!-- [Required] Table; one row per user type and concrete situation. -->
| User (role) | Situation | Frequency | Source |
|---|---|---|---|
| Registered customer | Forgot password, cannot sign in | ~40 times/week | Support report, week 48 |

## 3. Success criteria (measurable where possible)
<!-- [Required] Each criterion has a number, a date and a way to measure. If there is no number, write "not measurable yet" and say why. -->
Example: "Forgot password" support cases drop from 40 to under 10 per week, measured from the support report, 4 weeks after release.

## 4. Constraints (deadline, budget, legal, licence)
<!-- [Required] Write "none" if there are none; never leave blank. Each constraint has a source. Unconfirmed items are marked "hypothesis" with a Q-NN. -->
Example: Deadline 2027-01-31 (contract, clause 4.2). Hypothesis: SSO not needed; to confirm in Q-03.

## 5. Impact analysis (filled in by BA, PM)
<!-- [Required, filled by BA/PM, not by the Stakeholder] Every line has a concrete value; estimates are labelled as estimates. -->
- Type: feature / change / defect / technical debt
- Affected REQ: <REQ-NNN, or "new">   Needs TA / Designer / Security / Data?: <yes/no per role, one-line reason>
- Impact on scope, schedule, cost, risk: <days or size S-M-L, related R-NN, work pushed back>

## 6. Decision (filled in by the decision maker)
<!-- [Required, decision maker only] Choose one. Reject or defer needs a reason. Agents must not fill this. -->
- Approve / Reject / Defer until <date>   Reason:   Date:   Backlog item: <E-NN>

## Figures
<!-- [Optional] Context or before/after diagram of the user situation. Each figure: a source file in the repo, a caption, alt text, and a reference in the text. Optional: the problem is usually clear in words; draw only for multi-step flows or several parties. -->
![Figure N.x. <caption: what the figure shows>](img/context-before-after.svg)
- Source: `docs/<group>/img/context-before-after.svg` (or `context-before-after.mmd` with rendered output)
- Alt text: <one-sentence description for readers who cannot see the figure>

## Definition of Done
- [ ] Section 1 describes the problem and contains no solution or technology name.
- [ ] Section 3 has at least one measurable criterion (number, date, method) or states "not measurable yet" with a reason.
- [ ] Every fact has a source in `sources`; unconfirmed items are marked "hypothesis" with a Q-NN.
- [ ] Section 4 is not blank.
- [ ] Section 5 is filled by BA/PM, with affected REQs and an impact size.
- [ ] Section 6 is filled by the decision maker; if Approved, it has a backlog ID E-NN and that ID is added to `links`.
- [ ] No "TBD" remains; open items are Q- or CD- IDs.
- [ ] The TEMPLATE GUIDE block is deleted.
- [ ] Figures exist as files (SVG or Mermaid source plus rendered output), each has a caption, is referenced in the text, is readable at A4, and no text-only screenshot stands in for a diagram.

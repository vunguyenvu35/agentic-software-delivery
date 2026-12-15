---
id: CD-NNN                # e.g. CD-07; increasing number, never reused
status: draft             # draft / review / approved (approved = decision recorded)
date: YYYY-MM-DD
author-role: PM           # or BA when hitting a point outside its authority
sources: <SRS section, CR-, conversation, samples, regulation, data>
links: <blocked REQ-, E-, CR-; ADR- if technically related>
---
<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: lets a stakeholder answer a business question quickly, with options and a recommendation, instead of an agent guessing.
Owner (writes, R): PM (or BA when hitting a point outside its authority). Approver (signs off, A): the decision maker named in the header. Reviewers (C): BA, domain expert, TA if there is technical impact.
Save at: docs/06-governance/decisions/CD-NNN.md (one file per request; file name = ID).
Create when: a business question arises that agents may not decide (scope, price, licence, default behaviour, legal). Technical decisions go in an ADR, not a CD. Update when: the decision maker answers (section 4) or the deadline changes.
Gate: gate 1 (SRS `approved` needs every blocking CD answered); "Blocked" backlog items point to the CD.
Standard: none.
Inputs: related SRS and CR, backlog (blocked items), documents or data used as evidence.
Length: 25-50 lines; at most 5 questions.
Figures (required): decision flow: the question, the options, and the E-/REQ- items each option unblocks. Diagrams are repo files (SVG or Mermaid source plus rendered output), checked before commit; never images pasted from chat.
Anti-patterns: (1) an open question ("what do you want?") with no options; (2) a recommendation with no evidence stated as fact; (3) bundling unrelated questions; (4) an agent filling section 4.
-->
# CD-NNN - <question to decide>
<!-- [Required] The title is a question answerable by choosing an option. Example: CD-07 - How long should a password reset link stay valid? -->
- Type: business (stakeholder decides) - technical decisions go in an ADR, not a CD ticket
- Decision maker: <role/name>   Deadline: YYYY-MM-DD   Blocked work: <E-NN, REQ-NNN>
<!-- [Required] The deadline is a real date; state the consequence of missing it in section 1. -->

## 1. Context (3 sentences)
<!-- [Required] Exactly 3 sentences: the situation, why a decision is needed, the consequence of not deciding. Sourced. -->
Example: SRS section 4.3 does not state how long a password reset link is valid (REQ-033). The BA may not choose because it affects security and user experience. Until decided, E3-07 stays blocked.

## 2. Questions and options
<!-- [Required] At most 5 questions, numbered 2.1, 2.2... Each has at least 2 options, each option with all fields below. -->
### 2.1 <Question>
| Option | Description | Pros | Cons | Cost | Fits when |
|---|---|---|---|---|---|
| A | Expires after 30 minutes | Safer | Slow email may expire | No change | Sensitive data |
| B | Expires after 24 hours | More convenient | Longer attack window | No change | Less technical users |

## 3. Recommendation and evidence
<!-- [Required] State the recommended option and its evidence (samples, regulations, sourced data). With no evidence, write verbatim "opinion, no evidence". -->
Example: Recommend A. Evidence: OWASP guidance on password reset (source: <link>).

## 4. Decision (filled in by the decision maker)
<!-- [Required, decision maker only] Agents must not fill or infer this. After the decision, the PM updates the SRS/backlog and changes status. -->
- Option: <A/B/other>   Date: YYYY-MM-DD   Notes:

## Figures
<!-- [Required] Decision flow: the question, the options, and the E-/REQ- items each option unblocks. Each figure: a source file in the repo, a caption, alt text, and a reference in the text.  -->
![Figure N.x. <caption: what the figure shows>](img/decision-flow.svg)
- Source: `docs/<group>/img/decision-flow.svg` (or `decision-flow.mmd` with rendered output)
- Alt text: <one-sentence description for readers who cannot see the figure>

## Definition of Done
- [ ] This is a business question; any technical question moved to an ADR.
- [ ] A decision maker, deadline and concrete blocked work are named.
- [ ] Section 1 is exactly 3 sentences and sourced.
- [ ] At most 5 questions; each has 2 or more options, each with description, pros, cons, cost, fits when.
- [ ] Section 3 has sourced evidence, or states "opinion, no evidence".
- [ ] Section 4 is filled by the decision maker, not an agent.
- [ ] After the decision: SRS/backlog updated and the blocked work released.
- [ ] No "TBD" remains.
- [ ] Figures exist as files (SVG or Mermaid source plus rendered output), each has a caption, is referenced in the text, is readable at A4, and no text-only screenshot stands in for a diagram.

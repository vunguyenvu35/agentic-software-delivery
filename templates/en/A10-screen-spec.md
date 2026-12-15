---
id: DOC-NNN
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: Designer
sources: SRS section <…>, US-, platform interface guidelines, WCAG 2.2; no copying of other products
links: REQ-, US-, E-, CD-, docs/03-design/mockups/<screen>.svg, docs/03-design/design-tokens.md
---

<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: let the Engineer build exactly one screen and the Tester write UI test cases without asking again.
Owner (R): Designer. Approver (A): PM; the stakeholder decides related CD- items. Reviewers (C): BA, Engineer, Tester.
Save at: docs/03-design/screens/<screen>.md (lowercase, hyphenated, for example reset-password.md).
Create when: a REQ/US introduces or changes UI. Update when: mockup, labels or behaviour change; update the mockup script first. Gate: step 1 Analysis (ch.4) and gate 1 (SRS approved); spec at review or higher before the Engineer builds.
Standard: platform interface guidelines, WCAG 2.2 level AA.
Inputs: SRS, US-, docs/03-design/README.md, design-tokens.md, the Use / Do not use glossary, ch.9. Length: 60-120 lines.
Anti-patterns: (1) generic labels ("submit button") instead of exact wording and localisation keys; (2) only the success state drawn; (3) colour as the only status signal; (4) empty accessibility section.
Figures (required): mockup image of every state (empty, loading, error, success) plus an annotated layout (required). Rule: diagrams are files in the repo, rendered and checked before commit.
-->

# <Screen name>   Mockup: <file>   REQ/US: <…>   Task: <E->

## 1. Purpose and when users arrive here
<!-- [Required] 2-3 sentences: the user's goal and entry point (from which screen, on which event). -->
Example: A user who forgot their password enters an email to get a reset link; arrives from the Sign-in screen.

## 2. Layout and components
<!-- [Required] List in reading order; each component uses the platform's standard control. -->
| # | Component | Control type | Data / source | Required? |
|---|---|---|---|---|
| 1 | Email field | Text input | User input | Yes |

## 3. Labels and copy
<!-- [Required] Exact wording; every string goes through a localisation key; use terms from the "Use" glossary column. -->
| Key | Text (vi) | Text (en) | Note |
|---|---|---|---|
| reset.email.label | Địa chỉ email | Email address | |

## 4. States
<!-- [Required] All five states; write "Not applicable" with a reason if one does not exist. -->
| State | Condition | Display (copy key) | Remaining action |
|---|---|---|---|
| Empty | Nothing entered | Send button disabled | Enter email |
| Loading | Sending | Send button with spinner | None |
| Error | Malformed email | reset.email.error | Fix and resend |
| Success | Mail sent | reset.sent | Back to Sign-in |
| No permission | – | Not applicable: public screen | – |

## 5. Behaviour and navigation
<!-- [Required] One row per event; results are checkable. No blocking dialogs unless needed. -->
| Event | Condition | Result | Goes to |
|---|---|---|---|
| Press Send | Valid email | Call API, show reset.sent | Sign-in screen |

## 6. Accessibility
<!-- [Required] WCAG 2.2 AA: tab order, screen reader labels, contrast (values in design-tokens.md), scalable text, touch targets. -->
- Tab order: 1 → 2 → ...
- Screen reader labels: <control → label>.
- Error state uses text and an icon, not colour alone.

## 7. Light/dark, screen sizes
<!-- [Required] Mockups for both light and dark; which screen sizes apply and how the layout adapts. -->

## 8. Points to decide
<!-- [Required] One CD- per point; write "None" if none. Agents do not decide. -->
| CD | Question | Options | Recommendation |
|---|---|---|---|

## Figures
<!-- [Required] Each figure is a file in the repo (SVG/PNG, or Mermaid source plus rendered output), has a caption, is referenced in the text; text in the image readable at A4; labels match the glossary and IDs. One block per figure. -->
![Figure <n>.1. Annotated layout](img/layout-annotated.svg)
- Source: `docs/03-design/img/layout-annotated.mmd` (or generator script)
- Alt text: <1-2 sentences describing the figure>

![Figure <n>.2. Empty state](img/state-empty.svg)
- Source: `docs/03-design/img/state-empty.mmd` (or generator script)
- Alt text: <1-2 sentences describing the figure>

![Figure <n>.3. Loading state](img/state-loading.svg)
- Source: `docs/03-design/img/state-loading.mmd` (or generator script)
- Alt text: <1-2 sentences describing the figure>

![Figure <n>.4. Error state](img/state-error.svg)
- Source: `docs/03-design/img/state-error.mmd` (or generator script)
- Alt text: <1-2 sentences describing the figure>

![Figure <n>.5. Success state](img/state-success.svg)
- Source: `docs/03-design/img/state-success.mmd` (or generator script)
- Alt text: <1-2 sentences describing the figure>

## Definition of Done
- [ ] A script-generated mockup exists and its path is in the header line.
- [ ] Every label has exact wording, a localisation key and matches the glossary.
- [ ] All five states covered (or reason for not applicable).
- [ ] Every event has a checkable result.
- [ ] Accessibility has tab order, screen reader labels and contrast.
- [ ] Light and dark versions exist.
- [ ] No "TBD"; open points are CD- IDs.
- [ ] The screen shows or stores no sensitive data beyond what data-model.md allows.
- [ ] Figures exist as files (SVG/PNG or Mermaid source plus rendered output), each has a caption, is referenced in the text, text in the image is readable at A4, labels match the glossary and IDs.

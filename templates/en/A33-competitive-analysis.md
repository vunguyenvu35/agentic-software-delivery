---
id: DOC-COMPETITIVE-ANALYSIS
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: BA
sources: public documentation <URL, access date>, black-box observation <E-ID>, stakeholder meeting <date>
links: CR-NNN, REQ-NNN, Q-NNN
---
<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: compare our product with named alternatives by observed behaviour, to support scope and priority decisions.
Owner (writes): BA. Approver (signs off): Stakeholder (product owner). Reviewers (C): PM, Designer, Domain expert.
Save at: docs/01-business-analysis/competitive-analysis.md
Create when: a CR asks "what do others do" or before scoping a new feature area (step 1). Update when: a product ships a major change or scope changes.
Gate: none required; feeds gate (1) as source of REQ- statements. Legal log must be current before gate (5).
Standard: none (observation method per book section 3.7). Clean-room boundary: book section 3.6.
Inputs: CR-, SRS draft, CLEANROOM-LOG. Length: 2-4 pages.
Anti-patterns: copying text, screenshots, code or wording of a licensed product; reverse engineering; features listed with no
source or access date; opinions as facts; deciding priorities (that is a CD-).
Figures (required): feature comparison matrix chart and a positioning chart (two axes chosen from our own criteria). Mermaid/SVG files; built from section 3 data, no copied vendor graphics.
-->
# Competitive analysis: <market/feature area>

## 1. Scope and legal boundary
<!-- [Required] Clean-room rules, short. -->
- Question this analysis answers: <one sentence>
- Allowed: public documentation, user-visible behaviour, own inputs/outputs recorded with our own tools.
- Not allowed: copying licensed code, UI assets, text; decompiling; reading source of licensed products (only BA/domain expert may read reference sources, and only to write plain-language notes).
- Every reading logged in: spec/CLEANROOM-LOG.md (entry IDs: <list>)

## 2. Products compared
<!-- [Required] 2-6 products. -->
| Product | Version / date observed | Type (direct / indirect / open source) | Licence | Observation method (docs / black box) |
|---|---|---|---|---|
| Product A | 4.2, 2026-03-01 | direct | proprietary | black box |

## 3. Feature and behaviour comparison
<!-- [Required] One row per capability, in our words. Cell values: yes / partial / no / unknown (hypothesis) + short note. Each cell backed by an E- or source. -->
| Capability | Ours | Product A | Product B | Source (E-ID / URL + date) | Note |
|---|---|---|---|---|---|
| Password reset by email | planned | yes, link valid 1 h | partial | E-021 | link lifetime observed |

## 4. Strengths, weaknesses, gaps
<!-- [Required] 3-8 bullets, each tied to a row in section 3. State as observation, not opinion. -->

## 5. Implications for our scope
<!-- [Required] Proposals only. Each line: proposed REQ or change, rationale, confidence. Priority decisions go to a CD-. -->
| Proposal | Rationale (section 3 row) | Confidence (observed / hypothesis) | Q- / CD- ID |
|---|---|---|---|

## 6. Open questions
<!-- [Required] Unverified items are hypotheses with Q- IDs. -->

## Figures
<!-- [Required] Diagrams are files in the repo (SVG or Mermaid source + rendered), checked before commit. One slot per figure; delete unused slots. -->

![Figure 4.1. Feature comparison matrix](img/competitive-matrix.svg)
- Source file: docs/img/competitive-matrix.mmd or .svg
- Alt text: Capabilities against products, filled/partial/empty

![Figure 4.2. Positioning chart](img/competitive-positioning.svg)
- Source file: docs/img/competitive-positioning.mmd or .svg
- Alt text: Products placed on two axes <axis X> and <axis Y>

## Definition of Done
- [ ] Every product has version/date, licence and observation method
- [ ] Every comparison cell has a source or is marked unknown (hypothesis) with a Q- ID
- [ ] No text, code, screenshot or asset copied from a licensed product
- [ ] Every reading of reference material is in the clean-room log
- [ ] Section 5 holds proposals only; priority decisions are CD- IDs
- [ ] Reviewed by PM for legal boundary before status `approved`
- [ ] Required figures exist as files (SVG or Mermaid source + rendered), each has a caption, is referenced in the text, and is readable at A4

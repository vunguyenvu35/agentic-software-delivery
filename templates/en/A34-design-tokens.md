---
id: DOC-NNN
status: draft             # draft / review / approved
date: YYYY-MM-DD
author-role: Designer
sources: platform interface guidelines, WCAG 2.2 (SC 1.4.3, 1.4.11), brand supplied by the stakeholder
links: docs/03-design/README.md, docs/03-design/screens/, REQ-, NFR-
version: 0.1
---

<!-- TEMPLATE GUIDE (delete this block when done)
Purpose: a single source for colour, type, spacing, radius, elevation and motion so mockups and code use the same values.
Owner (R): Designer. Approver (A): PM; the stakeholder approves brand colours. Reviewers (C): Engineer, Tester.
Save at: docs/03-design/design-tokens.md; the mockup generation script reads the same values (docs/03-design/tools/).
Create when: UI design starts. Update when: a token value changes (edit this file and the script, regenerate mockups). Gate: step 1 Analysis (ch.4); at review or higher before the Engineer builds UI.
Standard: WCAG 2.2 level AA (text >= 4.5:1, large text and UI components >= 3:1), platform interface guidelines (ch.9.3).
Inputs: design README, brand, ch.9. Length: 60-120 lines.
Anti-patterns: (1) colour values without computed contrast ratios; (2) light mode only; (3) tokens named by value ("blue-500") instead of role ("accent"); (4) colour as the only status channel.
Figures (required): swatch image (light and dark) and type-scale image (required). Rule: diagrams are files in the repo, rendered and checked before commit.
-->

# Design tokens - <product>

## 1. Principles
<!-- [Required] 3-5 lines: use system colours for controls; brand colour only as accent; tokens named by role. -->

## 2. Colour (light and dark) and WCAG 2.2 contrast
<!-- [Required] Each colour token: light value, dark value, ratio against its background (computed by script, 2 decimals), requirement, result. Requirement: normal text 4.5, large text and UI components 3.0. -->
| Token | Role | Light | Dark | Light ratio (bg #FFFFFF) | Dark ratio (bg #0D1117) | Required | Pass? |
|---|---|---|---|---|---|---|---|
| text.primary | Main text | #1F2328 | #E6EDF3 | 15.80 | 16.02 | 4.5 | Yes |
| accent | Links, primary button | #0B57D0 | #8AB4F8 | 6.39 | 8.98 | 4.5 | Yes |
| danger | Error (with icon and text) | #B3261E | #F2B8B5 | 6.54 | 11.08 | 4.5 | Yes |
| border.control | Input border | #8C959F | #6E7781 | 3.04 | 4.16 | 3.0 | Yes |

<!-- Example: the values above are illustrative; replace with project values and recompute. -->

## 3. Typography
<!-- [Required] Font family (prefer system fonts), size scale, weight, line height; scalable units. -->
| Token | Size | Weight | Line height | Used for |
|---|---|---|---|---|
| type.body | 16 | 400 | 24 | Body content |

## 4. Spacing
<!-- [Required] Scale from one base step (for example 4). -->
| Token | Value | Used for |
|---|---|---|
| space.2 | 8 | Gap between label and input |

## 5. Radius
| Token | Value | Used for |
|---|---|---|
| radius.control | 8 | Buttons, inputs |

## 6. Elevation
<!-- [Required] Separate light and dark values; in dark mode prefer a surface colour change over shadow. -->
| Token | Light | Dark | Used for |
|---|---|---|---|
| elevation.1 | 0 1 3 rgba(0,0,0,.2) | surface #161B22 | Cards |

## 7. Motion
<!-- [Required] Duration, easing; must include a reduced-motion rule (prefers-reduced-motion). -->
| Token | Value | Used for |
|---|---|---|
| motion.fast | 150 ms ease-out | Hover, toggles |

## 8. Glossary: Use / Do not use
| Use | Do not use | Note |
|---|---|---|

## Figures
<!-- [Required] Each figure is a file in the repo (SVG/PNG, or Mermaid source plus rendered output), has a caption, is referenced in the text; text in the image readable at A4; labels match the glossary and IDs. One block per figure. -->
![Figure <n>.1. Colour swatches, light and dark](img/swatches.svg)
- Source: `docs/03-design/img/swatches.mmd` (or generator script)
- Alt text: <1-2 sentences describing the figure>

![Figure <n>.2. Type scale](img/type-scale.svg)
- Source: `docs/03-design/img/type-scale.mmd` (or generator script)
- Alt text: <1-2 sentences describing the figure>

## Definition of Done
- [ ] Every colour token has light and dark values.
- [ ] Each contrast ratio is computed by script, with the command recorded.
- [ ] Every "Pass?" cell is Yes; failing rows have a CD-.
- [ ] Tokens are named by role, not by value.
- [ ] A reduced-motion rule exists.
- [ ] The mockup script uses the same values; mockups regenerated after changes.
- [ ] No text embedded in images; colour is never the only status signal.
- [ ] Figures exist as files (SVG/PNG or Mermaid source plus rendered output), each has a caption, is referenced in the text, text in the image is readable at A4, labels match the glossary and IDs.

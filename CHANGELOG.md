# Changelog

## Unreleased

- Default path carried into the files people copy: template A.32 (levels, full-team conditions, steps and gates), the root instruction file in C.1, instruction B.0, new instruction B.17, the Level column in A.22 and QUICKSTART (which now copies A.24).
- Section 4.9: who does what in five steps. The checking agent writes the acceptance tests before the code, and a new session of the same role checks afterwards. Section 4.4 states the level 1 exception. The section also says that the writer and checker pair has not been measured.
- Section 4.8: a schema or API change needs the full team only when it breaks compatibility or is hard to reverse; changes that only add take the default path. A second FAIL at level 2 splits the item and no longer moves it to the full team by itself, in line with section 4.5.
- The level-0 fast lane is now a stated exception to "the main session never does a role's work" (1.3, C.1, E.2).
- Default path inverted after comparing the book with current practice (Spec Kit, Kiro, BMAD, Cognition, Claude Code agent teams) and research (MAST, CooperBench, DORA 2025, METR). Level 2 work now takes the default path of section 4.9 (one agent writes, one agent checks with a clean context, decisions recorded); the full seven-step team is kept for the new list "When the full team is needed" in section 4.8. Carried through 1.1, 4.1, 4.2, 4.12 (and Figure 4.5), the Afterword, E.2 rule 12 and Appendix H.
- Section 4.4: what makes a checker truly independent (clean context, acceptance tests from the spec before code, a different model when the risk is high, machines first).
- Reviewer minutes measured next to tokens: sections 4.11 and 21.2, the small work ticket in Appendix A and a "Review min" column in template A.22.
- New Appendix C.3, Claude Code adapter: the usage-guard script, hook and Claude-specific limits moved out of section 4.14, which now keeps only tool-agnostic principles.
- New section 5.10: mapping the book's documents onto Spec Kit and Kiro files, and what to keep from the book when using them.
- G.7: rows for spec-driven tools, multi-agent research and productivity studies; references 45 to 51.
- Appendix H: design of a second, larger validation (seeded defects, several runs, an independent stakeholder, Spec Kit as a baseline, reviewer minutes), marked as not yet run.

- New section 4.13, one build shared by three roles: a machine-wide lock allows one heavy job at a time, and the Tester and PM reuse the Engineer's build, identified by a key computed from source contents. Rules carried through 4.1, 4.7, 10.3, 12.4, 13, 19.2, templates A.12, A.16, A.32, instructions B.4 to B.6 and Appendices C to F. New Figure 4.6.
- New `templates/scripts/build-once.sh`, `build-once.conf` and `test-build-once.sh`.
- New section 4.14, a weekly ceiling for the whole account: 80% of the weekly limit for all projects, a meter and a hook that stop handing out work, a Cost Controller role, a "Deferred" backlog state and one weekly plan after the reset. Carried through 3.2, 4.11, 12.2, 13, 14.1, 14.2, 20.4, 21.2, A.0, A.22, new B.16, C.1, D, E.2, E.3, F, G.6 and templates A.22, A.32. New Figure 4.7.
- Section 4.11: two agents on a small model, `scribe` and `test-runner`, with definitions in `templates/en/agents/` and `templates/vi/agents/`. Carried through C.1 and C.2.
- New `templates/scripts/usage-guard.py` and `test-usage-guard.py`. The script reads the real weekly figure and reset time by itself, separately for each account. The hook covers messages to existing agents as well as new agents, and from 80% makes running agents wrap up and stop.
- `build-once.sh` hardened after trials on two projects: deletes an output only if its checksum is unchanged and keeps anything else, refuses symlinks, keeps the lock until the heavy command ends even if a lock-holding process is killed, makes leftover background jobs queue, and a closed pipe or changed HOME no longer causes a second build or lock. Section 4.13 updated.
- Section 4.5: limits for repeated FAILs. The second escalates or splits the item, the third goes back to the latest `good/<ID>` tag and asks the stakeholder. Section 4.11: a code map (`docs/02-architecture/code-map.md`) listing public functions. Carried through 10.3, 10.5, A.0, B.4, B.6, C.1, E.1, E.3, F and templates A.12, A.32. Ideas drawn from a comparison with arpit-deshmukh/AI-Multi-Agent-Development-System (reference 43).
- New `templates/` folder (`vi/`, `en/`): 40 full, copy-ready document templates. Each has front matter, a guide block (purpose, writer, approver, save path, when to create and update, gate, standard, inputs, required figures, anti-patterns), per-section guidance with examples, and a definition of done.
- 12 new templates for documents the book already named but had no template for: project context (A.30), master plan (A.31), process (A.32), competitive analysis (A.33), design tokens (A.34), data model (A.35), UAT plan and sign-off (A.36), user guide (A.37), SLO (A.38), capacity plan (A.39), release plan (A.40), security review (A.41).
- Appendix A.0 is now a document register: for every document, who writes it, who approves it, where it is saved, which template, and which figures are required.
- New section 5.3 (skeletons in the book, full templates in the repo) and 5.9 (required figures and diagrams: files in the repo, caption, referenced in text, readable at A4, no sensitive data, rendered before commit).
- Sections 2.1, 5.2, Appendix E.3 updated; A.30 to A.41 skeletons added to Appendix A.

## v1.1.0 — 2026-12-10

- Tool-agnostic wording: the root instruction file is called `AGENTS.md` and agent definitions live in `<agents folder>/`; Claude Code, Codex CLI, Gemini CLI and Cursor are named only as examples.
- New reference repository structure (section 3.8): numbered `docs/` folders from `00-overview` to `09-user-guide`, plus `10-operations`, `templates/` and `dist/`, with a folder → documents → role → template table. Marked as a reference, not a requirement.
- All example paths in the book follow the new structure; reports live in the `reports/` folder of their document group.
- Ownership table (Appendix E.3) and section 5.2 updated to match.
- Slides: "Start tomorrow" step uses `AGENTS.md` and the new paths.
- Section 3.8 refined: `04-wbs` renamed `04-planning` (holds master plan, backlog, WBS, risk register); `07-<custom>` reserved for a project-specific folder, more from 11 up; `spec/` versus `01-business-analysis/` clarified; when to commit or ignore `dist/`.
- Fixed inline code inside bold text rendering with literal backticks.
- Ten captioned figures: the agent team, the docs/ structure by owner, the seven steps, an always-green main, the seven parts of a delegation instruction, the fast lane, the routing decision, the decision-request lifecycle, the Chapter 10 flow by role, and the validation results. Generated by `book/figs.py` in both languages.

## v1.0.0 — 2026-12-09

- First public edition, English and Vietnamese. DOI: 10.5281/zenodo.25007432

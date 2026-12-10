# Changelog

## v1.1.0 — 2026-12-10

- Tool-agnostic wording: the root instruction file is called `AGENTS.md` and agent definitions live in `<agents folder>/`; Claude Code, Codex CLI, Gemini CLI and Cursor are named only as examples.
- New reference repository structure (section 3.8): numbered `docs/` folders from `00-overview` to `09-user-guide`, plus `10-operations`, `templates/` and `dist/`, with a folder → documents → role → template table. Marked as a reference, not a requirement.
- All example paths in the book follow the new structure; reports live in the `reports/` folder of their document group.
- Ownership table (Appendix E.3) and section 5.2 updated to match.
- Slides: "Start tomorrow" step uses `AGENTS.md` and the new paths.
- Section 3.8 refined: `04-wbs` renamed `04-planning` (holds master plan, backlog, WBS, risk register); `07-<custom>` reserved for a project-specific folder, more from 11 up; `spec/` versus `01-business-analysis/` clarified; when to commit or ignore `dist/`.
- Fixed inline code inside bold text rendering with literal backticks.

## v1.0.0 — 2026-12-09

- First public edition, English and Vietnamese. DOI: 10.5281/zenodo.25007432

# Mounir.ca — Agent instructions

> **Maintained by:** ChatGPT (Codex may propose changes via PR)  
> **Update when:** Ownership, handoff rules, or development workflow changes  
> **Last reviewed:** 2026-12-24

This root file is the single authoritative instruction file for development agents working on mounir.ca. At the start of a session, read [PROJECT_INDEX.md](project-management/PROJECT_INDEX.md) and the relevant documents, particularly [CHATGPT_PROJECT_CONTENT.md](project-management/CHATGPT_PROJECT_CONTENT.md) for what to build and [CHATGPT_PROJECT_STATUS.md](project-management/CHATGPT_PROJECT_STATUS.md) for current progress and blockers. Read [CODEX_PROGRESS.md](project-management/CODEX_PROGRESS.md) for the last verified development state and immediate next action. Consult the biography, technical setup and asset references as needed. Inspect actual source code and recent commits before edits.

## Ownership
- Mounir approves public personal information, major decisions, merges, and deployments.
- ChatGPT maintains the `CHATGPT_*` documents, `MOUNIR_ABOUT.md` drafts subject to Mounir's approval, project navigation, and these agent instructions.
- Codex maintains website code, tests and the single rolling `project-management/CODEX_PROGRESS.md` file. Flag hosting/domain changes for ChatGPT to document in `CHATGPT_TECHNICAL_SETUP.md`.
- GitHub is the source of truth. Google Drive holds original assets, references, and backups when configured.

## Source code layout
- Prefer `src/` for website application source code. Codex should create it when implementation begins, and keep application components, pages, and styles there where supported by the chosen framework.
- Keep required root-level files at root (including `CNAME` for GitHub Pages, `AGENTS.md`, package/build configuration, and framework-required entry points). Keep public/static assets in the location expected by the framework (often `public/`), not automatically in `src/`.
- Do not create a placeholder `src/` or move files until Codex selects/verifies the actual framework and deployment layout. Git does not track empty folders.
- Administrative documentation belongs in `project-management/`, not alongside source code.

## Development
Implement the owner-approved content, design, features and image requirements in [CHATGPT_PROJECT_CONTENT.md](project-management/CHATGPT_PROJECT_CONTENT.md). Do not duplicate feature requirements in this file. Build responsive, accessible pages, optimize approved original images, and test layouts/navigation. Mockups are references, not complete webpages. Do not publish unapproved personal content or confidential records.

Work on feature branches and submit PRs; do not merge or deploy without Mounir's approval. Do not change DNS, external accounts, secrets, or unrelated repositories without authorization. Do not claim tests or deployments without verification. Update only documentation affected by meaningful changes. Consult `CHATGPT_PROJECT_STATUS.md` and `CHATGPT_TECHNICAL_SETUP.md` for backup, hosting and deployment readiness; do not assume they are operational.

## Documentation discipline
Maintain one source of truth per purpose: this file for how agents work, `CHATGPT_PROJECT_CONTENT.md` for what to build, `CHATGPT_PROJECT_STATUS.md` for owner-level project decisions and readiness, `CODEX_PROGRESS.md` for the current development handoff, and the other specialized files only for their stated purpose. Consult `PROJECT_INDEX.md` for navigation. Update only the document affected by a change; do not mirror requirements across files.

## Codex progress handoff

- Read `project-management/CODEX_PROGRESS.md` at the start of a development session and verify its claims against actual code and the current branch.
- At the end of meaningful implementation work, refresh the same file with the latest date, current branch/PR if relevant, brief verified state, most recent relevant checks, and the immediate next action. Replace stale summaries rather than appending historical entries.
- Resolve issues as soon as reasonably feasible. If genuinely blocked by a missing decision, access, dependency, or failure that cannot be resolved immediately, record only the current blocker and the action needed. Remove it once resolved.
- Do not maintain a separate changelog, permanent issue list, architecture journal, or duplicate project-status file. Git commits and PRs retain the implementation history; code/configuration is the source of truth for architecture. Record only technical context essential to resuming work.
- Keep the progress file concise and useful to the next Codex session. Do not claim unverified work, tests or deployments. Update only after meaningful work or a changed blocker; do not create documentation work for its own sake.

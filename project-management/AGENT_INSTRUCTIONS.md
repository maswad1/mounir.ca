# Mounir.ca — Agent instructions

> **Maintained by:** ChatGPT (Codex may propose changes via PR)  
> **Update when:** Ownership, handoff rules, or development workflow changes  
> **Last reviewed:** 2026-12-23

At the start of each session, review the relevant files in `project-management/`, especially `PROJECT_INDEX.md`, `MOUNIR_ABOUT.md`, `CHATGPT_PROJECT_STATUS.md`, `CHATGPT_PROJECT_CONTENT.md`, `CHATGPT_TECHNICAL_SETUP.md`, `CHATGPT_GOOGLE_DRIVE_REFERENCE.md`, `CHATGPT_PROJECT_GUIDELINES.md`, `CODEX_CHANGELOG.md`, and `CODEX_IMPLEMENTATION_NOTES.md`. Inspect actual source code and recent commits before edits. This repository is only for mounir.ca.

## Ownership
- Mounir approves public personal information, major decisions, merges, and deployments.
- ChatGPT maintains the `CHATGPT_*` documents, `MOUNIR_ABOUT.md` drafts subject to Mounir's approval, project navigation, and these agent instructions.
- Codex maintains website code, tests, `CODEX_CHANGELOG.md`, and `CODEX_IMPLEMENTATION_NOTES.md`. Flag hosting/domain changes for ChatGPT to document in `CHATGPT_TECHNICAL_SETUP.md`.
- GitHub is the source of truth. Google Drive holds original assets, references, and backups when configured.

## Source code layout
- Prefer `src/` for website application source code. Codex should create it when implementation begins, and keep application components, pages, and styles there where supported by the chosen framework.
- Keep required root-level files at root (for example `CNAME`, `AGENTS.md`, package/build configuration, and framework-required entry points). Keep public/static assets in the location expected by the framework (often `public/`), not automatically in `src/`.
- Do not create a placeholder `src/` or move files until Codex selects/verifies the actual framework and deployment layout. Git does not track empty folders.
- Administrative documentation belongs in `project-management/`, not alongside source code.

## Development
Use approved Drive mockups: #2 Professional/Elegant Light provisional homepage and #4 Personal/Photographic alternative. Implement an accessible, reversible style switch with shared internal pages. Build responsive, accessible pages, optimize approved original images, and test layouts/navigation. Mockups are references, not complete webpages. Do not publish unapproved personal content or confidential records.

Work on feature branches and submit PRs; do not merge or deploy without Mounir's approval. Do not change DNS, external accounts, secrets, or unrelated repositories without authorization. Do not claim tests or deployments without verification. Update only documentation affected by meaningful changes. GitHub-to-Drive backups are not yet operational.

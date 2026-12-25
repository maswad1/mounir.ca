# Mounir.ca — Agent instructions

> **Maintained by:** ChatGPT (Codex may propose changes via PR)  
> **Update when:** Ownership, handoff rules, or development workflow changes  
> **Last reviewed:** 2026-12-24

This root file is the single authoritative instruction file for development agents working on mounir.ca. At the start of a session, read [PROJECT_PLAN.md](project-management/standard/PROJECT_PLAN.md), the one shared plan for what to build, owner decisions, asset readiness and project priorities. Open supporting references only as needed; [ABOUT.md](project-management/standard/ABOUT.md) includes the repository file map. Read [CODEX_PROGRESS.md](project-management/standard/CODEX_PROGRESS.md) for the last verified development state and immediate next action. Read [ABOUT.md](project-management/standard/ABOUT.md) for site purpose and [PORTFOLIO.md](project-management/project-specific/PORTFOLIO.md) for personal content. Consult technical setup and asset references as needed. Inspect actual source code and recent commits before edits.

## Ownership
- Mounir approves public personal information, major decisions, merges, and deployments.
- ChatGPT maintains `PROJECT_PLAN.md`, `ABOUT.md` as the high-level site overview, the technical setup reference, and `project-management/project-specific/PORTFOLIO.md` subject to Mounir's approval, the private Project Structure & Links and Chat Pickup files, and these agent instructions.
- Codex maintains website code, tests and the single rolling `project-management/standard/CODEX_PROGRESS.md` file. Flag hosting/domain changes for ChatGPT to document in `TECHNICAL_SETUP.md`.
- GitHub is the source of truth for website code and requirements. Google Drive holds original assets, references, and backups when configured; its source-location reference is now a dedicated section of the owner's private `Mounir.ca/01 - notes/Mounir.ca — Project Structure & Links` document. Use authorized access when needed; do not maintain a separate Drive reference file.

## Standard repository layout
- `src/` is for website application source only (components, pages, styles, and code). Framework-required package/build configuration, `AGENTS.md` and `CNAME` remain at root.
- `assets/images/` and `assets/videos/` contain approved media in descriptive category folders, separate from code. `assets/images/mockups/` contains design references only; exclude mockups and administrative materials from public build output. Configure the framework/build to resolve approved root assets without duplicating them into source folders. Preserve all originals in Google Drive.
- `project-management/standard/` uses the reusable standard file set: ABOUT, PROJECT_PLAN, CODEX_PROGRESS and TECHNICAL_SETUP. Each site's content is independent.
- `project-management/project-specific/` contains unique project content, including this site's PORTFOLIO.md. ABOUT.md directs agents to the relevant project-specific files. Do not create other files without a clear unique purpose.
- Inspect actual framework, build, and hosting before implementation; preserve any required framework entry points. This is the owner-approved organizational standard for this repository and a template for future website projects; do not change other repositories without authorization.

## Development
Implement the owner-approved content, design, features and image requirements in [PROJECT_PLAN.md](project-management/standard/PROJECT_PLAN.md). Do not duplicate feature requirements in this file. Build responsive, accessible pages, optimize approved original images, and test layouts/navigation. Mockups are references, not complete webpages. Do not publish unapproved personal content or confidential records.

Work on feature branches and submit PRs. For routine documentation updates and specific asset changes already approved by Mounir, complete verification and merge without requesting duplicate approval. Do not merge unapproved implementation changes, make major decisions, or deploy without Mounir's approval. Do not change DNS, external accounts, secrets, or unrelated repositories without authorization. Do not claim tests or deployments without verification. Update only documentation affected by meaningful changes. Consult `PROJECT_PLAN.md` and `TECHNICAL_SETUP.md` for backup, hosting and deployment readiness; do not assume they are operational.

## Documentation discipline
Maintain one source of truth per purpose: this file for how agents work, `PROJECT_PLAN.md` for all requirements, design decisions, asset readiness and project-level priorities, `CODEX_PROGRESS.md` for the current development handoff, and the other specialized files only for their stated purpose. Consult `ABOUT.md` for the repository file map and the private Project Structure & Links document for complete clickable links. Do not maintain a separate project index, guidelines file or maintenance register. Keep owner and update trigger in each document where relevant. Update only the document affected by a change; do not mirror requirements across files. At the end of each meaningful ChatGPT project chat, review and synchronize three files: `PROJECT_PLAN.md` (approved project decisions), `project-management/project-specific/PORTFOLIO.md` (new owner-supplied or verified personal/professional information), and the owner's Chat Pickup (current state and next action). Update only relevant information; never fabricate a change to an unaffected file. Update Project Structure & Links (including Google Drive reference) only when resources or locations change, `ABOUT.md` only when high-level site purpose/scope changes, and technical/instruction files only when their subject changes. Codex maintains `CODEX_PROGRESS.md` after its own implementation work.

## Codex progress handoff

- Read `project-management/standard/CODEX_PROGRESS.md` at the start of a development session and verify its claims against actual code and the current branch.
- At the end of meaningful implementation work, refresh the same file with the latest date, current branch/PR if relevant, brief verified state, most recent relevant checks, and the immediate next action. Replace stale summaries rather than appending historical entries.
- Resolve issues as soon as reasonably feasible. If genuinely blocked by a missing decision, access, dependency, or failure that cannot be resolved immediately, record only the current blocker and the action needed. Remove it once resolved.
- Do not maintain a separate changelog, permanent issue list, architecture journal, or duplicate project-status file. Git commits and PRs retain the implementation history; code/configuration is the source of truth for architecture. Record only technical context essential to resuming work.
- Keep the progress file concise and useful to the next Codex session. Do not claim unverified work, tests or deployments. Update only after meaningful work or a changed blocker; do not create documentation work for its own sake.

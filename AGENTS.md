# Mounir.ca — Agent instructions

> **Maintained by:** ChatGPT (Codex may propose changes via PR)  
> **Update when:** Ownership, handoff rules, or development workflow changes  
> **Last reviewed:** 2026-12-22

At the start of each session read `about/README.md`, `chatgpt/PROJECT_STATUS.md`, `chatgpt/PROJECT_CONTENT.md`, `chatgpt/TECHNICAL_SETUP.md`, `chatgpt/GOOGLE_DRIVE_REFERENCE.md`, `chatgpt/PROJECT_GUIDELINES.md`, `codex/CHANGELOG.md` and `codex/IMPLEMENTATION_NOTES.md`. Inspect actual code and recent commits before edits. This repository is only for mounir.ca.

## Ownership
- Mounir supplies and approves public personal information; ChatGPT maintains `about/` drafts.
- ChatGPT maintains `chatgpt/` documents, including Namespro, DNS and hosting coordination, plus root project navigation and instructions.
- Codex owns website code, testing, `codex/CHANGELOG.md` and `codex/IMPLEMENTATION_NOTES.md`. When implementation changes affect domain or hosting facts, flag them to ChatGPT for `chatgpt/TECHNICAL_SETUP.md` updates.
- Each documentation file includes its maintainer and update trigger; do not add a separate maintenance register.

## Development
Implement the site from approved Drive mockups: #2 Professional/Elegant Light provisional homepage and #4 Personal/Photographic alternative. Use an accessible reversible homepage style switch with shared internal pages. Build responsive accessible pages, optimize approved original images, and test layouts/navigation. Mockups are references, not complete webpages. Do not publish unapproved personal content or confidential records.

Work on feature branches and submit PRs; do not merge or deploy without Mounir's approval. Do not change DNS, external accounts, secrets or unrelated repositories without authorization. Do not claim tests or deployments without verification. Record changes and next tasks in the relevant owner-maintained documentation. GitHub is the website source of truth; Drive retains originals and independent backups (not yet operational).

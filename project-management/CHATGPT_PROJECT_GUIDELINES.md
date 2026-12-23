# Project guidelines

> **Maintained by:** ChatGPT  
> **Update when:** Project workflow, ownership, or publication rules change  
> **Last reviewed:** 2026-12-23

## Responsibilities
- `project-management/MOUNIR_ABOUT.md`: Mounir approves personal information; ChatGPT maintains drafts.
- `project-management/CHATGPT_*.md`: ChatGPT maintains project status, requirements, Google Drive references, and technical setup.
- `project-management/CODEX_*.md`: Codex maintains implementation notes and development changelog.
- `project-management/AGENT_INSTRUCTIONS.md` and `PROJECT_INDEX.md`: ChatGPT maintains agent handoff and navigation.
- Website source code and tests: Codex implements and verifies. Prefer `src/` for application code once the framework is chosen; keep framework-required root files and public assets in their appropriate locations.
- Root `AGENTS.md`: short pointer to detailed agent instructions. Root `CNAME`: GitHub Pages custom domain configuration.

## Update rules
Maintain owner and update trigger in documentation. Update only files affected by meaningful work; do not add a separate maintenance register. Keep confidential records and unapproved personal information out of the published site. Preserve original assets in Google Drive. Work via PRs; obtain Mounir's approval before merges or deployment.

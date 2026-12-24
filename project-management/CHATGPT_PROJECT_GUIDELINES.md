# Project guidelines

> **Maintained by:** ChatGPT  
> **Update when:** Project workflow, ownership, or publication rules change  
> **Last reviewed:** 2026-12-24

## Responsibilities
- `project-management/MOUNIR_ABOUT.md`: Mounir approves personal information; ChatGPT maintains drafts.
- `project-management/PROJECT_PLAN.md`: ChatGPT maintains the only shared project plan: requirements, decisions, readiness and priorities. `CHATGPT_*.md` files are supporting technical, Drive and governance references, not competing plans.
- `project-management/CODEX_PROGRESS.md`: Codex maintains its single rolling development handoff. No separate changelog or implementation journal; see `AGENTS.md` for the update rules.
- Root `AGENTS.md`: ChatGPT maintains the single canonical development-agent instructions; `project-management/PROJECT_INDEX.md` is navigation only.
- Website source code and tests: Codex implements and verifies. Prefer `src/` for application code once the framework is chosen; keep framework-required root files and public assets in their appropriate locations.
- Root `CNAME`: GitHub Pages custom domain configuration.

## Update rules
Maintain owner and update trigger in documentation. Update only files affected by meaningful work; do not add a separate maintenance register. For working, security, publication and merge rules, refer to [AGENTS.md](../AGENTS.md) rather than maintaining another copy here.

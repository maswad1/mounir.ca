# Mounir.ca — Codex progress

> **Maintained by** Codex · 2026-12-29
> Replace this checkpoint at milestones and before pausing or handing off.

## Current state
- Mounir explicitly approved PR #44 release in this chat. [PR #44](https://github.com/maswad1/mounir.ca/pull/44) merged as `6c30b9b056cde650afaa80c719055aad947c1336` after [CI passed](https://github.com/maswad1/mounir.ca/actions/runs/52631352513) on approved head `84d9ce5`.
- [Pages run 52635467154](https://github.com/maswad1/mounir.ca/actions/runs/52635467154) successfully built/deployed `6c30b9b` to [mounir.ca](https://mounir.ca/) and passed live verification. [Issue #43](https://github.com/maswad1/mounir.ca/issues/43) is closed as completed. This documentation-only checkpoint is on `docs/issue-43-release-complete`; no additional deployment is needed.
- Tooling/package/unchanged lockfile are in `codex/tooling/`; CNAME input is `codex/deployment/CNAME`; generated build/test/review output is ignored under `codex/output/`. Only AGENTS.md and .gitignore remain as loose root files; .github remains at root for workflow discovery. Source remains at root `src/` until separately implemented Issue #45. Shared tests, assets and project documents stay in their existing directories. No website content, DNS or hosting settings changed.

## Verified checks
- Issue #43 baseline and relocated clean install/build passed on Node 24.22.3. All 87 published paths/SHA-256 hashes and lockfile bytes matched. Full Playwright suite passed 11/11 before (41.1s) and after (35.9s), in PR CI, and in the deployed build (11/11, 13.5s). Syntax, diff and release-content guards passed; no lint script is configured.
- Baseline/final review generation produced 17 screenshots and both ZIPs. All 85 offline files and archive entry contents matched; CRC checks passed. Sixteen screenshots were byte-identical; only the native video loading-spinner region differed in the remaining one. Published HTML/video bytes were unchanged.
- Production logs confirm deployment of `6c30b9b`, DNS resolution, HTTP/www redirects to `https://mounir.ca/`, successful homepage and all 11 internal-route requests, Personal default and Professional option, unverified contacts disabled, and tested project documents returning 404. The artifact guard excluded source/tooling/admin directories. Live verification ran in the existing GitHub Actions job; no independent local-browser live check is claimed.
- Local evidence from Issue #43 remains at `/workspace/issue-43-baseline/` and ignored `codex/output/review/portfolio-yzqEak/`. Shell GitHub access is working again.

## Immediate next action and rollback
- Issue #43 release is complete. Read current AGENTS.md (`65cd809`) and execute Issue #45 on a fresh branch from updated main, moving actual root `src/` to `codex/src/` without duplicating it. Establish a fresh baseline, preserve all public bytes, test and open a separate approval PR. Do not merge/deploy Issue #45 without explicit approval of its tested revision.
- Clean-clone commands on Node 24 are in `codex/README.md`: `npm --prefix codex/tooling ci`, `npm --prefix codex/tooling run build`, `npm --prefix codex/tooling test`, `npm --prefix codex/tooling run review`, and `npm --prefix codex/tooling run preview`. Chromium and zip are required; optional local npm cache: `--cache /workspace/npm-cache`.
- Rollback only through a reviewed revert PR restoring tooling paths, workflows, source/test resolution and documentation together; never reset or force-push shared history. Any production rollback follows the existing approval and Pages release workflow.

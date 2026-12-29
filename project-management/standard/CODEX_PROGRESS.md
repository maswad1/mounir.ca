# Mounir.ca — Codex progress

> **Maintained by** Codex · 2026-12-29
> Replace this checkpoint at milestones and before pausing or handing off.

## Current state
- Approved PR #44 release is complete: merged as `6c30b9b`, [Pages run 52635467154](https://github.com/maswad1/mounir.ca/actions/runs/52635467154) passed production build (11/11 tests), deployment and live DNS/HTTPS/12-route/homepage/document-exclusion checks. Issue #43 is closed. Release handoff PR #46 merged as `f06eaf6`.
- Issue #45 is in progress on separate branch `chore/issue-45-source-layout`, created from updated main `f06eaf625a0e800ca32a50fd34372999b390073d` after the above release. Current AGENTS.md (`65cd809`) was read. No merge/deployment for Issue #45 is authorized yet; production remains `6c30b9b`.
- Moved the actual root `src/` directory (13 tracked files) to `codex/src/`; no duplicate/wrapper/root source directory remains. Repaired build imports/copy paths, shared-test source import and server-side icon dependency URL. Approved assets, shared tests and project documents stay at root in their designated directories; tooling, manifests/lockfile and CNAME input keep their existing codex locations. Proposed ABOUT/setup file-map updates are included for ChatGPT synchronization.
- Result: root contains AGENTS.md, .gitignore, .github/, assets/, codex/, tests/ and project-management/. Under codex/: src/, tooling/, deployment/ and ignored output/. No extra exceptions. CI/npm/preview/review/artifact paths stay valid because their tooling/output directories did not move; existing artifact guards exclude raw codex/source/admin trees.

## Verified checks
- Fresh baseline from updated main: Node 24.22.3; clean install/build, 11/11 Playwright tests (35.1s), review generation (17 screenshots/offline copy/both ZIPs) passed. Baseline files, lockfile and review package saved at `/workspace/issue-45-baseline/`.
- Clean post-move install passed with `npm --prefix codex/tooling ci --cache /workspace/npm-cache`; final build and verification are in progress. No dependency version changes or website content edits are intended. No lint script is configured.

## Next action, commands and rollback
- Finish post-move build, full tests, review/archive/screenshot and 87-file SHA-256 comparison, syntax/diff checks, artifact exclusions and CI; publish checkpoints and open a separate approval PR for Issue #45. Keep the issue open until a later approved release and live verification. Any website-affecting difference requires a verified interactive preview and owner review before proceeding to release.
- Commands remain `npm --prefix codex/tooling ci`, `npm --prefix codex/tooling run build`, `npm --prefix codex/tooling test`, `npm --prefix codex/tooling run review` and `npm --prefix codex/tooling run preview`. Use Node 24, Chromium and zip; see codex/README.md for clean-clone setup.
- Before merge, rollback by closing the PR. After a later approved merge, revert the source move and associated build/test/icon/documentation paths through a reviewed PR; never reset/force-push shared history. No DNS/hosting changes or new release approval are implied by this task.

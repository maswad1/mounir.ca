# Mounir.ca — Codex progress

> **Maintained by** Codex · 2026-12-29
> Replace this checkpoint at each milestone, before pausing or handing off, and when a blocker changes.

## Current state
- Issue #40 is in progress on `chore/codex-workspace-cleanup`. Existing scaffold `bc0d830` already contains latest `main` (`0bd8318`); no reconciliation conflicts.
- Inventory: 57 tracked files before cleanup. Only the internal review generator belongs in `codex/`: moved `scripts/review.mjs` to `codex/review.mjs`, repaired `npm run review`, and relocated generated review output to ignored `codex/review-output/`. Legacy root output stays ignored. Shared source, media, tests, build/configuration, project documents and CODEX_PROGRESS remain in their required locations.
- Added explicit `codex/` exclusion assertions to the shared artifact test and Pages release check. The build entry point, website source/assets, domain and hosting configuration are unchanged. No merge or deployment performed.

## Verified checks
- Baseline: Node 24.22.3; clean `npm ci --cache /workspace/npm-cache` passed after the default cache path failed. Build passed; all 11 Playwright tests passed (57.8s), covering 12 routes, both homepage styles, responsive layouts, accessibility and interactive behavior. Baseline review generation passed (17 screenshots and both ZIP packages).
- Baseline build and review outputs saved outside the repository at `/workspace/issue-40-baseline/` for comparison. No lint script is configured. Moved helper passes `node --check`; `git diff --check` passes.

## Immediate next action and rollback
- Run a fresh clean install/build, full suite and relocated review generator; compare output bytes, screenshots and archive contents with baseline, then open the approval PR with final evidence.
- Rollback before merge: close the PR and leave `main` unchanged. After an approved merge, revert the cleanup commits via a new reviewed PR, restoring the helper/npm/output paths and exclusion checks together. Never reset or force-push shared history.
- Production remains at the previously verified Personal-default release (PR #36 / `f200d89`). Await explicit approval of the tested cleanup PR before any merge or deployment.

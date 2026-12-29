# Mounir.ca — Codex progress

> **Maintained by** Codex · 2026-12-29
> Replace this checkpoint at milestones and before pausing or handing off.

## Current state
- Issue #43 is in progress on `chore/issue-43-tooling-layout`, created remotely from current `main` (`291c94af302727c8646b6d399d655567e1dd30a0`). Production remains at approved release `7749acc` ([Pages run](https://github.com/maswad1/mounir.ca/actions/runs/52615197202)); no merge/deployment for this task.
- Shell GitHub authentication is expired; the working connected GitHub tools handle remote operations. Local baseline snapshot and current main have identical tree `73643a0a1f4ae7b7c52368503b89031b8d888bc5`. Local baseline commit `4e44be9` has different metadata; remote checkpoints are parented to verified GitHub main, with exact local/remote tree-hash comparison.
- Moved manifests/unchanged lockfile, build and Playwright config into `codex/tooling/`, review helper into the same package, and CNAME input to `codex/deployment/CNAME`. Output is `codex/output/{dist,test-results,review}/`. No root wrappers or extra loose-file exceptions: only `AGENTS.md` and `.gitignore` remain. `.github/` must stay at root for GitHub workflow discovery.
- Shared tests stay in `tests/` as explicit `.mjs`; they resolve dependencies via the tooling package. Only the server-side icon reader in website source changes its dependency path. Repaired working directories, imports, output paths, preview/review, CI npm cache path, Pages artifact root and guards. Proposed path/command updates are included in owner-maintained ABOUT and TECHNICAL_SETUP for ChatGPT synchronization; no hosting/domain settings change.

## Verified checks
- Fresh baseline clean install/build, 11/11 Playwright tests (41.1s), review generation (17 screenshots and both ZIPs) passed on Node 24.22.3 with local Chromium and zip. Baseline main tree was verified against GitHub; evidence is at `/workspace/issue-43-baseline/`.
- New nested package clean install passed with `npm --prefix codex/tooling ci --cache /workspace/npm-cache`. Lockfile bytes are unchanged. Legacy root dependencies/output were moved outside the repository before validation, so they cannot mask path errors. Full post-change checks are pending.

## Commands, next action and rollback
- From a clean clone on Node 24: `npm --prefix codex/tooling ci`; `npm --prefix codex/tooling run build`; `npm --prefix codex/tooling exec -- playwright install --with-deps chromium`; `npm --prefix codex/tooling test`; `npm --prefix codex/tooling run review`; `npm --prefix codex/tooling run preview`. Review needs zip. See `codex/README.md` for layouts and optional cache/browser settings.
- Finish post-change tests, output/archive/screenshot comparisons, release guard, syntax/diff checks and CI; open PR with exact root before/after. Wait for explicit approval of the tested PR before merge/deploy; Issue #43 stays open until the later approved release and live verification.
- Rollback before merge: close the PR. After a later approved merge: reviewed revert of the tooling relocation, restoring manifests/configuration, source/test resolution, workflows and documentation together. Never force-push/reset shared history. No live changes or release approval are implied by this task.

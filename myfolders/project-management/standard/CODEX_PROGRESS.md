# Mounir.ca — Codex progress

> **Maintained by** Codex · 2026-12-31
> Replace this checkpoint at milestones and before pausing or handing off.

## Current state
- Last verified production release is approved PR #50 / `5b36741` ([Pages run 52899279304](https://github.com/maswad1/mounir.ca/actions/runs/52899279304)); Issue #49 is closed and its checkpoint PR #51 merged as `cbfc03f`.
- Issue #52 is in progress on fresh branch `chore/issue-52-myfolders-rename`, based on current main `1e71e93ebb52f9911518711f55a030e63ed6b317`. Latest AGENTS.md (`1e71e93`) was read. The owner approved plural lowercase `myfolders/` without a dash; this is implementation authorization only, not merge/deployment approval.
- Renamed the entire existing `myfolder/` tree to `myfolders/` (32 tracked files: 26 assets and six grouped project documents), without duplicates or ownership changes. Root now has .github/, .gitignore, AGENTS.md, codex/ and myfolders/. This single rolling handoff is now `myfolders/project-management/standard/CODEX_PROGRESS.md`, still maintained by Codex.
- Active build/document/instruction/backup references now use plural paths, and AGENTS.md no longer has pending-transition wording. Existing test cases remain under codex/tests/. Both singular legacy and plural current parent/admin/mockup paths stay in artifact, local HTTP and future Pages live exclusions. Source/test/tooling/deployment/output locations and hosting/DNS/CNAME are otherwise unchanged.
- Private Drive map and pickup need ChatGPT synchronization with the plural paths after the later approved and verified release; private Drive was not accessed or modified. Draft backup PR #1 remains nonoperational and its references now reflect the plural layout.

## Verified baseline
- Node 24.22.3, Chromium and zip. Fresh baseline clean install/build, all 11 Playwright tests (1.6m), review generation (17 screenshots/offline copy/both ZIPs) and [clean-checkout baseline CI](https://github.com/maswad1/mounir.ca/actions/runs/53033507745) passed. Baseline build, lockfile, review copy and hashes of all 32 owner files are saved at `/workspace/issue-52-baseline/`.
- Post-rename clean install/build passed. All 87 published paths/hashes, 12 routes and lockfile bytes match baseline; all 26 asset bytes and the five non-progress project documents are preserved apart from folder-reference spelling. All 33 links, original test bodies/legacy privacy URLs, syntax, workflow shell syntax and exact release guard passed. Full post-rename tests/review/CI remain pending. No website content/features or dependency versions changed.

## Next action, commands and rollback
- Run post-rename clean install/build/full 11-test suite/review, compare all 87 published paths/SHA-256 hashes and archive/screenshot content, verify input/media/document bytes, links/syntax/diff/privacy/ignore checks and CI. Checkpoint/push and open a separate approval PR. Keep Issue #52 open and stop for explicit approval before merge/deployment. Any website-affecting difference needs owner review with a verified interactive preview.
- Commands from root remain `npm --prefix codex/tooling ci`, `npm --prefix codex/tooling run build`, `npm --prefix codex/tooling test`, `npm --prefix codex/tooling run review` and `npm --prefix codex/tooling run preview`; use Node 24, Chromium and zip. See codex/README.md for browser setup; optional local npm cache: `--cache /workspace/npm-cache`.
- Before merge, close the PR to leave main unchanged. After a later approved merge, use a reviewed revert restoring the folder rename and all active references/guards together; never reset or force-push shared history. Production release follows the existing explicit-approval/Pages/live-verification workflow.

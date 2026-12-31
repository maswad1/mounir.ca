# Mounir.ca — Codex progress

> **Maintained by** Codex · 2026-12-31
> Replace this checkpoint at milestones and before pausing or handing off.

## Current state
- Issue #45 release is complete: PR #47 merged as `1e17cc2`; [Pages run 52815659048, attempt 2](https://github.com/maswad1/mounir.ca/actions/runs/52815659048) passed build (11/11 tests), deployment and live DNS/HTTPS/12-route/homepage/document-exclusion checks. Issue #45 is closed; checkpoint PR #48 merged as `e3b3cfd`. Production remains that approved `1e17cc2` release.
- Issue #49 is in progress on fresh branch `chore/issue-49-ownership-layout`, based on updated main `e3b3cfd55fd82eed90f0d6ab2c784d3a5e29e1d0`. Latest AGENTS.md (`71d4b4d`) was read. All new paths use lowercase `myfolder/` without a dash. No merge/deployment for this reorganization is authorized yet.
- Moved all 26 tracked assets intact to `myfolder/assets/`, all six grouped documents to `myfolder/project-management/`, and the shared test file to `codex/tests/`. The single rolling handoff is this file, still maintained by Codex. Root now contains only .github/, .gitignore, AGENTS.md, codex/ and myfolder/; no extra exceptions, duplicates or placeholders. Existing codex/src, tooling, deployment and ignored output remain in place.
- Repaired asset inputs, test discovery/dependency/source/output paths, instruction/document links and public asset references. AGENTS.md now describes actual locations without transition wording. Future release and local test guards reject both parent trees, raw source, relocated admin URLs and mockups. Output, CNAME, dependency versions, site features/content, DNS and hosting are unchanged in intent.
- Owner document content is preserved aside from location/reference updates and the backup-path reconciliation note. Private Drive Project Structure & Links and Chat Pickup need ChatGPT synchronization after approval; private Drive was not accessed or modified. Draft backup PR #1 remains unconfigured/nonoperational and must reconcile codex/myfolder paths before enablement.

## Verified checks
- Fresh baseline on Node 24.22.3: clean install/build, all 11 Playwright tests (1.7m), 17-screenshot/offline/ZIP review generation and [baseline clean-checkout CI](https://github.com/maswad1/mounir.ca/actions/runs/52896130315) passed. Baseline build, review, lockfile and input hashes are at `/workspace/issue-49-baseline/`.
- All 26 relocated asset hashes match baseline. PORTFOLIO and RESUME remain byte-identical. All 33 local Markdown links resolve; old root directories are absent. Post-move clean install passed using the workspace npm cache. Full post-move build/tests/output comparison and CI remain to be completed. No lint script is configured.

## Next action, commands and rollback
- Finish post-move build/full 11-test suite, privacy HTTP checks, 87-file SHA-256/ZIP/screenshot comparison, test-coverage preservation, syntax/diff/link/ignore checks and CI; open a separate PR with exact tree and evidence. Keep Issue #49 open and wait for explicit approval of the tested PR before merge/deployment. Any public behavior/content/appearance difference needs owner review and a verified interactive preview.
- Commands from repository root stay `npm --prefix codex/tooling ci`, `npm --prefix codex/tooling run build`, `npm --prefix codex/tooling test`, `npm --prefix codex/tooling run review` and `npm --prefix codex/tooling run preview`. Use Node 24, Chromium and zip; see codex/README.md. Optional local cache: `--cache /workspace/npm-cache`.
- Before merge, close the PR to leave main unchanged. After a later approved merge, use a reviewed revert restoring the moves and all build/test/workflow/documentation references together; never reset or force-push shared history. Release and live verification follow the existing approval/Pages workflow only.

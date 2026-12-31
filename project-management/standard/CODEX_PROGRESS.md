# Mounir.ca — Codex progress

> **Maintained by** Codex · 2026-12-31
> Replace this checkpoint at milestones and before pausing or handing off.

## Current state
- Mounir explicitly approved PR #47 merge/deployment. [PR #47](https://github.com/maswad1/mounir.ca/pull/47) merged as `1e17cc262d2cf4dff9e801f5b61ac4e7031f1c26` after [CI passed](https://github.com/maswad1/mounir.ca/actions/runs/52636888796) on approved head `890b99a`.
- [Pages run 52815659048](https://github.com/maswad1/mounir.ca/actions/runs/52815659048), attempt 2, successfully built/deployed `1e17cc2` to [mounir.ca](https://mounir.ca/) and passed live verification. The prior runner-queue blocker is resolved. [Issue #45](https://github.com/maswad1/mounir.ca/issues/45) is closed as completed. Documentation-only release checkpoint: PR #48 / `docs/issue-45-release-complete`; it needs no additional deployment.
- Actual website source is in `codex/src/`; tooling/manifests/lockfile in `codex/tooling/`; CNAME input in `codex/deployment/`; generated output ignored under `codex/output/`. Root assets/tests/project documents remain in place until separately implemented Issue #49. No website content, DNS or hosting settings changed.

## Verified checks
- Issue #45 baseline/post-move clean installs/builds passed on Node 24.22.3. All 87 published paths/SHA-256 hashes and lockfile bytes matched, including all 12 routes/media/fonts/browser scripts/styles/CNAME. Full Playwright passed 11/11 before (35.1s), after (41.7s), in PR CI, and in the deployed build (11/11, 15.8s). Syntax/diff and release-content guards passed; no lint script is configured.
- Review generation passed before/after: 17 screenshots and both ZIPs. All 85 offline files and archive entry names/content matched; CRC checks passed. Sixteen screenshots were byte-identical; only the native video loading-spinner region differed in the remaining screenshot. Published HTML/video bytes were unchanged.
- Production logs confirm deployment of `1e17cc2`, successful DNS resolution, HTTP/apex/www redirects to `https://mounir.ca/`, successful homepage and all 11 internal-route requests, Personal default and Professional option, unverified contacts disabled, and tested project documents returning 404. Artifact guards exclude codex/raw source/admin trees. Live verification ran in GitHub Actions; no independent local-browser live check is claimed.
- Local comparison evidence remains at `/workspace/issue-45-baseline/` and ignored `codex/output/review/portfolio-4AWTTw/`.

## Next action, commands and rollback
- Issue #45 release is complete. After merging this documentation-only checkpoint under existing authorization, read latest AGENTS.md and execute Issue #49 on a fresh branch from current main. Use lowercase `myfolder/` without a dash; do not add the ownership reorganization to this release checkpoint. Obtain explicit approval of that separate tested implementation PR before merge/deployment.
- Current commands are `npm --prefix codex/tooling ci`, `npm --prefix codex/tooling run build`, `npm --prefix codex/tooling test`, `npm --prefix codex/tooling run review`, and `npm --prefix codex/tooling run preview`. Node 24, Chromium and zip required; see codex/README.md. Optional local install cache: `--cache /workspace/npm-cache`.
- Roll back released code only through a reviewed revert PR restoring source/build/test/icon/documentation paths together, followed by the approved Pages workflow; never reset or force-push shared history.

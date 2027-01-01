# Mounir.ca — Codex progress

> **Maintained by** Codex · 2027-01-01
> Replace this checkpoint at milestones and before pausing or handing off.

## Current state
- Implementing [Issue #55](https://github.com/maswad1/mounir.ca/issues/55) on `feature/automated-repository-backup`, reusing [PR #1](https://github.com/maswad1/mounir.ca/pull/1). Original branch reconciled with main `71e0f18` without rewriting history. Latest AGENTS.md and required references read.
- One workflow under `.github/workflows/`, helpers under `codex/tooling/`, offline tests under `codex/tests/`. Removed obsolete root BACKUP_SETUP.md; updated the existing TECHNICAL_SETUP.md. No website, Pages, DNS or Drive files/permissions changed; prior approved PR #53 deployment remains the live release.
- Full mirror/archive with ref manifest, local strict fsck/restore, remote size/MD5/SHA-256/download/restore verification, one dated archive per UTC day, and seven-successful-day retention implemented. Only exact generated/provenance-marked direct children are candidates; recoverable trash by ID after all retained snapshots verify. Reruns verify existing files, uncertain uploads are not blindly repeated, incomplete/unrelated files are preserved. Concurrency, main-only protected environment, retries, sanitized errors and summaries included.
- Trusted-computer helper sends dedicated-account credentials to the protected environment secret and folder variable via stdin, without printing/saving them; read-only restore-drill mode included. Existing private target was verified empty under the plural owner layout; its ID is not in repository files.

## Verified checks
- All 24 offline backup safety/configuration fixtures passed in 4.5 seconds, including actual Git mirror extraction/fsck/checkout with multiple refs/history, same-day retry, failures preserving prior archives, corrupt retained archives blocking retention, pagination, exact-parent trash checks, transport retries and sanitized output.
- Full install/build/Playwright/review and PR CI are next; no real Drive backup or scheduled success claimed.

## Blocker and exact next action
- Backups are **not operational**. GitHub Actions secret/variable administration returned HTTP 403; no local rclone credential exists, and the connected Drive session cannot supply an unattended Actions credential. Follow TECHNICAL_SETUP.md on a trusted personal computer to authorize only a dedicated backup account, restrict `repository-backup` environment to main, and securely configure `GDRIVE_BACKUP_CREDENTIALS` plus repository variable `GDRIVE_BACKUP_FOLDER_ID`. Never paste credentials in chat.
- Complete full checks, push the tested checkpoint and submit PR #1 for owner approval/CI. Do not merge before approval. After approved merge/configuration, verify a real manual upload/download/restore, same-day rerun and a real scheduled event before marking operational or closing Issue #55. No production deployment is needed.

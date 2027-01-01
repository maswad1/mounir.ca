# Mounir.ca — Codex progress

> **Maintained by** Codex · 2027-01-01
> Replace this checkpoint at milestones and before pausing or handing off.

## Current state
- [Issue #55](https://github.com/maswad1/mounir.ca/issues/55) implementation is committed/pushed on `feature/automated-repository-backup`. Reused original [PR #1](https://github.com/maswad1/mounir.ca/pull/1), reconciled with main `71e0f18` without rewriting history, and marked ready for owner review. Latest AGENTS.md and required references read.
- One daily 06:17 UTC/manual workflow under `.github/workflows/`, helpers under `codex/tooling/`, offline tests under `codex/tests/`. Removed the draft's obsolete root BACKUP_SETUP.md and consolidated secure authorization, activation, restore, rotation and rollback instructions in existing TECHNICAL_SETUP.md.
- Full Git mirror/archive with ref manifest, local strict fsck/restore, remote size/MD5/SHA-256/download/restore verification, one archive per UTC day, and seven-successful-day retention implemented. Verify all retained snapshots before recoverable trash by exact ID; only generated/provenance-marked direct children qualify. Preserve incomplete/unrelated/legacy files; fail closed on collisions, corruption, metadata changes or date rollover. Main-only protected environment, concurrency, bounded retries and sanitized failure reporting included.
- Trusted-computer helper sends isolated backup-account credentials and destination variable via stdin without printing/saving them; read-only real Drive restore-drill mode included. Dedicated private folder was verified empty under the current plural owner layout; no private IDs or credentials were committed.
- No website source/assets/build/dependencies/Pages workflow, deployment, DNS, Drive files or sharing changed. Previous approved PR #53 deployment remains production. This administrative change needs no website preview or deployment.

## Verified checks
- All 26 offline backup/configuration safety tests passed, including actual fixture mirror/restore/history/branches/tags/extra ref, retention gaps, reruns, uncertain uploads, each failure stage preserving prior archives, corrupt retained snapshots, exact parent/ID checks, pagination, retries, sanitized errors, UTC rollover and completion metadata races.
- Real public GitHub mirror cloned all 102 advertised refs, passed strict fsck, compressed to 46,093,778 bytes and passed full extraction/fsck/ref/HEAD/working-copy restore. Evidence remains outside the repo at `/workspace/issue-55-mirror-check/`; this was a local test, **not a Drive upload**.
- Clean npm install, 12-route build, all 11 Playwright tests (1.2m) and review generation passed locally. Review output is ignored at `codex/output/review/portfolio-GIoTlq/`. Existing website source/assets/build inputs/Pages workflow match main exactly. Workflow YAML parsed, diff whitespace and changed-document relative links passed.
- [Initial PR CI](https://github.com/maswad1/mounir.ca/actions/runs/53088548565) passed on implementation `f69b052` (backup fixtures, build, Playwright and review). Checkpoint changes rerun CI; require green checks on the latest PR head before merging.

## Blockers and exact next action
- **NOT OPERATIONAL; Issue #55 remains open.** GitHub Actions secret/variable administration returned HTTP 403 for the development integration. No local unattended rclone credential exists; connected Drive access cannot provide one. Owner must follow TECHNICAL_SETUP.md on a trusted personal computer: authorize a dedicated isolated backup account, restrict environment `repository-backup` to main, and securely set environment secret `GDRIVE_BACKUP_CREDENTIALS` plus repository variable `GDRIVE_BACKUP_FOLDER_ID`. Never paste credentials in chat.
- Obtain owner approval of tested PR #1 and passing latest CI before merge, per AGENTS.md and Issue #55. After approved merge/configuration, verify an actual manual upload/download/restore and same-day rerun; observe an actual successful `schedule` run before marking operational or closing Issue #55. Do not substitute fixture/local tests for these gates. No Pages deployment is needed.
- Rollback/pause: disable only the backup workflow or submit a reviewed revert; preserve existing Drive snapshots. Do not reset or force-push shared history.

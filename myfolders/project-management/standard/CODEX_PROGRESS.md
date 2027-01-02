# Mounir.ca — Codex progress

> **Maintained by** Codex · 2027-01-02
> Replace this checkpoint at milestones and before pausing or handing off.

## Current state
- Continuing existing [PR #1](https://github.com/maswad1/mounir.ca/pull/1) on `feature/automated-repository-backup` for updated [Issue #55](https://github.com/maswad1/mounir.ca/issues/55). Latest main/AGENTS.md and issue read; main remains `71e0f18`. No new PR or duplicate workflow; no merge/deployment/account changes authorized by this continuation.
- Owner now requires repository-specific provider isolation for `Development/Mounir.ca/backups/github-backups/`, because the development Drive holds other projects/test data. Previous full-drive setup and owner-tree destination are obsolete. No actual Drive IDs or credentials are committed.
- Runtime and setup reject broad/legacy/cross-repository/test-purpose credentials. Require a distinct repository OAuth project, drive.file-only declared scope and Google's actual refreshed scope, with no downscoping to hide broad grants. An unfiltered provider listing rejects unexpected app-visible files before writes. Parent/filename/provenance retention checks remain independent protections.
- Added loopback-only, nonce/origin-protected Google Picker folder authorization and a separately credentialed test-project isolation probe. Probe accepts only explicit disposable negative mutation controls, uses no production token, and checks denied reads/updates plus synthetic upload/download/checksums/restore/recoverable trash. No live probe or account authorization has run.
- Existing TECHNICAL_SETUP.md now describes secure limited authorization, separate test project/canaries, actual evidence gates and an owner-approved app-created-folder fallback if existing-folder access fails. Never broaden scope or create/switch destinations silently. No website source/assets/build/Pages/DNS or other-project rollout changed.

## Verified checks and in progress
- All 36 offline backup/scope/configuration tests passed (6.5s), preserving the earlier full Git restore and seven-successful-day retention coverage. New checks cover effective scopes, purpose/project separation, unfiltered visibility, negative-proof failure handling and Picker configuration. More probe lifecycle/security fixtures and fresh full install/build/site tests/review/PR CI are next.
- Prior revision `cb60154` passed CI 53088850034, 26 backup tests and 11 site tests; those are historical checks, not verification of this new security revision.

## Authorization blockers and exact next action
- **NOT OPERATIONAL; Issue #55 remains open.** No unattended credential is bound in Cloud or local rclone. Actions secret/variable administration still returns HTTP 403. Connected Drive accounts alone do not prove restricted OAuth access; the new full destination path is not yet grounded through the accessible parent chain. Do not use the previous folder ID or assume the connected session is the backup credential.
- Complete offline checks and reviewed/pushed checkpoints on this PR. Before any actual permission probe, owner must authorize a distinct test-only OAuth project/drive.file grant, exact disposable test folder and negative controls via the secure TECHNICAL_SETUP.md process. Never request tokens or IDs in chat.
- Stop for account authorization and explicit approval before merging, as the user requested and AGENTS.md requires. After approved production setup/merge, require real scoped manual upload/restore, same-day rerun and actual scheduled success before closing Issue #55. Offline fixtures cannot establish live provider isolation or scheduling.

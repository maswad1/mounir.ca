> **Maintained by:** ChatGPT  
> **Update when:** When verified Namespro, DNS, hosting, or technical decisions change  
> **Last reviewed:** 2027-01-02 (Issue #55 per-repository drive.file isolation; activation pending)

# Mounir.ca — Technical setup

## Domain and hosting
- Domain: mounir.ca.
- Registrar/DNS provider: Namespro.ca (confirmed by registrar on 2026-12-13).
- Source repository: https://github.com/maswad1/mounir.ca; branch main.
- Hosting: GitHub Pages using GitHub Actions; publish only the generated `codex/output/dist/` artifact from approved `main`. The owner changed Pages Source from branch/root to GitHub Actions on 2026-12-26.
- Custom domain: https://mounir.ca/; first deployment on 2026-12-26 at `30c5b8c` (PR #31). ChatGPT independently opened the live homepage; Codex reports verification of all 12 routes, redirects and HTTPS. See [CODEX_PROGRESS.md](CODEX_PROGRESS.md) for current release state.

## DNS configuration — registrar confirmed
Namespro confirmed applying the requested changes on 2026-11-19. Requested GitHub Pages apex A records:
- 185.199.108.153
- 185.199.109.153
- 185.199.110.153
- 185.199.111.153
And www CNAME: maswad1.github.io.

Preserve existing mail/MX and other email-related DNS records. Do not change DNS without authorization. On 2026-12-13, Namespro confirmed four apex A records and one www CNAME associated with GitHub, and domain expiry 2033-01-06. The 2026-12-14 reply supplied DNS screenshots for the three GitHub domains; it did not enumerate exact record values in text or confirm HTTPS. On 2026-12-24, the Nov 19 and Dec 13–14 replies were rechecked. On 2026-12-26 the owner's authenticated Pages settings showed a successful DNS check. Codex subsequently reported both hostnames resolving to GitHub Pages, HTTP and www redirects to the HTTPS apex, and HTTPS enforcement enabled with an approved certificate. ChatGPT independently opened the HTTPS apex. No DNS changes made during this documentation update.

## Implementation
The site was implemented and launched through PR #31. Use Node 24 and run `npm --prefix codex/tooling ci`, `npm --prefix codex/tooling run build`, `npm --prefix codex/tooling run preview` (port 3000), and `npm --prefix codex/tooling test` from the repository root with Chromium installed. `npm --prefix codex/tooling run review` regenerates the review/deployment packages and screenshots (Chromium and `zip` required). [codex/README.md](../../../codex/README.md) documents exact clean-clone setup, dependency resolution and output paths. Website application source lives in `codex/src/`; shared tests are in `codex/tests/` and approved media in `myfolders/assets/`. The npm package, build and Playwright configuration live in `codex/tooling/`; the CNAME build input is `codex/deployment/CNAME`, copied unchanged to the artifact root. The reusable Codex Cloud environment is named `mounir.ca` and checks out `maswad1/mounir.ca`.

For future approved releases, run **Deploy portfolio to GitHub Pages** from `main`, verify the production build and live verification step, then update the rolling Codex progress checkpoint. The initial release workflow is https://github.com/maswad1/mounir.ca/actions/runs/51967401231. Only `codex/output/dist/` is deployed; mockups, original media, administrative documentation and review artifacts remain outside the public site output. The release checks covered project-document URLs returning 404. Repository visibility is separate from website output; do not commit private information.

## Reusable Google Drive → GitHub asset transfer procedure

Use this workflow for Mounir.ca and future website repositories, substituting the authorized source folder, repository, branch and destination path. It is an on-demand agent-run process, not a scheduled synchronization.

### Batch procedure
1. Confirm the owner-approved asset list and destination. List source folder metadata, retaining file names, sizes and MIME types; never import unrelated private files. Check repository visibility before transferring.
2. Inspect the destination branch and paths. Preserve names and existing content. Skip existing identical files and flag same-name, different-content collisions for approval. Never delete originals or overwrite a differing destination without authorization.
3. Fetch each approved Drive file as a streamed binary with the Drive connector (`download_raw_file=true`, `include_base64=false`). Materialize the authenticated file reference in temporary workspace storage. Do not log authenticated URLs or credentials. Confirm the actual file format and expected byte count. Keep originals unchanged.
4. If optimization is approved and needed, produce a separate website-ready variant under a stable descriptive filename; verify quality, dimensions, and format. For byte-identical transfers, compute `git hash-object path/to/file` and compare with the existing GitHub blob SHA. A content hash also detects duplicates under other filenames if destination blobs are inventoried.
5. For new binary assets, convert local bytes to base64 without line breaks, validate that the full encoding is present, then create GitHub blobs using `create_blob` with encoding `base64`. Verify each returned blob SHA against the local Git object hash. Process files in small batches, not parallel large binary calls.
6. Build a tree from the verified current parent tree containing only the approved changed paths, create a commit from the current branch head, then advance the intended feature-branch ref using the expected prior SHA. Never force-update main or ignore a concurrent head change. If a required tree/head identifier is unavailable, stop or use an authorized Git client; do not fabricate identifiers.
7. Read back the commit and compare the branch against its base. Verify each expected destination path, hash where transport permits, and absence of unrelated changes. A blob alone is not an upload. Open a pull request for owner review; never merge or deploy without approval.
8. Report confirmed, skipped, failed and unverified files separately. In case of transport limits, keep the original in Drive, use an approved optimized web variant or authorized Git client, and leave the uncertain item pending rather than reporting success. Remove temporary binary copies once verification is complete.

### Verified trial — 2026-12-24
- Two existing approved images were streamed from Drive, downloaded, and hashed locally. The Bodhi leaves PNG (2,074,086 bytes) and cycling photo 06 (268,165 bytes) both matched their respective GitHub blob SHAs exactly.
- The local bytes of cycling photo 06 were encoded and submitted to GitHub `create_blob`. The returned SHA matched the existing blob, proving the small binary ingestion step is repeatable; no duplicate destination path or new photo commit was needed.
- The existing 2026-12-24 main-branch comparison confirms all nine selected cycling paths plus the Bodhi PNG. The two largest cycling files could not be read back through the binary connector owing to transport errors, but are present in the committed change list.
- The earlier single-image transfer was followed by the isolated multi-file trial below.

### End-to-end batch test — 2026-12-24

**Verified:** five selected cycling images already present on main were transferred from Drive to missing destinations on a historical-base test branch. No new personal content was published. The branch is an audit artifact only; never merge it into main.

- Test branch: `test/drive-batch-transfer-2026-12-24`.
- Historical parent: `90358c7906d449a5eeb4234fc31696e837d452bf`.
- Three-image commit: `8324f9ebab36099fc5e69e4dc24207bdfb5f29c6`.
- Two-large-image commit: `cde7f2746a937b027f58485505bd519852834d41`.
- Branch comparison: exactly five intended added paths in two commits; no unrelated changes. Main remained unchanged.

| Cycling photo | Bytes | Blob SHA matched local | Fresh destination readback |
| --- | ---: | --- | --- |
| 06 — Friends bridge | 268,165 | Yes | Yes |
| 04 — Open road with friend | 1,835,034 | Yes | Yes |
| 07 — Group three riders | 5,104,221 | Yes | Yes |
| 08 — Beach break | 9,517,214 | Yes | Transport limit; committed path verified |
| 01 — Hero bike and sky | 12,061,502 | Yes | Transport limit; committed path verified |

**Reliable agent execution details:** use streamed Drive fetch and a temporary local download for each approved source; check byte count and Git object SHA. For larger binary uploads, read the local file in 196,608-byte (192 KiB) chunks, each divisible by three, and base64-encode each chunk without line wrapping (e.g. `dd if=FILE bs=196608 skip=INDEX count=1 status=none | base64 -w0`). Validate each encoded length against 4 × ceil(chunk byte count / 3), concatenate the ordered chunks in memory, and send the complete base64 string in a single GitHub create_blob call. Do not upload chunks as separate blobs. This avoids truncation of shell tool output. Submit binary blobs sequentially; compare each returned SHA to `git hash-object FILE` before forming the tree. For the tested connector, create_tree accepted the verified parent commit SHA as base_tree_sha; the resulting tree SHA was then usable as the next tree base. Create commit, compare against intended parent before advancing the feature ref, and update ref with expected prior SHA and force=false. Verify the final branch comparison and readback; for large files the exact blob SHA and committed path are evidence of successful upload, but do not claim independent byte readback if the fetch transport fails. Remove temporary images when finished.

No manual user uploads were needed. This verifies the batch transfer mechanism on an isolated branch through 12.06 MB uploads. It is reusable by a connected agent for owner-approved website assets; scheduled background sync, new previously unseen binary assets, and independent readback of the two largest files remain unverified.

## Backup and private registrar references

- Complete Namespro correspondence, account screenshots and other-domain details remain in the owner's private Gmail and Drive Project Structure & Links document. Do not put account screenshots, support links, private email forwarding destinations or unrelated domain administration records into this public repository.
- Daily full Git mirror implementation is proposed in [PR #1](https://github.com/maswad1/mounir.ca/pull/1), reused for [Issue #55](https://github.com/maswad1/mounir.ca/issues/55). **Not operational:** secure authorization/configuration, PR approval/merge, a real manual upload/restore, and an observed successful scheduled run are still required. The owner-approved destination is now private `Development/Mounir.ca/backups/github-backups/`; the previous owner-tree destination is obsolete. Its ID and credentials must never appear in this public repository or its history.
- This review sanitizes current files; earlier Git commits, branches and pull requests may retain prior content. Coordinate any repository-wide history cleanup separately with the owner and check Pages implications before changing visibility. Do not force-rewrite history or change repository visibility without explicit owner approval.


### Daily Git mirror mechanics and safety

The single workflow [backup-to-google-drive.yml](../../../.github/workflows/backup-to-google-drive.yml) runs on approved `main` at **06:17 UTC daily** and by manual dispatch. It never invokes Pages. [backup.py](../../../codex/tooling/backup.py) clones the public GitHub repository with `git clone --mirror`: every advertised ref, branch, tag and reachable history supported by Git's mirror protocol, including the current `codex/` and `myfolders/` trees. Each independent `mounir-ca-git-mirror-YYYY-MM-DD.tar.gz` contains a bare `repo.git` and a `backup.json` ref/HEAD manifest. This is a **Git backup**, excluding GitHub issues/PR discussions/settings/secrets, Actions artifacts, Git LFS payloads (if introduced), unreachable server objects, private Drive originals and external services.

The helper runs full strict `git fsck`, creates SHA-256, and tests local extraction/clone before upload. It reads back the upload metadata, downloads the bytes, checks size, Drive MD5 and SHA-256, then extracts, runs `fsck`, compares all refs/HEAD with the manifest and clones an actual working copy. Drive app properties record format/repository/date/checksum and `verified=true` only after remote restore succeeds. One canonical filename per UTC day and a repository-wide non-cancelling concurrency group prevent duplicate scheduled/manual runs. Reruns verify the existing dated archive instead of uploading again. A date rollover stops the run before completion/retention; rerun for the new UTC day.

Only the latest **seven successful daily snapshots** count toward retention; gaps and failed days do not age out previous successes. Before trashing anything, the current snapshot and every snapshot to retain are downloaded and restored successfully. Retention accepts only exact generated filenames with matching provenance/completion metadata, in the single configured direct parent. It rechecks each candidate's exact ID/metadata before recoverable Drive trash; it never recursively deletes, hard-deletes, overwrites, or touches unrelated/legacy files. Duplicate dates, future dates, unexpected metadata, filename collisions, missing credentials or verification failures stop retention. Incomplete uploads remain untouched for investigation and are never counted or automatically pruned. Trash is recoverable only until Google's/account's trash policy removes it; monitor storage quota, including trash.

Transient reads/idempotent updates retry four times with bounded backoff. An uncertain upload is deliberately not blindly retried: rerun the workflow to discover and verify any completed dated file. A corrupt/conflicting dated file requires the owner to inspect and recoverably trash that specific failed object before rerunning; never delete prior successful backups to fix a failed run. Job timeout is 60 minutes. Actions errors, job summary and run history report failures without provider responses, folder IDs or credentials. Enable GitHub Actions failure notifications in your GitHub notification settings and monitor for missed/disabled schedules; GitHub may delay cron or disable it after repository inactivity. Do not infer operational status from configuration or fixtures.

### Repository-specific authorization and provider isolation

**Owner security decision (Issue #55, 2027-01-02):** the development Drive holds other projects and test data. Full `drive`, `drive.readonly`, and other broad grants are prohibited, even on a development account. Use a **new Google Cloud project/OAuth application solely for Mounir.ca**, with only `https://www.googleapis.com/auth/drive.file`. Different OAuth clients in one shared Google Cloud project are not a substitute for separate applications/projects: file grants can be app/project-scoped. Do not reuse another repository's client, project or refresh token. Roll out Mounir.ca only; other projects wait for its actual scheduling and restore evidence.

`drive.file` authorizes files created by or explicitly opened with this app. It is **not a folder ACL**: the app can create new files, and additional Picker selections can expand its access. Use only the approved folder, never select parents, sibling projects, the test spreadsheet or personal files with the production app. A root-folder setting or parent query is only a software guard. The runtime requires repository/purpose/project metadata, refreshes with Google's token endpoint, and rejects any response that does not confirm **exactly drive.file**. It never requests a downscoped response to conceal a broad refresh grant. Missing scope confirmation fails closed. Before writes, an **unfiltered** provider listing must contain only the approved folder and this application's generated backup archives; unexpected visibility stops the run. File-name/provenance/parent/ID retention guards remain separate protections.

No production token is used for fixture tests or live isolation probes. The live probe requires a separate test-only Google Cloud project/client/refresh token and test folder; it rejects matching production client/project/folder identities. The connected Drive plugin is useful for privately grounding the destination, but its permissions cannot establish what an unattended OAuth credential can access. Only real requests with the specifically authorized test credential provide live isolation evidence.

### Secure owner authorization (stop before account changes)

The development integration currently receives HTTP 403 for Actions secret/variable administration; no local rclone credential or Cloud credential binding is present. Account authorization, fresh OAuth projects and protected GitHub configuration require the owner. **Do not paste credentials, actual folder/file IDs, downloaded client JSON, or private probe plans in chat/issues/PRs.** Keep them outside the public checkout, including branches/history. Run the following only on a trusted personal computer using reviewed code, Python 3.12+, trusted rclone and GitHub CLI. Protect local config files with restrictive permissions and disk encryption.

1. In the approved development Google account, verify the exact private `Development/Mounir.ca/backups/github-backups/` destination. Do not reuse the previous personal owner-tree folder. Create a fresh Mounir.ca-only Google Cloud project, enable **Google Drive API and Google Picker API**, and configure an OAuth **Desktop app** client with only `drive.file`. Download its Desktop client JSON outside the repository. Complete Google's consent/publishing requirements for durable refresh tokens; external applications left in Testing may have expiring refresh tokens. Never bypass required authorization/verification. Consumer My Drive service accounts cannot ordinarily own uploaded files; do not substitute a service-account uploader.
2. Revoke any previous broad grants before obtaining a fresh token; merely changing a local scope label does not revoke an accumulated Google grant. In interactive `rclone config`, create a new remote `gdrive-mounir-ca`, supply this project's own client ID/secret, select **drive.file** only, no service account/domain delegation. In Google's browser consent choose the approved development account and verify the requested scope. Never authorize full personal or development Drive. The production workflow itself uses Python/Drive API and does not need rclone.
3. Existing-folder access is not automatic with `drive.file`. In this same OAuth project create a Google Picker API key restricted to **Google Picker API** and HTTP referrer **`http://127.0.0.1:8765/*`**. Note its numeric project number privately. Run `python3 codex/tooling/configure_backup.py --authorize-folder` on the trusted computer. It prompts for the remote, hidden exact folder ID, local Desktop client JSON, hidden Picker key and project number. A nonce-protected loopback-only page opens Google Picker; select **only that exact existing folder**. No GitHub setting or Drive file is written by this mode. The helper checks the returned selection, provider scope and folder visibility. Close its browser tab afterwards. If any wrong folder is selected, revoke the app grant and start fresh; a local ID check cannot undo Google's grant.
4. If Google Picker cannot authorize the existing folder or a limited credential cannot list/upload/download/trash there, **stop**. Do not broaden scopes. Proposed fallback, subject to explicit owner approval: a folder created by the Mounir.ca-specific `drive.file` application, then manually moved by the owner into the intended private project backup location. Do not create or switch to that destination silently; retest provider access/visibility after the move. A separately reviewed design with real provider restrictions is another option.
5. Before production configuration, perform the separate live test below. Its results must be recorded without IDs/secrets. The production account/app remains independent. In GitHub repository **Settings → Environments**, create/review `repository-backup`, allow selected deployment branch **main only**, and restrict administration to trusted maintainers. This environment is a credential boundary and does not publish the website. Deliberately choose whether per-run reviewers are required: they prevent fully unattended scheduling.
6. After approval to configure production, authenticate trusted local `gh` with repository administration rights and run `python3 codex/tooling/configure_backup.py`. It performs read-only operational scope/folder/visibility checks, then sends the credential over stdin to **environment secret `GDRIVE_BACKUP_CREDENTIALS`** and the exact destination over stdin to **repository Actions variable `GDRIVE_BACKUP_FOLDER_ID`**. It never prints/saves these values. The credential contains `type=authorized_user`, `repository=maswad1/mounir.ca`, `purpose=backup`, `scopes=[https://www.googleapis.com/auth/drive.file]`, downloaded `project_id`, `client_id`, `client_secret`, and `refresh_token`. Local labels are checked, but the provider's actual refreshed scope remains authoritative. Legacy broad/untagged credentials and test credentials are rejected. Revoke/remove obsolete `GDRIVE_RCLONE_TOKEN` or broad backup secrets rather than leaving them configured. A partial GitHub setup failure is safely rerunnable.
7. PR #1 requires passing latest CI **and explicit owner merge approval**. No account authorization, successful fixtures or permission to continue implies merge approval. Keep Issue #55 open and backups nonoperational until actual manual and scheduled gates pass. Do not deploy Pages for this administrative change.

### Separate live isolation test (owner-authorized, test-only)

Create a **different test-only Google Cloud project**, Desktop client and `drive.file` refresh token/remote. Do not copy the backup token, share its project, or supply it to this test. Use a separate disposable test destination, never the production backup folder. Repeat only the matching test project's Drive/Picker API setup and restricted local key steps. On the owner's trusted computer, prepare an untracked **private JSON plan outside the repository** with this shape (replace placeholders locally, never in GitHub):

```json
{
  "owner_verified_existing_controls": true,
  "test_folder_id": "PRIVATE_TEST_FOLDER_ID",
  "production_folder_id": "PRIVATE_PRODUCTION_FOLDER_ID",
  "production_client_id": "PRIVATE_PRODUCTION_CLIENT_ID",
  "production_project_id": "PRIVATE_PRODUCTION_PROJECT_ID",
  "negative_controls": [
    {"category": "sibling_folder", "id": "PRIVATE_DISPOSABLE_FOLDER_ID", "disposable": true},
    {"category": "other_project_backup", "id": "PRIVATE_DISPOSABLE_BACKUP_CANARY_ID", "disposable": true},
    {"category": "test_spreadsheet", "id": "PRIVATE_DISPOSABLE_SHEET_ID", "disposable": true},
    {"category": "personal_drive", "id": "PRIVATE_DISPOSABLE_PERSONAL_CANARY_ID", "disposable": true}
  ]
}
```

Independently confirm every control and production-folder ID exists through the owner's normal authorized Drive UI/connection before setting `owner_verified_existing_controls=true`: a 404 for a nonexistent or mistyped ID proves nothing. The controls must be **existing, owner-created disposable fixtures** representing the sibling folder, another project's backup artifact, isolated test spreadsheet and personal Drive. They must not be authorized to/opened with the test app. Use harmless canaries, not genuine backups, originals or a working personal spreadsheet: negative mutation tests intentionally attempt a description update and could change a disposable control if authorization is wrong. IDs must all differ from the test destination and production destination. The production folder itself is an extra **read-only** negative control; it is never updated. Do not grant the development account extra personal data access just to run a test.

Run `python3 codex/tooling/probe_backup_isolation.py --authorize-folder` to authorize **only the disposable test folder** via its test project's Picker; then run `python3 codex/tooling/probe_backup_isolation.py`. It prompts for the separate test remote, test client JSON and private plan, never the production refresh token. It first validates actual provider scope and unfiltered visibility, requires 404 for metadata reads of protected controls, and requires 404 for description updates to the explicitly disposable controls. Generic 403/quota/auth/network errors are **inconclusive**, never isolation success. Any accessible control stops the test before an upload. No bytes of protected files are downloaded, and no real backup/personal original receives a mutation request.

The positive test creates a tiny synthetic Git history, uploads only into the authorized disposable folder, verifies list/readback/download/MD5/SHA-256 and actual Git restore, then recoverably trashes **only the exact newly created object** identified by a unique run marker and rechecked metadata. It never hard-deletes, globally cleans up, or runs production retention. Its sanitized report names categories/stages only. On failure leave artifacts/canaries for private investigation. Seven-day retention is verified by offline fixtures, with no real historical backup deletions needed for testing.

This probe establishes evidence for the **actual test credential** and sampled provider controls. It does not transfer a file grant to the production app, certify unseen objects, or prove the production schedule. The production app independently enforces provider scope/visibility on each real run; its approved manual backup must still pass upload/download/restore, followed by a successful real scheduled run. Preserve separate evidence for each gate and revoke test grants when finished.

### Activation, restore drill and ongoing verification

After approved merge and authorized secure setup, use **Actions → Backup repository to Google Drive → Run workflow → main**, or `gh workflow run backup-to-google-drive.yml --ref main --repo maswad1/mounir.ca`. Confirm a successful actual run and the one dated archive in the exact private development destination. Require remote checksum/restore verification before retention. Rerun the same UTC day and verify there is still one archive. Record the sanitized real test-credential isolation result, production manual run and eventual actual `schedule` event links in CODEX_PROGRESS.md. Do not publish IDs, credentials or screenshots of account configuration. A manual dispatch does not prove scheduling; do not close Issue #55 or mark operational until all gates pass.

For a real read-only operational restore drill after there is an actual production snapshot, run `python3 codex/tooling/configure_backup.py --verify YYYY-MM-DD` on the trusted computer. This mode uses the production credential **only to recover its actual production snapshot**, not for permission testing, and sets no GitHub configuration. It downloads temporarily, checks authenticated checksum metadata and Git restore, then prints only date/SHA-256 on success. For a persistent recovery, safely extract a trusted verified archive into an empty private directory, run `git --git-dir=repo.git fsck --full --strict`, then `git clone repo.git recovered-mounir-ca`; pushing restored refs or deploying needs separate approval. SHA-256 is integrity verification, not encryption; mirrors include history and must remain private.

For failures preserve successful snapshots, inspect sanitized stages, and resolve exact scope/authorization/quota before rerunning. Never fix access errors by broadening scopes. Rotate/revoke the repository-specific OAuth grant and protected secret together. To pause/roll back, disable only the backup workflow or submit a reviewed revert; preserve Drive archives. No website deployment, DNS changes or other-project rollout is involved.

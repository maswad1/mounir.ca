> **Maintained by:** ChatGPT  
> **Update when:** When verified Namespro, DNS, hosting, or technical decisions change  
> **Last reviewed:** 2026-12-26 (initial production launch; public-safe technical reference)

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
- Daily full Git mirror implementation is reviewed in [PR #1](https://github.com/maswad1/mounir.ca/pull/1), reused for [Issue #55](https://github.com/maswad1/mounir.ca/issues/55). **Not operational:** secure authorization/configuration, PR approval/merge, a real manual upload/restore, and an observed successful scheduled run are still required. The current dedicated private folder was verified empty on 2027-01-01. Its ID and credentials must never appear in this public repository or its history.
- This review sanitizes current files; earlier Git commits, branches and pull requests may retain prior content. Coordinate any repository-wide history cleanup separately with the owner and check Pages implications before changing visibility. Do not force-rewrite history or change repository visibility without explicit owner approval.


### Daily Git mirror mechanics and safety

The single workflow [backup-to-google-drive.yml](../../../.github/workflows/backup-to-google-drive.yml) runs on approved `main` at **06:17 UTC daily** and by manual dispatch. It never invokes Pages. [backup.py](../../../codex/tooling/backup.py) clones the public GitHub repository with `git clone --mirror`: every advertised ref, branch, tag and reachable history supported by Git's mirror protocol, including the current `codex/` and `myfolders/` trees. Each independent `mounir-ca-git-mirror-YYYY-MM-DD.tar.gz` contains a bare `repo.git` and a `backup.json` ref/HEAD manifest. This is a **Git backup**, excluding GitHub issues/PR discussions/settings/secrets, Actions artifacts, Git LFS payloads (if introduced), unreachable server objects, private Drive originals and external services.

The helper runs full strict `git fsck`, creates SHA-256, and tests local extraction/clone before upload. It reads back the upload metadata, downloads the bytes, checks size, Drive MD5 and SHA-256, then extracts, runs `fsck`, compares all refs/HEAD with the manifest and clones an actual working copy. Drive app properties record format/repository/date/checksum and `verified=true` only after remote restore succeeds. One canonical filename per UTC day and a repository-wide non-cancelling concurrency group prevent duplicate scheduled/manual runs. Reruns verify the existing dated archive instead of uploading again. A date rollover stops the run before completion/retention; rerun for the new UTC day.

Only the latest **seven successful daily snapshots** count toward retention; gaps and failed days do not age out previous successes. Before trashing anything, the current snapshot and every snapshot to retain are downloaded and restored successfully. Retention accepts only exact generated filenames with matching provenance/completion metadata, in the single configured direct parent. It rechecks each candidate's exact ID/metadata before recoverable Drive trash; it never recursively deletes, hard-deletes, overwrites, or touches unrelated/legacy files. Duplicate dates, future dates, unexpected metadata, filename collisions, missing credentials or verification failures stop retention. Incomplete uploads remain untouched for investigation and are never counted or automatically pruned. Trash is recoverable only until Google's/account's trash policy removes it; monitor storage quota, including trash.

Transient reads/idempotent updates retry four times with bounded backoff. An uncertain upload is deliberately not blindly retried: rerun the workflow to discover and verify any completed dated file. A corrupt/conflicting dated file requires the owner to inspect and recoverably trash that specific failed object before rerunning; never delete prior successful backups to fix a failed run. Job timeout is 60 minutes. Actions errors, job summary and run history report failures without provider responses, folder IDs or credentials. Enable GitHub Actions failure notifications in your GitHub notification settings and monitor for missed/disabled schedules; GitHub may delay cron or disable it after repository inactivity. Do not infer operational status from configuration or fixtures.

### One-time secure owner authorization (before activation)

This setup needs authorization unavailable to the connected development integration: Actions secret/variable administration currently returns HTTP 403, and the connected Drive session cannot supply an unattended credential. Do these steps on a **trusted personal computer**, never paste credentials in chat, issue/PR text or shell arguments/history, and never save OAuth JSON in the repository.

1. Use a **dedicated Google backup account**, with storage quota, whose only shared access is **Editor on the existing private `Mounir.ca/myfolders/backups/github-backups` folder**. Share that exact folder privately with the backup account; do not share the owner tree, original assets or personal Drive. Keep the folder private (no public link). An rclone root-folder setting only limits a tool's paths; it is not an OAuth permission boundary. Do **not** authorize the owner's broad personal Drive token. A service account cannot ordinarily own new My Drive files without storage quota; do not substitute one without a reviewed Shared Drive/WIF design.
2. In an owner-controlled Google Cloud project enable the Drive API, configure an OAuth consent application and create a **Desktop app OAuth client**. Restrict authorized users to the dedicated account where supported. Download the desktop client JSON outside the repository. Ensure the OAuth application's publishing/authorization policy permits durable refresh tokens: external apps left in Testing typically expire Drive refresh tokens after seven days. Complete any Google-required publishing/verification before relying on unattended backups; never bypass Google authorization warnings/policies.
3. Install trusted `rclone`, Python 3.12+ and GitHub CLI locally. Run interactive `rclone config`; create a Drive remote named `gdrive-backup` with **your downloaded client ID and client secret**, scope `drive` (full Drive for this isolated account), no service account and no domain-wide delegation. In the browser select **only the dedicated backup account**. This scope can access that account's own files and shared files, so keep it exclusive to backups; it does not grant access to the owner's other personal files. The workflow itself uses the Drive API and needs no rclone installation. Protect the local rclone config/client JSON with account permissions and disk encryption.
4. In repository **Settings → Environments**, create `repository-backup`, restrict deployment branches to **Selected branches: `main` only**, and keep credential access limited to trusted maintainers. This environment is only a secret boundary, not a website deployment. Configure any environment reviewers deliberately: required approval on each run prevents fully unattended daily backups. Do not use a repository-wide credential exposed to feature-branch workflow dispatches. Workflow guard also permits only the intended repository and `main`.
5. Authenticate local `gh` with repository administration rights. From the reviewed checkout run `python3 codex/tooling/configure_backup.py`. It captures the named rclone remote in memory, reads the matching downloaded Desktop client JSON, asks for the existing destination folder ID with hidden input, and sends the credential directly over stdin to **environment secret `GDRIVE_BACKUP_CREDENTIALS`**. It sets **repository Actions variable `GDRIVE_BACKUP_FOLDER_ID`** through stdin. Neither value is printed or written by the helper. The secret is authorized-user JSON with `type`, `client_id`, `client_secret`, `refresh_token`. The old draft's `GDRIVE_RCLONE_TOKEN` is unused; revoke/remove it if previously configured. Do not capture terminal sessions or upload configs. If setup partially fails, fix permissions and rerun safely.
6. Review passing PR CI and approve/merge **PR #1**. The schedule runs only from the default branch. Do not merge just to test before approval. Keep Issue #55 open and status nonoperational until the checks below complete.

### Activation, restore drill and ongoing verification

After approved merge, use **Actions → Backup repository to Google Drive → Run workflow → main**, or `gh workflow run backup-to-google-drive.yml --ref main --repo maswad1/mounir.ca`. Confirm the actual Actions run succeeds and the one dated archive appears in the exact private folder. The successful job must include remote checksum and restore verification before retention. Run manually again the same UTC day: verify there is still one archive for that date. Never publish a Drive folder URL/ID in CI output or issue evidence.

For an independent read-only restore drill on a trusted computer with the dedicated rclone remote and matching Desktop client JSON, run:

```sh
python3 codex/tooling/configure_backup.py --verify YYYY-MM-DD
```

It prompts for the remote, hidden folder ID and local Desktop client JSON path; it does not set GitHub configuration in this mode. It downloads the specified successful snapshot into a temporary private directory, validates authenticated Drive checksum metadata and the full Git restore, then prints only date and SHA-256 on success. No credentials, IDs or archive bytes are printed. Replace the date with an actual successful snapshot date.

The workflow already downloads and performs this actual restore automatically on every successful run. For a persistent recovery working copy, safely extract only a trusted verified archive into an empty private directory, run `git --git-dir=repo.git fsck --full --strict`, then `git clone repo.git recovered-mounir-ca`; do not push restored refs or deploy without separate approval. Archive SHA-256 is an integrity check, not encryption: mirrors of this public repository still include historical material and should remain private.

Observe at least one **real `schedule` event** after merge; a manual dispatch does not establish scheduled operation. Record the manual and scheduled run links plus successful restore evidence in CODEX_PROGRESS.md (no private identifiers), then close Issue #55 only when its criteria are met. Restore evidence from local fixtures is not a real Drive upload. For failures, preserve existing snapshots, inspect the sanitized stage and authorization/quota, and rerun. Revoke/replace the dedicated OAuth grant in Google account security and update the protected secret when rotating credentials. To pause/roll back, disable this backup workflow in Actions or submit a reviewed revert; leave Drive archives intact. No website deployment or DNS changes are involved.

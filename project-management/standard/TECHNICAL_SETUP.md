> **Maintained by:** ChatGPT  
> **Update when:** When verified Namespro, DNS, hosting, or technical decisions change  
> **Last reviewed:** 2026-12-24 (Namespro correspondence and main source structure rechecked; live DNS/deployment not independently verified)

# Mounir.ca — Technical setup

## Domain and hosting
- Domain: mounir.ca.
- Registrar/DNS provider: Namespro.ca (confirmed by registrar on 2026-12-13).
- Source repository: https://github.com/maswad1/mounir.ca; branch main.
- Intended hosting: GitHub Pages, deployed from main/root (owner-reported; not independently verified).
- Intended custom domain: mounir.ca (owner-reported).

## DNS configuration — registrar confirmed
Namespro confirmed applying the requested changes on 2026-11-19 (ticket 790545874). Requested GitHub Pages apex A records:
- 185.199.108.153
- 185.199.109.153
- 185.199.110.153
- 185.199.111.153
And www CNAME: maswad1.github.io.

Preserve existing mail/MX and other email-related DNS records. Do not change DNS without authorization. On 2026-12-13, Namespro confirmed four apex A records and one www CNAME associated with GitHub (ticket 790547096), and domain expiry 2033-01-06. The 2026-12-14 reply supplied DNS screenshots for the three GitHub domains; it did not enumerate exact record values in text or confirm HTTPS. On 2026-12-24, the Nov 19 and Dec 13–14 replies were rechecked. A live DNS lookup could not be completed in the current environment, and GitHub Pages settings require authenticated access (the unauthenticated settings page returned 404). Independent live DNS, GitHub Pages deployment, root/www routing and HTTPS verification remain outstanding. No DNS changes made during this documentation update.

## Implementation
Codex will implement the site according to [PROJECT_PLAN.md](PROJECT_PLAN.md), which owns all homepage design decisions. Main repository inspected 2026-12-24: only `src/README.md` is present in `src/`, with no framework/build configuration or application source at root. Framework/build pipeline and deployed files are not yet established. This does not block Codex implementation on a feature branch. Owner-approved repository layout: use `src/` for code only, keep framework-required configuration and `CNAME` at root, and reference approved website media from root `assets/images/` and `assets/videos/`. The selected mockups are in `assets/images/mockups/`; exclude these reference files and administrative documentation from public build output. Configure the eventual framework to resolve these canonical assets without duplicating them. Inspect actual repository contents before implementation. Confirm actual repository configuration before updating this section.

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

## Retained registrar and backup reference (from former project status)

The following confirmed registrar correspondence is preserved for reference, not a new authorization to change any domain. This repository is for mounir.ca only.
- Namespro support ticket 790547096, replies dated Dec 12–14, confirms `mounir.ca`, `abir.ca`, and `freesyrians.ca` have four apex A records and one www CNAME associated with GitHub; screenshots of zone records were supplied at `https://www.namespro.ca/tmp/img/20261214-130322-F7ZfLp.png` (mounir.ca), `https://www.namespro.ca/tmp/img/20261214-130357-5DRdTP.png` (abir.ca), and `https://www.namespro.ca/tmp/img/20261214-130322-8o8RXG.png` (freesyrians.ca). Exact values in screenshots, authoritative nameservers, live website resolution and HTTPS still require independent verification. No DNS changes authorized.
- Namespro also confirms `freesyrians.ca` email MX `mailroot8.namespro.ca`, SPF `v=spf1 a mx include:_spf.mailroots.namespro.ca ~all`, DMARC `v=DMARC1; p=none;`, and configured forwarding of `info@freesyrians.ca` to `maswad@gmail.com`. Delivery/sending not independently tested. `freesyrians.msoftsolutions.com` has no DNS records and is not resolvable. **Decision 2026-12-17: not needed; retired from project plans.** No DNS removal or changes required; leave nonexistent subdomain alone. This does not affect `freesyrians.ca` or `msoftsolutions.com`. Do not recreate or configure it unless Mounir explicitly requests it. `msoftsolutions.com` root/www forward to `https://mouniraswad.blogspot.com/`. `dailyhubapp.ca` and `thedailyhubapp.com` are parked without custom records.
- Namespro expiry dates: `dailyhubapp.ca` 2027-10-16; `msoftsolutions.com` 2027-11-08; `thedailyhubapp.com` 2028-10-27; `freesyrians.ca` 2029-01-09; `abir.ca` 2032-06-05; `mounir.ca` 2033-01-06.
- GitHub-to-Drive daily mirror workflow and `BACKUP_SETUP.md` prepared on branch `feature/automated-repository-backup`, draft PR #1 (https://github.com/maswad1/mounir.ca/pull/1). Not operational: authorize rclone/Google Drive, configure GitHub Actions secret and destination folder variable, review/merge PR, and verify a successful backup. Preserve existing Drive folders and contents.

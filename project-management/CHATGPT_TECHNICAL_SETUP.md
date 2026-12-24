> **Maintained by:** ChatGPT  
> **Update when:** When verified Namespro, DNS, hosting, or technical decisions change  
> **Last reviewed:** 2026-12-24 (asset transfer procedure tested; live DNS/deployment not reverified)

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

Preserve existing mail/MX and other email-related DNS records. Do not change DNS without authorization. On 2026-12-13, Namespro confirmed four apex A records and one www CNAME associated with GitHub (ticket 790547096), and domain expiry 2033-01-06. The latest reply did not enumerate exact record values or confirm HTTPS. Independent live DNS, GitHub Pages deployment, root/www routing and HTTPS verification remain outstanding. No DNS changes made during this documentation update.

## Implementation
Codex will implement the site. Approved homepage mockup #2 is default; #4 is alternate, sharing all internal pages. Framework/build pipeline and deployed files are not yet established. Codex should prefer `src/` for application code if supported by the framework, with framework-required configuration and `CNAME` at root. Do not move or generate source files until inspecting actual repository contents. Confirm actual repository configuration before updating this section.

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
- End-to-end automated transfer of **new** multiple assets, including large files and tree/commit/ref advancement, has not yet been tested in this session. The earlier successful single-photo commit is documented in the Chat Pickup. This procedure is ready for the next owner-approved batch, but should not yet be described as a fully automated proven pipeline.

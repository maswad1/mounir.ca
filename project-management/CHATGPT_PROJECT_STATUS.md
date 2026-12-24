> **Maintained by:** ChatGPT  
> **Update when:** After substantive project work or changed blockers  
> **Last reviewed:** 2026-12-24 (cycling and meditation asset inventory verified)

# Mounir.ca — Project Status

Last reviewed: 2026-12-24. Repository: maswad1/mounir.ca; branch: main.

## Goal
Build a personal portfolio site using Codex, with switchable homepage designs (#2 Professional/Elegant Light initially selected; #4 Personal/Photographic alternative) sharing the same internal pages. Codex should perform most implementation work.

## Current Status
- Repository documentation is consolidated in `project-management/` (see `PROJECT_INDEX.md`). Root retains `AGENTS.md` and `CNAME`; the obsolete root `PROJECT_STATUS_PREVIOUS.md` was removed in merged PR #5.
- `project-management/MOUNIR_ABOUT.md` contains accumulated interview material, including leadership, career, technology, community, personal values, and the owner's chosen Seneca quotation: “It is not that we have a short time to live, but that we waste a lot of it.” The quotation is a priority for the homepage hero near the owner's actual portrait.
- The Drive `assets-originals/Mockups` folder contains seven inventoried mockup files: four individual designs, a combined original, and two Seneca variants. The two Seneca variants were renamed `SELECTED_Mockup-02-Elegant-Hero-Light-Seneca.png` and `SELECTED_Mockup-04-Full-Background-Overlay-Seneca.png` for **owner review, not final approval**. They have not been copied to GitHub. Generated portraits are illustrative, not the owner's actual photograph.
- Owner wants an obvious but elegant Professional/Personal homepage style switch; Professional is the **provisional** default until both live versions can be compared. Both styles must share content/navigation pages.
- Google Drive Mounir.ca reference folders currently include: `assets-originals` (formerly Assets; contains Pictures/Meditation and Pictures/Cycle), `assets-originals/Mockups` (contains the seven inventoried mockup files; former `design-refs` folder deleted on 2026-12-22), `github-backups` (new; backup automation prepared but not active), and `04 - notes` (project file index and temporary Chat Pickup; older portfolio material may remain). The empty former design-refs folder was removed; no claim is made that all older source material has been migrated.
- Namespro support ticket 790547096, replies dated Dec 12–14, confirms `mounir.ca`, `abir.ca`, and `freesyrians.ca` have four apex A records and one www CNAME associated with GitHub; screenshots of zone records were supplied at `https://www.namespro.ca/tmp/img/20261214-130322-F7ZfLp.png` (mounir.ca), `https://www.namespro.ca/tmp/img/20261214-130357-5DRdTP.png` (abir.ca), and `https://www.namespro.ca/tmp/img/20261214-130322-8o8RXG.png` (freesyrians.ca). Exact values in screenshots, authoritative nameservers, live website resolution and HTTPS still require independent verification. No DNS changes authorized.
- Namespro also confirms `freesyrians.ca` email MX `mailroot8.namespro.ca`, SPF `v=spf1 a mx include:_spf.mailroots.namespro.ca ~all`, DMARC `v=DMARC1; p=none;`, and configured forwarding of `info@freesyrians.ca` to `maswad@gmail.com`. Delivery/sending not independently tested. `freesyrians.msoftsolutions.com` has no DNS records and is not resolvable. **Decision 2026-12-17: not needed; retired from project plans.** No DNS removal or changes required; leave nonexistent subdomain alone. This does not affect `freesyrians.ca` or `msoftsolutions.com`. Do not recreate or configure it unless Mounir explicitly requests it. `msoftsolutions.com` root/www forward to `https://mouniraswad.blogspot.com/`. `dailyhubapp.ca` and `thedailyhubapp.com` are parked without custom records.
- Namespro expiry dates: `dailyhubapp.ca` 2027-10-16; `msoftsolutions.com` 2027-11-08; `thedailyhubapp.com` 2028-10-27; `freesyrians.ca` 2029-01-09; `abir.ca` 2032-06-05; `mounir.ca` 2033-01-06.

## Source of Truth and Backups
- **GitHub is the single source of truth** for website source code, published content, implementation instructions, and optimized approved images. Codex works against GitHub. Avoid two separately editable masters.
- **Google Drive is for original high-resolution photographs, supporting/reference materials and independent repository backups**, not a competing website master. Approved/optimized assets should be copied into the GitHub repo for deployment.
- GitHub-to-Drive daily mirror workflow and `BACKUP_SETUP.md` have been prepared on branch `feature/automated-repository-backup`, draft PR #1 (`https://github.com/maswad1/mounir.ca/pull/1`). **Not operational**: Mounir must authorize rclone/Google Drive, configure the GitHub Actions secret and destination folder variable, review/merge PR, and verify a successful backup. No automatic synchronization is active.
- Preserve existing Drive folders and contents; do not reorganize or delete without reviewing them.

## Action Items

Each action has one accountable owner: **Mounir**, **ChatGPT**, or **Codex**. Use priority (High / Medium / Low) and status (Not Started / In Progress / Completed). If work changes hands, create or update the corresponding owner's action; don't obscure who is responsible.

## Pre-Codex readiness — 2026-12-23
- **Ready:** repository ownership and Codex branch/PR rules; GitHub documentation consolidation; code should be organized under `src/` where the eventual framework permits.
- **Needs owner review before public launch:** authentic homepage portrait, chosen design references (#2 and #4), permission to publish selected photos, public contact method, and final first-person biography/leadership claims.
- **Needs content verification:** exact career dates/credentials/achievements from Portfolio Master and authorized work archive; real photos for Cycling, Meditation and Community; any public project links and descriptions.
- **Needs Codex verification:** actual repository code/framework, GitHub Pages build/deployment, DNS/HTTPS, and responsive/accessibility checks. Do not assume a deployed site exists.
- **Can start now:** Codex scaffolding and non-public preview using placeholders, a feature branch and PR. Avoid publishing unapproved personal content or imagery.
- **Documentation:** PR #5 merged 2026-12-23; `PROJECT_STATUS_PREVIOUS.md` removed. Google Drive `04 - notes` includes a separate temporary Chat Pickup to refresh on explicit session wrap-up.

### Mounir
1. **[High | In Progress] Review selected homepage mockups** — inspect the two `SELECTED_` Seneca versions in Drive and approve or request changes before GitHub transfer.
2. **[Medium | Not Started] Provide authentic portrait and confirm any missing public biographical facts** before publication.

3. **[High | Not Started] Start Codex development safely** — when ready, ask Codex: “Work on Mounir.ca in a separate GitHub branch and open a pull request for review before merging into `main`. Do not deploy or merge until I approve.”

### ChatGPT
1. **[High | In Progress] Prepare selected mockups for Codex** — inventory complete and files marked `SELECTED_`; await Mounir's approval before copying to GitHub.
2. **[Medium | In Progress] Verify deployment/domain status** — Namespro's GitHub DNS routing confirmation documented; independently verify actual records, GitHub Pages, root/www and HTTPS.
3. **[High | In Progress] Activate and test GitHub-to-Drive backups** — workflow and instructions prepared in draft PR #1; needs Google authorization and GitHub Actions configuration, merge and successful test.

### Codex
1. **[High | Not Started] Use a reviewable GitHub workflow** — create a separate feature branch for implementation, commit changes there, and open a pull request into `main` so Mounir and ChatGPT can review the code and preview before approval. Do not merge or deploy without approval.
2. **[High | Not Started] Improve and optimize website image quality** — follow `project-management/CHATGPT_PROJECT_CONTENT.md`; use best original portrait, cycling, meditation and other photos, create sharp responsive assets for both homepage styles and internal pages, optimize formats and loading, and flag low-resolution sources needing replacement.
3. **[High | Not Started] Rebuild Seneca quotation as readable live text in both homepage designs** — follow `project-management/CHATGPT_PROJECT_CONTENT.md`; use HTML/CSS (not image-embedded lettering), improve font size and contrast, and verify mobile/tablet/desktop legibility while preserving approved layouts.
4. **[High | Not Started] Implement the professional-first homepage** — follow approved design references once available; build an obvious, reversible Professional/Personal style switch with shared internal pages.
5. **[Medium | Not Started] Build site sections** — About, Professional Journey, Leadership/Seven Habits, Technology/Projects, Cycling, Meditation, Community, and Contact.
6. **[Medium | Not Started] Implement photographic alternate and test responsive layouts** — mobile, tablet, desktop; coordinate deployment testing with ChatGPT.



## Asset checkpoint — 2026-12-24
- Cycling: all nine selected files (01–09) are present in Drive and GitHub main at `src/assets/images/cycling/`. Their complete downloaded Drive bytes produce identical Git blob SHA-1 hashes to the repository entries. Duplicate 11 is excluded; no missing files in the current Drive Cycle folder. Several originals are large (up to approximately 12 MB); Codex should produce responsive optimized variants before public deployment.
- Meditation: four reference images exist in Drive. Only the owner-selected Bodhi tree leaves image is in GitHub main, `src/assets/images/meditation/meditation-nature-bodhi-tree-leaves.png`, and its content hash matches the Drive original. Keep the other three reference images in Drive until explicitly selected. No additional image was uploaded in this checkpoint.
- Portraits: two candidate files exist in both locations by filename; actual published selection and responsive optimization still need verification.
- Privacy: add the `/privacy` route and footer link, with content reviewed against actual site behavior before publication.

### Repeatable Drive-to-GitHub asset transfer procedure
1. List intended Drive folder and target GitHub branch directory. Include only explicitly approved assets. Keep originals in Drive and record stable descriptive filenames; do not publish private source IDs or credentials.
2. Download raw files via the Drive connector's authenticated file reference (not a text fetch or inline base64 response). Retrieve complete bytes into a temporary workspace and verify size and image format. This retrieval was tested against all nine cycling originals and the selected meditation image.
3. Compute Git blob SHA-1 over the binary bytes (the UTF-8 header `blob <byte_length>\\0` plus bytes); compare it with the destination GitHub directory entry. Skip exact matches. Flag different bytes at an existing path for owner review rather than overwrite silently. For approved optimization, preserve the original, create responsive variants, strip unnecessary metadata, and compare optimized hashes separately.
4. For genuinely missing approved files, use GitHub blob creation with base64 binary content, then tree creation with current base tree, one commit on a review branch, and a non-forced branch-ref update. Read back the branch/commit and compare each file's Git blob hash with the expected bytes before reporting success. Submit a PR; owner approves merging/deployment. Smaller files can be transferred individually if the connector imposes request limits; never silently drop files.
5. Today's batch read-back and duplicate detection succeeded for 10 files. No new assets were required, so no new batch write was attempted. Prior single-image uploads succeeded; a multi-image batch write remains unverified. Validate the next approved new batch on a feature branch before calling the workflow fully automated.

# Mounir.ca — Project Status

Last reviewed: 2026-12-14. Repository: maswad1/mounir.ca; branch: main.

## Goal
Build a personal portfolio site using Codex, with switchable homepage designs (#2 Professional/Elegant Light initially selected; #4 Personal/Photographic alternative) sharing the same internal pages. Codex should perform most implementation work.

## Current Status
- Repository exists; project documentation includes ABOUT.md, PROJECT_STATUS.md, CHANGELOG.md, AGENTS.md and TECHNICAL_SETUP.md.
- ABOUT.md contains accumulated interview material, including leadership, career, technology, community, personal values, and the owner's chosen Seneca quotation: “It is not that we have a short time to live, but that we waste a lot of it.” The quotation is a priority for the homepage hero near the owner's actual portrait.
- Two new illustrative mockup images were generated in the ChatGPT conversation on 2026-12-14 (Professional light and Personal photographic); these have **not** been confirmed uploaded to GitHub or Google Drive. Generated portraits are illustrative, not the owner's actual photograph.
- Owner wants an obvious but elegant Professional/Personal homepage style switch; Professional is the **provisional** default until both live versions can be compared. Both styles must share content/navigation pages.
- Connected Google Drive (maswad@gmail.com) Mounir.ca folder was reorganized on 2026-12-14 into four top-level folders: `assets-originals` (formerly Assets; contains Pictures/Meditation and Pictures/Cycle), `design-refs` (formerly Mockups; currently empty), `github-backups` (new; backup automation not configured), and `notes` (new; contains the preserved Portfolio folder with Resume and 'Mounir Aswad - Professional Portfolio Master'). No files were deleted.
- Owner reports GitHub Pages configured and a DNS request sent to Namespro; actual live deployment, DNS and HTTPS have not been independently verified in this review.

## Source of Truth and Backups
- **GitHub is the single source of truth** for website source code, published content, implementation instructions, and optimized approved images. Codex works against GitHub. Avoid two separately editable masters.
- **Google Drive is for original high-resolution photographs, supporting/reference materials and independent repository backups**, not a competing website master. Approved/optimized assets should be copied into the GitHub repo for deployment.
- A periodic GitHub-to-Drive repository backup is **recommended but NOT configured**. Do not claim automatic synchronization or backups are active.
- Preserve existing Drive folders and contents; do not reorganize or delete without reviewing them.

## Action Items

Each action has one accountable owner: **Mounir**, **ChatGPT**, or **Codex**. Use priority (High / Medium / Low) and status (Not Started / In Progress / Completed). If work changes hands, create or update the corresponding owner's action; don't obscure who is responsible.

### Mounir
1. **[High | Not Started] Recover original homepage mockup pictures** — locate Professional/Elegant Light #2 and Personal/Photographic #4 in archived ChatGPT conversations or obtain copies from son/friend. Share all recovered versions for filing in Google Drive `Mounir.ca/design-refs`.
2. **[Medium | Not Started] Provide authentic portrait and confirm any missing public biographical facts** before publication.

3. **[High | Not Started] Start Codex development safely** — when ready, ask Codex: “Work on Mounir.ca in a separate GitHub branch and open a pull request for review before merging into `main`. Do not deploy or merge until I approve.”

### ChatGPT
1. **[High | Blocked: awaiting Mounir's images] Organize recovered mockups** — save all received versions in Google Drive `Mounir.ca/design-refs`, identify the selected references, and make those available in GitHub for Codex.
2. **[Medium | Not Started] Verify deployment/domain status** — check GitHub Pages, Namespro DNS, and HTTPS when the site is ready.
3. **[Medium | Not Started] Plan independent GitHub-to-Drive backups** — document and implement only after confirming the intended schedule and method.

### Codex
1. **[High | Not Started] Use a reviewable GitHub workflow** — create a separate feature branch for implementation, commit changes there, and open a pull request into `main` so Mounir and ChatGPT can review the code and preview before approval. Do not merge or deploy without approval.
2. **[High | Not Started] Improve and optimize website image quality** — follow `PROJECT_CONTENT.md`; use best original portrait, cycling, meditation and other photos, create sharp responsive assets for both homepage styles and internal pages, optimize formats and loading, and flag low-resolution sources needing replacement.
3. **[High | Not Started] Rebuild Seneca quotation as readable live text in both homepage designs** — follow `PROJECT_CONTENT.md`; use HTML/CSS (not image-embedded lettering), improve font size and contrast, and verify mobile/tablet/desktop legibility while preserving approved layouts.
4. **[High | Not Started] Implement the professional-first homepage** — follow approved design references once available; build an obvious, reversible Professional/Personal style switch with shared internal pages.
5. **[Medium | Not Started] Build site sections** — About, Professional Journey, Leadership/Seven Habits, Technology/Projects, Cycling, Meditation, Community, and Contact.
6. **[Medium | Not Started] Implement photographic alternate and test responsive layouts** — mobile, tablet, desktop; coordinate deployment testing with ChatGPT.



# Mounir.ca — Master Project Plan

> **Maintained by:** ChatGPT with Mounir's decisions; all collaborators read this plan.  
> **Last reviewed:** 2026-12-25  
> **Purpose:** The single shared source of truth for what we are building, approved requirements, major decisions, asset readiness and the next project priorities. Update this file when the plan changes; do not maintain a separate requirements or status plan. Codex maintains only its rolling technical handoff in `CODEX_PROGRESS.md`. Working rules are in root `AGENTS.md`; the other files are supporting references, not parallel plans.

## 1. Project goal

See [ABOUT.md](ABOUT.md) for the high-level site identity and purpose, and [PORTFOLIO.md](../project-specific/PORTFOLIO.md) for Mounir's personal content. This plan is the single authoritative source for what to build. GitHub repository: https://github.com/maswad1/mounir.ca.

## 2. Homepage — two selectable designs (confirmed)

**Build BOTH selected homepage designs. Do not choose one and discard the other.**

| Design | Reference mockup in Google Drive | Portrait | Role |
| --- | --- | --- | --- |
| #2 Professional / Elegant Hero Light | `SELECTED_Mockup-02-Elegant-Hero-Light-Seneca.png` | Grey suit and purple tie | Provisional first-visit default |
| #3 Personal / Modern Split Photo Left | `SELECTED_Mockup-03-Modern-Split-Photo-Left.png` | Seated white shirt and dark vest (use the authentic wider crop where available) | Alternate selectable homepage |

Both files were verified in `Mounir.ca/01 - assets-originals/Mockups` on 2026-12-24. On 2026-12-25 the Drive #3 filename was marked SELECTED and the former #4 Seneca variant was relabeled REFERENCE; the image bytes and existing GitHub filenames remain unchanged. That folder contains seven reference PNGs. Mounir explicitly changed the alternate from #4 to #3 on 2026-12-24 because #3 shows his hand. #4 is no longer a selected homepage design; retain it as an unselected reference. #2 uses its Seneca variant; #3 uses the existing original reference and must incorporate the Seneca quotation as live text. Treat the PNGs as visual design references, not production portraits or entire finished pages. Preserve them unchanged. The illustrated faces in mockups are not the owner; use his two approved authentic portraits as separate assets. The direction and ability to switch are confirmed; exact final typography, spacing and composition will be reviewed in the implemented preview. Both selected PNGs are copied unchanged to `assets/images/mockups/` on GitHub; Codex now has the original references. Use #2 `SELECTED_Mockup-02-Elegant-Hero-Light-Seneca.png` and #3 `Mockup-03-Modern-Split-Photo-Left.png` from that folder. Do not publish any other private reference files without approval.

**Switch behavior and acceptance criteria**
- Provide an obvious but elegant, accessible Professional/Personal switch. For #3, preserve the wider photograph framing with the owner's hand and natural posture visible; don't crop to only his face. Validate the approved authentic portrait at desktop/tablet/mobile and seek a better original or owner's review if the reference framing cannot be achieved. Both designs must be working implementations with an actual reversible switch, not merely screenshots.
- Switch the homepage presentation only — composition, image treatment, color/visual style as appropriate. The internal pages, shared navigation, content and functionality are identical; do not build duplicate versions of internal pages.
- Remember the chosen homepage style when visitors return to the homepage or refresh (proposed simple local preference, no account needed). On first visit, #2 is the provisional default until Mounir compares the working designs. Reflect actual preference storage in the privacy notice if used.
- Build both in maintainable shared components with independently defined presentation, so future homepage styles can be added without duplicating content.
- Test both styles and switching on mobile, tablet and desktop, with keyboard navigation, visible focus, legible contrast and reduced-motion support.

**Hero quote:** “It is not that we have a short time to live, but that we waste a lot of it.” — Seneca.
Render wording as real selectable HTML, never baked into a mockup image. Ensure the quote is prominent near the authentic portrait; use appropriate font size, line spacing, contrast and subtle overlay if needed without obscuring the face, navigation, other important images or the switch. Review final typography and photographic crop in both live previews.

## 3. Shared site pages and required content

| Page | Direction |
| --- | --- |
| About Me | Whole-person profile; use owner-reviewed interview material and approved public facts. |
| Professional Journey | Career from oilfield engineering through software, telecom and people leadership. Reuse the approved grey-suit portrait and present the career progression as a responsive, accessible HTML timeline, including a dedicated clickable oilfield engineering card and detail page described below. Verify dates, credentials and claims against authorized source records. Add an accessible LinkedIn icon/link to the owner's CV-listed profile, https://www.linkedin.com/in/mouniraswad; verify the live destination before publishing. Do not publish a broken link or block the preview. |
| Leadership | Ethical character, intention, attitude, collaboration and Mounir's interpretations/practical applications of Stephen Covey's Seven Habits; include a dedicated Seven Habits deep dive. Use the approved conceptual shared-journey visual; it represents leadership through teamwork and mutual growth, not Mounir or his actual colleagues. |
| Technology / Projects | A curated set of public-safe project cards and short case studies connecting technology with time saved, practical outcomes and human benefit. See the draft shortlist below. |
| Cycling / Fitness | “The Road to Freedom”; all nine distinct selected cycling photos. Preserve descriptive names; do not display numeric ordering as gallery content. |
| Meditation / Personal Growth | “The Journey Within”; Mounir's personal approach to Zen-inspired practice and the approved interactive tool described below. |
| Community | Approved personal values, volunteering and Syrian awareness/community involvement. Use verified, public-safe material. |
| Contact | Only use the owner's approved public contact channel. The verified LinkedIn link may also appear here as a secondary placement. |
| Privacy | Dedicated `/privacy` route accessible from the shared navigation/footer in both homepage styles. Describe the actual implementation, including local design preference storage if used; do not invent analytics, cookies, retention, tracking or sharing practices. Obtain owner review before release. |

Use [PORTFOLIO.md](../project-specific/PORTFOLIO.md) for public-safe editorial material and biography drafts, rather than duplicating the interviews here. Use placeholder copy/images during scaffolding when approval or facts are missing. The same pages and content serve both homepage styles.

### Professional Journey — My Oilfield Engineering Years (approved)

Mounir approved on 2026-12-24 a dedicated clickable square/card **inside Professional Journey**, not an additional homepage tile. Title: **My Oilfield Engineering Years**. Link it to a dedicated detail page (proposed route: `/professional-journey/oilfield-engineering`), shared by both homepage designs.

- Feature his 1991–1995 Schlumberger Wireline & Testing field engineering career, international assignments, responsibilities, technical learning, safety and leadership under demanding conditions. Confirm specific locations, titles, timelines and achievements against his authorized CV, Professional Portfolio Master and historical records; avoid unsupported claims.
- Include the formative leadership lesson from the cement-bond-log experience documented in PORTFOLIO.md, as an owner-reviewed personal story about informed judgment, rather than a technical procedure.
- Mounir supplied and authorized use of his personal oilfield archive photo and video on 2026-12-24. Use the optimized authentic photo `assets/images/oilfield-engineering/oilfield-engineering-historical-photo.webp` (804 × 656, uncropped) as the card image and on the detail page. Provide descriptive alt text (two men standing beside oilfield equipment) and a neutral archival caption; verify individual identities, date and location before naming them. The older unrelated image candidates are not needed.
- On the detail page, optionally show `assets/videos/portfolio/oilfield-engineering-archive-clip.mp4` (8 seconds, silent, 882 × 720), an excerpt of the owner's recent montage showing archival photographs of a Schlumberger vehicle and the Euphrates Dam. Label it as an archival photo montage, not period video footage; provide equivalent descriptive text, native playback controls, no autoplay, and lazy-load/preload none. It retains original Arabic captions. The full original also includes contemporary material unrelated to the oilfield career and unreviewed audio; do not embed or publish it. Both unchanged full originals are preserved in Drive/Pictures/Oilfield Engineering.
- Keep the detail page accessible, mobile-friendly and connected to the main career timeline with a clear return link. No separate homepage navigation square; preserve both approved homepage mockups.

### Technology / Projects — approved page direction (2026-12-24)

**Central message:** “Technology should give people their time back.” Mounir approved the four sections below. Keep them on the shared Technology & Projects page, available from both homepage styles. Use the professional and technology interview material and CV-derived career reference in [PORTFOLIO.md](../project-specific/PORTFOLIO.md) to prepare owner-reviewable case studies.

| Section | Scope and examples |
| --- | --- |
| Software Innovation | Programming, reusable tooling, systems integration, application performance improvement, solution architecture and technical project leadership. Use the owner-recalled application launch improvement as a candidate case study only; verify dates, metrics and scope before publication. |
| Business Automation | Telecom operational transformation, process improvement, reporting, audit and cost controls; emphasize practical outcomes and people’s time saved. No internal metrics, customer names, confidential screenshots or private artifacts. |
| Artificial Intelligence | Mounir's philosophy and practical AI-assisted learning, automation and analytics. Describe public-safe examples such as acquiring new reporting skills without showing employer data or implying endorsement. |
| My Digital Projects | Daily Hub, FreeSyrians.ca, Abir.ca and Mounir.ca. Distinguish development from launch; verify current availability, project role and publication permissions. Daily Hub previews must use synthetic/demo data only. |

Use compact case studies: problem, Mounir's role, approach, verified public-safe outcome and lesson. Use actual approved public project previews where appropriate, otherwise clearly labeled synthetic/illustrative visuals and text-led cards. Avoid generic stock-photo galleries. Final project preview selection, detailed claims and metrics still require review. The complete private CV and professional source records remain in Google Drive; a public-safe CV reference is available to Codex in [RESUME.md](../project-specific/RESUME.md), with public-safe interview summaries in [PORTFOLIO.md](../project-specific/PORTFOLIO.md). Do not commit the unsanitized CV. Historical credentials should not imply active certification.

### Meditation — The Journey Within: approved interactive practice tool

Owner approved 2026-12-24. Build an optional interactive practice tool using the Bodhi leaves image as a calm visual backdrop with readable controls and accessible contrast.

- Explain Mounir's personal Zen-inspired counting: 1-1 through 1-10, then 2-1 through 2-10, and so on. If attention wanders, notice it, estimate the remembered count and resume rather than requiring restart; present it as a personal practice.
- Customizable timer: suggested editable 20-minute default, start, pause/resume and reset. The recommendation is personal, not a clinical threshold.
- Optional breath count: advance inner count through ten and then the outer set; permit correction and continuation. Allow a session without interacting or following an imposed breath rhythm.
- Optional gentle silent breathing animation, independently disableable; respect reduced motion. No sound, forced breath holds or fixed breathing pace.
- Keyboard operation, meaningful labels, legible time/count, visible focus and responsive design; no account or collection of personal session data required.
- Test timer controls, nested transitions, count correction, animation/reduced motion, mobile/tablet/desktop. Keep the same tool shared by both homepage designs. This is a requirement, not a claim of completed implementation.

## 4. Asset plan and readiness

| Image category | Current verified state / next action |
| --- | --- |
| Homepage design mockups | Selected #2 Seneca variant and #3 split-photo reference verified in Drive and GitHub `assets/images/mockups/` with matching bytes. Both ready for Codex; build the two designs from these references. |
| Homepage portraits | Both approved genuine photos verified in Drive and GitHub with matching SHA hashes. Their actual format is WebP (original extension misleadingly `.jpg`); repository paths standardized to `assets/images/portraits/portrait-professional.webp` and `assets/images/portraits/portrait-personal.webp` without changing image bytes. Original Drive copies preserved. |
| Cycling | All nine distinct images (01–09) verified on main in `assets/images/cycling/`; exclude duplicate photo 11; no reupload. |
| Meditation | Owner-selected `assets/images/meditation/meditation-nature-bodhi-tree-leaves.png` verified in Drive and GitHub with matching bytes. Other nature references remain in Drive unless separately approved. |
| Professional Journey | Reuse `assets/images/portraits/portrait-professional.webp` with a visual career timeline; no duplicate photo needed. Owner approved 2026-12-24. |
| Oilfield Engineering | Owner-supplied authentic photo and silent 8-second archival photo montage excerpt ready for Codex; use the image and optional clip as specified in Section 3. Both full originals preserved in Drive/Pictures/Oilfield Engineering. |
| Leadership | Owner approved conceptual visual direction 2026-12-24. Generated illustration selected for that direction: `assets/images/portfolio/leadership-shared-journey.webp`, optimized from the original PNG kept in Drive/Pictures/Leadership. A group walking forward together toward sunrise symbolizes guidance, cooperation and growth. Do not present it as a real workplace image or identify the people as Mounir or his team. |
| Technology / Projects | Reviewed the CV and portfolio. Draft visual direction: real approved public-site previews, safe synthetic demonstrations and simple project cards; no confidential workplace screenshots. Confirm candidate projects and individual visuals before publication. |
| Community | Owner approved three December 2026 Syrian celebration photos on 2026-12-24. Use `assets/images/community/community-celebration-gathering.webp` (DSC_7821) as the main Community visual, `community-celebration-unity.webp` (DSC_7882) and `community-celebration-stage.webp` (DSC_7886) in the gallery/detail content, all under the same folder. Original files stay in 2026_Event Pictures. Use descriptive captions/alt text, avoid identifying or tagging attendees, and use the same gallery in both homepage styles. Build the gallery as an extensible collection; Mounir can approve and add more photos later, including one showing his personal involvement. Do not require those extra photos to launch the preview. |

**Asset rules:** Preserve original high-resolution photos in Google Drive; commit only approved optimized website copies to GitHub. Optimize the nine cycling source assets (about 36 MB total) and other large media as part of implementation. Use crisp responsive crops/variants and WebP/AVIF with fallback where appropriate, preserving identity and approved composition. Avoid upscaling poor originals; flag needed replacements or AI enhancement for approval. Verify display on mobile/tablet/desktop and high-density screens. Do not overwrite/delete originals, use generated mockup portraits as actual photos, or publish unrelated/private photos. No cleanup of unused originals without explicit approval.

**Transfer readiness:** Five-photo automated on-demand transfer tested on an isolated historical-base branch (PR #10 documentation merged). All upload SHA hashes matched originals; three independent readbacks succeeded, two large 9.52 and 12.06 MB files had readback transport limits but their committed paths were verified. Never merge the test branch `test/drive-batch-transfer-2026-12-24` into main. The exact reusable method is in [TECHNICAL_SETUP.md](TECHNICAL_SETUP.md), not repeated here. No scheduled synchronization established. The Google Drive source-location reference is consolidated inside the owner's private `Mounir.ca/01 - notes/Mounir.ca — Project Structure & Links` document; see [ABOUT.md](ABOUT.md) for repository navigation.

## 5. Source of truth and release readiness

- GitHub is a public repository and the single website source of truth: repository code, approved content, optimized assets and project plan. Drive holds original photos, the full private interview archive, private reference materials and independent backups; do not recreate the deleted Drive SRC snapshot or competing editable source.
- GitHub Pages/custom domain deployment is intended, not independently verified. Namespro confirmed GitHub-related routing records; actual DNS/root/www/HTTPS and build/deployment still require verification. No DNS changes authorized; technical facts live in [TECHNICAL_SETUP.md](TECHNICAL_SETUP.md).
- GitHub-to-Drive daily mirror was prepared in draft PR #1 but is not operational. Google authorization, Actions secret and folder variable, merge and successful verification needed; see technical reference.
- Repository instructions, selected mockups, approved assets and public-safe résumé/portfolio references are ready for full Codex implementation on a reviewable feature branch. Main was checked on 2026-12-24: `src/` contains only its placeholder README; no website build configuration or app source is present on main. Codex should choose a suitable framework/build setup, implement the full approved scope and test a non-public preview. Do not wait for optional Technology previews or extra Community photos; use public-safe placeholders where necessary. Public release remains subject to owner approval and technical checks.
- Public launch requires owner review of the real working designs, portrait/remaining image permissions, final first-person About/leadership claims, public contact information, verified career/public project facts, privacy notice, responsive/accessibility and deployment checks. Never publish unapproved personal or confidential source records.

## 6. Current priorities and ownership

Maintain this as one concise project-level plan, with one accountable owner per action. Codex records only actual development state and immediate next development action in `CODEX_PROGRESS.md`. Resolve issues promptly; do not create a second technical progress log here.

| Priority | Owner | Next action / state |
| --- | --- | --- |
| High | ChatGPT | Both homepage mockups, real portraits, cycling and meditation images ready. Professional Journey / Leadership visual direction completed; owner approved an oilfield engineering detail page and supplied the historical photo and video; optimized assets are ready, final captions and public preview require review. Community's three approved images are ready; additional owner-approved pictures may be added later. Finalize approved Technology / Projects preview selection. |
| High | Codex | Inspect current branches and main, then establish the framework/build/CI and build a non-public reviewable preview on a feature branch. Implement BOTH homepage styles and switch, using live text for Seneca quote and shared internal pages. Test style switching and responsive/accessibility. |
| High | Mounir | Compare working homepage designs, confirm final default and public copy/asset permissions. Confirm missing facts and approved contact details when requested, one decision at a time. |
| Medium | ChatGPT | Finalize the Technology / Projects visuals and case-study content one at a time with Mounir’s approval; verify public-safe facts from authorized sources. |
| Medium | Codex | Build shared pages, approved meditation tool and privacy route; optimize website asset loading, verify tests and accessibility. |
| Medium | ChatGPT | Coordinate with Codex to verify GitHub Pages live build, DNS/root/www/HTTPS before release. |
| High | ChatGPT | Coordinate any required owner authorization to complete backup setup and verify successful backup; not operational yet. |

Codex works through feature branches and PRs, with owner approval before merge or release. See `AGENTS.md` for working rules. No changes to unrelated repositories, DNS, credentials or public deployment without authorization.

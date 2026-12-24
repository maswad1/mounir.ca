> **Maintained by:** ChatGPT  
> **Update when:** When content/design requirements change  
> **Last reviewed:** 2026-12-24 (selected gallery assets verified; privacy and meditation tool requirements recorded)

# Mounir.ca — Project Content

## Homepage design references and Seneca quotation

- Use the two selected visual references: **Mockup 02 — Elegant Hero Light** (Professional, provisional default) and **Mockup 04 — Full Background Overlay** (Personal/photographic alternative).
- Preserve the approved visual composition, authentic portrait/photo assets, and overall aesthetic. The mockups are **visual references**, not images to use as an entire finished webpage.
- Render all homepage wording, including the Seneca quotation, as **real selectable HTML text styled with CSS**, not text baked into the mockup image.
- Quotation: “It is not that we have a short time to live, but that we waste a lot of it.” — Seneca.
- Make the quotation easy to read: suitable font size, line spacing, strong text/background contrast, and, where needed, a subtle gradient or overlay behind text without obscuring the portrait.
- Ensure responsive placement and readability on mobile, tablet, and desktop. Avoid text overlapping the face, important imagery, navigation, or the Professional/Personal switch.
- Both homepage designs must retain the same internal pages and content, with a clear reversible Professional/Personal switch.
- Keep the original reference mockup images unchanged. Final typography and positioning should be assessed on the live website.

## Image quality and optimization

- Use the highest-resolution authentic source photographs available for the portrait, cycling, meditation, and other website imagery. Prefer originals over enlarged mockup screenshots.
- Prepare crisp, properly cropped images for both selected homepage designs and internal pages; preserve the subject's identity, natural appearance, and approved composition.
- Generate appropriately sized responsive image variants and modern web formats (such as WebP/AVIF with fallback where needed), balancing visual sharpness with fast loading.
- Avoid stretching low-resolution files. Upscaling alone cannot restore missing detail; flag assets that require a better original or owner approval before AI enhancement.
- Check image quality and loading on mobile, tablet, desktop, and high-density screens. Preserve untouched originals in Google Drive and commit approved optimized website assets to GitHub.

## Publication readiness
- Confirm the authentic portrait and photo selections before public deployment; illustrative mockup faces must not be mistaken for the owner.
- Obtain approval of final homepage mockup #2 and #4 layouts, public contact channel, and first-person About copy.
- Use placeholder copy and images during Codex scaffolding rather than guessing facts or publishing private Drive materials.

## Approved portrait selections — 2026-12-23
- Owner approved the recent grey-suit/purple-tie portrait as the professional homepage portrait and the seated white-shirt/dark-vest photograph as the personal homepage alternative.
- Name the selected website images consistently (e.g. `portrait-professional.webp` and `portrait-personal.webp`), with the source originals preserved. Do not overwrite or delete any existing photos.
- Owner wants the Drive assets collection and GitHub website assets to align as selected photos are approved. Review and brainstorm from originals first; only later, with explicit approval, clean out unused assets. No cleanup is authorized now.
- **Asset transfer:** the two descriptively named portrait candidates were located in the Drive originals folder. Their exact GitHub paths and bytes have not been verified; do not claim their transfer is complete. Codex must use actual approved image bytes rather than mockup-generated faces.

## Cycling and meditation gallery selections — 2026-12-24

- Cycling: use all nine distinct selected photographs (01–09) verified on main in `src/assets/images/cycling/`. Exclude the duplicate photo 11. Preserve descriptive filenames and avoid presenting numeric file ordering as gallery content.
- Meditation: the approved nature image is `src/assets/images/meditation/meditation-nature-bodhi-tree-leaves.png`; use it as the chosen meditation visual, preserving original proportions and accessible text treatment. Other reference nature images remain in Drive unless separately approved.
- Keep original photos in Drive and optimize approved copies for the site; do not publish unrelated personal photographs.

## Meditation — The Journey Within: interactive practice tool

**Owner approved 2026-12-24.** Build an optional, interactive breath-counting and meditation timer on the Meditation/Personal Growth page. Use the approved Bodhi leaves visual as a calm visual backdrop, preserving readable controls and accessible contrast.

- Explain Mounir's personal Zen-inspired practice using nested breath counts: 1-1 through 1-10, then 2-1 through 2-10, and so on. If attention wanders, notice it, choose the most plausible remembered count, and resume instead of requiring a restart. Present this as Mounir's personal practice, not mandatory guidance.
- Include a customizable meditation timer with start, pause/resume and reset controls. Use 20 minutes as the editable suggested default, consistent with Mounir's personal recommendation, not a clinical threshold.
- Provide an optional breath-counting control that advances the inner count through ten and then the outer set; allow the practitioner to adjust their remembered count and continue. The visitor may also meditate without interacting or following an externally imposed breathing rhythm.
- Include an optional gentle, silent breathing animation; make it independently disableable, respect reduced-motion settings, and do not require sound, breath holds or a fixed breathing pace.
- Ensure keyboard operation, meaningful labels, legible time/count display, responsive layout and accessible focus states. The session should work without requiring account creation or storing personal data.
- Test timer, pause/resume, reset, nested count transitions, count correction, optional animation, reduced motion, and mobile/tablet/desktop layouts. Keep the tool and its copy in the same shared Meditation page for both homepage designs.
- This is a **Codex implementation requirement**, not a claim that the feature is already built. Final public copy and release remain subject to owner review.

## Privacy

- Include a dedicated `/privacy` route, accessible through the shared site navigation/footer in both homepage styles.
- Draft the privacy notice against the actual site implementation and approved contact details; do not invent analytics, tracking, cookies, retention, or sharing practices. Obtain owner review before public launch.

# Mounir.ca — Codex progress

> **Maintained by** Codex · Refreshed 2026-12-25 · [PR #31](https://github.com/maswad1/mounir.ca/pull/31) · `feature/portfolio`
> Replace this snapshot after meaningful implementation work or a changed blocker.

## Current state
- Both homepage styles and 11 shared interior routes are implemented. Professional is the provisional default. Copy is for review. Daily Hub uses fictional data, and FreeSyrians.ca and Abir.ca have no live previews yet.
- Node 24 · `npm ci`, `npm run build`, `npm run preview` (port 3000). Only `dist/` is for Pages. The PR workflow runs checks without deploying. No merge, deployment or DNS change.

## Verified checks
- Built all 12 routes. Checked internal links, CNAME, asset exclusions, responsive images and local video playback. Chromium and axe checks covered both styles at 390, 768 and 1440 px, keyboard controls, preference persistence, navigation, search, both galleries, timer, count correction and reduced motion. Checked layout overflow across all routes from 320 to 1440 px. Run `npm test` with Chromium installed.

## Immediate next action
- Mounir to compare the two styles and confirm public contact, copy, project details, images and privacy before merge. Network policy blocked live LinkedIn and apex/www checks. Keep `LINKEDIN_VERIFIED` unset until the profile is verified and approved. Verify GitHub Pages build source, domain routing and HTTPS before release. The Drive backup remains unverified.

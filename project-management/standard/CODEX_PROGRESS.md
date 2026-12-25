# Mounir.ca — Codex progress

> **Maintained by** Codex · Refreshed 2026-12-25 · `feature/portfolio` from `082235e`
> Replace this snapshot after meaningful implementation work or a changed blocker.

## Current state
- Both homepage styles and 11 shared interior routes are implemented. Professional is the default. The preview uses public-safe draft copy, approved media, original decorative illustrations and a fictional Daily Hub example.
- Node 24 · `npm ci`, `npm run build`, `npm run preview`. Only `dist/` is for Pages. The PR workflow runs checks without deploying. No merge, deployment or DNS change.

## Verified checks
- The build generated 12 static routes. Checked internal links, asset exclusions, both styles and preference persistence in Chromium at 390, 768 and 1440 px. Full regression run in progress.

## Immediate next action
- Finish the regression run and submit for owner review. The network policy blocked live LinkedIn and apex/www HTTPS checks. No public contact channel is confirmed. Keep `LINKEDIN_VERIFIED` unset until the CV-listed profile is verified and approved. Confirm Pages configuration before any release.

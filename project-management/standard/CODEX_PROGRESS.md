# Mounir.ca — Codex progress

> **Maintained by** Codex · 2026-12-25 · [PR #31](https://github.com/maswad1/mounir.ca/pull/31) · `feature/portfolio`
> Replace this checkpoint at each milestone, before pausing or handing off, and when a blocker changes.

## Current state
- Review checkpoint. Both homepage styles and 11 shared interior pages are complete for review. Professional is the provisional default. Daily Hub uses fictional data. FreeSyrians.ca and Abir.ca previews remain pending. No implementation edits in progress, merge, deployment or DNS changes.
- Recover from `feature/portfolio` on GitHub. With Node 24, run `npm ci`, `npm run build` and `npm run preview` (port 3000). Only `dist/` is for Pages.
- With Chromium and `zip` installed, `npm run review` after the build recreates the portable review ZIP, deployment ZIP and 17 screenshots in ignored `review-output/`. Review files stay outside the public repository and site.

## Verified checks
- All 10 Playwright tests passed locally and in [GitHub Actions](https://github.com/maswad1/mounir.ca/actions/runs/51857083637) at `d169b07`. Coverage includes axe, layouts, keyboard and storage, galleries, navigation, search, timer, counting and reduced motion. Checked video playback and all 12 routes. Regenerated ZIP contents matched the original review and deployment packages.

## Immediate next action
- Await Mounir’s review of the two designs, contact channel, copy, project details, images and privacy. Keep PR #31 open. Network policy blocked live LinkedIn and apex/www checks. Leave `LINKEDIN_VERIFIED` unset pending verification and approval. Confirm Pages source, routing and HTTPS before release. Drive backup remains unverified.

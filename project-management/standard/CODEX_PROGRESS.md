# Mounir.ca — Codex progress

> **Maintained by** Codex · 2026-12-26 · [PR #31](https://github.com/maswad1/mounir.ca/pull/31) · `feature/portfolio`
> Replace this checkpoint at each milestone, before pausing or handing off, and when a blocker changes.

## Current state
- Mounir approved merging PR #31 and publishing through GitHub Pages, with Professional as the default and unverified contact links disabled. The manual Pages workflow builds, checks and uploads only `dist/` from `main`. PR #31 is open and the portfolio has yet to deploy.
- Recover from `feature/portfolio` on GitHub. With Node 24, run `npm ci`, `npm run build` and `npm run preview` (port 3000). Only `dist/` is for Pages.
- With Chromium and `zip` installed, `npm run review` after the build recreates the portable review ZIP, deployment ZIP and 17 screenshots in ignored `review-output/`. The workspace archive `Mounir.ca-PR31-review-archive.zip` contains both packages, screenshots, test results and a checksum manifest. Generated review files stay outside the public repository and site.

## Verified checks
- All 10 Playwright tests passed locally and in [GitHub Actions](https://github.com/maswad1/mounir.ca/actions/runs/51857083637) at `d169b07`. Coverage includes axe, layouts, keyboard and storage, galleries, navigation, search, timer, counting and reduced motion. Checked video playback and all 12 routes. GitHub Actions also passed at the review checkpoint [1905b63](https://github.com/maswad1/mounir.ca/actions/runs/51858065543). A fresh GitHub clone at that commit installed from the lockfile, built all 12 routes and regenerated both ZIPs and all 17 screenshots. Every ZIP member matched the saved packages byte for byte. The production build passed local checks for 12 pages, the Professional default, contact links and exclusion of project files.

## Immediate next action
- The Pages settings API returned HTTP 403 on the source change. The repository owner needs to select **GitHub Actions** under **Settings → Pages → Build and deployment → Source**, and enable **Enforce HTTPS**. The current source is the root of `main`, which would expose project files if the portfolio were merged as configured.
- After confirming those settings and green PR checks, merge PR #31 and dispatch the Pages workflow from `main`. Confirm DNS resolution, HTTPS redirects and live routes in the deployment run. The Cloud network returned HTTP 403 for direct apex and www HTTPS checks.

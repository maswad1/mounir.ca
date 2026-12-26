# Mounir.ca — Codex progress

> **Maintained by** Codex · 2026-12-26
> Replace this checkpoint at each milestone, before pausing or handing off, and when a blocker changes.

## Current state
- [Mounir.ca](https://mounir.ca/) defaults to Personal for visitors without a valid saved choice. Professional remains selectable. Both saved choices continue to use the existing `homepage-style` key.
- [PR #36](https://github.com/maswad1/mounir.ca/pull/36) merged as `f200d89`. [GitHub Pages published that revision](https://github.com/maswad1/mounir.ca/actions/runs/51971141994). Unverified contact links are disabled, and Pages publishes only the generated `dist/` package.
- Recover from `main` on GitHub. With Node 24, run `npm ci`, `npm run build` and `npm run preview`. With Chromium and `zip` installed, `npm run review` regenerates the review packages and screenshots.

## Verified checks
- All 11 Playwright tests passed locally, in PR CI and in the deployment run. Tests cover both saved choices, first visits, cleared or blocked storage, and keyboard switching at mobile, tablet and desktop widths.
- The live deployment check confirmed the Personal default and Professional option, reached all 12 routes, verified exclusion of the tested project documents and confirmed DNS and HTTPS redirects to `https://mounir.ca/`.

## Immediate next action
- For the next approved release, run **Deploy portfolio to GitHub Pages** from `main` and check the live verification step. Leave unverified contact links disabled until separately confirmed.

# Mounir.ca — Codex progress

> **Maintained by** Codex · 2026-12-26
> Replace this checkpoint at each milestone, before pausing or handing off, and when a blocker changes.

## Current state
- The portfolio is live at [mounir.ca](https://mounir.ca/). [PR #31](https://github.com/maswad1/mounir.ca/pull/31) merged as `30c5b8c` and [GitHub Pages published that commit](https://github.com/maswad1/mounir.ca/actions/runs/51967401231) on December 26, 2026.
- The live release still defaults to Professional. The approved Personal default is implemented on `feature/personal-homepage-default`, with Professional still selectable and existing `homepage-style` values preserved. Release checks are in progress. Unverified contact links are disabled. Pages publishes only the generated `dist/` package, with project documents, development files and review artifacts excluded.
- Recover from `main` on GitHub. With Node 24, run `npm ci`, `npm run build` and `npm run preview`. With Chromium and `zip` installed, `npm run review` regenerates the review packages and screenshots.

## Verified checks
- The release build passed all 10 Playwright tests and the production content checks. The live check reached all 12 routes, confirmed the Professional default and Personal switch, and verified that the tested project document URLs returned HTTP 404.
- Both hostnames resolved to GitHub Pages addresses. HTTP requests to the apex and www, and HTTPS requests to www, redirected to `https://mounir.ca/`. GitHub reports HTTPS enforcement enabled and the certificate approved.

## Immediate next action
- Complete the homepage preference tests, merge the approved change, then run **Deploy portfolio to GitHub Pages** from `main` and verify the live Personal default. Leave unverified contact links disabled until separately confirmed.

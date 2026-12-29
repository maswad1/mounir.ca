# Codex internal workspace

Use this directory for Codex-specific operational helpers and review artifacts that are safe to track. Keep secrets, private data and transient/generated bulk material out of Git; ignore or store the latter privately. The root AGENTS.md governs this directory. Do not move shared tests, application source, approved assets, project management documents, or framework-required files here. The rolling CODEX_PROGRESS.md stays in project-management/standard/. Do not include this directory in the public build output.

`review.mjs` is the internal review-package generator, moved from `scripts/review.mjs`. From the repository root, run `npm ci`, `npm run build`, then `npm run review` with Chromium and `zip` installed. It uses the shared root Playwright configuration (including `CHROMIUM_PATH` when set) and writes ignored `codex/review-output/portfolio-*/` folders containing responsive screenshots, an extracted offline review copy, `Mounir.ca-review.zip` and `Mounir.ca-dist.zip`. The latter contains the built deployment artifact; generating it does not deploy anything.

The build copies an explicit set of website files into `dist/`; it never copies this directory. Shared tests and the Pages release checks enforce that exclusion. The legacy root `review-output/` remains ignored for older local runs; new runs write here.

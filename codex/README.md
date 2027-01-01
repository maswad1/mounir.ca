# Codex workspace

Root `AGENTS.md` governs this directory. Keep website source in `codex/src/`, approved media in `myfolders/assets/`, shared application tests in `codex/tests/`, and the rolling handoff in `myfolders/project-management/standard/CODEX_PROGRESS.md`. Never commit secrets, private records or generated output.

## Layout

- `src/`: website components, pages, styles and code, relocated from the former root source directory without duplication; approved media stay at repository-root `myfolders/assets/`.
- `tests/`: all shared automated application tests, relocated intact from the former root test directory.
- `tooling/`: the single npm package (`package.json` and unchanged lockfile), build script, Playwright configuration and review generator.
- `deployment/CNAME`: build input for the unchanged public `CNAME` file (`mounir.ca`); no domain or hosting settings change.
- `output/` (ignored): `dist/` is the complete Pages artifact; `test-results/` is Playwright output; `review/portfolio-*/` contains 17 responsive screenshots, an offline `Mounir.ca/` copy, `Mounir.ca-review.zip` and `Mounir.ca-dist.zip`. Package generation does not deploy anything.

Only `AGENTS.md` and `.gitignore` remain as tracked loose root files. `.github/` stays at root because GitHub discovers workflows there. There are no additional root-file exceptions or convenience wrappers.

## Clean-clone commands

With Node 24 and npm installed, run these from the repository root:

```sh
npm --prefix codex/tooling ci
npm --prefix codex/tooling run build
npm --prefix codex/tooling exec -- playwright install --with-deps chromium
npm --prefix codex/tooling test
npm --prefix codex/tooling run review
npm --prefix codex/tooling run preview
```

The preview serves `codex/output/dist/` on port 3000. The review generator also needs `zip`. On this Cloud computer, installed `/usr/bin/chromium` is detected automatically; `CHROMIUM_PATH` can select another executable. If npm's default cache is unavailable, add `--cache /workspace/npm-cache` to the install command. No root `node_modules/` or package manifest is needed. Commands can also run inside `codex/tooling/` without the `--prefix` option. Browser installation from that directory is `npx playwright install --with-deps chromium`.

The build and review scripts resolve the repository from their own location. Playwright resolves test discovery, results and its preview-server working directory from its configuration. Shared tests use Node's `createRequire` against the tooling package to resolve test dependencies, and use `.mjs` to declare ESM without a root manifest. The server-side icon reader resolves the tooling dependency by file URL; no browser source or published URLs change.

Both workflows run npm commands in `codex/tooling/` and cache against `codex/tooling/package-lock.json`. CI also regenerates review packages. Pages uploads only `codex/output/dist/` (its contents are the artifact root, including `CNAME`), never either surrounding `codex/` or `myfolders/` directory. Legacy singular owner paths remain in the privacy denylists. Build copies are explicit; artifact tests and release checks exclude source, tooling and administrative materials. Existing root `dist/`, test reports and review output remain ignored for older local runs; new output stays here. Merge and deployment require the owner's explicit approval of the tested revision.

# Road to v1.0

This page explains how FlaUI for Python gets from where it is today to a **stable `v1.0.0`** on PyPI, how you can help by testing **beta releases**, and how the documentation is **versioned** so the docs you read always match the package you installed.

For the feature-level checklist see the [Roadmap](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/roadmap/index.md>); this page is about *releasing*.

## Why a fresh 1.0

The last published release on PyPI is several years old and was a **thin, experimental layer**. The current codebase is effectively a ground-up rewrite: Pydantic-backed models, a 1:1 FlaUI surface (elements, patterns, events, capturing), UIA2/UIA3 facades, and a typed, Pythonic API. Because of that, **0.x and 1.x are not API-compatible** — see the [Upgrade guide](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/upgrade-guide/index.md>) before migrating.

## Release stages

```
graph LR
  A[Complete Phase 0 + Phase 6] --> B[Beta releases on PyPI]
  B --> C[Community soak & feedback]
  C --> D[Stable v1.0.0]
  D --> E[stable docs alias]
```

1. **Finish the intended scope** — close out [Phase 0 — Stabilize](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/roadmap/index.md#in-progress>) (green CI + coverage gate) and the [Phase 6 enhancers](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/roadmap/index.md#in-progress>) (context managers, collections, `expect()`, `py.typed` + `ty`).
2. **Publish betas to PyPI** — cut `1.0.0bN` pre-releases so users can try the new API on real apps without it becoming the default `pip install`.
3. **Soak & gather feedback** — triage issues against the [v1.0 milestones](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/roadmap/index.md#status-at-a-glance>); iterate on betas as needed.
4. **Promote to stable `v1.0.0`** — once the betas are clean, publish the stable release and make `stable` the default documentation version.

## Testing a beta release

Pre-releases are **not** installed by default. Opt in explicitly:

```
uv pip install --prerelease=allow flaui-uiautomation-wrapper
```

```
pip install --pre --upgrade flaui-uiautomation-wrapper
```

Pin an exact beta when you want reproducibility:

```
pip install flaui-uiautomation-wrapper==1.0.0b1
```

Please report anything surprising on the [issue tracker](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/issues>) — beta feedback is the whole point of this stage.

## How releases are automated

Releases are **tag-driven**, which sidesteps the protected-`master` problem (no workflow needs to push commits to `master`):

PyPI publishing runs entirely on **GitHub Actions** with [Trusted Publishing](<https://docs.pypi.org/trusted-publishers/>): the workflow authenticates to PyPI through GitHub's OIDC token, so no API token is stored in the repository, and every upload carries [PEP 740 attestations](<https://docs.pypi.org/attestations/>). PyPI shows them as **provenance** on each file. `publish-pypi.yml` is the single PyPI publish path (it builds the package at a tag and uploads it); `publish-testpypi.yml` handles pull-request dev builds.

| Event | What happens | Where |
| --- | --- | --- |
| **Pull request** | A dev build `1.0.0.dev<run_id>` is published to **TestPyPI** so reviewers can install the candidate. | `.github/workflows/publish-testpypi.yml` |
| **Merge to `master`** | The `release-beta` workflow mints the next `1.0.0bN`, publishes a GitHub **pre-release** with notes drafted by [release-drafter](<https://github.com/release-drafter/release-drafter>), pushes tag `v1.0.0bN`, then starts `publish-pypi.yml` to build and upload to **PyPI**. PyPI auto-classifies it as a pre-release (only `--pre` installs it). | `release-beta.yml` → `publish-pypi.yml` |
| **Stable release (manual)** | You run the **Draft stable release** workflow (Actions → Run workflow → type the version, e.g. `1.0.0`). It creates a **draft** release — *no tag yet*. You review and click **Publish**, which creates tag `v1.0.0` and emits a `release: published` event. | `.github/workflows/release-stable.yml` |
| **Publishing the stable draft** | The `release: published` event runs `publish-pypi.yml`, which ships the **stable** release to PyPI. | `release-stable.yml` → `publish-pypi.yml` |
| **Manual backfill** | Run `publish-pypi.yml` directly (Actions → Run workflow → enter an existing tag, e.g. `v1.0.0b1`) to build and publish a tag that was created on GitHub but never reached PyPI. | `.github/workflows/publish-pypi.yml` |

Betas are minted and published automatically on merge; the **stable** release is the one human checkpoint — nothing stable reaches PyPI until you publish the reviewed draft from GitHub Releases. Uploads use `skip-existing`, so re-runs are idempotent.

Each GitHub release links back to its PyPI version and the docs site (see `.github/release-drafter.yml`).

> [!NOTE]
>
> **Why the beta flow starts publish explicitly**
>
> The beta pre-release is published with `GITHUB_TOKEN`, and GitHub does **not** trigger a downstream `release`/tag workflow from `GITHUB_TOKEN` actions (a recursion guard). So `release-beta.yml` starts `publish-pypi.yml` with `workflow_dispatch` (exempt from that guard) rather than relying on its `release: published` trigger. It has to be a separate run: when `publish-pypi.yml` is called as a reusable workflow, the attestations name `release-beta.yml` and PyPI rejects the upload. The stable flow is published by a human, so its `release: published` event fires normally.

> [!NOTE]
>
> **Enabling / disabling the automation**
>
> - **PyPI / TestPyPI**: gated on the trusted publishers registered for this repository (project → Settings → Publishing on pypi.org and test.pypi.org):
>
>   | Index | Workflow | Environment |
>   | --- | --- | --- |
>   | PyPI | `publish-pypi.yml` | `pypi` |
>   | TestPyPI | `publish-testpypi.yml` | `testpypi` |
>
>   Betas, stable releases and backfills all upload from a `publish-pypi.yml` run, so PyPI needs only that one entry.
> - **Betas**: set the repository variable `ENABLE_BETA_RELEASES` to `true` (Settings → Secrets and variables → Actions → Variables).

## Changelog page

The [Changelog](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/changelog/index.md>) is generated at **docs build time** by `scripts/build_changelog.py`, which fetches published GitHub Releases (betas and stable) and renders their notes into a single page. It is gitignored and refreshes on every docs build, so it always matches GitHub Releases without manual upkeep. The fetch is build-safe: if the GitHub API is unreachable (offline local builds, rate limits) a small fallback page is written instead so the strict build never fails.

## Documentation versioning

The docs site is **versioned** so that each release has its own snapshot. Versioning uses [mike](<https://github.com/squidfunk/mike>) (Zensical's fork) and is enabled in `zensical.toml`:

```
[project.extra.version]
provider = "mike"
alias = true
```

Versions are published as subdirectories of the site, with two moving aliases:

| Alias | Points at | URL |
| --- | --- | --- |
| `latest` | docs built from `master` (in-development, version `dev`) | `…/latest/` |
| `stable` | the most recent stable release (version `MAJOR.MINOR`) | `…/stable/` |

Until the first stable release ships, **`latest` is the default** landing version. The first stable release sets `stable` as the default so first-time visitors see released docs.

### Maintainer workflow

> [!NOTE]
>
> **mike installs from GitHub, not PyPI**
>
> ```
> pip install git+https://github.com/squidfunk/mike.git
> ```

Build the static site, then deploy it under a version + alias (run from the repo root):

```
# Build the current docs
uv run python scripts/extract_versions.py
uv run zensical build -f zensical.toml

# Deploy in-development docs as the `latest` alias
mike deploy --push --update-aliases dev latest

# On a release, deploy the version and move the `stable` alias
mike deploy --push --update-aliases 1.0.0 stable

# At v1.0.0, make `stable` the landing version
mike set-default --push stable
```

Each `mike deploy` commits to the `gh-pages` branch; `--push` publishes immediately.

### Automated deployment (CI)

The GitHub Actions workflow [`docs.yml`](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/blob/master/.github/workflows/docs.yml>) is the **only** thing that publishes the docs. It runs the strict build, then `mike deploy --push` to the `gh-pages` branch as `github-actions[bot]`:

| Trigger | Published version | Alias | Default? |
| --- | --- | --- | --- |
| Push to `master` | `dev` | `latest` | `latest`, only if no default exists yet |
| Stable release published (`vX.Y.Z`) | `X.Y` | `stable` | yes (`mike set-default stable`) |
| Prerelease published (`vX.Y.ZbN`) | skipped | – | – |
| Manual run (`workflow_dispatch`) | input | input | optional |

Betas are tagged on every merge to `master`, so they never get a docs version of their own; `dev` already tracks `master`. Use the manual run to backfill an older version: pick the tag in "Use workflow from", then enter the version and alias.

Runs are serialised by a `concurrency` group so two runs never push `gh-pages` at once. mike only touches version directories, `versions.json` and the root `index.html` redirect, so root-level files such as `llms.txt`, `llms-full.txt` and a future `CNAME` survive deploys.

> [!WARNING]
>
> **One-time manual step (maintainer)**
>
> After the first run creates the `gh-pages` branch, go to **Settings → Pages → Build and deployment → Source** and choose **Deploy from a branch** → `gh-pages` / `/ (root)`. Until you do, GitHub keeps serving the previous "GitHub Actions" artifact and the versioned site is not live.

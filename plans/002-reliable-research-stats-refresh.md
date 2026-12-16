# Plan 002: Make research-stats refresh reliable and automatic

> **Executor instructions**: Follow this plan step by step. Run every
> verification command and confirm the expected result before moving to the
> next step. If anything in the "STOP conditions" section occurs, stop and
> report — do not improvise. When done, update the status row for this plan
> in `plans/README.md` — unless a reviewer dispatched you and told you they
> maintain the index.
>
> **Drift check (run first)**: `git diff --stat e5c48d0..HEAD -- .github/workflows/research-stats.yml scripts/update_research_stats.py hooks/research_stats.py data/research-stats.json tests/test_site.py .github/dependabot.yml`
> If any in-scope file changed since this plan was written, compare the
> excerpts below to the live code before proceeding.

## Status

- **Priority**: P1
- **Effort**: M
- **Risk**: MED
- **Depends on**: none
- **Category**: correctness
- **Planned at**: commit `e5c48d0`, 2026-12-16

## Why this matters

The monthly OpenAlex refresh writes public research metrics that are rendered
into the site. The updater currently trusts the response shape, has no direct
tests, and the workflow creates its pull request with `GITHUB_TOKEN`. GitHub
places pull-request workflows created with that token in an approval-required
state, so the required `build` check is not automatic. This plan validates the
data, makes repeated monthly runs safe, and uses an installed GitHub App token
so the pull request checks can start automatically.

The `updated` field is displayed as an “as of” date and is refreshed monthly.
Keep that meaning: a new monthly snapshot and review is intentional even if
the numeric metrics have not changed.

## Current state

- `scripts/update_research_stats.py` fetches OpenAlex fields and writes the
  JSON file. It currently sets `updated` to today's UTC date and copies
  `cited_by_count`, `summary_stats.h_index`, `summary_stats.i10_index`, and
  `works_count` without validating their types or values.

  ```python
  "updated": datetime.now(UTC).date().isoformat(),
  "citations": author["cited_by_count"],
  "h_index": author["summary_stats"]["h_index"],
  "i10_index": author["summary_stats"]["i10_index"],
  "works": author["works_count"],
  ```

- `hooks/research_stats.py` reads that JSON and inserts its values into the
  generated site. The current test in `tests/test_site.py` checks only that
  the citation value appears.
- `.github/workflows/research-stats.yml` runs monthly and on
  `workflow_dispatch`, compares the full JSON, pushes
  `chore/research-stats-YYYY-MM`, and calls `gh pr create` with
  `${{ github.token }}`.

  ```yaml
  permissions:
    contents: write
    pull-requests: write
  ```

  ```yaml
  GH_TOKEN: ${{ github.token }}
  ```

- `.github/workflows/pages.yml` runs on `pull_request` and has a `build` job.
  `AGENTS.md` records that the `build` check is required for merging.
- GitHub documents that pull-request workflows created with `GITHUB_TOKEN`
  require approval. To run them automatically, use a GitHub App installation
  token or a personal access token. Prefer the GitHub App token, scoped to
  repository contents and pull-request write permissions:
  <https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow>

## Commands you will need

| Purpose | Command | Expected on success |
|---------|---------|---------------------|
| Focused tests | `uv run --frozen pytest tests/test_site.py` | All tests pass |
| Workflow lint | `uv run --frozen pre-commit run actionlint --files .github/workflows/research-stats.yml` | Exit 0 |
| Strict build | `NO_MKDOCS_2_WARNING=1 uv run --frozen mkdocs build --strict` | Exit 0 |
| Repository gate | `uv run --frozen pre-commit run --all-files` | All hooks pass |

## Scope

**In scope**:

- `.github/workflows/research-stats.yml`
- `scripts/update_research_stats.py`
- `hooks/research_stats.py` only if a small schema boundary is needed there
- `tests/test_site.py`
- `data/research-stats.json` only if the schema must be clarified; do not
  invent or alter the published metric values

**Out of scope**:

- Manual changes to GitHub repository settings or secret values.
- Adding a personal access token or storing any credential in the repository.
- Changing the monthly schedule, data source, public metrics, or site layout.
- Changing the Pages deployment workflow.
- Pushing branches, opening a live PR, or dispatching the workflow during
  implementation.

## Git workflow

- Work on a dedicated branch/worktree, never directly on `master`.
- Follow the repository's configured branch prefix.
- Do not push or open a pull request unless the operator explicitly asks.

## Prerequisites for automatic checks

Before implementing the workflow token change, the repository owner must have
an installed GitHub App with access to this repository and `contents: write`
and `pull_requests: write` permissions, plus repository secrets containing
the App ID and private key. Use clearly named secrets, but never put their
values in source, logs, tests, or this plan. The workflow should mint a
short-lived installation token with only the permissions it needs. Pin the
token action to a verified full commit SHA with a version comment; the existing
Dependabot GitHub Actions ecosystem should update it.

If the App is not installed or the secrets are not available, stop and ask the
owner to configure them. Do not silently fall back to `GITHUB_TOKEN`, a PAT,
or a permission change.

## Steps

### Step 1: Validate the OpenAlex response before writing

Add a small validation boundary in `fetch_stats()` (or a focused helper) that
requires all four metric fields to be non-negative integers and rejects
`null`, booleans, strings, or missing keys with a clear exception. Keep
`source`, `orcid`, and the UTC `updated` date in the existing JSON shape.
`main()` must write only after the complete response has passed validation,
so an invalid response leaves the existing JSON untouched.

**Verify**: `uv run --frozen pytest tests/test_site.py` → new valid-response
and invalid-response tests pass without network access.

### Step 2: Cover updater and rendering behavior

Add focused tests following the existing `importlib.util` loading pattern in
`tests/test_site.py`. Mock `urllib.request.urlopen` with a fixed OpenAlex JSON
payload. Cover:

- valid response maps all fields into the expected JSON data;
- null, missing, or invalid metric values fail clearly;
- invalid data does not overwrite an existing output file;
- the rendering hook emits all four metrics, the source/date footer, and the
  profile links when given valid test data.

Do not assert current live citation counts or call the network from tests.

**Verify**: `uv run --frozen pytest tests/test_site.py` → all existing and new
tests pass.

### Step 3: Use an App token and update the monthly PR idempotently

Update the workflow to mint the short-lived App token using the owner-provided
secrets. Use the token only in the workflow step that pushes the refresh
branch and creates or updates the PR. Keep the token action pinned to a full
verified SHA.

Keep the current monthly date in the output, and change the step name/log
message so it accurately describes a refreshed snapshot rather than claiming
to open a PR only when numeric values change. Use the existing month-based
branch. On a rerun, fetch and update that branch without force-pushing; create
a PR only if no open PR for the branch exists. If the branch already has an
open PR, pushing a new commit should update it rather than attempting a second
`gh pr create`. Preserve any existing commits on the bot branch.

**Verify**: `uv run --frozen pre-commit run actionlint --files .github/workflows/research-stats.yml`
→ exit 0. Review the workflow to confirm no force-push remains, the branch
update is non-destructive, and the App token is scoped to the push/PR step.

### Step 4: Run all repository gates

Run the focused tests, strict site build, and full pre-commit gate. Do not
dispatch the workflow or create a live PR as part of this plan.

**Verify**:

- `uv run --frozen pytest tests/test_site.py` → all tests pass.
- `NO_MKDOCS_2_WARNING=1 uv run --frozen mkdocs build --strict` → exit 0.
- `uv run --frozen pre-commit run --all-files` → all hooks pass.

## Test plan

Use the existing test module `tests/test_site.py` and its standard-library
`importlib.util` loading pattern. Tests must be deterministic and offline.
Mock the HTTP response and patch the updater's output path to a temporary
directory. The invalid-response cases must prove that bad data is not written.

## Done criteria

- [ ] OpenAlex metrics are validated before JSON is written.
- [ ] Invalid or incomplete API data fails explicitly and preserves the prior
  JSON file.
- [ ] Tests cover field mapping, invalid values, no-overwrite behavior, and all
  rendered metrics/links without network access.
- [ ] The monthly `updated` date remains a meaningful “as of” refresh date.
- [ ] A repeated run updates the month branch and does not create a duplicate
  open PR or force-push.
- [ ] The App token is created with only the required repository permissions
  and is not persisted in checkout credentials.
- [ ] Pull-request checks start automatically after the App-created PR.
- [ ] Focused tests, strict build, actionlint and full pre-commit gate pass.
- [ ] No credential values or application files outside the in-scope list are
  added; this plan file and its status row in `plans/README.md` are allowed
  metadata changes.
- [ ] This plan's status row in `plans/README.md` is updated.

## STOP conditions

Stop and report if:

- The repository owner has not installed the App or configured the required
  secrets.
- The actual OpenAlex response schema differs from the fields listed above.
- A safe update of an existing month branch would require force-pushing or
  discarding commits.
- App-created PR checks still require manual approval under repository policy.
- Any verification fails twice after a reasonable fix attempt.
- The scope requires changing repository settings, site content, or any
  out-of-scope file.

## Maintenance notes

OpenAlex may evolve its response schema; keep the validation and mocked
response tests in sync with the documented fields. The App token must remain
short-lived and least-privileged. The monthly `updated` stamp is deliberately
part of the published snapshot, so a monthly review PR is expected even when
the metric values remain stable.

# Plan 001: Restrict Pages workflow permissions

> **Executor instructions**: Follow this plan step by step. Run every
> verification command and confirm the expected result before moving to the
> next step. If anything in the "STOP conditions" section occurs, stop and
> report — do not improvise. When done, update the status row for this plan
> in `plans/README.md` — unless a reviewer dispatched you and told you they
> maintain the index.
>
> **Drift check (run first)**: `git diff --stat e5c48d0..HEAD -- .github/workflows/pages.yml`
> If the workflow changed since this plan was written, compare the excerpts
> below to the live file before proceeding.

## Status

- **Priority**: P1
- **Effort**: S
- **Risk**: LOW
- **Depends on**: none
- **Category**: security
- **Planned at**: commit `e5c48d0`, 2026-12-16

## Why this matters

The Pages workflow grants `pages: write` and `id-token: write` at workflow
scope, so lint and build jobs inherit permissions they do not need, including
on pull requests. Keeping deployment permissions only on the deployment job
reduces the impact of a compromised build step while preserving the existing
deployment flow.

## Current state

- `.github/workflows/pages.yml` runs `lint`, `build`, and `deploy`.
- Its top-level permissions currently include:

  ```yaml
  permissions:
    contents: read
    pages: write
    id-token: write
  ```

- `deploy` is already gated to non-PR events and is the only job that calls
  `actions/deploy-pages`.
- The existing job-level deployment condition is:

  ```yaml
  deploy:
    if: github.event_name != 'pull_request'
  ```

- `AGENTS.md` documents that the site deploys through GitHub Pages and that
  pushing to `master` deploys the site. Keep deployment behavior unchanged.

## Commands you will need

| Purpose | Command | Expected on success |
|---------|---------|---------------------|
| Workflow lint | `uv run --frozen pre-commit run actionlint --files .github/workflows/pages.yml` | Exit 0 |
| Structural tests | `uv run --frozen pytest` | All tests pass |
| Strict build | `NO_MKDOCS_2_WARNING=1 uv run --frozen mkdocs build --strict` | Exit 0 |
| Repository gate | `uv run --frozen pre-commit run --all-files` | All hooks pass |

## Scope

**In scope**:

- `.github/workflows/pages.yml`

**Out of scope**:

- `.github/workflows/research-stats.yml`; its token lifecycle is handled by
  Plan 002.
- Action version or SHA changes.
- Repository settings, branch protection, secrets, and deployment behavior.
- Any changes to site content or the generated `site/` directory.

## Git workflow

- Work on a dedicated branch/worktree, never directly on `master`.
- Follow the repository's configured branch prefix.
- Do not push or open a pull request unless the operator explicitly asks.

## Steps

### Step 1: Limit deployment permissions to the deploy job

Keep `contents: read` at workflow scope. Remove `pages: write` and
`id-token: write` from the top-level `permissions` map and add those two
permissions to the existing `deploy` job. Do not change job conditions,
dependencies, artifact handling, or action references.

**Verify**: `uv run --frozen pre-commit run actionlint --files .github/workflows/pages.yml`
→ exit 0.

### Step 2: Run the site gates

Run the structural tests and strict build, then the full pre-commit gate.
Inspect the final diff to confirm the only workflow change is permission
placement.

**Verify**:

- `uv run --frozen pytest` → all tests pass.
- `NO_MKDOCS_2_WARNING=1 uv run --frozen mkdocs build --strict` → exit 0.
- `uv run --frozen pre-commit run --all-files` → all hooks pass.

## Test plan

No new application tests are needed for this YAML-only permission change.
`actionlint` validates workflow syntax; review the resulting YAML to confirm
that only `deploy` declares `pages: write` and `id-token: write`.

## Done criteria

- [ ] Workflow-level permissions contain only `contents: read`.
- [ ] The `deploy` job declares `pages: write` and `id-token: write`.
- [ ] `lint` and `build` have no Pages or OIDC write permissions.
- [ ] The deployment condition and job dependency are unchanged.
- [ ] `actionlint`, pytest, strict MkDocs build, and the full pre-commit gate pass.
- [ ] No application files outside the in-scope list are modified; this plan
  file and its status row in `plans/README.md` are allowed metadata changes.
- [ ] This plan's status row in `plans/README.md` is updated.

## STOP conditions

Stop and report if:

- The current workflow has materially changed from the excerpt above.
- The Pages deployment action requires a permission not listed in this plan.
- Any check fails twice after a reasonable fix attempt.
- The change appears to require editing repository settings or another workflow.

## Maintenance notes

If a future job starts deploying or requesting an OIDC token, grant those
permissions only to that job. Review the workflow permission map whenever a
new job is added.

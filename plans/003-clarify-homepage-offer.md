# Plan 003: Clarify the homepage offer and align its proof

> **Executor instructions**: Follow this plan step by step. Run every
> verification command and confirm the expected result before moving to the
> next step. If anything in the "STOP conditions" section occurs, stop and
> report — do not improvise. When done, update the status row for this plan
> in `plans/README.md` — unless a reviewer dispatched you and told you they
> maintain the index.
>
> **Drift check (run first)**: `git diff --stat e5c48d0..HEAD -- docs/index.md docs/about.md docs/projects.md docs/publications.md`
> If any in-scope file changed since this plan was written, compare the
> excerpts below to the live content before proceeding.

## Status

- **Priority**: P1
- **Effort**: S
- **Risk**: LOW
- **Depends on**: none
- **Category**: docs
- **Planned at**: commit `e5c48d0`, 2026-12-16

## Why this matters

The homepage has a strong, differentiating story—governed Data & AI platforms
made ready for safe agent use—but the first paragraph carries a long list of
technical details and the service cards give equal weight to several broad
offers. A shorter first message and one clear next action will help visitors
understand the main offer quickly. The homepage also says there are eight
peer-reviewed papers while About and Publications say and list seven, which
undercuts credibility.

## Current state

- `docs/index.md:18` introduces the PhD, ENGIE platform migration, ingestion,
  CI/CD, guardrails, Copilot reviews, autonomous teams, AI-readiness and
  broader AI/data/cloud work in one paragraph.
- `docs/index.md:22-24` presents three adjacent buttons with equal visual
  prominence.
- `docs/index.md:47` says “8 peer-reviewed papers”.
- `docs/about.md:80` says “7 peer-reviewed publications”.
- `docs/publications.md:7` describes two journal articles and five conference
  papers, followed by a separately listed thesis.

  ```markdown
  <!-- docs/index.md -->
  8 peer-reviewed papers

  <!-- docs/about.md -->
  7 peer-reviewed publications

  <!-- docs/publications.md -->
  2 journal articles, 5 conference papers and a PhD thesis.
  ```

- `docs/projects.md:90-106` describes the AI-ready platform case study. The
  related article `docs/blog/posts/plateforme-data-ai-ready.md` explains
  metadata-as-code, access guardrails, answer-quality measurement and cost
  monitoring.
- `AGENTS.md` requires factual content, says not to invent clients, metrics,
  availability or publications, and asks the owner when facts are uncertain.
  `docs/projects.md` also states that some client details and figures are
  confidential; preserve that boundary.

## Commands you will need

| Purpose | Command | Expected on success |
|---------|---------|---------------------|
| Structural tests | `uv run --frozen pytest` | All tests pass |
| Strict build | `NO_MKDOCS_2_WARNING=1 uv run --frozen mkdocs build --strict` | Exit 0 |
| Repository gate | `uv run --frozen pre-commit run --all-files` | All hooks pass |

## Scope

**In scope**:

- `docs/index.md`
- `docs/about.md`
- `docs/publications.md`
- `docs/projects.md`

**Out of scope**:

- Adding a new page or changing navigation.
- Adding client names, performance metrics, claims, availability, or
  publications not already supported by the repository or confirmed by the
  owner.
- Rewriting the resume or translating pages as part of this content pass.
- Changing CSS, images, or the site's visual theme.

## Git workflow

- Work on a dedicated branch/worktree, never directly on `master`.
- Follow the repository's configured branch prefix.
- Do not push or open a pull request unless the operator explicitly asks.

## Steps

### Step 1: Reconcile the publication count

Change the homepage count to match the seven peer-reviewed items actually
listed in Publications: two journal articles plus five conference papers.
Keep the PhD thesis separate from the peer-reviewed publication count. If the
owner confirms an additional paper, add its complete bibliographic entry to
`docs/publications.md` first and then update the totals consistently.

**Verify**: `rg -n "8 peer-reviewed papers|7 peer-reviewed publications|2 journal articles, 5 conference papers" docs/index.md docs/about.md docs/publications.md`
→ no homepage claim of eight remains; the About and Publications pages agree
on seven (unless a newly verified entry was added).

### Step 2: Make the homepage's first message concise and focused

Rewrite the first paragraph in `docs/index.md` to lead with the main offer:
governed Data & AI platforms that teams and agents can use safely. Keep the
ENGIE Databricks platform and migration as one evidence point, and move the
implementation inventory to the Projects page or lower on the homepage.
Retain the PhD and broad historical expertise elsewhere on the site.

Make one contact action visually primary. Keep Projects as a secondary path;
move the article link into the lower “Selected articles” section rather than
presenting three equally prominent first-screen actions. Preserve the existing
destination pages and do not add a service promise.

**Verify**: review `docs/index.md` and confirm its opening paragraph expresses
one main offer, one supported proof point, and no new factual claim; run the
strict build command from the table.

### Step 3: Connect the AI-ready case study to its supporting article

In the AI-ready case study in `docs/projects.md`, include a direct link to
`docs/blog/posts/plateforme-data-ai-ready.md`. Align the case-study wording
with the article's existing themes—catalog metadata, access guardrails,
answer quality and cost monitoring—only where the article states those
practices. Do not invent a client-specific outcome or imply a metric was
measured if the repository does not say so.

**Verify**: `rg -n "plateforme-data-ai-ready|monitoring|answer quality|cost" docs/projects.md docs/blog/posts/plateforme-data-ai-ready.md`
→ the case study links to the article and any newly shared terms are supported
by the article.

### Step 4: Run all repository gates

Run the structural tests, strict build, and full pre-commit gate. Inspect the
diff to make sure it remains a content-only change within the scope.

**Verify**:

- `uv run --frozen pytest` → all tests pass.
- `NO_MKDOCS_2_WARNING=1 uv run --frozen mkdocs build --strict` → exit 0.
- `uv run --frozen pre-commit run --all-files` → all hooks pass.

## Test plan

This plan changes Markdown only; do not add brittle tests that assert prose
wording. Use the existing site structure tests and strict MkDocs build to
verify that front matter, internal links, and Markdown remain valid. Manually
verify the cross-page publication count and that all new content is supported
by the cited repository sources.

## Done criteria

- [ ] The homepage, About page, and Publications page agree on the verified
  peer-reviewed publication count; thesis is not counted as a paper.
- [ ] The homepage opens with one focused Data & AI platform offer and a
  supported proof point.
- [ ] The first-screen action hierarchy has one primary contact CTA.
- [ ] The AI-ready project links to its supporting article and contains no
  invented metrics or client claims.
- [ ] Structural tests, strict build, and full pre-commit gate pass.
- [ ] No application files outside the in-scope list are modified; this plan
  file and its status row in `plans/README.md` are allowed metadata changes.
- [ ] This plan's status row in `plans/README.md` is updated.

## STOP conditions

Stop and ask the owner if:

- The owner disputes the seven-item count or confirms an unlisted publication.
- A stronger proof point would require confidential or unverified client data.
- The proposed CTA would imply a service or availability not already stated.
- The live content has materially drifted from the excerpts above.
- Any verification fails twice after a reasonable fix attempt.

## Maintenance notes

Keep the public proof consistent across Home, About, Projects and Publications.
When adding a publication, update the bibliography and any repeated count in
the same change. The AI-ready article can evolve independently, but claims
repeated in the case study should remain supported by it.

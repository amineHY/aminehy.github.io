# Plan 004: Correct social-page metadata and email-link wording

> **Executor instructions**: Follow this plan step by step. Run every
> verification command and confirm the expected result before moving to the
> next step. If anything in the "STOP conditions" section occurs, stop and
> report — do not improvise. When done, update the status row for this plan
> in `plans/README.md` — unless a reviewer dispatched you and told you they
> maintain the index.
>
> **Drift check (run first)**: `git diff --stat e5c48d0..HEAD -- overrides/main.html docs/contact.md docs/assets/javascripts/email.js`
> If any in-scope file changed since this plan was written, compare the
> excerpts below to the live code before proceeding.

## Status

- **Priority**: P2
- **Effort**: S
- **Risk**: LOW
- **Depends on**: none
- **Category**: docs
- **Planned at**: commit `e5c48d0`, 2026-12-16

## Why this matters

The shared template labels every non-home page as an Open Graph article, even
though Contact, Resume and Projects are ordinary site pages. Correct page
types make shared-link metadata more accurate. Separately, the email script
claims the address never appears in served HTML, while the contact page
includes split address parts and a no-JavaScript fallback. Keep the existing
contact behavior, but describe the split-address mechanism honestly; it is a
basic obfuscation, not a privacy boundary or reliable anti-scraping measure.

## Current state

- `overrides/main.html` sets `og:type` to `website` for the homepage and
  `article` for every other page.

  ```jinja
  <meta property="og:type" content="{{ 'website' if page.is_homepage else 'article' }}">
  ```

- `mkdocs.yml` serves the blog under `blog/` and site pages such as
  `contact.md`, `projects.md` and `resume.md` are ordinary content pages.
- `docs/assets/javascripts/email.js` selects `a.obfuscated-email` and
  reconstructs the `mailto:` URL from `data-user` and `data-domain`.
- `docs/contact.md` includes those data attributes and a no-JavaScript
  fallback. Do not copy the address into this plan or expose any additional
  personal data.

  ```javascript
  // Build the mailto link at runtime so the address never appears in the served HTML.
  document.querySelectorAll("a.obfuscated-email").forEach((link) => {
    const address = `${link.dataset.user}@${link.dataset.domain}`;
  ```

  The contact page also carries `data-user`, `data-domain`, and a `<noscript>`
  fallback, so the address components are present in the page source.

## Commands you will need

| Purpose | Command | Expected on success |
|---------|---------|---------------------|
| Strict build | `NO_MKDOCS_2_WARNING=1 uv run --frozen mkdocs build --strict` | Exit 0 |
| Structural tests | `uv run --frozen pytest` | All tests pass |
| Repository gate | `uv run --frozen pre-commit run --all-files` | All hooks pass |

## Scope

**In scope**:

- `overrides/main.html`
- `docs/assets/javascripts/email.js`
- `docs/contact.md`

**Out of scope**:

- Adding a contact form, third-party service, backend, or external dependency.
- Removing the email contact route or changing the displayed address.
- Claiming that client-side obfuscation prevents scraping.
- Reworking titles, descriptions, Twitter cards, JSON-LD, images, or other
  metadata not identified here.

## Git workflow

- Work on a dedicated branch/worktree, never directly on `master`.
- Follow the repository's configured branch prefix.
- Do not push or open a pull request unless the operator explicitly asks.

## Steps

### Step 1: Use the correct Open Graph type for each page

Set `og:type` to `article` only for individual blog posts under
`blog/posts/`. Use `website` for the homepage, blog index, Contact, Resume,
Projects and all other non-article pages. Use a reliable property already
available to the MkDocs/Jinja template; confirm the actual value of
`page.file.src_uri` in a built site before relying on its path shape.

**Verify**: `NO_MKDOCS_2_WARNING=1 uv run --frozen mkdocs build --strict`
→ exit 0. Inspect generated HTML for one blog post and for
`contact/index.html`, `projects/index.html` and `resume/index.html`: only the
blog post has `og:type=article`; the static pages have `og:type=website`.

### Step 2: Correct the email-link naming and comment

Rename the internal class `obfuscated-email` to a neutral name such as
`email-link` in both `docs/contact.md` and `docs/assets/javascripts/email.js`.
Update the JavaScript comment to say it reconstructs the `mailto:` link from
split data attributes, without claiming the address is absent from served
HTML. Keep the no-JavaScript fallback and user-visible behavior unchanged.
Do not add stronger anti-scraping measures or a service.

**Verify**: `rg -n "obfuscated-email|never appears in the served HTML" docs`
→ no matches. The strict build succeeds and the rendered contact page still
contains the existing fallback and a link initialized by `email.js`.

### Step 3: Run all repository gates

Run the structural tests and full pre-commit gate, then inspect the diff for
unintended content or metadata changes.

**Verify**:

- `uv run --frozen pytest` → all tests pass.
- `uv run --frozen pre-commit run --all-files` → all hooks pass.

## Test plan

There is no JavaScript test runner in this repository. Use the strict build to
verify that the Jinja template renders, inspect the generated metadata for a
blog post and static pages, and verify that the contact fallback remains in
the output. Do not add a test framework for this small static-site change.

## Done criteria

- [ ] Individual blog posts use `og:type=article`.
- [ ] The homepage and non-article pages use `og:type=website`.
- [ ] The template still builds in strict mode.
- [ ] Email link behavior and no-JavaScript fallback are preserved.
- [ ] No comment claims the split address is absent from served HTML or
  protected from scraping.
- [ ] Pytest and the full pre-commit gate pass.
- [ ] No application files outside the in-scope list are modified; this plan
  file and its status row in `plans/README.md` are allowed metadata changes.
- [ ] This plan's status row in `plans/README.md` is updated.

## STOP conditions

Stop and report if:

- The template does not expose a reliable page-source path or equivalent
  metadata for distinguishing individual blog posts from other pages.
- Correct metadata requires changing the public URL or MkDocs navigation.
- The email behavior cannot be preserved without adding a dependency or
  exposing additional personal data.
- Any verification fails twice after a reasonable fix attempt.

## Maintenance notes

When adding a new page type, verify its Open Graph metadata in generated HTML.
Treat the email link as public contact information; client-side splitting is
not a security mechanism. If spam protection becomes a requirement, discuss
the trade-offs before adding a contact service.

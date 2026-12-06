---
name: new-article
description: Add a new blog article to the MkDocs site (front-matter, slug, tags, build check). Use when asked to write, import or publish an article or blog post.
---

# Add a blog article

1. **Frame**: confirm title, language (articles are mostly French), audience and the source material. Do not invent facts, clients or metrics.
2. **Create** `docs/blog/posts/<slug>.md` (kebab-case slug, no accents) with this front-matter:

```yaml
---
title: "Title"
description: "One sentence, 120-160 characters, used for SEO and social cards."
date: YYYY-MM-DD
slug: <slug>
categories:
  - AI Engineering
tags:
  - Tag
---
```

3. **Body**: one `# H1` equal to the title, a byline `*Par Amine Hadj-Youcef*`, then `##` sections. Use admonitions (`!!! tip`), tables and mermaid diagrams; prefer an animated SVG in `docs/assets/images/` for flows. Add `<!-- more -->` after the intro so the blog index shows an excerpt (every existing post does).
4. **Assets**: optimize images (max 1600px, under 500 KB) in `docs/assets/images/`.
5. **Validate**: `NO_MKDOCS_2_WARNING=1 uv run --frozen mkdocs build --strict`, then check `site/<slug>/index.html` exists.
6. **Deliver**: commit on a branch and open a PR. Do not merge or push to `master`.

## Replay cases

Re-run these when the skill changes; each must end with a passing strict build.

1. Import a Markdown file with no front-matter: the skill adds all six fields and a `<!-- more -->` marker.
2. Title with accents and punctuation ("Données : où ça ?"): slug is ASCII kebab-case (`donnees-ou-ca`).
3. Request to rename an existing article: the skill adds a `redirects` entry in `mkdocs.yml` instead of breaking the old URL.
4. Source text states a client or figure the skill cannot verify: it asks the owner instead of publishing it.

## Summary

<!-- What changes and why. A diagram, tree or diff sketch beats prose. -->

## Evidence

- **Before:**
  **After:**

<!-- Screenshot for visual changes; `mkdocs build --strict` output otherwise. -->

## Checklist

- [ ] `NO_MKDOCS_2_WARNING=1 uv run --frozen mkdocs build --strict` passes
- [ ] Renamed or removed pages have a `redirects` entry
- [ ] Images optimized (max 1600px, under 500 KB)
- [ ] No secrets, personal data or unverified claims
- [ ] Diff reviewed by a human before merge

## Merge Danger

**Door:** one-way / two-way

**Blast Radius:** merging to `master` deploys to <https://aminehy.github.io/>

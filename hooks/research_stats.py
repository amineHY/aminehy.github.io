"""MkDocs hook: replace the `<!-- research-stats -->` marker with the research impact band."""

import json
from pathlib import Path

MARKER = "<!-- research-stats -->"
DATA = Path(__file__).resolve().parent.parent / "data" / "research-stats.json"
SCHOLAR = "https://scholar.google.com/citations?user=NXUvxIMAAAAJ&hl=en"


def render(stats: dict) -> str:
    items = [
        (stats["citations"], "citations"),
        (stats["h_index"], "h-index"),
        (stats["i10_index"], "i10-index"),
        (stats["works"], "indexed works"),
    ]
    cells = "\n".join(
        f'<div><span class="stat-value">{value}</span><span class="stat-label">{label}</span></div>'
        for value, label in items
    )
    orcid = f"https://orcid.org/{stats['orcid']}"
    return (
        f'<div class="stats">\n{cells}\n</div>\n\n'
        f"*Source: {stats['source']}, as of {stats['updated']}. "
        f"See also [Google Scholar]({SCHOLAR}) and [ORCID]({orcid}); "
        "counts differ slightly between databases.*"
    )


def on_page_markdown(markdown: str, **_kwargs) -> str:
    if MARKER not in markdown:
        return markdown
    stats = json.loads(DATA.read_text(encoding="utf-8"))
    return markdown.replace(MARKER, render(stats))

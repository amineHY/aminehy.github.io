"""Refresh data/research-stats.json from the OpenAlex API (free, no key).

Usage: uv run --frozen python scripts/update_research_stats.py
"""

import json
import urllib.request
from datetime import UTC, datetime
from pathlib import Path

ORCID = "0000-0001-9313-5470"
URL = f"https://api.openalex.org/authors/orcid:{ORCID}?select=works_count,cited_by_count,summary_stats"
OUTPUT = Path(__file__).resolve().parent.parent / "data" / "research-stats.json"


def fetch_stats() -> dict:
    request = urllib.request.Request(URL, headers={"User-Agent": "aminehy.github.io stats updater"})
    with urllib.request.urlopen(request, timeout=30) as response:
        author = json.load(response)
    return {
        "source": "OpenAlex",
        "orcid": ORCID,
        "updated": datetime.now(UTC).date().isoformat(),
        "citations": author["cited_by_count"],
        "h_index": author["summary_stats"]["h_index"],
        "i10_index": author["summary_stats"]["i10_index"],
        "works": author["works_count"],
    }


def main() -> None:
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(json.dumps(fetch_stats(), indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()

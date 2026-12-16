"""Structural checks that `mkdocs build --strict` does not cover."""

import importlib.util
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
POSTS = sorted((DOCS / "blog" / "posts").glob("*.md"))
REQUIRED_FIELDS = {"description", "date", "slug", "categories"}
ASSET_REF = re.compile(r"""(?:src|href)=["'](/assets/[^"']+)["']""")


class _IgnoreTagsLoader(yaml.SafeLoader):
    """mkdocs.yml uses !!python/name tags that SafeLoader rejects."""


_IgnoreTagsLoader.add_multi_constructor("", lambda *_: None)


def front_matter(path: Path) -> dict:
    match = re.match(r"---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.DOTALL)
    assert match, f"{path.name}: missing front-matter"
    return yaml.safe_load(match.group(1))


@pytest.mark.parametrize("post", POSTS, ids=lambda p: p.name)
def test_post_front_matter(post: Path) -> None:
    meta = front_matter(post)
    assert meta.keys() >= REQUIRED_FIELDS, f"missing {REQUIRED_FIELDS - meta.keys()}"
    assert 60 <= len(meta["description"]) <= 210, "description should be 60-210 characters"


def test_post_slugs_are_unique_and_kebab_case() -> None:
    slugs = [front_matter(p)["slug"] for p in POSTS]
    assert len(slugs) == len(set(slugs))
    assert all(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", s) for s in slugs)


def test_redirect_targets_exist() -> None:
    config = yaml.load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"), _IgnoreTagsLoader)
    redirects = next(
        p["redirects"] for p in config["plugins"] if isinstance(p, dict) and "redirects" in p
    )
    for old, new in redirects["redirect_maps"].items():
        assert (DOCS / new).exists(), f"{old} redirects to missing {new}"


def test_included_assets_exist() -> None:
    sources = [*(ROOT / "includes").glob("*.html"), *DOCS.glob("*.md")]
    for source in sources:
        for ref in ASSET_REF.findall(source.read_text(encoding="utf-8")):
            assert (DOCS / ref.lstrip("/")).exists(), f"{source.name}: missing {ref}"


def test_images_are_optimized() -> None:
    for image in (DOCS / "assets").rglob("*"):
        if image.is_file():
            assert image.stat().st_size <= 500 * 1024, f"{image.name} exceeds 500 KB"


def test_research_stats_hook_fills_marker() -> None:
    spec = importlib.util.spec_from_file_location(
        "research_stats", ROOT / "hooks/research_stats.py"
    )
    assert spec
    assert spec.loader
    hook = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(hook)
    html = hook.on_page_markdown(hook.MARKER)
    assert hook.MARKER not in html
    stats = json.loads((ROOT / "data/research-stats.json").read_text(encoding="utf-8"))
    assert f'<span class="stat-value">{stats["citations"]}</span>' in html


@pytest.fixture(scope="module")
def built_site(tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("site")
    subprocess.run(
        [sys.executable, "-m", "mkdocs", "build", "--strict", "-q", "-d", str(out)],
        cwd=ROOT,
        env={**os.environ, "NO_MKDOCS_2_WARNING": "1"},
        check=True,
    )
    return out


@pytest.mark.parametrize(
    ("page", "og_type"),
    [
        ("blog/plateforme-data-ai-ready/index.html", "article"),
        ("contact/index.html", "website"),
        ("blog/index.html", "website"),
        ("404.html", "website"),
    ],
)
def test_open_graph_type(built_site: Path, page: str, og_type: str) -> None:
    html = (built_site / page).read_text(encoding="utf-8")
    assert f'<meta property="og:type" content="{og_type}">' in html

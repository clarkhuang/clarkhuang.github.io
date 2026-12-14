"""Check public lesson and reference discovery without a browser or network."""
import json
from pathlib import Path
from urllib.parse import urlsplit

root = Path(__file__).resolve().parents[1]
catalog = json.loads((root / "lessons.json").read_text())
index = (root / "llms.txt").read_text()
identifiers = set()
for series in catalog["series"]:
    for lesson in series["lessons"]:
        if lesson["status"] != "available":
            continue
        assert lesson["id"] not in identifiers, lesson["id"]
        identifiers.add(lesson["id"])
        for key in ("page_url", "markdown_url", "agents_url", "video_url"):
            url = urlsplit(lesson[key])
            assert url.netloc == urlsplit(catalog["site"]).netloc, url
            path = root / url.path.lstrip("/")
            if key == "page_url":
                path /= "index.html"
                html = path.read_text()
                assert 'rel="collection" type="application/json" href="/lessons.json"' in html, path
            assert path.is_file(), path
        assert lesson["markdown_url"] in index, lesson["id"]
sitemap = (root / "sitemap.xml").read_text()
assert f"{catalog['site']}/about/index.md" in index, "About missing from llms.txt"
assert f"<loc>{catalog['site']}/about/</loc>" in sitemap, "About missing from sitemap.xml"
for course in ("software-engineering-501", "software-engineering-601"):
    directory = root / course
    assert directory.is_dir(), course
    for guide in directory.glob("*.html"):
        twin = guide.with_suffix(".md")
        html = guide.read_text()
        assert twin.is_file() and f'type="text/markdown" href="{twin.name}"' in html, guide
        assert f"/{course}/{twin.name}" in html, guide
    for guide in directory.glob("*.md"):
        if guide.name == "AGENTS.md":
            continue
        assert f"{catalog['site']}/{course}/{guide.name}" in index, guide
        assert guide.with_suffix(".html").is_file(), guide
print(f"Validated {len(identifiers)} lesson records, About and SE 501/601 guides.")

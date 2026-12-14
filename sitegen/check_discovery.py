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
for guide in (root / "software-engineering-501").glob("*.html"):
    twin = guide.with_suffix(".md")
    html = guide.read_text()
    assert twin.is_file() and f'type="text/markdown" href="{twin.name}"' in html, guide
    assert f"/software-engineering-501/{twin.name}" in html, guide
# Pages in the header and on the SE 501 course page must be reachable from llms.txt (and the sitemap for HTML pages).
sitemap = (root / "sitemap.xml").read_text()
assert f"{catalog['site']}/about/index.md" in index, "About missing from llms.txt"
assert f"<loc>{catalog['site']}/about/</loc>" in sitemap, "About missing from sitemap.xml"
for guide in (root / "software-engineering-501").glob("*.md"):
    if guide.name in ("index.md", "AGENTS.md"):
        continue
    assert f"{catalog['site']}/software-engineering-501/{guide.name}" in index, f"{guide.name} missing from llms.txt"
print(f"Validated {len(identifiers)} lesson records and SE 501 Markdown alternates, About and SE 501 guides in llms.txt.")

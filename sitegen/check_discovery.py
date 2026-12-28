"""Check public lesson and reference discovery without a browser or network."""
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

root = Path(__file__).resolve().parents[1]
catalog = json.loads((root / "lessons.json").read_text())
index = (root / "llms.txt").read_text()
full = (root / "llms-full.txt").read_text()
identifiers = set()
for series in catalog["series"]:
    for lesson in series["lessons"]:
        if lesson["status"] != "available":
            continue
        assert lesson["id"] not in identifiers, lesson["id"]
        identifiers.add(lesson["id"])
        keys = ["page_url", "markdown_url", "agents_url"]
        if lesson.get("format") != "written":
            keys.append("video_url")
        for key in keys:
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
baseline = f"{catalog['site']}/software-engineering-401/01-build-the-baseline/index.md"
assert baseline in index, "SE 401 optional earlier exercise missing from llms.txt"
assert f"{catalog['site']}/software-engineering-401/01-build-the-platform-first/index.md" in index, "SE 401 Lesson 1 missing from llms.txt"
# Public pages and the SE 701 lab dataset must be reachable from both agent catalogs.
for catalog_name, text in (("llms.txt", index), ("llms-full.txt", full)):
    for path in (
        "/book/guest/",
        "/book/guest/index.md",
        "/book/guest/himanshu112-wq-home-staff-ledger/",
        "/my-learning/",
        "/change-log/",
        "/change-log/daily/",
        "/change-log/weekly/",
        "/change-log/monthly/",
        "/change-log/archive/",
        "/software-engineering-701/day.csv",
    ):
        assert f"{catalog['site']}{path}" in text, f"{path} missing from {catalog_name}"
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


# Search results must not send readers or agents to a redirect page.
search_entries = json.loads((root / "search-index.json").read_text())["entries"]
for entry in search_entries:
    path = urlsplit(entry["url"]).path.lstrip("/")
    page = root / path
    if path.endswith("/") or path == "":
        page = page / "index.html"
    if page.suffix == ".html" and page.is_file():
        assert 'http-equiv="refresh"' not in page.read_text(), f"{entry['url']} is a redirect page but is listed in search-index.json"

# Check every public page with the shared navigation, including independently built pages.
checked = 0
courses = [urlsplit(s["page"]).path for s in catalog["series"]]
for page in root.rglob("*.html"):
    if page.relative_to(root).parts[0] in {"admin", "integrations", "lesson-sources", ".git", "node_modules"}:
        continue
    text = page.read_text()
    if 'aria-label="Primary"' not in text:
        continue
    checked += 1
    for label in ("Primary","Learn"):
        nav = re.search(r'<nav [^>]*aria-label="' + label + r'"[^>]*>(.*?)</nav>', text, re.S)
        assert nav, (page,label)
        for course in courses:
            assert nav[1].count(f'href="{course}"') == 1, (page,label,course)
home = (root / "index.html").read_text().split('aria-labelledby="series-heading"',1)[1].split('</section>',1)[0]
for course in courses:
    assert f'href="{course}"' in home, course
legal = (
    '<a href="/book/editorial-policy/#analytics">Privacy note</a> · '
    '<a href="https://clarkbot.ai/privacy">Privacy Policy</a> · '
    '<a href="https://clarkbot.ai/terms">Terms &amp; Conditions</a>.'
)
footers = 0
for page in root.rglob("*.html"):
    if page.relative_to(root).parts[0] in {"admin", "integrations", "lesson-sources", ".git", "node_modules"}:
        continue
    text = page.read_text()
    if '<footer class="site-footer">' not in text:
        continue
    footers += 1
    fine = text.split('<div class="footer-fine">', 1)[1].split("</div>", 1)[0]
    assert legal in fine, page
print(f"Validated {len(identifiers)} lessons and {len(courses)} courses across {checked} public headers and {footers} footers.")

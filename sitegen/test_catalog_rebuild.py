"""Check the public catalog against independently published pages and search."""
import html
import json
from pathlib import Path
import re
import unittest
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


class CatalogTest(unittest.TestCase):
    def test_published_lesson_coverage(self):
        catalog = json.loads((ROOT / "lessons.json").read_text())
        entries = json.loads((ROOT / "search-index.json").read_text())["entries"]
        search = {row["id"] for row in entries if row["type"] == "lesson"}
        lessons = [row for s in catalog["series"] for row in s["lessons"]]
        ids = {row["id"] for row in lessons}
        self.assertEqual(len(ids), len(lessons))
        self.assertEqual(ids, search)
        index = (ROOT / "llms.txt").read_text()
        sitemap = (ROOT / "sitemap.xml").read_text()
        pages = set()
        for row in lessons:
            with self.subTest(lesson=row["id"]):
                self.assertIn(row["markdown_url"], index)
                self.assertIn(f'<loc>{row["page_url"]}</loc>', sitemap)
                twin = ROOT / urlsplit(row["markdown_url"]).path.lstrip("/")
                self.assertIn("transcript", twin.read_text().lower())
                self.assertEqual(row["watched_key"], row["id"] + "@" + row["video_version"])
                pages.add(twin.parent)
        for path in ROOT.glob("software-engineering-*/*/index.html"):
            # Unnumbered supplemental videos such as se401/baseline are outside the lesson catalog.
            if re.search(r'data-watch-id="se\d+/\d+"', path.read_text()):
                self.assertIn(path.parent, pages)

    def test_home_video_counts(self):
        home = (ROOT / "index.html").read_text()
        for group in json.loads((ROOT / "lessons.json").read_text())["series"]:
            path = urlsplit(group["page"]).path
            card = re.search(rf'<a href="{re.escape(path)}"><b>.*?<span>(\d+) videos', home)
            self.assertIsNotNone(card, path)
            self.assertEqual(int(card[1]), len(group["lessons"]), path)

    def test_harness_examples_keep_line_breaks(self):
        lesson = ROOT / "software-engineering-301/04-connect-coding-harnesses-to-clarkbot"
        md = (lesson / "index.md").read_text()
        examples = re.findall(r"^```\w+\n(.*?)^```", md, re.M | re.S)
        page = (lesson / "index.html").read_text()
        blocks = re.findall(r"<pre[^>]*><code[^>]*>(.*?)</code></pre>", page, re.S)
        self.assertTrue(examples)
        self.assertEqual(examples, [html.unescape(block) for block in blocks])

    def test_archive_destinations(self):
        archive = ROOT / "book-source/preview/archive"
        self.assertTrue((archive / "NAMING-POLICY.md").is_file())
        for edition in sorted(archive.glob("book-v*")):
            scenes = edition / "scenes"
            index = (scenes / "index.md").read_text()
            for scene in scenes.glob("[0-9]*.md"):
                self.assertIn(f"({scene.name})", index)
            for older in archive.glob("book-v*"):
                if older < edition:
                    self.assertTrue((edition / "archive" / older.name / "index.html").is_file())

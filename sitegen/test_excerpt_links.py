import json
from pathlib import Path
import re
import unittest

from ai_friendly import BASE, excerpt_links
from stage_site import rewrite_text

ROOT = Path(__file__).resolve().parents[1]


class ExcerptLinks(unittest.TestCase):
    def test_preserves_other_destinations(self):
        text = "[section](#here) [other](https://example.org/x) [root](/book/)"
        self.assertEqual(excerpt_links(text, "course/index.md"), text)
        self.assertEqual(excerpt_links("![diagram](./a.png)", "course/index.md"),
                         f"![diagram]({BASE}/course/a.png)")

    def test_public_sources(self):
        full = (ROOT / "llms-full.txt").read_text()
        self.assertFalse(re.findall(r"\]\((?!https?://|/|#)[^()\s]+\)", full))
        scene_index = "book-source/preview/scene-scripts.md"
        paths = [scene_index, "book-source/preview/chapters.json",
                 "book-source/preview/script.md", "book-source/preview/music/MUSIC.md",
                 "software-engineering-301/orchestrate-assistant-bots/render-job-spec.md"]
        paths.extend("software-engineering-401/" + name for name in
                     ("platform.md", "platform_lab.py", "architecture.png", "lesson-one.md"))
        preview = rewrite_text(full)
        for path in paths:
            self.assertTrue((ROOT / path).is_file(), path)
            self.assertIn(f"{BASE}/{path}", full)
            self.assertIn(f"{BASE}/staging/{path}", preview)
        scenes = (ROOT / scene_index).read_text()
        for chapter in json.loads((ROOT / "videos/book-preview-chapters.json").read_text()):
            path = f"book-source/preview/scenes/{chapter['id']}.md"
            self.assertIn(f"({BASE}/{path})", scenes)
            self.assertTrue((ROOT / path).is_file(), path)

    def test_rebuild_retains_independent_lessons(self):
        from ai_friendly import independent_excerpts

        full = "\n".join(independent_excerpts(ROOT))
        pages = ["software-engineering-301/03-trace-a-request-through-t3-code/index.md",
                 "software-engineering-301/computer-use/index.md"]
        catalog = json.loads((ROOT / "lessons.json").read_text())
        course = next(s for s in catalog["series"] if s["id"] == "se401")
        pages.extend(row["markdown_url"].removeprefix(BASE + "/") for row in course["lessons"])
        for path in pages:
            with self.subTest(path=path):
                body = excerpt_links((ROOT / path).read_text().strip(), path)
                self.assertEqual(full.count(body), 1)

    def test_lab_source_links(self):
        source = ROOT / "lesson-sources/se601/labs.txt"
        for label, guide in (("hardware trials", "architecture.md"), ("final exam", "factory.md#final-exam")):
            link = re.search(r"\[" + re.escape(label) + r"\]\(([^)]+)\)", source.read_text())[1]
            self.assertEqual(link, "../../software-engineering-601/" + guide)
            self.assertTrue((source.parent / link.split("#")[0]).is_file())

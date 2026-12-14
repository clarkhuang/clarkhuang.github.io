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

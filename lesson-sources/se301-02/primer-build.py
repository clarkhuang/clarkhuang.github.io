"""Render the SE 301 Lesson 2 primer video with the shared narrated-card layout from ai-tips-19/render.py.

Set VIDEO_FONT_DIR to a folder holding Arial.ttf, Arial Bold.ttf, Georgia.ttf and
Courier New Bold.ttf (the macOS Supplemental names). XAI_API_KEY is read from the
environment at call time by render.py and is never written anywhere.

    VIDEO_FONT_DIR=/path/to/fonts python3 lesson-sources/se301-02/primer-build.py
"""
import json
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "ai-tips-19"))
import render

render.STEM = "se301-02-goose-primer"
render.SCENES = json.loads((HERE / "primer-scenes.json").read_text())
if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        render.render(Path(tmp), "SE 301   /   LESSON 2")

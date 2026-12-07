"""Render AI Tips 22 with the shared narrated-card layout from ai-tips-19/render.py.

Set VIDEO_FONT_DIR to a folder holding Arial.ttf, Arial Bold.ttf, Georgia.ttf and
Courier New Bold.ttf (the macOS Supplemental names). XAI_API_KEY is read from the
environment at call time by render.py and is never written anywhere.
"""
import json
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "ai-tips-19"))
import render

render.STEM = "ai-tips-22-pick-the-model-for-the-job"
render.SCENES = json.loads((HERE / "scenes.json").read_text())
if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        render.render(Path(tmp), "AI TIPS   /   22")

# How to build Software Engineering 301, Lesson 2

Lesson: **Run goose on a MacBook Pro, then scale it to a Mac Studio**, Software Engineering 301.
Page: https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/

The lesson is a detailed written lesson with a short narrated video primer (2:22) at the top. The page, its Markdown twin, its AGENTS.md and the recipe file are written from this folder. The primer's MP4, captions and poster are built from `primer-scenes.json` and committed in `videos/`.

| File | What it is |
|---|---|
| `lesson.md` | The lesson body. Canonical text. Edit this. |
| `publish_page.py` | Writes the public `index.html`, `index.md` and `AGENTS.md`, and copies the recipe into the lesson folder. Holds the title, summary and rule. |
| `se301-site-study-note.yaml` | The recipe readers download. It must match the YAML block in `lesson.md` byte for byte. |
| `primer-scenes.json` | The primer's eight scenes: title, label, three on-screen lines and the narration. Edit this to change the video. |
| `primer-chapters.json` | Chapter titles and start seconds, taken from the captions. Update after any re-render. |
| `primer-build.py` | Renders the primer with the AI Tips 19 renderer (`lesson-sources/ai-tips-19/render.py`): xAI text-to-speech at speed 0.95, 1280×720, 25 fps, H.264 and AAC. Needs `XAI_API_KEY` in the environment and `VIDEO_FONT_DIR`. |
| `primer-review-1.txt`, `primer-review-2.txt` | The two script reviews that ran before rendering. |
| `facts.md` | Every factual claim and where it was checked. |
| `brief.md` | What the lesson was asked to do. |
| `test-run-2026-12-07.txt` | Tool calls and the final answer from the one recorded run. |

## Rebuild

```bash
pip install markdown      # once
python3 lesson-sources/se301-02/publish_page.py
python3 sitegen/check_site.py .
```

Do not run `sitegen/gen.py` or `scripts/build_ai_index.py` for this lesson. Catalog entries (`lessons.json`, `llms.txt`, `llms-full.txt`, `search-index.json`, `sitemap.xml`, the SE 301 page, the home page and About) were patched by hand. If the title, summary or rule changes, update those too. Then run `python3 sitegen/about_state.py` and `python3 sitegen/my_learning.py`.

## Check the recipe

```bash
goose recipe validate lesson-sources/se301-02/se301-site-study-note.yaml
```

## Re-render the primer

```bash
VIDEO_FONT_DIR=/path/to/fonts python3 lesson-sources/se301-02/primer-build.py   # needs XAI_API_KEY in the environment; never write it to a file
# update primer-chapters.json from the new videos/se301-02-goose-primer.vtt
python3 lesson-sources/se301-02/publish_page.py
python3 sitegen/stamp_versions.py .
python3 sitegen/my_learning.py
```

A re-render gives the MP4 a new version (first 8 hex of its SHA-256), so every reader sees it as unwatched. Commit the media before `publish_page.py` so the publish date comes from git. The video must keep making no Mac timing claim and must keep calling Studio picks plans.

## Authorship

The text was written for this lesson from the goose docs, the goose repository, Google's Gemma 4 model card, Apple's spec pages and the SE 301 playbook. It is not a quote from Clark and makes no claims about Clark's own machines beyond what the public SE 301 playbook already says.

# How to build Software Engineering 301, Lesson 2

Lesson: **Run goose on a MacBook Pro, then scale it to a Mac Studio**, Software Engineering 301.
Page: https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/

This is a text lesson with no video. The page, its Markdown twin, its AGENTS.md and the recipe file are written from this folder.

| File | What it is |
|---|---|
| `lesson.md` | The lesson body. Canonical text. Edit this. |
| `publish_page.py` | Writes the public `index.html`, `index.md` and `AGENTS.md`, and copies the recipe into the lesson folder. Holds the title, summary and rule. |
| `se301-site-study-note.yaml` | The recipe readers download. It must match the YAML block in `lesson.md` byte for byte. |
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

## If a video is added later

Record narration only after Clark approves the script and `facts.md`. Then follow the SE 301 Lesson 1 BUILD.md pattern (MP4, VTT and poster in `videos/`, `stamp_versions.py`, a `video_url` in `lessons.json`).

## Authorship

The text was written for this lesson from the goose docs, the goose repository, Google's Gemma 4 model card, Apple's spec pages and the SE 301 playbook. It is not a quote from Clark and makes no claims about Clark's own machines beyond what the public SE 301 playbook already says.

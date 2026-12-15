# SE 701 · Ambient intelligence

Edit labs.md. Separate labs with a horizontal rule. Each starts with a title, opening question and standing rule. The fictional day is software-engineering-701/day.csv. Keep all examples synthetic. The five sections of each film use the labels and diagrams in boards.txt. The final two paragraphs of the capstone share a scene. The publisher checks the captions against these scripts.

To reproduce the films use Pillow, FFmpeg, ffprobe and Inter variable from Google Fonts. Run `python3 lesson-sources/se701/render.py OUTPUT --font PATH_TO_INTER` for review boards, then add `--record` for xAI Clark narration. Use a private output folder outside the public site. The SE 601 and SE 701 renderers use XAI_API_KEY or the macOS Keychain service clarkhuang.github.io.xai-tts, account narration. Never put credentials or raw narration caches in the site. Copy only the final se701-*.mp4, se701-*.jpg and se701-*.vtt files into videos/. Captions use the measured clip duration and estimated phrase boundaries.

Run from a disposable checkout with Python-Markdown installed.

```sh
python3 lesson-sources/se701/publish_page.py
python3 sitegen/stamp_versions.py
python3 sitegen/about_state.py
SITE="$PWD" python3 sitegen/my_learning.py
python3 scripts/build_ai_index.py --search-only
python3 sitegen/check_discovery.py
python3 sitegen/check_site.py .
```

The shared navigation lives in sitegen/gen.py. When adding a course, update the checked-in pages from every independent publisher and verify both shared menus. Keep linked course cards in the homepage course section.

# SE 701 · Ambient intelligence

Edit labs.md. Separate labs with a horizontal rule. Each starts with a title, opening question and standing rule. The fictional day is software-engineering-701/day.csv. Keep all examples synthetic. These labs are available in written form and have no video, time or watched key.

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

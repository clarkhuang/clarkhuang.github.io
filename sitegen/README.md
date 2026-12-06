# Site generator

These scripts build the static HTML, CSS, Markdown twins, and `llms.txt` for this site.

```bash
# from the repository root
SITE=. python3 sitegen/gen.py
```

There is no build step on GitHub Pages: the generated files in the repo root are what gets published. Run the generator when you change lesson data, book copy, or styles, then commit the output.

`python3 sitegen/admin_page.py` renders the owner-only `/admin/` statistics page (noindex, never in the sitemap or `llms` catalogs; `scripts/build_ai_index.py` skips `admin`). The Pages head snippet and `assets/site.js` also send GA4 a `login` event and a hashed `user_id` for signed-in readers; see `integrations/reader-sync/README.md`.

The production site loads Google Analytics 4 (`G-F50XBTM25X` in `sitegen/gen.py`) with IP anonymization and ads personalization / Google Signals turned off. The tag must not fire on `/staging/` pages (the snippet skips them by path). Keep the “Use this page with your AI” prompt, `AGENTS.md`, and `llms.txt` so other people (and their AIs) can read the site without a browser. The public privacy note is at `/book/editorial-policy/#analytics`.

Publish dates come from git history (`media_dates.py`) and are baked into the HTML, JSON-LD (`VideoObject.uploadDate`), `lessons.json`, and Markdown twins at generate time. New tags for videos added since a reader's last visit are applied in `site.js` from first-party `last_visit` / `visit_ref` cookies; they are not sent to a server. After changing date or New-tag behavior, run `python3 sitegen/check_site.py .`, `python3 sitegen/test_watched_versions.py`, and `python3 sitegen/test_new_tags.py`.


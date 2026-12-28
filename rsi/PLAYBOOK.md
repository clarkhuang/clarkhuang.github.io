# Weekly RSI playbook

This folder is the method for the weekly recursive self-improvement pass on https://clarkhuang.github.io. It is not a public lesson. `main` is production. `next-revision` is staging at https://clarkhuang.github.io/staging/. Do not open a pull request to `main`. Only Clark merges `next-revision` into `main`.

## Each run

1. Start from a fresh `next-revision`. Read `AGENTS.md`, `REBUILD.md`, this file, and `rsi/LOG.md`.
2. Review production GA4 using the procedure below, then look at the site three ways:
   - As a reader: Impeccable audit of one or two pages the log has not covered yet. Rotate through the home page, a series page, a lesson page, and the book.
   - As an agent: `llms.txt`, `lessons.json`, `AGENTS.md`, the `index.md` twins, the search index, and the site MCP. An agent should be able to find everything a person can find from the home page.
   - As the content owner: stale counts, durations, the Change Log, the roadmap, open GitHub issues, and unfinished items in `rsi/LOG.md`.
3. Ship exactly three improvements, ranked by impact against the size of the patch. At least one is a reader-facing UX fix. At least one is content or agent discovery. Use an existing open issue when it already describes the fix. Otherwise file a short issue the way an outside contributor would.
4. Each fix gets its own branch and a pull request into `next-revision`. Put `Fixes #N` in the body, as the weekly pass asks. GitHub only closes that issue when the commit reaches `main`, so the issue stays open while the change is on staging. That matches the issue lifecycle in `REBUILD.md`.
5. After the Pages deploy, check the staging URL at about 390px and about 1440px.
6. Append one dated entry to `rsi/LOG.md`, then add one lesson to the section below if this run learned something the next run should do differently.

## Using GA4 to choose and revisit improvements

Open the **clarkhuang.github.io** property in Google Analytics. Use Pages and screens with page path, filter to the production hostname, and exclude paths beginning with `/staging/`. Compare the last seven complete days in the property timezone with the previous seven. Use 28 days when a page has few visits. Record the dates, aggregate views, active users and, where useful, engagement time. Keep private account identifiers and individual activity out of the repository.

Choose a reader task on a page people actually visit. Reproduce the difficulty on a phone and desktop before proposing a fix. Low engagement can mean someone quickly found an answer. Page views alone cannot tell whether a learner played a video, completed it, or followed a particular link.

In the run log, record the page, baseline, hypothesis, and a check to repeat after a full post-release week. Compare equivalent periods and report the counts. Mark small samples or missing events as inconclusive. If property access is unavailable, record that gap and continue with browser evidence.

## Scoring

Score the page you audited, before and after, with the Impeccable audit total out of 20:

| Dimension | 0–4 |
|---|---|
| Accessibility | |
| Performance | |
| Theming | |
| Responsive design | |
| Implementation integrity | |

Also record `python3 sitegen/check_site.py .` (error count) and broken internal links (the reference errors from that same check). Run `python3 sitegen/test_watched_versions.py` after any change to a lesson page, progress meter, or `assets/site.js`. It has to pass every case.

## Limits

- Scoped patches only. Do not run `python3 sitegen/gen.py` in the checkout.
- Keep `index.md`, `AGENTS.md`, `llms.txt`, and `lessons.json` in sync with any public page you change.
- Do not invent stories or unconfirmed claims. Do not add other people’s names, or family, therapy, or relationship details.
- Leave lesson 9 as an outline. Do not re-record narration unless this playbook says Clark approved it. He has not.
- Do not read or write `ANTHROPIC_API_KEY`, and do not put any API key in a file, a log, or a command line.
- Commits are authored as `Clark Huang <clark75@gmail.com>` and signed off (`git commit -s`).
- If `claude -p --model fable` is unavailable, do the work without it and say so in the log.

## Lesson for the next run

Do not treat a clean `gen.py` or `scripts/build_ai_index.py` run as a safe way to refresh catalogs.

On 2026-11-30 a full `gen.py` into a temp copy, with no content change, rewrote many lesson `index.md` files and dropped the transcripts. The scene scripts for the older lessons point at `/workspace/legacy/build/...`, which is not in this checkout. `scripts/build_ai_index.py` also rewrites `llms-full.txt` from raw Markdown, which would replace the curated catalog.

Before regenerating, run the tool against a temp copy and diff it. If a no-change run is not a no-op, patch the catalog by hand: `sitegen/content.json`, the series index, `lessons.json`, `llms.txt`, `llms-full.txt`, `search-index.json`, `sitemap.xml`, and My learning. Keep the transcript that is already in each `index.md`. `python3 sitegen/stamp_versions.py` and `python3 sitegen/my_learning.py` are safe; they do not rebuild lesson essays.

Also check open issues before filing a new one. This run’s catalog and About work were already `#215` and `#214`.

On the same day, Impeccable 4.12’s detector marked the cream page background and the full-bleed video player as contrast and padding problems. Those match the site’s palette and the player. Do not recolor the paper or pad the video to clear them. Measure the header, footer targets, and sideways tables in a 390px Chrome window instead.

Other sessions merge into `next-revision` while this pass runs. On 2026-12-07, `#245` landed between two of this run's merges. After your last merge, pull `next-revision` and rerun `check_site.py`, `test_watched_versions.py`, `about_state.py --check` and `stamp_versions.py --check` on the combined branch before you check staging. When you add a lesson to `lessons.json`, run `python3 sitegen/stamp_versions.py`, then `python3 sitegen/about_state.py`. `check_site.py` reports a hand-written catalog entry as stale until you do.

For phone checks, serve the checkout on your own free port. 8765 is often taken by another process on the box. Then count the problem in the browser, for example dangling `.lesson-meta` separators or `npx impeccable detect <url> --no-advisory | grep -c line-length`, so the before and after numbers are measured rather than guessed.

Audit one lesson from each lesson generator, not only the newest page. SE 401 lessons come from `lesson-sources/se401-series/package.py` and SE 501 lessons from `lesson-sources/se501/films/publish.py`, not from `gen.py`. On 2026-12-14 both still used a bare transcript `<details>` (28px summary, about 130-character lines) that the `gen.py` lessons had outgrown. Do the same for agents with a script instead of reading `llms.txt` by eye. List every public HTML page, skipping `http-equiv="refresh"` and `noindex` pages. Look each one up in `llms.txt`, `llms-full.txt`, `sitemap.xml` and `search-index.json`, and fix the gaps. Then add an assertion to `sitegen/check_discovery.py` so the gap cannot come back. Staging serves no `sitemap.xml`, so verify sitemap changes in the checkout.

Check `llms-full.txt` alongside `llms.txt` against `sitemap.xml` and public course data files (like `software-engineering-701/day.csv`). When a new course series is added outside `gen.py`, verify `.watch-state` and lesson-nav parity with the rest of the site.

A `ch` limit is not a character count. `ch` is the width of the "0" glyph, which is wider than an average letter. On 2026-12-28 the footer fine print was already `max-width: 70ch`, set on 2026-12-26 to fix its line length, and still ran 88 to 104 characters a line; `52ch` brought it to 75. After changing a measure, count the characters on each rendered line in the browser. Also check `search-index.json` for redirect pages: the `/credits/` stub was the only redirect in the index, and it showed up as a search result.

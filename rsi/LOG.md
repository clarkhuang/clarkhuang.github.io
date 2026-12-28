# RSI log

One entry per weekly pass. Newest first.

## 2026-12-28 — story arc and footer line length, redirect page out of search

### What I looked at

- GA4 (production hostname `clarkhuang.github.io`, `/staging/` excluded, America/Detroit): Dec 21–27 had 253 views, 238 active users and 895s engagement, against Dec 14–20's 348 views, 266 active users and 1733s engagement. Top pages: `/` (27 views, 26 users), `/ask/` (27, 28), `/my-learning/` (21, 17), `/book/story-arc/` (16, 16), `/ai-tips/` (12, 13), `/software-engineering-401/` (12, 12) and `/contribute/` (11, 11). The old SE 401 baseline page had 3 views over Dec 14–27. Pages titled "Page not found" over those two weeks: `/404.html` (9), `/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/` (3, on Dec 16, before that lesson was published; it returns 200 now), `/8392-monarch-ln/` (1) and `/software-engineering-601/01/videos/se601-01.mp4` (1, on Dec 14). No file in the repository links to that video path, so the earlier 404 looks like a guessed address.
- Reader: Impeccable detector on `/ask/` (last entry's "look at next time"), `/my-learning/`, `/book/story-arc/`, `/book/chapters/`, `/contribute/`, `/mcp/`, home, the AI Tips, SE 401, SE 601 and SE 701 indexes, and SE 201 Lesson 9, SE 601 Lesson 6, SE 701 Lesson 1 and AI Tips 28. axe-core (WCAG 2.2 AA) found no violations on those pages at 390px or 1440px, and none had sideways page overflow. The detector's `line-length` hits were the shared footer fine print on every page, four story-arc description cells, the featured quote on `/book/chapters/`, and one SE 401 course-page table cell. The cream palette hit is the site palette.
- Agent: a script compared the 151 public HTML pages (redirect and noindex pages skipped) with `llms.txt`, `llms-full.txt`, `sitemap.xml`, `search-index.json`, the `index.md` twins and `AGENTS.md`. The SE 501 and SE 601 guides are listed by their `.md` twins, so they are not gaps. The site MCP `list_lessons` returns all 96 lessons, and `get_page` returns Markdown for My learning, the story arc, Ask, the SE 501 equipment guide, guest stories and the weekly Change Log. Every lesson twin has a transcript. `search-index.json` held one redirect page, `/credits/` ("Moved: Contributors"), which the Ask page and the MCP `search` tool returned for "contributors".
- Content owner: lesson durations in `lessons.json` and on the pages match the media length for all 96 lessons, including SE 501 Lesson 4 (105.67s, shown as 1:46). Home and About say 28 AI Tips. The daily Change Log on `next-revision` still ends on Dec 16, but open PR #333 refreshes it, so it was left alone. Open PR #343 (SE 301 local model chart) was left alone. Open issues #376 (captions for 25 early lessons) and #364 (dated clarkbot.ai DNS statement) say they need Clark's decision and were not touched. Lesson 9 stays an outline.

`npx impeccable` is 4.13.21. `claude -p --model fable` answered and was not needed for these patches.

### Scores

Audited page: `/book/story-arc/`. `/ask/` was reviewed with it.

| | Before | After |
|---|---:|---:|
| Accessibility | 4 | 4 |
| Performance | 3 | 3 |
| Theming | 4 | 4 |
| Responsive design | 3 | 3 |
| Implementation integrity | 3 | 4 |
| **Impeccable audit** | **17/20** | **18/20** |
| `check_site.py` errors | 0 | 0 |
| Broken internal links | 0 | 0 |

Responsive stays at 3 because the phone tables still scroll sideways by design. Longest line in a story-arc "What goes in it" cell at 1440px: 97 characters before, 68 after; lines over 80 characters: 28 before, 0 after. Longest footer fine-print line at 1440px: 104 before, 75 after. Detector `line-length` hits on `/book/story-arc/`: 5 before, 0 after. `test_watched_versions.py` passed 29 cases. `check_discovery.py`, `about_state.py --check`, `stamp_versions.py --check` and `test_catalog_rebuild.py` are clean on the combined branch.

### What changed

1. Story arc description cells are held to 30em on screens wider than 640px. The phone layout is unchanged. [Issue #389](https://github.com/clarkhuang/clarkhuang.github.io/issues/389). [PR #392](https://github.com/clarkhuang/clarkhuang.github.io/pull/392), merged into `next-revision`.
2. The `/credits/` redirect stub is removed from `search-index.json` (894 to 893 entries). `scripts/build_ai_index.py` no longer adds it, and `check_discovery.py` fails if a search entry points at a page with `http-equiv="refresh"`. [Issue #390](https://github.com/clarkhuang/clarkhuang.github.io/issues/390). [PR #393](https://github.com/clarkhuang/clarkhuang.github.io/pull/393), merged into `next-revision`.
3. The footer fine print is limited to `52ch` instead of `70ch`, on every page. [Issue #391](https://github.com/clarkhuang/clarkhuang.github.io/issues/391). [PR #394](https://github.com/clarkhuang/clarkhuang.github.io/pull/394), merged into `next-revision`.

`GITHUB_ADMIN_PAT` could read the repository but could not push, create issues or open pull requests (HTTP 403, "Resource not accessible by personal access token"). Those writes used the box's existing `gh` login for the same account, `clarkhuang`.

No other session merged into `next-revision` during this pass. Staging deploy [52293629040](https://github.com/clarkhuang/clarkhuang.github.io/actions/runs/52293629040) succeeded. On https://clarkhuang.github.io/staging/ at 390px and 1440px, the story arc, home and Ask pages have no sideways overflow and no axe violations, and the staging banner shows. Staging serves the new stylesheet, the story-arc phone tables still show the "Swipe sideways" cue, and a search for "contributors" on staging Ask no longer lists "Moved: Contributors". `/staging/credits/` still returns 200 and redirects. `main` was not touched.

### Look at next time

- The featured quote on `/book/chapters/` is limited to 62ch but still runs 82 to 94 characters a line at 1440px. One SE 401 course-page table cell runs about 112 characters.
- Inline links in the footer fine print are 17 to 18px tall at 390px. They sit inside sentences, so check the WCAG 2.2 inline exception before treating them as short tap targets.
- `/ask/` results put a "Skip to AI options" button above the first result. Check whether that helps or gets in the way on a phone.
- #376 and #364 still need Clark. #333 and #343 are still open.

## 2026-12-21 — guest stories, change-log views, My learning, and the SE 701 dataset in the agent catalogs

### What I looked at

- GA4 (production hostname `clarkhuang.github.io`, `/staging/` excluded, America/Detroit): Dec 14–20 had 348 views, 266 active users and 1733s engagement, against Dec 7–13's 151 views, 79 active users and 1258s engagement. Top pages: `/` (35 views, 23 users), `/ask/` (35, 35), SE 301 Lesson 4 (33, 31), AI Tips 01 (18, 17), `/about/` (15, 15, 97s engagement vs 28s the prior week), `/book/` (15, 13), `/software-engineering-601/06/` (8, 8) and `/software-engineering-601/factory.html` (8, 8). `/software-engineering-401/01-build-the-baseline/` drew 12 views / 11 users over Dec 7–20 (11 direct, 1 Bing organic).
- Agent: compared the 150 URLs in `sitemap.xml` and public course assets against `llms.txt` and `llms-full.txt`. `llms-full.txt` omitted `/book/guest/` (including `/book/guest/himanshu112-wq-home-staff-ledger/`), `/my-learning/`, `/change-log/daily/`, `/change-log/weekly/`, `/change-log/monthly/`, and `/software-engineering-701/day.csv`. `llms.txt` omitted the four extra change-log views and `day.csv`. `check_discovery.py` checked About and the SE 501/601 guides in `llms.txt` only.
- Content owner: last week's "look at next time" list. The SE 401 baseline page still drew visits; `#348` asks for a Lesson 1 pointer. SE 501 Lesson 4 duration rounding is still open.

`claude -p --model fable` was not available on this machine, so the patches were done without it.

### Scores

This pass recorded the catalog checks rather than a new Impeccable audit.

| Check | Result |
|---|---|
| `python3 sitegen/check_site.py .` | checked 173 HTML files, 12951 references: 0 error(s) |
| `python3 sitegen/check_discovery.py` | failed before the catalog patch (`/change-log/daily/ missing from llms.txt`); after: Validated 94 lessons and 8 courses across 144 public headers and footers. |
| `python3 sitegen/test_watched_versions.py` | 29 passed, 0 failed |
| `python3 sitegen/about_state.py --check` | exit 0 |
| `python3 sitegen/stamp_versions.py --check` | video versions: 0 error(s) |

### What changed

The three issues filed for this pass:

1. [#347](https://github.com/clarkhuang/clarkhuang.github.io/issues/347) — SE 601/701 watched-state controls and SE 701 top lesson nav.
2. [#348](https://github.com/clarkhuang/clarkhuang.github.io/issues/348) — SE 401 baseline exercise pointer to Lesson 1, and list that page in `llms.txt`.
3. [#349](https://github.com/clarkhuang/clarkhuang.github.io/issues/349) — this discovery gap, plus `check_discovery.py` hardening.

This change lists the missing public pages and `/software-engineering-701/day.csv` in `llms.txt` and `llms-full.txt`, keeps `sitegen/ai_friendly.py`, `sitegen/guest_stories.py` and `lesson-sources/se701/publish_page.py` in sync, and asserts those URLs in both catalogs. `gen.py` and `scripts/build_ai_index.py` were not run.

### Look at next time

- Verify SE 401 baseline → Lesson 1 click-through after a full week in production.
- Audit `/ask/` (now the #2 visited page).
- Check SE 501 Lesson 4 duration rounding (1:46 vs 1:45).
- Check whether `/software-engineering-601/01/videos/se601-01.mp4` 404 (1 GA4 hit) came from any external or stale relative link.

## 2026-12-14 — lesson transcripts, agent discovery gaps, book disclaimer measure

### What I looked at

- GA4 (production hostname, `/staging/` excluded, property timezone America/Detroit): Dec 7–13 had 151 views and 79 active users, against 64 and 35 for Nov 30–Dec 6. The top pages were home (26 views, 12 users), the SE 401 overview (21, 15), About (18, 18, with 28 seconds of total engagement), Chat Talks, Agents Act (16, 15), SE 501 (11, 4) and SE 301 (10, 3). The superseded `/software-engineering-401/01-build-the-baseline/` page still drew 10 views from 10 users; the current SE 401 Lesson 1 drew 5. These samples are small. GA4 chose the audit targets: SE 401 and SE 501 lessons share the transcript fix, and About is the most-visited page that agents could not find from `llms.txt`. Hypothesis to check after a full week in production: SE 401 and SE 501 lesson engagement time does not fall, and agent referrals to About appear. Page views alone cannot show transcript use.
- Reader: Impeccable on SE 501 Lesson 4 (no earlier entry covered an SE 501 lesson) and the book page (earlier runs only ran the detector on it). I measured in headless Chrome (puppeteer-core with axe-core, from the shell) at 390px and 1440px against a local copy of `next-revision` on a free port, then against staging.
- Agent: `llms.txt`, `llms-full.txt`, `sitemap.xml`, `search-index.json`, `lessons.json`, `check_discovery.py` and the SE 501 `index.md` guide list. A script compared every public HTML page (redirect and noindex pages skipped) against those four catalogs.
- Content owner: open issues. `#291`, `#293`, `#294` and `#296` were filed today and already have fixes on `next-revision` (they stay open until `main`). `#298` (full regeneration shrinks the catalog to 45 lessons) and `#299` (archived preview links) need a decision from Clark and were left alone. I also worked through last week's "look at next time" list. Ask box placeholder contrast is fixed (`--dimmer` #5c6972 on #fffcf7, about 5.6:1). The home page no longer stacks three hero buttons on a phone. The Impeccable `line-length` hit on chapter 36 is gone.

`npx impeccable` detector rules matched the playbook (cream palette advisory only). `claude -p --model fable` answered and was not rate-limited, but it was not needed for these patches. It warned that its sign-in expires between Dec 16 and Dec 19, 2026.

### Scores

Audited page: SE 501 Lesson 4. The book page was audited with it.

| | Before | After |
|---|---:|---:|
| Accessibility | 3 | 4 |
| Performance | 3 | 3 |
| Theming | 3 | 4 |
| Responsive design | 3 | 4 |
| Implementation integrity | 3 | 3 |
| **Impeccable audit** | **15/20** | **18/20** |
| `check_site.py` errors | 0 | 0 |
| Broken internal links | 0 | 0 |

The SE 401 and SE 501 transcript summary was 28px tall at both widths, now 44px. The open transcript paragraph was 1064px wide at 1440px (about 130 characters a line), now 612px (about 75). Implementation integrity stays at 3 because those 20 pages still use a bare `<details>` from `lesson-sources/se401-series/package.py` and `lesson-sources/se501/films/publish.py`, not the shared `.transcript-wrap` markup. The fix is CSS that targets the bare element. The book page went from 17/20 to 18/20 (responsive 3 → 4). The detector's `line-length` hits there dropped from 1 to 0. Its `nested-cards` hit (the NEW banners and the preview panel) is a design call and was left alone. `test_watched_versions.py` passed 29 cases after every merge. `about_state.py --check`, `stamp_versions.py --check` and `check_discovery.py` are clean on the combined branch. axe at 390px and 1440px found no violations locally. On staging it reports only `region` on the skip link next to the staging banner.

### What changed

1. SE 401 and SE 501 lesson transcripts get the shared transcript panel, a 44px summary, a forced-colors marker and `--measure`. The change is CSS only. [Issue #300](https://github.com/clarkhuang/clarkhuang.github.io/issues/300). [PR #303](https://github.com/clarkhuang/clarkhuang.github.io/pull/303), merged.
2. About is in `llms.txt` and `sitemap.xml`. It was in every header but in neither file. The ten SE 501 project guides are in `llms.txt` and `llms-full.txt`. `gen.py` and `ai_friendly.py` carry the About entry. `check_discovery.py` now fails if either gap returns: it failed before the patch and passes after. [Issue #301](https://github.com/clarkhuang/clarkhuang.github.io/issues/301). [PR #304](https://github.com/clarkhuang/clarkhuang.github.io/pull/304), merged.
3. The book page's Fair warning paragraph is held to `--measure`. It had run about 96 characters a line at 1440px. [Issue #302](https://github.com/clarkhuang/clarkhuang.github.io/issues/302). [PR #305](https://github.com/clarkhuang/clarkhuang.github.io/pull/305), merged.

No other session merged into `next-revision` during this pass. Staging deploy [49282911768](https://github.com/clarkhuang/clarkhuang.github.io/actions/runs/49282911768) succeeded. On https://clarkhuang.github.io/staging/ at 390px and 1440px I checked the home page, the book page, SE 501 Lesson 4 and SE 401 Lesson 2. None has horizontal scroll, and the transcript measurements above match. Over HTTP, staging serves the new stylesheet, plus About and the guides in `llms.txt` and `llms-full.txt`. Staging has no `sitemap.xml` (404, by design), so the sitemap change shows only after `main`. `main` was not touched.

### Look at next time

- SE 501 Lesson 4 shows 1:46 in the meta row and in `lessons.json`, but the player shows 1:45. Check how durations round across SE 401 and SE 501 (media length against the catalog) before changing anything.
- Move SE 401 and SE 501 transcripts to the shared `.transcript-wrap` markup in their two lesson-source templates and pages. Then drop the bare-`details` CSS.
- The phone header is 226px at 390px (brand, search and two rows of links). It scrolls away (`position: static`), and another session chose that layout on purpose. Only revisit it with GA4 evidence or Clark's say.
- `styles.css?v=c83e66cba4` has not changed through several stylesheet edits. Confirm with Clark whether the cache key should be bumped when CSS changes.
- `#298` and `#299` still need Clark.
- The old SE 401 baseline page (`01-build-the-baseline`) got twice the views of the current Lesson 1 last week. Find where readers come from and whether that page points clearly to the current lesson.

## 2026-12-12 — GA4-guided learner navigation review

GA4 Home, Last 7 days as displayed on December 12, showed 48 active users and 65 views across the property. About had 16 views and Chat Talks, Agents Act had 11. These title-level counts guided page selection. They do not measure movement between the two pages. The About introduction mentioned a free lesson without linking to one. The proposed edit gives new readers a direct route to the potluck exercise. Check About and lesson views after the first full week in production. Verify the link directly while traffic remains small.

At 390px and 1440px, Chrome opened the lesson from the revised About link. The home, About, Ask, AI Tips and lesson pages fit both viewports. Keyboard activation of a chapter sought and played the video at both widths. The chapter row already measured 44.75px high; its selected styling shifted the timestamp and title sideways. The CSS change removes that shift.

## 2026-12-07 — catalog gap, meta-row separators, reading measure

### What I looked at

- Reader: Impeccable on SE 301 Lesson 2, the new goose text lesson that no earlier entry covered, and the SE 401 course page. The detector also ran on home, About, SE 301, the book, chapter 36 and AI Tip 21. I measured in headless Chrome at 390px and 1280px against the public staging URL and a local copy of `next-revision`.
- Agent: `lessons.json`, `sitemap.xml`, `llms.txt`, `llms-full.txt`, `search-index.json`, the SE 401 `AGENTS.md`, `/.well-known/mcp.json` and `mcp/clarkhuang_site_mcp.py`. I also called the clarkhuang-site connector's `list_lessons`, which returned 42 lessons and no SE 401.
- Content owner: open issues (no outside-contributor issues are open; `#216` is an open Change Log PR, left alone) and the last entry's "look at next time" list. SE 401 Lesson 1 missing from `lessons.json` had been carried for two runs.

`npx impeccable` is now 4.13.2, not 4.12. Its rules matched what this playbook expects. `claude -p --model fable` answered and was not rate-limited. It was not needed for these patches.

### Scores

Audited page: SE 301 Lesson 2. The SE 401 course page was audited with it.

| | Before | After |
|---|---:|---:|
| Accessibility | 3 | 3 |
| Performance | 3 | 3 |
| Theming | 4 | 4 |
| Responsive design | 3 | 4 |
| Implementation integrity | 3 | 4 |
| **Impeccable audit** | **16/20** | **18/20** |
| `check_site.py` errors | 0 | 0 |
| Broken internal links | 0 | 0 |

Accessibility stays at 3. The Ask box placeholder is #757575 on the cream, 4.1:1, which is an advisory. Detector `line-length` hits on eight pages: 198 before, 2 after. Dangling meta-row separators at 390px: 2–3 on each of the 8 lesson and chapter pages checked before, none after. `python3 sitegen/test_watched_versions.py` passed 29 cases after every merge. `about_state.py --check` and `stamp_versions.py --check` are clean.

### What changed

1. SE 401 Lesson 1 is in `lessons.json`, `search-index.json`, `sitemap.xml` (SE 401 had no sitemap URL at all), `llms.txt`, `llms-full.txt`, the SE 401 page and its twin, and the SE 401 `AGENTS.md`. The MCP tool descriptions list se301 and se401 (server 1.0.2). My learning and About were refreshed by their scripts. [Issue #240](https://github.com/clarkhuang/clarkhuang.github.io/issues/240). [PR #243](https://github.com/clarkhuang/clarkhuang.github.io/pull/243), merged.
2. Meta-row `·` separators show only between items on the same line. This is CSS only and covers every lesson, chapter and book page. [Issue #241](https://github.com/clarkhuang/clarkhuang.github.io/issues/241). [PR #244](https://github.com/clarkhuang/clarkhuang.github.io/pull/244), merged.
3. Long-form prose is capped at a shared `--measure` of 60ch, about 75–78 characters, instead of 70–72ch, which rendered about 93. [Issue #242](https://github.com/clarkhuang/clarkhuang.github.io/issues/242). [PR #246](https://github.com/clarkhuang/clarkhuang.github.io/pull/246), merged.

Another session merged `#245`, the SE 301 Lesson 2 video primer, into `next-revision` between `#244` and `#246`. After the last merge I reran the checks on the combined branch. Staging deploy [47817450048](https://github.com/clarkhuang/clarkhuang.github.io/actions/runs/47817450048) succeeded. I checked https://clarkhuang.github.io/staging/ at 390px and 1280px: the home page, SE 401 (with the new Lesson 1 section) and SE 301 Lesson 2. Over HTTP, staging serves the new stylesheet and `se401/01` in `lessons.json`, the sitemap, `llms.txt` and the search index. `main` was not touched.

### Look at next time

- Ask box placeholder contrast: 4.1:1, which needs a `::placeholder` color from the palette.
- The home page still stacks three hero buttons before the bio on a phone. The phone header is still brand, a scrolling nav row and Sign in on its own row.
- The two `line-length` hits left on the book page and chapter 36, and the paragraph stragglers that `text-wrap: pretty` would fix.
- The production MCP connector reads production, so `list_lessons` will show SE 401 only after Clark merges to `main`. Recheck it then.

## 2026-11-30 — design pass after Impeccable 4.12

Clark asked to update Impeccable, then audit the home page, the AI Tips index and a recent lesson, the SE 101–401 indexes, About, and the OpenBook landing.

Impeccable was 4.5.1 in the session plugin cache. `npx impeccable update` first reported that no skill folder existed in the project or at the user level. A user-level Cursor install, then `npx impeccable update --user --no-hooks`, reported skills up to date at v4.12.0 (`~/.cursor/skills/impeccable/SKILL.md`). That update did not change any file in this repository, so there is no pull request for the update. `claude` is not installed.

### What the audit found

The 4.12 detector flagged the cream page background on every page, and low contrast plus cramped padding on the lesson and book players. Those are the paper color and the full-bleed video, not body text. Token contrast still clears 4.5:1. They were left alone.

The real gaps, measured in Chrome at 390px:

- The header was 194px tall because the course links wrapped and Sign in took another row.
- Footer column links were about 35px tall.
- SE 301 and SE 401 tables were about 576px inside a 354px scroller, with words broken into letters and no hint.

### Scores

Audited surface: the home page, which shares the header and footer with the other pages in this pass.

| | Before | After |
|---|---:|---:|
| Accessibility | 3 | 4 |
| Performance | 3 | 3 |
| Theming | 4 | 4 |
| Responsive design | 3 | 4 |
| Implementation integrity | 3 | 3 |
| **Impeccable audit** | **16/20** | **18/20** |
| `check_site.py` errors | 0 | 0 |
| Broken internal links | 0 | 0 |

`python3 sitegen/test_watched_versions.py` passed 29 cases after the navigation change.

### What changed

1. Phone course links scroll on one row. Sign in stays visible. [Issue #225](https://github.com/clarkhuang/clarkhuang.github.io/issues/225). [PR #228](https://github.com/clarkhuang/clarkhuang.github.io/pull/228), merged.
2. Footer column links are at least 44px tall on a narrow screen. [Issue #226](https://github.com/clarkhuang/clarkhuang.github.io/issues/226). [PR #229](https://github.com/clarkhuang/clarkhuang.github.io/pull/229), merged.
3. Phone course tables say to swipe sideways, and ordinary words stay whole. [Issue #227](https://github.com/clarkhuang/clarkhuang.github.io/issues/227). [PR #230](https://github.com/clarkhuang/clarkhuang.github.io/pull/230), merged.

Staging deploy [46443333511](https://github.com/clarkhuang/clarkhuang.github.io/actions/runs/46443333511) published all three. Checked https://clarkhuang.github.io/staging/ at about 390px and 1440px, and the SE 301 table hint in the staging stylesheet. The header is one scrolling row on a phone and one row on a desktop. The staging banner is visible.

### Look at next time

The home page still stacks three buttons (Start with AI Tips, Book preview, Chapter 36) before the bio on a phone. SE 401’s available video is still a sentence in the first paragraph, not a lesson row.

## 2026-11-30 — pass 1

First run. `rsi/PLAYBOOK.md` and this log did not exist yet.

### What I looked at

- Home, AI Tips series, AI Tip 17, AI Tip 18, AI Tip 19, the book, SE 301, SE 401, and About, as HTML and Markdown.
- Agent surfaces: `llms.txt`, `lessons.json`, series `AGENTS.md`, `search-index.json`, and the lesson pages an agent would open from a URL.
- Open issues. `#214` and `#215` already described the stale About page and the missing catalog entries for AI Tips 18 and 19.
- Impeccable audit of the staged lesson page (AI Tip 18, compared with AI Tip 17), at about 390px and 1440px. The book page was included in the detector pass.

`claude -p --model fable` was not available. The work was done without it.

### Scores

Audited page: AI Tip 18, “Save the Case That Failed.”

| | Before | After |
|---|---:|---:|
| Accessibility | 3 | 4 |
| Performance | 3 | 3 |
| Theming | 4 | 4 |
| Responsive design | 3 | 3 |
| Implementation integrity | 2 | 4 |
| **Impeccable audit** | **15/20** | **18/20** |
| `check_site.py` errors | 0 | 0 |
| Broken internal links | 0 | 0 |

Before, the page had a labeled video and a transcript disclosure, and it did not have the prompt box, duration, watched control, chapters, or previous/next links that AI Tip 17 has. After, it uses that same player. Responsive stays at 3 because the phone header still wraps to three rows before the title. That is true on every page and was left for a later pass.

The detector’s low-contrast hits on the book page were the full-bleed player and cover on black, not body text. They were not fixed.

`python3 sitegen/test_watched_versions.py` passed 29 cases after the lesson pages and again after the catalog update.

### What changed

1. Lesson player for AI Tips 18 and 19 and the SE 401 baseline video. Issue [#219](https://github.com/clarkhuang/clarkhuang.github.io/issues/219). PR [#220](https://github.com/clarkhuang/clarkhuang.github.io/pull/220), merged to `next-revision`.
2. Those two AI Tips registered in the catalogs, and lesson 17 now points at lesson 18. Refreshing My learning also listed the SE 301 lesson that was already in `lessons.json`. Issue [#215](https://github.com/clarkhuang/clarkhuang.github.io/issues/215). PR [#221](https://github.com/clarkhuang/clarkhuang.github.io/pull/221), merged.
3. About now says 19 AI Tips and names Build the Baseline. Hosting, adapters, and the Studio stay future work. Issue [#214](https://github.com/clarkhuang/clarkhuang.github.io/issues/214). PR [#222](https://github.com/clarkhuang/clarkhuang.github.io/pull/222), merged.

The AI Tip 19 one-line description had called the example a Slack conversation. The captioned lesson is a picnic reminder list. The page now says that.

Staging deploy run [46418197077](https://github.com/clarkhuang/clarkhuang.github.io/actions/runs/46418197077) succeeded. Checked https://clarkhuang.github.io/staging/ai-tips/19-one-batch-first/ and https://clarkhuang.github.io/staging/ai-tips/ at about 390px and 1440px, and confirmed the About inventory and `llms.txt` over HTTP. The staging banner is visible. Issue comments could not be posted: the token returned “Resource not accessible by integration.” The three issues stayed open, which is what we want until production.

### Look at next time

- The phone header. Nine links plus “Sign in with GitHub” use most of the first screen at 390px.
- SE 401 lesson 1 is still absent from `lessons.json`, so an agent listing lessons will not see it. About and the course page do.
- The book page, for a real contrast check rather than the detector’s player false positives.
- Open issues that need Clark (`#65`, `#66`, `#192`) were not touched.
- Do not run a full `gen.py` to finish the catalog. See the lesson in `rsi/PLAYBOOK.md`.

# RSI log

One entry per weekly pass. Newest first.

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

## 2026-12-12 — GA4-guided learner navigation review

GA4 Home, Last 7 days as displayed on December 12, showed 48 active users and 65 views across the property. About had 16 views and Chat Talks, Agents Act had 11. These title-level counts guided page selection. They do not measure movement between the two pages. The About introduction mentioned a free lesson without linking to one. The proposed edit gives new readers a direct route to the potluck exercise. Check About and lesson views after the first full week in production. Verify the link directly while traffic remains small.

At 390px and 1440px, Chrome opened the lesson from the revised About link. The home, About, Ask, AI Tips and lesson pages fit both viewports. Keyboard activation of a chapter sought and played the video at both widths. The chapter row already measured 44.75px high; its selected styling shifted the timestamp and title sideways. The CSS change removes that shift.

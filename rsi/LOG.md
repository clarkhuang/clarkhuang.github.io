# RSI log

One entry per weekly pass. Newest first.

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

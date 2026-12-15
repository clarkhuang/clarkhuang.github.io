# Rebuild the site

This repository is the public site. `main` is production. `next-revision` is staging.

| Branch | What it is | URL |
|---|---|---|
| `main` | The live site | https://clarkhuang.github.io/ |
| `next-revision` | Staging preview (not the live site) | https://clarkhuang.github.io/staging/ |

A GitHub Actions workflow (`.github/workflows/deploy-pages.yml`) builds both branches on every push to `main` or `next-revision`, and on a manual **Run workflow**. Production files sit at the site root. The `next-revision` tree is copied to `/staging/`, with root-relative links rewritten so the preview is self-contained. Every staging page gets `<meta name="robots" content="noindex, nofollow">` and a visible “Staging preview — not the live site” banner. `/staging/` is disallowed in `robots.txt` and is kept out of `sitemap.xml` and `llms.txt`.

**Contributors and agents open PRs; only Clark merges to `main`; the site rebuilds from `main` via GitHub Pages; agent PRs target `next-revision`.** Only Clark merges `next-revision` into `main`.

## Generator commands

The published pages are static HTML. The generator lives in `sitegen/` (and, on the build machine, `/workspace/legacy/build/sitegen`). It reads lesson data and writes HTML, Markdown twins, `AGENTS.md`, `llms.txt`, `llms-full.txt`, `book.json`, and `lessons.json`.

From a checkout of this repository:

```bash
# Run in a disposable checkout with full history and published files
SITE="$PWD" python3 sitegen/gen.py
python3 sitegen/archive_indexes.py
python3 sitegen/check_discovery.py
python3 sitegen/check_site.py .
python3 scripts/check_hybrid.py
git diff --stat
```

The general generator owns AI Tips and SE 101–201. SE 301–701 have independent publishers. For the written labs follow the [SE 701 build instructions](lesson-sources/se701/README.md). For SE 601 follow [the course build instructions](lesson-sources/se601/README.md#site-build). Keep their checked-in catalog records, Markdown, discovery sections and sitemap in the checkout. For older recordings without a local render script, the published transcript and chapters supply the fallback. Review the diff before copying back intended outputs. Pages composes the checked-in files directly.

The archive index command adds navigation alongside the frozen preview sources. It leaves recordings and historical documents intact. Use the numbered scene files as inputs, excluding the index and agent instructions.

On the build machine used for narration and video:

```bash
SITE=/workspace/legacy/site python3 /workspace/legacy/build/sitegen/gen.py
```

Do not run `gen_extra.py` for a public build. It would add private pages that must not ship.

### Lesson video sources

Lessons that ship with their build source keep it in `lesson-sources/<lesson>/` (for example `lesson-sources/se201-01/`): the script generator, the scene script, the brief, a facts file listing every claim and where to check it, the caption builder, and the render timeline. Each folder has `BUILD.md`, `index.md`, and `AGENTS.md`. Lesson captions (`.vtt`) sit next to the MP4 in `videos/` and are set with the lesson's `captions` field in `sitegen/content.json`.

### Media versions (watched state)

`assets/site.js` keys the `watched`, `vpos`, and `book_pos` cookies on `<id>@<version>` (for example `watched=se201/01@1a2b3c4d`, `vpos=se201/01@1a2b3c4d:73.4`, `book_pos=preview@4226615c:31.2`). The version is the first 8 hex characters of the SHA-256 of the media file. It is stamped into the HTML as `data-video-version` on each `<video>`/`<audio>` and on every `data-watch-id`, `data-toggle-watched`, and `data-lesson-link` element, and as `data-video-versions` (same order as the ids) on each `data-progress` meter, so series and home pages can judge versions too. A re-rendered file gets a new version: readers see it as unwatched, with no stale resume offer. Keys without a version, and keys for an old version of media the page shows, are pruned when a page loads. The videobook and audiobook are separate files, so each keeps its own bookmark.

**After re-rendering any video or audio, run:**

```bash
python3 sitegen/stamp_versions.py          # rewrites only the version attributes, idempotent
python3 sitegen/check_site.py .            # fails if any page's version does not match its media file
```

`gen.py` calls the same `stamp_site()` at the end of a build, so both paths agree. `python3 sitegen/test_watched_versions.py` runs a headless-browser test of the whole flow against a temporary copy of the site.

### Publish dates and New tags

Every lesson video and the book videobook shows a publish date taken from git history: the first time that file landed on `main` (or on the current branch, for a staging-only video). If the current file bytes landed on a later calendar day (America/New_York), the page also shows “Updated <date>”. The same dates are written into VideoObject `uploadDate` / `dateModified` in the page JSON-LD, into `lessons.json` / `book.json`, and into the Markdown twins and `llms.txt`. `sitegen/media_dates.py` computes them at generate time, so a new video (for example the next AI Tips lesson) picks them up automatically.

A “New” tag is shown, in the browser only, on any video published or updated since the visitor's previous visit. A first-party `last_visit` cookie stores the start of the most recent visit; a session cookie `visit_ref` freezes the previous visit's timestamp for the whole browsing session so the tags do not vanish on the next page click. A first visit shows no New tags. Nothing is sent to a server. `python3 sitegen/test_new_tags.py` covers this flow. After a rebuild, `python3 sitegen/check_site.py .` also checks that dates and VideoObject `uploadDate` are present and match git when history is available.

When a lesson slug changes, leave a small redirect page (`index.html` with `noindex`, a canonical link, and a refresh to the new page, plus `index.md` and `AGENTS.md` pointing at the new address) in the old folder so live links keep working.

### Cover and book preview

```bash
python3 book-source/cover/render_cover.py
# Preview narration, loudnorm, videobook: see book-source/preview/REBUILD.md
```

The xAI API key, if needed for narration, stays in the environment as `XAI_API_KEY` and is never written to a file. In GitHub Actions, use the project secret `GROKBOT_CLARKBOT_XAI_KEY` for approved lesson narration. Map it to `XAI_API_KEY` only on the trusted speech step. Never supply it to pull request code or print it. The SE 401 review workflow pins the source revision and returns a review artifact. Check the pinned revision before a new run. Each narration run can spend xAI credits. Publishing requires separate approval.

### Compose production + staging locally (as the workflow does)

```bash
# After both branches exist locally, or using two checkouts:
python3 sitegen/compose_pages.py \
  --prod /path/to/main-checkout \
  --staging-src /path/to/next-revision-checkout \
  --out /tmp/site-out

# Preview locally
python3 -m http.server 8765 --bind 127.0.0.1 --directory /tmp/site-out
# Production: http://127.0.0.1:8765/
# Staging:    http://127.0.0.1:8765/staging/
```

`compose_pages.py` copies prebuilt files; it does not re-run the generator. Run `gen.py` on each branch first if the HTML is stale.

### Publish

1. Clark reviews the pull request and merges it into `next-revision`. Staging updates at https://clarkhuang.github.io/staging/.
2. Clark QAs staging (checklist below).
3. Only Clark merges `next-revision` into `main`. Production updates at https://clarkhuang.github.io/.
4. If the Actions deploy misbehaves, switch GitHub Pages back to the branch source (`main`, `/`) until it is fixed.

A tagged edition (`book-v0.1`, `book-v1.0`, …) is cut only when Clark approves that cut. See [book-source/VERSIONING.md](book-source/VERSIONING.md).

## QA checklist

Run this against production, and against staging after rewriting, before calling a rebuild done.

- [ ] **Links.** Home, series, lessons, book, contribute, copy-this, 404, footer and prompt-box links resolve. Staging links stay under `/staging/` and do not drop visitors onto the live tree by accident (except the “live site” banner).
- [ ] **HTML.** Pages are well-formed enough to open; the book cover renders; players load the preview audio and video.
- [ ] **Desktop and mobile screenshots.** Light and dark, a home page, a lesson, and the book page. Staging shows the banner.
- [ ] **Accessibility basics.** Images have descriptive alt text (especially the cover). The staging banner is visible and marked as a status. Captions are attached to the videobook. Keyboard can reach the prompt box and players.
- [ ] **AI twins / llms / AGENTS.** Every HTML page has `index.md` and `AGENTS.md`. `llms.txt` and `llms-full.txt` match the production tree and do not list `/staging/`. The “Use this page with your AI” box is on each page.
- [ ] **Media versions.** After any re-render, `python3 sitegen/stamp_versions.py` was run and `python3 sitegen/check_site.py .` passes (a re-rendered video must show as unwatched).
- [ ] **Media transcripts and captions.** `book-source/preview/transcript.md`, per-scene scripts, `videos/book-preview.vtt`, and chapter JSON are present and in sync with the audio/video.
- [ ] **Privacy grep.** Search the public tree (not `.git`) against the private name map. No real private-person names, no real company names in book/story context, no “memoir” framing on the book, no private paths (`legal/`, `*.private.md`, `interviews/`). The homepage bio and lesson transcripts may still use factual public details (for example Berkeley in a Software Engineering 101 lesson).
- [ ] **Noindex on staging.** Every staging HTML page has `noindex`. Root `robots.txt` has `Disallow: /staging/`. Staging is absent from the production sitemap and `llms.txt`.

Nothing goes live until Clark merges to `main`.

## Maintaining the public Change Log

Use a full checkout and Python 3.12 or later. Fetch `origin/main`, then run
`python3 sitegen/change_log.py --ref origin/main` from the repository root.
Pass `--repo /path/to/production-checkout --ref HEAD` to preview from a separate
checkout. Both site environments report production history. Direct commits and
merges on the first-parent path each appear once. The sequence begins at the
first commit. Dates use the commit’s integration time in America/Detroit.
The timestamp is independent of when the Pages deployment finished.

At release review, an editor or AI assistant should inspect each new mainline diff,
its merged PR and the resulting public pages. Write one sentence on what changed
for readers in `sitegen/change_log_editorial.json`, keyed by the short production
SHA. Write separate daily, ISO-week and calendar-month retrospectives explaining
the most significant outcome for that period. Cite production SHAs from that
period. Distinguish plans from shipped features. A new release appears immediately
in deployment builds with an editorial note pending until the reviewed copy lands.

Regenerate and inspect `change-log/history.json` plus each HTML and Markdown view.
The JSON is public and contains identical release records for all visitors.
It contains no reader activity. Commit the reviewed notes and generated pages
together, run `python3 sitegen/check_site.py .`, and review the staged result.

## Reviewing recorded lessons

Keep course descriptions aligned with the mission in About. Preserve recorded lessons during copy and layout changes. When a recording teaches something that conflicts with the mission or current AI engineering practice, find or open a correction issue. Include the lesson URL, timestamp and transcript excerpt, what has changed, a dated source or reproducible example, and the smallest proposed correction. Explain whether a text correction is sufficient or the recording needs revision. Present the issue to Clark and wait for his validation before rewriting the script, synthesizing narration, or replacing media. Track an approved revision through staging and production.

## Issue lifecycle

1. **Before staging.** Find the existing ticket for the deliverable or create one with observable acceptance criteria. List the issue numbers in the implementation and production PRs using neutral references such as `Refs #123`. Automatic closing keywords can close a ticket as soon as a PR merges, before the deployment succeeds.
2. **Verified on staging.** The releasing agent checks the actual staging page, API or workflow. Add a ticket comment with the implementation PR, deployed commit, staging link or workflow run and what passed. Keep the ticket open. Record missing checks or partial delivery explicitly.
3. **Verified on production.** The agent promoting the release owns reconciliation. After deployment, check each ticket against its acceptance criteria on the production system. For changes spanning Pages and Reader, verify both deployments. Comment with the release PR, deployed commit or workflow run, live evidence and verification result. Close fully delivered tickets as completed. A merge, green CI or a staging URL alone is insufficient.
4. **Exceptions and retries.** Keep blocked, partial, editorial-decision and ongoing feedback tickets open until their own completion conditions are met. Preserve the author’s reserved issues. If a release rolls back delivered work, reopen the affected ticket and link the rollback. Before retrying a release update, check the thread for the same deployment evidence to avoid duplicate comments.

### SE 201 hybrid search

Run these commands at the repository root with Python 3, Python-Markdown for the lab renderer, and Node 22.12+ for the cross-runtime regression check.

```sh
python3 sitegen/hybrid_lab.py
python3 scripts/build_ai_index.py --search-only
python3 scripts/check_hybrid.py
python3 sitegen/check_site.py .
```

The committed model is a compressed, whole-word adaptation of [MinishLab potion-base-8M](https://huggingface.co/minishlab/potion-base-8M), derived from [Model2Vec](https://github.com/MinishLab/model2vec). See assets/search-model.LICENSE. Normal reindexing works offline. Only to recreate the model, run `python3 scripts/pack_search_model.py` with network access. It pins the revision and verifies both SHA-256 hashes. For model changes, bump the identifier in the packer and both rankers, then regenerate the index. Never add reader records, private sources or query logs to the build. The optional MongoDB design in the lab is for a larger dataset.

MCP clients using a saved copy need the updated mcp/clarkhuang_site_mcp.py (1.1.0) and a process restart. The server reads and caches the public index and word table in memory. Browser clients download the table on their first hybrid or vector search. If the table is unavailable they can still search by keyword.

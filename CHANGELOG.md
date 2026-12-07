# Changelog

## book-v0.1 — 2026-11-22

First public teaser for a smaller test audience, before a wider social launch.

- Production site: learning series (AI Tips, Software Engineering 101 and 201) plus the Silicon Valley C Players preview.
- Narrator in the story chapters is the fictional Charlie Hack (initials C.H.), with Clark Huang as author. Takedown requests: clark75-7bw9ct@mail.grokbot.com.
- Videobook and audiobook preview (about 2:33), narrated in Clark's AI voice. Names of private people and real companies have been removed from the teaser; the book is framed as an embellished fictional dramatization.
- OpenBook contribution path: "Contribute with your AI" and "Copy this for yourself" pages, issue templates, and contributor terms.
- Corrections and takedown policy published. Previous editions will be kept as named tagged releases.

All notable changes to the site and to *Silicon Valley C Players* are listed here. The book is versioned like software. Edition tags look like `book-v0.1`.

## [Unreleased]

Work in progress on the `next-revision` branch, until Clark approves cutting the next edition.

- Weekly design and discovery pass (2026-12-07). SE 401 Lesson 1, **Build the Baseline**, is now in `lessons.json`, the search index, the sitemap, `llms.txt` and the SE 401 page, so the site MCP and agents can find it (#240). The `·` separators under lesson and chapter titles no longer hang at the end of a wrapped line (#241). Long-form paragraphs keep to about 75 characters a line (#242). Staging only until Clark approves production.

- Software Engineering 301, **Lesson 2: Run goose on a MacBook Pro, then scale it to a Mac Studio**. It has a detailed written lesson and, added on staging, a 2:22 narrated video primer that covers the same plan with no Mac timings. The lesson covers the open-source goose agent with built-in local inference, a Gemma 4 model chosen for each memory tier for tool calling, the site's read-only MCP server as the first extension, and a downloadable recipe that is validated and rerun. A Mac Studio plan covers larger models, parallel subagents, `goose serve` over a private TLS connection, and a cloud fallback only for chosen steps. Model sizes are file sizes from `goose local-models search` on December 7, 2026. The one recorded run used a CPU-only Linux box. Catalogs, llms.txt, the SE 301 page, home, About and My learning list it, including the primer's captions and transcript. `sitegen/my_learning.py` now accepts a lesson without a video. Staging only until Clark approves production.

- Chapter 17b, **Building Blocks**, videobook and narration now include the race-day story after the Boston qualifier: a 20-week training calendar, the same gel, water, and shoes in training and on race day, a “nothing new on race day” card, a calm start line, and a long-run chart capped at 20–21 miles with 26.2 reserved for race day. About 10:24. Staging only until Clark approves production.

- Chapter 17b, **Building Blocks**, adds a short race-day beat at the 2023 Boston qualifier (REVEL Mt Charleston, 3:03:55): twenty weeks of training, one shot that year, nothing new on race day, long runs of 20 or 21 miles rather than 26, and race day as just another Saturday, in Clark's words. The videobook was not re-rendered for this pass. Chapter 15, **CTO, Again and Again**, now has Clark's work-side version as a story beat: when foundations are stable, BFCM is just another Thursday; the chicken-and-pig Scrum fable (involved vs committed); hold others accountable; don't listen to the noise. It cross-references Chapter 17b. The company-by-company stories in Chapter 15 are still needed. Staging only until Clark approves production.

- Book chapter 17b, **Building Blocks**, staging follow-up: the false grip is redrawn so the hands wrap the bottom of the rings (straps attach at the top). The triathlon arc is a distance ladder — sprint (Challenge Miami: 750 m / 20 km / 5 km), Olympic (St. Anthony's: 1.5 km / 40 km / 10 km), half (Challenge Daytona: 1.2 / 56 / 13.1 mi), and a full Ironman (2.4 / 112 / 26.2) only as something ahead. No triathlon dates or times. Jump-rope scenes use a real rope (handles and a flexible arc, not a hoop) and build from single unders to penguin jumps to double unders; he is just starting triple unders and can knock out a few, only useful after 100 unbroken doubles. Progressive overload is illustrated with the legend of Milo of Croton (Greek, 6th century B.C., cited to Encyclopaedia Britannica as legend), then bodyweight work, added load, and a clean and jerk. Staging only until Clark approves production.

- Book chapter 17b, **Building Blocks**, now cites and links public Instagram posts and reels that support beats already in the chapter (early CrossFit 9, Open 21.3/21.4, double unders, Carlsbad and Mesa, Boston, the 2024 Quarterfinals work after Boston, strict ring muscle-ups, and the 50th-birthday chipper). Posts that name triathlon races, or that include family, a partner, or other people's names, are not linked. Staging only until Clark approves production.

- Book chapter 17b, **Building Blocks**, rewritten start to finish as a v1 draft with a full-chapter videobook and audio track. The fitness arc now includes the ring muscle-up and the false grip, double unders and the six-year progression to unbroken sets under fatigue, the running ladder through the Carlsbad half, the swim and bike ladders, half triathlons and a full triathlon (2.4-mile swim, 112-mile bike, 26.2-mile run), and the official marathon results already on the record. Half and full triathlons are kept unnamed and undated. The videobook uses stick-figure animation (muscle-ups, gymnastics, jump rope, general weightlifting including the clean and jerk, swim, bike, and run). Staging only until Clark approves production.

- Added a featured 75th-percentile line, in Clark's wording, to the “From the back cover” section on the book page and echoed it in the Introduction (preview). The book catalog description in `book.json`, `llms.txt`, and `llms-full.txt` carries the same line. The book preview video and audio were not re-recorded.

- Book chapter 17b, **Building Blocks**, drafted as a text-only v0: a nonfiction interlude in Clark's own voice, in “Themes along the way,” after Chapter 17 and before reserved Chapter 18. Numbered 17b so existing chapter numbers and the Chapter 36 URL stay put. No videobook yet. Builds on [issue #67](https://github.com/clarkhuang/clarkhuang.github.io/issues/67) without closing it. Clark later confirmed the Age-Group Quarterfinals year as 2024 and filled in the vision board (guitar, piano, retiring by 50, and some business-specific things). The home page now also mentions the Chapter 36 pre-release and links to it.

- Every video now shows a publish date (from git history: when it first landed on `main`). Re-rendered videos also show an Updated date when the current file landed on a later day. A New tag marks videos published or updated since the visitor's previous visit, using first-party `last_visit` and `visit_ref` cookies (a first visit shows no New tags; the cutoff stays for the whole browsing session). The same dates are in JSON-LD, `lessons.json`, `book.json`, and the Markdown twins. Staging only until Clark approves production.

- Contributors page at `/contributors/` (machine-readable `contributors.json`, `CONTRIBUTORS.md`, and `index.md` / `AGENTS.md` twins). `/credits/` now redirects there. [@himanshu112-wq](https://github.com/himanshu112-wq) is credited for the [issue #80](https://github.com/clarkhuang/clarkhuang.github.io/issues/80) feedback that led to the reworded “AI writes essentially all the code” claim and the book's editorial policy. Any outside contribution that lands is credited on this page in the same pull request.

- Book preview follow-up: struck “Stay humble. Stay curious,” and in that passage added the better father, brother, sister, and daughter. A new scene, with a new videobook ladder graphic, adds that software engineering was never about writing code: writing code was the tedious part of building your ideas, abstraction is key, and each part is data in, some logic, and data out. About 2:59. Staging only until Clark approves production.

- Added Google Analytics 4 on the production site (property `clarkhuang.github.io`, measurement ID `G-F50XBTM25X`), with IP anonymization and no ads signals. Staging pages under `/staging/` do not send hits. The footer no longer says “No analytics, no third-party scripts”; it links to a privacy note on the [editorial policy](https://clarkhuang.github.io/book/editorial-policy/#analytics) page.

- Mid-book preview re-recorded (about 2:39) so the narration matches the own-workflow wording and flows more like Clark talking. A follow-up re-record makes the letter A in “A Things,” “A players,” and “an A thing” sound like the letter (/eɪ/), not “eye,” and fully re-renders the videobook so the pictures, captions, and timing match. Staging only until Clark approves production.

- Clarified the book preview claim: “AI writes essentially all of the code” is Clark's own workflow (the code he ships), not a measured team result or a prediction. Chapter 20 of the outline no longer says “100% of the code.” That claim is now also in the mid-book preview narration and captions ([issue #80](https://github.com/clarkhuang/clarkhuang.github.io/issues/80)). Fixed a staging rewrite bug that left some `AGENTS.md` Markdown URLs pointing at production.

- Public story arc and chapter list for Silicon Valley C Players (`/book/story-arc/`), with a machine-readable outline at `book-source/outline.json`. The book is framed as two halves: the career arc, then the site and future directions. Chapter 32 now describes Software Engineering 201 as ten lessons, with lesson 10 a capstone and lesson 9 still an outline.
- Public editorial policy for the book (`/book/editorial-policy/`): how conflicting recollections are handled, how claims and sources are tracked, and a per-edition changelog of changed claims and sources. Book backlog started in `book-source/BACKLOG.md`. Guest-story path added in `book-source/guest/` and CONTRIBUTING.md ([issue #80](https://github.com/clarkhuang/clarkhuang.github.io/issues/80))

- Book teaser rewrite and matching videobook preview
- OpenBook working source, issue templates, and self-updating agent workflow
- Site design upgrade
- Software Engineering 201 retitled “From Loop to Enterprise Systems”: new intro and a re-planned eight-lesson path from one AI loop to AI-native enterprise systems
- New Software Engineering 201 lesson 1, “Build the Whole System, AI-Native” (video, captions, transcript, and build source in `lesson-sources/se201-01/`). The earlier lesson 1, “From Loop to Graph”, is folded into lesson 2 (outline); old lesson URLs redirect to their new pages
- Software Engineering 201 path tightened: lesson 2 is now “Decompose the System into a Graph” (old address redirects), lesson 1, 6, and 7 summaries tie each step to the path from one loop to enterprise systems, and lesson 1's chapter sources in `sitegen/content.json` point at `lesson-sources/se201-01/`
- Software Engineering 201 lessons 2 and 3 recorded: “Decompose the System into a Graph” and “Parallel Agents, One Integration” (video, captions, chapters, rule, transcript, and build source in `lesson-sources/se201-02/` and `lesson-sources/se201-03/`). The series now has 3 of 8 lessons available; lesson 2 keeps its related-reading credit and the link to the earlier recording
- Workflow fixes: `cut-edition.yml` parse error; contributor-credits PRs now target `next-revision`
- Software Engineering 201 restructured into nine lessons. New lesson 1, “Four Eras of Building Systems” (video, captions, chapters, rule, transcript, and build source in `lesson-sources/se201-01/`): how building whole systems changed over thirty years, one lens, and four things that never changed
- Software Engineering 201 lessons renumbered: the recorded lessons are now 2 (“Build the Whole System, AI-Native”), 3 (“Decompose the System into a Graph”) and 4 (“Parallel Agents, One Integration”), re-rendered with only the title, rule and closing clips re-narrated; their build sources moved to `lesson-sources/se201-02/` to `se201-04/`. Outlines 5–9 rewritten. Every old lesson address redirects straight to its new page. The series now has 4 of 9 lessons available
- Software Engineering 101 lesson 10 re-rendered with a new “What's next” ending that hands off to 201, and now has captions
- Watched ticks and saved positions are now keyed per video version (`se201/01@<first 8 hex of the file's SHA-256>`), so a re-rendered video or audio shows as unwatched again; older unversioned entries are dropped. After re-rendering media, run `python3 sitegen/stamp_versions.py` (`check_site.py` now fails if a version is stale)
- Software Engineering 201 lessons 5 to 8 recorded: “Governance: Where People Decide”, “Quality, Feedback, and Observability”, “Skills as Building Blocks” and “Routines, Pipelines, and Integration” (video, captions, chapters, rule, transcript, and build source in `lesson-sources/se201-05/` to `lesson-sources/se201-08/`). The series now has 8 of 9 lessons available; lesson 9 is still an outline
- Software Engineering 201 lesson 10 recorded: “Capstone: One Feature, End to End” (video, captions, chapters, rule, transcript, notes on what the video simplifies, and build source in `lesson-sources/se201-10/`). The series is now ten lessons with 9 of 10 available; lesson 9 is still an outline, and its text now leads into the capstone
- Software Engineering 201 lesson 9 recorded: “Agents That Operate Enterprise Systems” (video, captions, chapters, rule, transcript, notes on what the video simplifies, and build source in `lesson-sources/se201-09/`). The series now has 10 of 10 lessons available; lesson 10's note about lesson 9 now says it covers the operator in full, and the story arc's “Also planned” list no longer says lesson 9 is an outline
- Software Engineering 201 lessons 1 and 8 re-rendered with one scene re-narrated each for the ten-lesson series (lesson 1's path now lists the capstone; lesson 8's close says “That's next” instead of “That's the last lesson”); captions for lessons 1, 8 and 10 spell EDI, CTO and ID without dots
- Software Engineering 201 lesson 2 re-rendered with its path scene re-narrated so it ends on the lesson 10 capstone (video now 3:58); the series wording in `AGENTS.md`, the home page and the AI-readable files now ends “with a capstone that builds one feature end to end”; lesson 10's rule card uses the “In full:” format; a missing period restored in lesson 7's captions (PR #86)
- Agent dogfooding fixes (issues #88–#94): a first-party, read-only site MCP server (`/mcp/`, `/.well-known/mcp.json`) with lesson, transcript, caption, media-check, search and issue-draft tools; `/redirects.json` and a 404-page redirect for old Software Engineering 201 video, caption and poster addresses; a “Site or lesson problem” issue form; `video_version` and `watched_key` for every lesson video in `lessons.json`; `<time datetime>` durations that match the visible text; and lesson 9's summary now calls it “the last step before the capstone”

## [v0.1-wip] — 2026-11-22

What is live on [clarkhuang.github.io](https://clarkhuang.github.io) today, before the first tagged book edition.

### Added

- AI Tips, lessons 1–16
- Software Engineering 101, lessons 1–10
- Software Engineering 201, lesson 1 (lesson 2 is still an outline)
- AI-friendly layer: `llms.txt`, `AGENTS.md` at every level, Markdown `index.md` twins, and a copy-paste “Use this page with your AI” prompt
- Public book teaser page for *Silicon Valley C Players*

### Changed

- AI Tips lessons 1–2 and Software Engineering 101 lessons 1–2 re-recorded in the current Clark voice, so the series sound consistent

## Unreleased: fiction framing (Nov 22, 2026)

- The book is now framed as an **embellished fictional dramatization** that may or may not be based on true stories. Added `DISCLAIMER.md`, `TAKEDOWN.md`, `book-source/NAMING-POLICY.md`, a `takedown-request` issue template, and contributor terms (DCO sign-off, warranties, consent to fictionalization) in `CONTRIBUTING.md`.
- Story-world names in the outline and issues replaced with fictional ones.

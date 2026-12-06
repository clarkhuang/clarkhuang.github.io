# How this book is edited

HTML page: https://clarkhuang.github.io/book/editorial-policy/

The HTML version of this page has a “Use this page with your AI” box at the top. Copy the prompt below into ChatGPT, Claude, Grok, or any other chat tool:

> Read https://clarkhuang.github.io/llms.txt and https://clarkhuang.github.io/book/editorial-policy/index.md (plus https://clarkhuang.github.io/book/editorial-policy/AGENTS.md). Summarize this page, then act as my guide to Clark Huang's site: list related lessons, answer my questions citing page URLs, and quiz me if I ask. Also read https://clarkhuang.github.io/llms-full.txt, https://clarkhuang.github.io/book.json, and the preview transcript at https://clarkhuang.github.io/book-source/preview/transcript.md. Cite chapter titles or timestamps. Charlie Hack is the fictional narrator; Clark Huang is the author. Do not identify real people or companies behind the fictional names.

This is the editorial policy for *Silicon Valley C Players*. I'll keep it short, and I'll change this page when the process changes.

This page, and the clarified “AI writes essentially all the code” wording in the changelog, were added after feedback from [@himanshu112-wq](https://github.com/himanshu112-wq) in [issue #80](https://github.com/clarkhuang/clarkhuang.github.io/issues/80). See [Contributors](/contributors/).

## Story chapters and the how-to half

The story chapters are an embellished fictional dramatization. Names are changed. The Foreword and Part Five (How to Work Now) are nonfiction: my own views, with real, cited sources. That split is also in the [disclaimer](https://github.com/clarkhuang/clarkhuang.github.io/blob/main/DISCLAIMER.md).

## Conflicting recollections

People remember the same days differently. If you were there and your memory does not match what's on the page, [file a correction](https://github.com/clarkhuang/clarkhuang.github.io/issues/new?template=correction.yml) or [share your side](https://github.com/clarkhuang/clarkhuang.github.io/issues/new?template=new-story.yml). I will read it. I may keep more than one account in view rather than quietly picking a winner. I will not invent a resolution I do not have.

Story chapters may still be fictionalized. Sending a recollection is not a promise that the published scene will match anyone's memory word for word.

## How claims and sources are tracked

In the nonfiction half, a claim should have a source, or be clearly marked as my view. I will not treat "in my view" as the same thing as a measured result.

When a claim or a source in a published edition changes, it is recorded in the changelog below: what it used to say, what it says now, and which edition made the change.

The current public preview is the starting point for this log. This page is the policy going forward. I am not describing a formal process from earlier drafts.

## Claims and sources changelog

This log starts with the current public preview on the site. Earlier preview files are kept in the repository under `book-source/preview/archive/`. When a later edition changes a published claim or source, it will be listed here.

### Current public preview

- **Was:** “In my view, AI now writes essentially all of the code,” and in the chapter 20 outline, “Clark's view is that AI now writes 100% of the code.”
- **Now:** “In my own work, AI now writes essentially all of the code I ship. That is my workflow, not a measured team result or a general industry figure.”
- **Why:** [Issue #80](https://github.com/clarkhuang/clarkhuang.github.io/issues/80), point 4, raised by [@himanshu112-wq](https://github.com/himanshu112-wq). Clark clarified this is his own workflow, not a measured result or a prediction.

### Editorial policy (24 November 2026)

- **Added:** This public editorial policy, including how conflicting recollections are handled and this changelog of claims and sources.
- **Why:** [Issue #80](https://github.com/clarkhuang/clarkhuang.github.io/issues/80), point 7, raised by [@himanshu112-wq](https://github.com/himanshu112-wq).

### Mid-book preview re-record (24 November 2026)

- **Edition:** The previous mid-book recording is archived in `book-source/preview/archive/book-v0.2/` (2:24). That recording still said the earlier line, “In my view, AI now writes essentially all of the code.”
- **Now:** The audiobook, videobook, and captions match the own-workflow wording: “In my own work, AI now writes essentially all of the code I ship. That's how I work. Not a measured team result. Not a general industry figure.”
- **Also:** The letter A in “A players” and “A Things” is now spoken as the letter, not the article. Captions and transcripts still write “A players.” The line-by-line script revision is in `book-source/preview/REVISION-2026-11-24.md`.

## Privacy and analytics

This applies to the whole site, not only the book. The production site uses Google Analytics 4 to see which pages people read. IP addresses are anonymized. Google Signals and ads personalization are off, so the tag is not used for advertising. Watched-lesson progress, resume positions, and a last-visit timestamp stay in first-party cookies in your browser; they are not sent to Google. The last-visit cookie is used only to mark videos published or updated since your previous visit with a New tag. On a first visit, no New tags are shown. The comparison time is kept for the whole browsing session so the tags do not disappear when you open the next page. Pages under `/staging/` do not send analytics hits.

When you sign in with GitHub, Google Analytics counts the sign-in using an anonymous ID, a one-way hash of your GitHub account number. Your GitHub handle, name and email are never sent to Google. The reader service stores your handle, sign-in times and saved lesson progress, which only the site owner can see.

When you visit a published page, your browser may send one background request to the reader service so sign-in starts sooner. The service receives ordinary connection details such as your IP address. The request omits cookies, account information and the page address. A local timestamp limits requests to one per service per 15 minutes. Browsers that signal Save-Data, Global Privacy Control or Do Not Track skip it.

Questions or a correction: [contribute with your AI](/contribute/), or see [takedowns](https://github.com/clarkhuang/clarkhuang.github.io/blob/main/TAKEDOWN.md). The OpenBook process is also in the [book preview](/book/) and in [VERSIONING.md](https://github.com/clarkhuang/clarkhuang.github.io/blob/main/book-source/VERSIONING.md).

## For agents

- This page: https://clarkhuang.github.io/book/editorial-policy/index.md
- This folder’s agents file: https://clarkhuang.github.io/book/editorial-policy/AGENTS.md
- Site index: https://clarkhuang.github.io/llms.txt
- Site agents: https://clarkhuang.github.io/AGENTS.md

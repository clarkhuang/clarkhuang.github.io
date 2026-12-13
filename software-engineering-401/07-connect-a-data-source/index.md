# Connect a data source

_Software Engineering 401 · Lesson 7_

HTML page: https://clarkhuang.github.io/software-engineering-401/07-connect-a-data-source/

The HTML version of this page has a “Use this page with your AI” box at the top. Copy the prompt below into ChatGPT, Claude, Grok, or any other chat tool:

> Read https://clarkhuang.github.io/llms.txt and https://clarkhuang.github.io/software-engineering-401/07-connect-a-data-source/index.md (plus https://clarkhuang.github.io/software-engineering-401/07-connect-a-data-source/AGENTS.md). Summarize this page, then act as my guide to Clark Huang's site: list related lessons, answer my questions citing page URLs, and quiz me if I ask.

- Series: [Software Engineering 401](https://clarkhuang.github.io/software-engineering-401/index.md)
- Series agents file: [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md)
- Site index: [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt)
- This folder’s agents file: [https://clarkhuang.github.io/software-engineering-401/07-connect-a-data-source/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/07-connect-a-data-source/AGENTS.md)
- Video (MP4): https://clarkhuang.github.io/videos/se401-07.mp4
- Duration: 2:02 (121.6 seconds)
- Published: Dec 12, 2026
- Poster: https://clarkhuang.github.io/videos/posters/se401-07.jpg
- Captions (WebVTT): https://clarkhuang.github.io/videos/se401-07.vtt

## Chapters

- [0:00] Sharing the link
- [0:17] Build a tiny fixture
- [0:36] Calculate the expected answers
- [0:57] Limit the query
- [1:20] Test the cache
- [1:40] Revoke while work is queued

[Architecture diagram](https://clarkhuang.github.io/lesson-sources/se401-series/review/diagrams/SE401-07-architecture.png)

## The lesson

How can two people open one app and see different records?

## The rule

Authorize reads, totals, exports and refreshes as the current viewer. Recheck access on cache hits and deny stale grants.

This rule is written so an AI agent can follow it as a standing instruction.


## Transcript

Two employees open the same gift review page. One works across both funds. The other can see only Fund A. If the application runs every query as its creator, a perfectly ordinary shared link can disclose records the second employee should never see.

Create three fictional gifts. The first belongs to Fund A and totals sixty dollars. The second belongs to Fund B and totals forty. The third spans both funds and totals a hundred. For this exercise, a viewer must have access to every fund in a gift to see that record.

Work out the answers before writing the query. The first reviewer sees three gifts totaling two hundred dollars. The second sees one gift worth sixty. Hide the mixed gift entirely. Even a summary showing two hidden rows could disclose information, so calculate counts and totals after permission checks.

Offer one named operation with typed inputs instead of arbitrary query text. Verify the viewer, limit the returned columns and cap the query cost. Google sign-in establishes identity. Reading BigQuery needs separate authorization. If the organization hasn't approved delegated access, stay with your fictional records.

Load the page as the first reviewer. Without clearing the cache, open it as the second. If both see two hundred dollars, investigate how results are stored. Include the viewer, current grant version and query in the cache key. Recheck authorization before returning anything, even on a cache hit.

Schedule a test refresh for the first reviewer. Remove Fund B access before the job runs. A report prepared under the old grant must never be delivered. Recompute with current permissions or stop the job. Compare the page, export and scheduled result against the source. They should all respect the same boundary.

## For agents

Read [AGENTS.md](https://clarkhuang.github.io/software-engineering-401/07-connect-a-data-source/AGENTS.md) in this folder, [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md) for the series, and [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt) for the whole site.

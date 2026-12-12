# Hand it to another team

_Software Engineering 401 · Lesson 10_

HTML page: https://clarkhuang.github.io/software-engineering-401/10-hand-it-to-another-team/

The HTML version of this page has a “Use this page with your AI” box at the top. Copy the prompt below into ChatGPT, Claude, Grok, or any other chat tool:

> Read https://clarkhuang.github.io/llms.txt and https://clarkhuang.github.io/software-engineering-401/10-hand-it-to-another-team/index.md (plus https://clarkhuang.github.io/software-engineering-401/10-hand-it-to-another-team/AGENTS.md). Summarize this page, then act as my guide to Clark Huang's site: list related lessons, answer my questions citing page URLs, and quiz me if I ask.

- Series: [Software Engineering 401](https://clarkhuang.github.io/software-engineering-401/index.md)
- Series agents file: [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md)
- Site index: [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt)
- This folder’s agents file: [https://clarkhuang.github.io/software-engineering-401/10-hand-it-to-another-team/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/10-hand-it-to-another-team/AGENTS.md)
- Video (MP4): https://clarkhuang.github.io/videos/se401-10.mp4
- Duration: 2:03 (123.2 seconds)
- Published: Dec 12, 2026
- Poster: https://clarkhuang.github.io/videos/posters/se401-10.jpg
- Captions (WebVTT): https://clarkhuang.github.io/videos/se401-10.vtt

## Chapters

- [0:00] The second team test
- [0:18] Specify a different outcome
- [0:38] Reuse the platform
- [0:59] Measure the cost
- [1:19] Restore before retiring
- [1:41] The final handoff

[Architecture diagram](https://clarkhuang.github.io/lesson-sources/se401-series/review/diagrams/SE401-10-architecture.png)

## The lesson

Can a second department succeed without custom infrastructure?

## The rule

Have a second team build, recover and retire an app with the shared controls. Verify that other teams retain access and that retired resources stop generating usage.

This rule is written so an AI agent can follow it as a standing instruction.


## Transcript

Your donor services team has a working preview. Now hand the platform to facilities. They need a supply request tracker. Give them the portal address and the operating guide. Watch where they get stuck. Every step that requires the original engineer is something the platform still needs to teach or automate.

Facilities requests twelve boxes. Seven are available. The app should show a shortage of five and ask a coordinator to review it. It must never place an order. Import request seventeen twice. You still expect one request and one shortage. This is the retry lesson in another department.

Create a new application folder with its own specification, roles and examples. Reuse sign-in, the isolated build worker and the release checks. Confirm that the facilities coordinator can see supply requests but cannot open the gift register. Sharing a platform should never create a new path to donor information.

Suppose forty builds cost twelve dollars in our fictional pilot. That's thirty cents per build on average. A fifteen dollar allowance leaves three dollars before outstanding reservations. If a new job could cost four dollars, stop it before starting. Use the estimate for admission and reconcile actual charges afterward.

Export the schema, request identifiers and permitted records without credentials. Restore them into a clean test environment. Reapply access rules before opening it. Compare the record count, the shortage of five and the duplicate import behavior. Have the backup owner perform the recovery using only the written guide.

Suspend the supply app. Stop scheduled work, revoke its grants and retire its resources under the retention policy. Verify that no new usage appears and gift review still works. Your final demonstration is a second team building, operating, recovering and retiring its own application. That's the platform you set out to build.

## For agents

Read [AGENTS.md](https://clarkhuang.github.io/software-engineering-401/10-hand-it-to-another-team/AGENTS.md) in this folder, [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md) for the series, and [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt) for the whole site.

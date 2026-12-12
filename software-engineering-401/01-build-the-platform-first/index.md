# Build the platform first

_Software Engineering 401 · Lesson 1_

HTML page: https://clarkhuang.github.io/software-engineering-401/01-build-the-platform-first/

The HTML version of this page has a “Use this page with your AI” box at the top. Copy the prompt below into ChatGPT, Claude, Grok, or any other chat tool:

> Read https://clarkhuang.github.io/llms.txt and https://clarkhuang.github.io/software-engineering-401/01-build-the-platform-first/index.md (plus https://clarkhuang.github.io/software-engineering-401/01-build-the-platform-first/AGENTS.md). Summarize this page, then act as my guide to Clark Huang's site: list related lessons, answer my questions citing page URLs, and quiz me if I ask.

- Series: [Software Engineering 401](https://clarkhuang.github.io/software-engineering-401/index.md)
- Series agents file: [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md)
- Site index: [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt)
- This folder’s agents file: [https://clarkhuang.github.io/software-engineering-401/01-build-the-platform-first/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/01-build-the-platform-first/AGENTS.md)
- Video (MP4): https://clarkhuang.github.io/videos/se401-01.mp4
- Duration: 2:49 (168.83 seconds)
- Published: Dec 12, 2026
- Poster: https://clarkhuang.github.io/videos/posters/se401-01.jpg
- Captions (WebVTT): https://clarkhuang.github.io/videos/se401-01.vtt

## Chapters

- [0:00] Build the platform first
- [0:12] Who runs what?
- [0:28] Read the architecture
- [0:45] Start with a question
- [0:58] A gift with a missing answer
- [1:14] Turn the gap into a test
- [1:30] What builds the app?
- [1:46] One repository, many apps
- [2:00] Share the app safely
- [2:15] Three possible reference apps
- [2:30] Your first architecture test

[Architecture diagram](https://clarkhuang.github.io/software-engineering-401/architecture.png)

## The lesson

How does an employee turn a request into a private app that respects each viewer’s permissions?

## The rule

Check the builder’s authority before accepting a change. Check each viewer’s permissions again when the app reads data. Prove both decisions with fictional records before connecting a live source.

This rule is written so an AI agent can follow it as a standing instruction.


## Transcript

Imagine you work at a nonprofit. A gift arrived this morning, and two funds could receive it. You want a tool that flags missing instructions. What would your organization need to put that tool in your hands?

An administrator connects Google Cloud and a private GitHub repository. The platform team sets budgets, models and access rules. Employees use a website. They can build and test an app with their work account, without handling provider keys.

Look at the top row. Google checks who signed in. The portal checks the request and reserves a budget before it queues a build. In the middle, an isolated coding agent proposes a change. At the bottom, the running app asks what the current viewer may see.

You type, show me gifts that need a second look. The portal checks for a tool your team already uses. If one exists, propose a change. Otherwise, agree on an example that the new app must handle.

A fictional gift totals one thousand dollars. The instructions assign six hundred to Fund A. That leaves four hundred. Should the app send the rest to Fund B? Pause here. What evidence would authorize that decision?

The app can calculate the difference. It cannot infer the donor's intent. Flag the missing instruction and leave the ledger alone. Save that example as a test. If an update silently fills in Fund B, the platform should reject the change.

Behind the portal, a worker starts an isolated T3 session. The platform selects a coding model approved for this task. The model gets fictional records and a schema. A separate service submits the proposed change to the organization's GitHub repository.

A second team builds a follow-up queue. Both apps use the same permission checks. Each has its own release history. Change a label and test the form. Change a shared permission check and test every app that depends on it.

One reviewer can see both funds. A colleague can see only Fund A. Both open the same app. The gateway checks each viewer's permissions. The colleague must learn nothing about restricted gifts, even from totals or exports.

Try three reference apps. One flags missing instructions. Another compares a proposed split with a sample accounting entry. A third tracks follow-up questions. Test all three with fictional records, without connecting a live donor account.

Sketch the path from sign-in to preview. Mark where the platform checks identity, approves a tool and limits data access. Now revoke one user's access and refresh. If the old preview still reveals a gift, you have found a failed test.

## For agents

Read [AGENTS.md](https://clarkhuang.github.io/software-engineering-401/01-build-the-platform-first/AGENTS.md) in this folder, [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md) for the series, and [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt) for the whole site.

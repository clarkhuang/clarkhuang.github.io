# Build the employee console

_Software Engineering 401 · Lesson 6_

HTML page: https://clarkhuang.github.io/software-engineering-401/06-build-the-employee-console/

The HTML version of this page has a “Use this page with your AI” box at the top. Copy the prompt below into ChatGPT, Claude, Grok, or any other chat tool:

> Read https://clarkhuang.github.io/llms.txt and https://clarkhuang.github.io/software-engineering-401/06-build-the-employee-console/index.md (plus https://clarkhuang.github.io/software-engineering-401/06-build-the-employee-console/AGENTS.md). Summarize this page, then act as my guide to Clark Huang's site: list related lessons, answer my questions citing page URLs, and quiz me if I ask.

- Series: [Software Engineering 401](https://clarkhuang.github.io/software-engineering-401/index.md)
- Series agents file: [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md)
- Site index: [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt)
- This folder’s agents file: [https://clarkhuang.github.io/software-engineering-401/06-build-the-employee-console/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/06-build-the-employee-console/AGENTS.md)
- Video (MP4): https://clarkhuang.github.io/videos/se401-06.mp4
- Duration: 1:56 (116.2 seconds)
- Published: Dec 12, 2026
- Poster: https://clarkhuang.github.io/videos/posters/se401-06.jpg
- Captions (WebVTT): https://clarkhuang.github.io/videos/se401-06.vtt

## Chapters

- [0:00] Start in the portal
- [0:17] Make the request testable
- [0:37] Choose an eligible model
- [0:57] Keep the workspace disposable
- [1:16] Show progress people can use
- [1:36] Run a real acceptance test

[Architecture diagram](https://clarkhuang.github.io/lesson-sources/se401-series/review/diagrams/SE401-06-architecture.png)

## The lesson

Can an employee create a preview with only a work login?

## The rule

Agree on a test and cost limit before starting an isolated build. Keep credentials outside the workspace and preserve the last working preview.

This rule is written so an AI agent can follow it as a standing instruction.


## Transcript

Imagine you work in donor services. You open the company portal and type, show me gifts that need a second look. Before creating a new application, the portal searches the tools you're allowed to see. It finds a gift register. Would a new review tab solve your problem?

Ask one question. What should the new tab do when the instructions are incomplete? The employee supplies the thousand dollar example. Show an editable specification with the expected four hundred dollar gap, the proposed audience and a cost limit. Approving this screen authorizes a private preview.

The platform checks which coding providers may handle this work. Compare only the approved models that passed the task tests and fit the remaining allowance. Start an isolated T3 session with the selected provider. If none qualify, explain the constraint instead of quietly sending the request elsewhere.

Give the worker a fresh workspace, a limited copy of the source and fictional examples. Keep repository credentials in a separate broker. When the agent proposes a patch, the broker checks changed paths. Reject an attempted edit to the release workflow even if the requested form also works.

Show the employee what happened in plain language. For example, the draft disappeared after refresh, so your previous preview is still available. Offer a retry, a comparison and a cancel button. Each should refer to the same recorded job. Closing the browser should never start a second build.

Ask a colleague to rename the review tab, compare both versions and restore the first. Then cancel a second build and verify that tool calls stop. A saved response can demonstrate the interface. Claim a working T3 integration only after an actual isolated session produces the tested patch.

## For agents

Read [AGENTS.md](https://clarkhuang.github.io/software-engineering-401/06-build-the-employee-console/AGENTS.md) in this folder, [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md) for the series, and [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt) for the whole site.

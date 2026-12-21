# Build the Baseline

_Software Engineering 401 · Optional exercise_

This is an earlier optional exercise. Continue with [Lesson 1: Build the platform first](https://clarkhuang.github.io/software-engineering-401/01-build-the-platform-first/index.md).

HTML page: https://clarkhuang.github.io/software-engineering-401/01-build-the-baseline/

The HTML version of this page has a “Use this page with your AI” box at the top. Copy the prompt below into ChatGPT, Claude, Grok, or any other chat tool:

> Read https://clarkhuang.github.io/llms.txt and https://clarkhuang.github.io/software-engineering-401/01-build-the-baseline/index.md (plus https://clarkhuang.github.io/software-engineering-401/01-build-the-baseline/AGENTS.md). Summarize this page, then act as my guide to Clark Huang's site: list related lessons, answer my questions citing page URLs, and quiz me if I ask.

- Series: [Software Engineering 401](https://clarkhuang.github.io/software-engineering-401/index.md)
- Series agents file: [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md)
- Site index: [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt)
- This folder’s agents file: [https://clarkhuang.github.io/software-engineering-401/01-build-the-baseline/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/01-build-the-baseline/AGENTS.md)
- Video (MP4): https://clarkhuang.github.io/videos/se401-01-build-the-baseline.mp4
- Duration: 1:55 (115.9 seconds)
- Published: Nov 27, 2026
- Poster: https://clarkhuang.github.io/videos/posters/se401-01-build-the-baseline.jpg
- Captions (WebVTT): https://clarkhuang.github.io/videos/se401-01-build-the-baseline.vtt

## Chapters

- [0:00] Write the handoff first
- [0:09] The source notes
- [0:33] What earns a pass
- [0:45] The flawed draft
- [1:23] Your turn

## The lesson

Use a fictional shift log to build the first test for a member app. Try scoring the sample handoff before the answer appears.

## The rule

Write a handoff you would trust, score it against the source notes, then apply the same checks to a model’s draft.

This rule is written so an AI agent can follow it as a standing instruction.


## Transcript

Imagine the evening coordinator has thirty seconds to tell tomorrow's crew what changed. Before choosing an AI model, write one handoff you would trust.

Read these three lines. Jo owns the crate pickup. The key has a location. The driver is still unconfirmed. Pause here and write the handoff you would give the morning crew.

Here is one reference answer. It keeps the owner and deadline, points back to the source lines, and leaves the open question open. Save your version before looking at a model draft.

Decide now what earns a pass. Could someone act on the deadline? Can you trace every statement? Would an unknown assignment still look unknown? These checks work with any model.

Score this deliberately flawed draft. It sounds efficient: Jo drives Route B at nine. But that sentence joined two unrelated facts. Someone reading it might stop looking for a driver.

Mark the exact claim that failed. Keep the original notes, reference answer, rubric, draft and decision together. When you run a real model, add its version, elapsed time and the edits the coordinator made.

Here’s the rule to take with you. A handoff is ready when the next person can act on it and trace each claim to the notes. If nobody has a driver yet, the handoff should still say so.

Your turn. Write three fictional shift notes and leave one assignment open. Write your own handoff first. Then give the notes to a model and score its reply. Did it preserve the gap? Keep both answers and your score.

You now have a baseline: one small example you can trust. Bring it with you as the app grows. When you change a prompt or try another model, run those notes again and see what changed. See you in the next lab.

## For agents

Read [AGENTS.md](https://clarkhuang.github.io/software-engineering-401/01-build-the-baseline/AGENTS.md) in this folder, [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md) for the series, and [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt) for the whole site.

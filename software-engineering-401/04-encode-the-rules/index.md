# Encode the rules

_Software Engineering 401 · Lesson 4_

HTML page: https://clarkhuang.github.io/software-engineering-401/04-encode-the-rules/

The HTML version of this page has a “Use this page with your AI” box at the top. Copy the prompt below into ChatGPT, Claude, Grok, or any other chat tool:

> Read https://clarkhuang.github.io/llms.txt and https://clarkhuang.github.io/software-engineering-401/04-encode-the-rules/index.md (plus https://clarkhuang.github.io/software-engineering-401/04-encode-the-rules/AGENTS.md). Summarize this page, then act as my guide to Clark Huang's site: list related lessons, answer my questions citing page URLs, and quiz me if I ask.

- Series: [Software Engineering 401](https://clarkhuang.github.io/software-engineering-401/index.md)
- Series agents file: [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md)
- Site index: [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt)
- This folder’s agents file: [https://clarkhuang.github.io/software-engineering-401/04-encode-the-rules/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/04-encode-the-rules/AGENTS.md)
- Video (MP4): https://clarkhuang.github.io/videos/se401-04.mp4
- Duration: 1:53 (113.09 seconds)
- Published: Dec 12, 2026
- Poster: https://clarkhuang.github.io/videos/posters/se401-04.jpg
- Captions (WebVTT): https://clarkhuang.github.io/videos/se401-04.vtt

## Chapters

- [0:00] A policy that survives a model change
- [0:15] Sort preferences from limits
- [0:34] Resolve conflicting instructions
- [0:57] Enforce at the operation
- [1:15] Carry context between agents
- [1:32] Test the rule in both directions

[Architecture diagram](https://clarkhuang.github.io/lesson-sources/se401-series/review/diagrams/SE401-04-architecture.png)

## The lesson

What survives when an employee switches AI tools?

## The rule

Enforce mandatory rules at the operation itself. Check the current grant on every request and test the same allow and deny cases across assistants.

This rule is written so an AI agent can follow it as a standing instruction.


## Transcript

An employee asks an assistant to export every gift to a spreadsheet. The assistant refuses. Then the employee switches coding tools and asks again. Where does the organization keep the rule that makes both requests reach the same decision?

Start with two rules. The team likes the newest records first. The organization forbids exporting restricted gifts. A user can change the sort order. Nobody can relax the export restriction by writing an instruction in a project file. Label which settings are preferences and which are mandatory.

Imagine somebody belongs to finance and outreach. A finance grant allows reading assigned gifts. An outreach rule excludes donor details from exports. These are different operations. Resolve the actor, resource and requested action together. Where a mandatory restriction applies, it wins. Missing authority means stop.

Write a test that calls the export operation directly, without asking a model. Send the same request from the console and through an agent tool. The data gateway must reject both. Save the decision, policy version and request identifier without copying the donor record into the log.

Now switch assistants halfway through the work. The new session should find the issue, the approved scope and the failing test in the repository. It should fetch current grants again. A sentence in yesterday's conversation saying somebody approved access is never enough to grant it today.

Run three checks. Read one permitted gift. Try exporting a restricted one. Revoke the original read grant and repeat the first request in both sessions. If you deny everything, the first test fails. If an old session keeps its access, the last test fails. Keep all three as release checks.

## For agents

Read [AGENTS.md](https://clarkhuang.github.io/software-engineering-401/04-encode-the-rules/AGENTS.md) in this folder, [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md) for the series, and [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt) for the whole site.

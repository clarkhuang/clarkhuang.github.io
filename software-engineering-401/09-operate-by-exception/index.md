# Operate by exception

_Software Engineering 401 · Lesson 9_

HTML page: https://clarkhuang.github.io/software-engineering-401/09-operate-by-exception/

The HTML version of this page has a “Use this page with your AI” box at the top. Copy the prompt below into ChatGPT, Claude, Grok, or any other chat tool:

> Read https://clarkhuang.github.io/llms.txt and https://clarkhuang.github.io/software-engineering-401/09-operate-by-exception/index.md (plus https://clarkhuang.github.io/software-engineering-401/09-operate-by-exception/AGENTS.md). Summarize this page, then act as my guide to Clark Huang's site: list related lessons, answer my questions citing page URLs, and quiz me if I ask.

- Series: [Software Engineering 401](https://clarkhuang.github.io/software-engineering-401/index.md)
- Series agents file: [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md)
- Site index: [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt)
- This folder’s agents file: [https://clarkhuang.github.io/software-engineering-401/09-operate-by-exception/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/09-operate-by-exception/AGENTS.md)
- Video (MP4): https://clarkhuang.github.io/videos/se401-09.mp4
- Duration: 2:02 (121.6 seconds)
- Published: Dec 12, 2026
- Poster: https://clarkhuang.github.io/videos/posters/se401-09.jpg
- Captions (WebVTT): https://clarkhuang.github.io/videos/se401-09.vtt

## Chapters

- [0:00] What earns an automatic release?
- [0:18] Define a release policy
- [0:39] Calculate the error budget
- [1:00] Contain one bad release
- [1:18] Remember the data
- [1:37] Run the incident drill

[Architecture diagram](https://clarkhuang.github.io/lesson-sources/se401-series/review/diagrams/SE401-09-architecture.png)

## The lesson

When should an automatic release stop?

## The rule

Automate only within an approved release policy. Stop when evidence is missing or the error budget is exhausted. Test rollback with the current data schema.

This rule is written so an AI agent can follow it as a standing instruction.


## Transcript

A spelling fix and a request for access to another fund arrive together. Should they travel through the same release process? Separate them. A reversible wording change may qualify for an automatic release. A new data permission needs a decision from the person responsible for that data.

For this simulation, let the organization preapprove a narrow class of changes. Require a tested artifact, a healthy observation period in staging and a scheduled release window. A missing report or an active hold blocks promotion. An agent cannot grant itself an exception by changing its own instructions.

Here is a simplified reliability budget. In a fixed sample of a thousand requests, the target is ninety nine percent success. That permits ten failures. Eight have already occurred. You have two left. If two more fail, the allowance is exhausted. Pause the next routine promotion under this example policy.

Suppose version four stops saving explanations. Place gift review on hold and restore the previous tested artifact. Leave the follow-up queue running if it is unaffected. If the error comes from a shared service, check the other consumers before deciding how wide the hold should be.

Before switching versions, ask whether the old application can still read today's data. An optional field might be harmless. Removing a field the old version requires can make rollback fail. Rehearse recovery from a clean copy. Restoring the program alone cannot undo a bad data change.

Run the release twice in simulation. First, remove the evidence and verify the release stops. Then supply valid evidence, simulate the failure and time the recovery. Verify a saved explanation survives. Keep the issue, agent session, release fingerprint and recovery result together so another operator can reconstruct the incident.

## For agents

Read [AGENTS.md](https://clarkhuang.github.io/software-engineering-401/09-operate-by-exception/AGENTS.md) in this folder, [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md) for the series, and [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt) for the whole site.

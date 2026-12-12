# Rehearse provisioning

_Software Engineering 401 · Lesson 2_

HTML page: https://clarkhuang.github.io/software-engineering-401/02-rehearse-provisioning/

The HTML version of this page has a “Use this page with your AI” box at the top. Copy the prompt below into ChatGPT, Claude, Grok, or any other chat tool:

> Read https://clarkhuang.github.io/llms.txt and https://clarkhuang.github.io/software-engineering-401/02-rehearse-provisioning/index.md (plus https://clarkhuang.github.io/software-engineering-401/02-rehearse-provisioning/AGENTS.md). Summarize this page, then act as my guide to Clark Huang's site: list related lessons, answer my questions citing page URLs, and quiz me if I ask.

- Series: [Software Engineering 401](https://clarkhuang.github.io/software-engineering-401/index.md)
- Series agents file: [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md)
- Site index: [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt)
- This folder’s agents file: [https://clarkhuang.github.io/software-engineering-401/02-rehearse-provisioning/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/02-rehearse-provisioning/AGENTS.md)
- Video (MP4): https://clarkhuang.github.io/videos/se401-02.mp4
- Duration: 1:52 (112.08 seconds)
- Published: Dec 12, 2026
- Poster: https://clarkhuang.github.io/videos/posters/se401-02.jpg
- Captions (WebVTT): https://clarkhuang.github.io/videos/se401-02.vtt

## Chapters

- [0:00] The missing reply
- [0:16] Give the request an identity
- [0:35] Record before sending
- [0:54] Recover the missing resource
- [1:12] Run the offline exercise
- [1:31] Try to take it over

[Architecture diagram](https://clarkhuang.github.io/lesson-sources/se401-series/review/diagrams/SE401-02-architecture.png)

## The lesson

How do you retry a build without paying twice?

## The rule

Record the owner and intent before provisioning. Reconcile an uncertain result before retrying. Reject requests that reuse an operation ID with a different owner or payload.

This rule is written so an AI agent can follow it as a standing instruction.


## Transcript

You click Create preview. The spinner stops, and the portal says the request timed out. Should you click again? Imagine the cloud provider already created the service, but the reply never reached your worker. A second click could leave you paying for two previews.

Give this request a stable name. We'll call it build forty two. Save the owner, environment, requested version and cost limit together. If the same request arrives again, return its status. If somebody changes the version while reusing the name, reject the mismatch.

Here's another place a crash matters. The database saves the job, then the worker stops before sending a message. Write a pending message in the same transaction. A dispatcher can find it later. This pattern is called an outbox. A duplicate delivery still needs a safe handler.

On restart, look up the provider's existing service by a stable identifier. Check its owner and configuration. If it matches, record the service and continue with storage. If the provider can't tell you whether creation succeeded, pause and investigate before spending again.

Open the course repository. Run the Python exercise shown here. It closes a temporary database after the simulated service appears. Then it reopens the database and retries twice. Count the rows. You should find one service and one database for the first project.

Now try the same project as a second owner. Both reading and claiming it should fail. The local exercise proves those checks and the retry count. It cannot prove how a real provider handles lost replies. Save that case for your adapter tests. Next, we'll decide where those tests belong.

## For agents

Read [AGENTS.md](https://clarkhuang.github.io/software-engineering-401/02-rehearse-provisioning/AGENTS.md) in this folder, [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md) for the series, and [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt) for the whole site.

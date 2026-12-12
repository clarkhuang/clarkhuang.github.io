# Prepare Google Cloud

_Software Engineering 401 · Lesson 5_

HTML page: https://clarkhuang.github.io/software-engineering-401/05-prepare-google-cloud/

The HTML version of this page has a “Use this page with your AI” box at the top. Copy the prompt below into ChatGPT, Claude, Grok, or any other chat tool:

> Read https://clarkhuang.github.io/llms.txt and https://clarkhuang.github.io/software-engineering-401/05-prepare-google-cloud/index.md (plus https://clarkhuang.github.io/software-engineering-401/05-prepare-google-cloud/AGENTS.md). Summarize this page, then act as my guide to Clark Huang's site: list related lessons, answer my questions citing page URLs, and quiz me if I ask.

- Series: [Software Engineering 401](https://clarkhuang.github.io/software-engineering-401/index.md)
- Series agents file: [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md)
- Site index: [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt)
- This folder’s agents file: [https://clarkhuang.github.io/software-engineering-401/05-prepare-google-cloud/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/05-prepare-google-cloud/AGENTS.md)
- Video (MP4): https://clarkhuang.github.io/videos/se401-05.mp4
- Duration: 1:57 (117.2 seconds)
- Published: Dec 12, 2026
- Poster: https://clarkhuang.github.io/videos/posters/se401-05.jpg
- Captions (WebVTT): https://clarkhuang.github.io/videos/se401-05.vtt

## Chapters

- [0:00] Start with an empty page
- [0:15] Inventory the project
- [0:34] Read the infrastructure plan
- [0:56] Separate service identities
- [1:16] Verify the Google front door
- [1:37] Prove the boundary

[Architecture diagram](https://clarkhuang.github.io/lesson-sources/se401-series/review/diagrams/SE401-05-architecture.png)

## The lesson

Can you prove the pilot is private before loading data?

## The rule

Inspect the target project and review the infrastructure plan before making changes. Prove that only authorized users can reach the private pilot before adding data.

This rule is written so an AI agent can follow it as a standing instruction.


## Transcript

Your first cloud deployment should display a single sentence. Welcome to the pilot. If an employee outside the pilot can see it, stop there. You have learned something important before uploading a single gift record or paying for a model call.

Ask the administrator for the project identifier, approved region and pilot group. Check billing, enabled services and organization restrictions using read-only access. If you cannot inspect a setting, record it as unknown. A successful project lookup tells you very little about who can deploy.

Review the proposed infrastructure changes before applying them. Suppose the plan adds your private service and replaces a database another team owns. Reject the plan. Correct the resource names or state ownership. Verify that a second plan leaves existing resources untouched. Establish a cleanup owner and a spending limit.

Give the build process permission to write its container image. Give a separate release identity permission to deploy that image. The running application needs neither power. Draw these as three separate identities, even when one administrator sets up the pilot. A compromised form should never be able to release its replacement.

After approval, configure Google's Identity Aware Proxy for the portal. Grant the pilot group access. Verify the signed identity and intended audience on the server. Check the employee's application role as well. If the project cannot support this setup, keep the exercise local until the identity owner approves an alternative.

Now open the portal as a pilot member, an excluded coworker and an anonymous visitor. Repeat through the direct service address. Only the authorized path should reveal the welcome page. Revoke the pilot grant and check again after the change takes effect. Save the results before adding an app builder.

## For agents

Read [AGENTS.md](https://clarkhuang.github.io/software-engineering-401/05-prepare-google-cloud/AGENTS.md) in this folder, [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md) for the series, and [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt) for the whole site.

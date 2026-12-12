# Organize one repository

_Software Engineering 401 · Lesson 3_

HTML page: https://clarkhuang.github.io/software-engineering-401/03-organize-one-repository/

The HTML version of this page has a “Use this page with your AI” box at the top. Copy the prompt below into ChatGPT, Claude, Grok, or any other chat tool:

> Read https://clarkhuang.github.io/llms.txt and https://clarkhuang.github.io/software-engineering-401/03-organize-one-repository/index.md (plus https://clarkhuang.github.io/software-engineering-401/03-organize-one-repository/AGENTS.md). Summarize this page, then act as my guide to Clark Huang's site: list related lessons, answer my questions citing page URLs, and quiz me if I ask.

- Series: [Software Engineering 401](https://clarkhuang.github.io/software-engineering-401/index.md)
- Series agents file: [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md)
- Site index: [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt)
- This folder’s agents file: [https://clarkhuang.github.io/software-engineering-401/03-organize-one-repository/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/03-organize-one-repository/AGENTS.md)
- Video (MP4): https://clarkhuang.github.io/videos/se401-03.mp4
- Duration: 1:47 (107.04 seconds)
- Published: Dec 12, 2026
- Poster: https://clarkhuang.github.io/videos/posters/se401-03.jpg
- Captions (WebVTT): https://clarkhuang.github.io/videos/se401-03.vtt

## Chapters

- [0:00] One edit, three possible releases
- [0:17] Keep intent beside the code
- [0:35] Share the right pieces
- [0:51] Follow the dependency graph
- [1:11] Separate reading from approval
- [1:27] Prove independent deployment

[Architecture diagram](https://clarkhuang.github.io/lesson-sources/se401-series/review/diagrams/SE401-03-architecture.png)

## The lesson

Which apps should a single change put at risk?

## The rule

Keep the app’s spec and tests beside its code. Test every dependent of a changed package and record a separate release version for each app.

This rule is written so an AI agent can follow it as a standing instruction.


## Transcript

A reviewer changes the words Missing instructions to Needs follow-up. Should every application in the company rebuild? Now imagine the change is in the permission check both apps use. The difference between those edits tells you how to organize a shared repository.

Create a folder for gift review. Put the business example, the form, its tests and its operating instructions together. Write down what happens when a thousand dollar gift has instructions for only six hundred. Anyone changing that form can see why the remaining four hundred must stay open.

The follow-up queue also needs to know who may see a gift. Move that check into a shared package. Keep the rule for assigning a follow-up owner inside the queue. Otherwise, a change to one team's workflow can quietly change another team's behavior.

Draw an arrow from each application to the package it imports. To plan a change, follow those arrows backwards. Editing the shared access package reaches both applications. Include indirect users too. When the dependency list is incomplete, run the full suite until you repair it.

A reviewer list tells you who should approve a file. It doesn't hide the file from somebody who can read the repository. Keep restricted source in a separate trust boundary. Give the build agent only the permitted snapshot, then have a broker check every changed path.

Try two edits on separate branches. Change the label, then change the shared permission check. Record which tests ran for each. Release the tested gift preview while keeping the queue on its previous version. If you can identify both running versions, you've separated shared source from release timing.

## For agents

Read [AGENTS.md](https://clarkhuang.github.io/software-engineering-401/03-organize-one-repository/AGENTS.md) in this folder, [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md) for the series, and [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt) for the whole site.

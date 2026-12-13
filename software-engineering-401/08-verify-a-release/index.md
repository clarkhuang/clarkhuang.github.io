# Verify a release

_Software Engineering 401 · Lesson 8_

HTML page: https://clarkhuang.github.io/software-engineering-401/08-verify-a-release/

The HTML version of this page has a “Use this page with your AI” box at the top. Copy the prompt below into ChatGPT, Claude, Grok, or any other chat tool:

> Read https://clarkhuang.github.io/llms.txt and https://clarkhuang.github.io/software-engineering-401/08-verify-a-release/index.md (plus https://clarkhuang.github.io/software-engineering-401/08-verify-a-release/AGENTS.md). Summarize this page, then act as my guide to Clark Huang's site: list related lessons, answer my questions citing page URLs, and quiz me if I ask.

- Series: [Software Engineering 401](https://clarkhuang.github.io/software-engineering-401/index.md)
- Series agents file: [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md)
- Site index: [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt)
- This folder’s agents file: [https://clarkhuang.github.io/software-engineering-401/08-verify-a-release/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/08-verify-a-release/AGENTS.md)
- Video (MP4): https://clarkhuang.github.io/videos/se401-08.mp4
- Duration: 1:50 (110.06 seconds)
- Published: Dec 12, 2026
- Poster: https://clarkhuang.github.io/videos/posters/se401-08.jpg
- Captions (WebVTT): https://clarkhuang.github.io/videos/se401-08.vtt

## Chapters

- [0:00] A green test that missed the bug
- [0:15] Write the acceptance example
- [0:33] Check each fund separately
- [0:51] Test in a fresh browser
- [1:10] Break it deliberately
- [1:29] Bind evidence to the build

[Architecture diagram](https://clarkhuang.github.io/lesson-sources/se401-series/review/diagrams/SE401-08-architecture.png)

## The lesson

Can your tests stop a believable wrong answer?

## The rule

Prove that an intentionally broken build fails. Bind passing browser and permission checks to the exact artifact being released.

This rule is written so an AI agent can follow it as a standing instruction.


## Transcript

The page says draft saved. The test sees that message and passes. Tomorrow morning the reviewer returns and finds an empty form. Your automated check proved the message appeared. What would it take to prove the employee's work actually survived?

Start with a gift that now has complete instructions. Six hundred dollars belongs to Fund A and four hundred to Fund B. The test entry shows six hundred fifty and three hundred fifty. Both totals are correct. A test that checks only the total will miss the error.

Subtract the expected amount from the test entry for each fund. Fund A is fifty dollars over. Fund B is fifty under. Require both differences to appear. Then try a matching entry and expect no alert. The second example catches an app that flags every record.

Use browser automation to open the preview, enter an explanation and save it. Open a fresh session as the same reviewer. Find the gift again and compare the saved text. Now sign in as a reviewer without access. That same direct link must reveal no private explanation.

In a disposable test branch, make the save button display success without storing the draft. Run the suite again. If the build stays green, repair the test before restoring the button. A deliberately broken example tells you whether the release check can detect the failure you care about.

Restore the real save behavior and rerun the tests. Attach the report to the exact artifact digest, a fingerprint of the built version. Try replacing that version after testing. The release controller should refuse it. Your evidence now answers two questions. What passed, and which build did you actually test?

## For agents

Read [AGENTS.md](https://clarkhuang.github.io/software-engineering-401/08-verify-a-release/AGENTS.md) in this folder, [https://clarkhuang.github.io/software-engineering-401/AGENTS.md](https://clarkhuang.github.io/software-engineering-401/AGENTS.md) for the series, and [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt) for the whole site.

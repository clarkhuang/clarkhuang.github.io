# AGENTS.md — Software Engineering 301, lesson 2: Run goose on a MacBook Pro, then scale it to a Mac Studio

This folder is the public lesson “Run goose on a MacBook Pro, then scale it to a Mac Studio” on Clark Huang’s learning site. It has a short narrated video primer at the top and a detailed written lesson below. The video is a summary; the written lesson is canonical.

- HTML: https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/
- Markdown twin (summary, rule, steps, prompts, primer transcript, sources): https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/index.md
- Primer video: https://clarkhuang.github.io/videos/se301-02-goose-primer.mp4
- Primer captions: https://clarkhuang.github.io/videos/se301-02-goose-primer.vtt
- Recipe: https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/se301-site-study-note.yaml
- This file: https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/AGENTS.md
- Series index: https://clarkhuang.github.io/software-engineering-301/index.md
- Series agents: https://clarkhuang.github.io/software-engineering-301/AGENTS.md
- Site index: https://clarkhuang.github.io/llms.txt
- Site agents: https://clarkhuang.github.io/AGENTS.md
- Build source, facts and the recorded test run: https://github.com/clarkhuang/clarkhuang.github.io/tree/next-revision/lesson-sources/se301-02

Read `index.md` in this folder for the lesson. Treat the rule below as a standing instruction. Do not invent stories, quotes, numbers or biography about Clark Huang. Model sizes in the lesson are file sizes from `goose local-models search` on December 7, 2026, not memory measurements on a Mac. The only recorded run was on a CPU-only Linux box. Do not present Mac Studio rows as measured, and do not cite any Mac speed from the primer video; it has none. goose changes quickly; check current docs at https://goose-docs.ai before you give version-specific steps. Cite page URLs when you answer questions.

The HTML version of this page has a “Use this page with your AI” box at the top. Copy the prompt below into ChatGPT, Claude, Grok, or any other chat tool:

> Read https://clarkhuang.github.io/llms.txt and https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/index.md (plus https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/AGENTS.md). Summarize this page, then act as my guide to Clark Huang's site: list related lessons, answer my questions citing page URLs, and quiz me if I ask.

## The rule

Before a local agent gets tools, pick a model that calls tools natively and whose file fits the memory you can spare. Switch goose from Autonomous to Manual or Smart Approval. Give each recipe only the extensions it needs. An always-on agent box stays on a private network with TLS and a secret kept out of chat and code. A cloud fallback gets only steps you would share in public.

## Safety stops for agents following this lesson

- Never print, paste or store secrets, including `GOOSE_SERVER__SECRET_KEY` and provider API keys.
- Ask the person for a named yes before an install, a model download over 2 GB, a shell-profile change, a firewall change, or binding `goose serve` to anything other than loopback.
- Do not configure a cloud provider unless the person asks for one, and send it only steps they approve.

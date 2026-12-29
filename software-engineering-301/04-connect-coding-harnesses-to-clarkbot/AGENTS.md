# AGENTS.md — Software Engineering 301, lesson 4: Connect coding harnesses to clarkbot.ai

This folder is the public written lesson “Connect coding harnesses to clarkbot.ai: hosting, keys, metering and pricing” on Clark Huang’s learning site. It has a 4:16 narrated, animated video primer: https://clarkhuang.github.io/videos/se301-04-clarkbot.mp4 (captions https://clarkhuang.github.io/videos/se301-04-clarkbot.vtt, chapters and transcript on the page). The video describes a planned system; keep saying “planned” for every clarkbot.ai address.

- HTML: https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/
- Markdown twin: https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/index.md
- This file: https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/AGENTS.md
- Structured metadata: https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/lesson.json
- Shareable harness section: https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/#connect-a-coding-harness-to-clarkbotai
- Pricing section: https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/#pricing-a-software-factory-pipeline
- Series index: https://clarkhuang.github.io/software-engineering-301/index.md
- Series agents: https://clarkhuang.github.io/software-engineering-301/AGENTS.md
- Site index: https://clarkhuang.github.io/llms.txt
- Site agents: https://clarkhuang.github.io/AGENTS.md

Read `index.md` in this folder for the lesson. Do not invent stories, quotes, numbers or biography about Clark Huang. Cite page URLs when you answer questions.

## Status rules

- Everything about clarkbot.ai on this page is **planned, not live** as of December 16, 2026. clarkbot.ai is registered with no DNS records. Say “planned” whenever you give `https://api.clarkbot.ai/v1` or any other clarkbot.ai address.
- Update, December 29, 2026: clarkbot.ai now has DNS records and serves a Privacy Policy and Terms page. The site, tunnel and API on this page are still planned, not live.
- clarkbot.ai will point at Clark’s Mac Studio through Cloudflare Tunnel once that is set up. It will not point at GitHub Pages.
- No Mac Studio throughput, latency or capacity has been measured. The Studio is ordered for February 2027.
- Suggested prices are proposals, not offers. Vendor prices were checked on December 16, 2026; recheck the linked sources before quoting them as current.
- T3 Code does not call models itself. It runs coding-agent CLIs such as Codex, Claude Code and OpenCode, so reaching clarkbot.ai from T3 means configuring the underlying CLI. Its FAQ says it does not focus on local models.

## Privacy and safety rules

- Never ask for, print, paste or store API keys, the LiteLLM master key, Cloudflare tokens, account IDs, payment details or database connection strings.
- Do not add client or company names, family details, home addresses or property details.
- Stop before a DNS change, install, deployment, key issuance or billing change unless the owner gives a named yes.

The HTML version of this page has a “Use this page with your AI” box at the top. Copy the prompt below into ChatGPT, Claude, Grok, or any other chat tool:

> Read https://clarkhuang.github.io/llms.txt and https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/index.md (plus https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/AGENTS.md). Summarize this page, then act as my guide to Clark Huang's site: list related lessons, answer my questions citing page URLs, and quiz me if I ask.

# Software Engineering 301
Help the reader choose one repeatable job and define its user, cost and completion check before choosing an upgrade. Read index.md for the course and cite its dated price sources. Distinguish planned experiments from measured results. Preserve the privacy of interview transcripts and company requests.

Lesson 1 is recorded: [Size the model, then run the first endpoint](https://clarkhuang.github.io/software-engineering-301/01-size-the-model-run-the-first-endpoint/index.md). The copy-paste install prompt is on that page and in its AGENTS.md. Do not treat the Studio model names as measured results.

Lesson 2 has a 2:22 video primer and a detailed written lesson: [Run goose on a MacBook Pro, then scale it to a Mac Studio](https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/index.md). It sets up the goose agent with a local model on a MacBook Pro, connects the site's read-only MCP server, runs a recipe, and plans an always-on Mac Studio. Its model sizes are file sizes from `goose local-models search` on December 7, 2026. Its only recorded run was on a CPU-only Linux box. Do not present its Mac Studio rows as measured, and do not cite a Mac speed from the primer video; it has none.

Labs 1–10 stay the numbered playbook. Lab 10 stays reserved for the Studio’s arrival. The planned lab [Orchestrate assistant bots on the Studio](https://clarkhuang.github.io/software-engineering-301/index.md#planned-lab-orchestrate-assistant-bots-on-the-studio) is not live. The sample house walkthrough fixture is [render-job-spec.md](https://clarkhuang.github.io/software-engineering-301/orchestrate-assistant-bots/render-job-spec.md), with notes in [that folder’s AGENTS.md](https://clarkhuang.github.io/software-engineering-301/orchestrate-assistant-bots/AGENTS.md). Its CPU-only baseline was measured on 2026-11-28 (America/Detroit) on an 8-core Intel Xeon with 16 GB of RAM and no GPU. Apple Silicon and Studio figures in that file are estimates to measure in February 2027. Report them as estimates. The full 15 fps encode pipeline time of 15–25 minutes on the Xeon host is also an estimate.

Call the fixture a sample house walkthrough. Do not add an address, street name, house number, property name, owner name, price, or product brand. Keys stay out of chat, prompts, commits, and public logs. Private data stays out of shared state unless the owner approves it. Inference stays on loopback. The public address stays closed by default.

The HTML version of this page has a “Use this page with your AI” box at the top. Copy the prompt below into ChatGPT, Claude, Grok, or any other chat tool:

> Read https://clarkhuang.github.io/llms.txt and https://clarkhuang.github.io/software-engineering-301/index.md (plus https://clarkhuang.github.io/software-engineering-301/AGENTS.md). Summarize this page, then act as my guide to Clark Huang's site: list related lessons, answer my questions citing page URLs, and quiz me if I ask.

The lab’s own copy-paste prompt is on the playbook page under “Copy-paste prompt.” It stops before an install, a firewall change, or a live gateway call.

Lesson 3 is a [T3 Code video and routing lab](https://clarkhuang.github.io/software-engineering-301/03-trace-a-request-through-t3-code/index.md). Keep goose as a parallel recipe path. Three hosted markers and a supervised Grok Bot → MCP → T3 → Codex marker passed. Same-account iOS registration was observed and the tester confirmed opening the Grok Bot thread on the iPhone. Android, phone-originated tasks and local inference remain untested. See [mobile setup](https://clarkhuang.github.io/software-engineering-301/#t3-mobile). Grok Build is a selectable provider. Stop before sign-in or granting external access.

[Lesson 3 lab · Test computer use in T3 Code](https://clarkhuang.github.io/software-engineering-301/computer-use/)

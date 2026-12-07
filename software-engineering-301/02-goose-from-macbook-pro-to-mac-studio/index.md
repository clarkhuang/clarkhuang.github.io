# Run goose on a MacBook Pro, then scale it to a Mac Studio

_Software Engineering 301 · Lesson 2 · short video primer plus a detailed written lesson_

HTML page: https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/

The HTML version of this page has a “Use this page with your AI” box at the top. Copy the prompt below into ChatGPT, Claude, Grok, or any other chat tool:

> Read https://clarkhuang.github.io/llms.txt and https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/index.md (plus https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/AGENTS.md). Summarize this page, then act as my guide to Clark Huang's site: list related lessons, answer my questions citing page URLs, and quiz me if I ask.

- Series: [Software Engineering 301](https://clarkhuang.github.io/software-engineering-301/index.md)
- Series agents file: [https://clarkhuang.github.io/software-engineering-301/AGENTS.md](https://clarkhuang.github.io/software-engineering-301/AGENTS.md)
- Site index: [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt)
- This folder’s agents file: [https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/AGENTS.md](https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/AGENTS.md)
- Video primer (MP4): https://clarkhuang.github.io/videos/se301-02-goose-primer.mp4
- Duration: 2:22 (142.1 seconds)
- Published: Dec 7, 2026
- Poster: https://clarkhuang.github.io/videos/posters/se301-02-goose-primer.jpg
- Captions (WebVTT): https://clarkhuang.github.io/videos/se301-02-goose-primer.vtt
- Recipe file: https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/se301-site-study-note.yaml
- Previous lesson: [Size the model, then run the first endpoint](https://clarkhuang.github.io/software-engineering-301/01-size-the-model-run-the-first-endpoint/index.md)
- Facts checked: December 7, 2026
- How it was built (sources, facts, test run): https://github.com/clarkhuang/clarkhuang.github.io/tree/next-revision/lesson-sources/se301-02

## Primer chapters

- [0:00] Meet goose
- [0:13] Start on a MacBook Pro
- [0:25] Pick a model by memory
- [0:47] Ask first. Add one tool.
- [1:05] Save it as a recipe
- [1:25] Scale to a Mac Studio
- [1:45] What more memory buys
- [2:05] Now do the lesson

## The lesson

goose is an open-source AI agent that runs on your own machine, with a desktop app and a CLI. It can run a local model inside the app with no Ollama or separate server. On a MacBook Pro you pick a model that calls tools natively and fits your memory, turn off the default Autonomous mode, connect this site's read-only MCP server, and save the job as a recipe you can rerun. On a Mac Studio the same recipe gets a larger model, longer context and parallel subagents. The Studio runs goose all the time as a private, TLS-protected server that the laptop drives. A cloud model handles only the steps you choose. A short narrated video primer sits at the top of the page, and the detailed lesson follows.

## What you will have at the end

1. goose running a local model on a MacBook Pro. No prompt or file goes to a cloud model provider. You still download goose, the model and the extension script.
2. One MCP extension connected: this site’s read-only server.
3. One saved recipe that you validate, run, and rerun with new parameters.
4. A written plan for moving the same recipe to a Mac Studio that runs goose all the time and that the laptop drives over a private network.

Watch the short video primer at the top of the page first for the whole path in about two and a half minutes. It is a summary and gives no Mac timings. The steps, commands and checks are below. Lesson 1 sized one model and ran one endpoint. A chat reply did not prove that tool calls work. This lesson adds the agent and checks tool calls on purpose. Facts below were checked on December 7, 2026. goose ships often, so check the version you install.

## What goose is

[goose](https://goose-docs.ai/) is an open-source, general-purpose AI agent that runs on your own machine. It has a desktop app for macOS, Linux and Windows and a full command-line interface (CLI). It is built in Rust and licensed Apache-2.0. The project belongs to the [Agentic AI Foundation](https://aaif.io/) at the Linux Foundation, and the code is at [github.com/aaif-goose/goose](https://github.com/aaif-goose/goose). The latest release on December 7, 2026 was v1.62.0 (December 4). The `stable` CLI download installed v1.61.1 that day, and every command below was checked on that version. Homebrew may install a newer one.

| Piece | What it does | Why it matters here |
|---|---|---|
| Extensions | MCP servers that give goose tools. The docs list 70+ extensions. | One read-only extension is a small, safe first tool. |
| Recipes | YAML files with instructions, a prompt, parameters, extensions and optional subrecipes. | A recipe is a job you can rerun and compare on two machines. |
| Subagents | Independent goose instances that run tasks in sequence or in parallel. Each one can use its own provider and model. | This is how a larger machine runs more work at once. |
| Built-in local inference | llama.cpp runs GGUF models inside goose. On Apple silicon there is also an MLX backend. You do not need Ollama or a separate server. | The simplest private setup: one app and one model download. |
| Providers | 85+ providers, including local servers (Ollama, LM Studio) and cloud APIs. | Use a cloud model only for a step you choose. |
| Safety controls | Permission modes, per-tool permissions, prompt-injection detection, an adversary reviewer and a sandbox mode. | An agent can edit and delete files. You decide what it may do. |
| `goose serve` | An ACP server over HTTP. goose Desktop on another machine can use it as its backend. | This is how a MacBook drives a Mac Studio. |

**Before anything else:** the goose docs say Autonomous mode is the default. In that mode goose can change and delete files without asking. Switch to Manual Approval or Smart Approval before your first session.

## Part 1 · MacBook Pro

### Step 1. Pick a model that calls tools

goose depends on tool calls. The goose docs say a model without tool calling can only chat, with every extension turned off. In goose’s built-in inference post, Gemma 4 has native tool calling, which the post calls “genuinely good.” Other models are emulated and limited to shell commands. Google’s model card lists native function calling for every Gemma 4 size. Start with Gemma 4, then compare other models against the same recipe.

Use the weight floor from Lesson 1 before you download. The file size is the floor. Add the runtime, macOS, your browser and editor, and a context cache. The sizes below come from `goose local-models search` on December 7, 2026. Current MacBook Pro configurations, from Apple’s spec page that day: M6 with 16, 24 or 32 GB; M5 Pro with 24, 48 or 64 GB; M5 Max with 36, 48, 64 or 128 GB.

The last column holds planning notes, not test results.

| Unified memory | First model to try | File (Q4_K_M) | Plan for |
|---|---|---:|---|
| 16 GB | Gemma 4 E4B (4.5B effective, 8B with embeddings) | 4.6 GB | Short recipes with only a few tools. Check multi-step chains closely. |
| 24–32 GB | Gemma 4 12B | 6.6 GB | A larger model with room left over for a longer context. Compare its tool choices with E4B on the same recipe. |
| 36–48 GB | Gemma 4 26B A4B (mixture of experts, 3.8B active) | 15.8 GB | The first model to try on the playbook’s 48 GB laptop. Only about 4B parameters are active per token. The 31B file (17.1 GB) also fits on paper; compare the two. |
| 64 GB and up | Gemma 4 31B (dense) | 17.1 GB (Q8_0: 30.4 GB) | The largest dense Gemma 4. With 128 GB, compare the 8-bit file. |

These are file sizes and planning choices, not measurements on a Mac. The goose post says local models usually work with 4K–8K tokens of context in practice, and goose sizes the context window from the memory it finds. goose’s model recommendation picks the largest downloaded model that fits the memory it can see for inference.

### Step 2. Install goose and set the permission mode

Desktop app (Homebrew, or download it from the [install page](https://goose-docs.ai/docs/getting-started/installation)):

```bash
brew install --cask block-goose
```

CLI:

```bash
brew install block-goose-cli
# or the official script; CONFIGURE=false skips the setup wizard
curl -fsSL https://github.com/aaif-goose/goose/releases/download/stable/download_cli.sh | CONFIGURE=false bash
goose --version
```

Set the mode before the first session. In the desktop app: Settings → Chat → Default Mode → **Manual Approval** (or **Smart Approval**). In the CLI: type `/mode approve` in a session, or add `export GOOSE_MODE=approve` to your shell profile and open a new terminal. Manual Approval is for sessions you watch. For a one-off `goose run` of a recipe that has only read-only tools (Step 5), set `GOOSE_MODE=auto` for that one command. Never use auto mode with a recipe that can run shell commands or write files unless the job runs in a sandbox.

### Step 3. Load the model inside goose

Desktop: open Settings → Local Inference, search Hugging Face for the model, and click download. CLI:

```bash
goose local-models search gemma-4 --limit 5
goose local-models download 'unsloth/gemma-4-26B-A4B-it-GGUF:Q4_K_M'   # 36–48 GB tier; pick your tier's file
goose local-models list
```

Models go into the shared Hugging Face cache. The provider is called `local`. The first request can take 30–120 seconds while the model loads into memory.

### Step 4. Connect one MCP extension

This site has a [small, read-only MCP server](https://clarkhuang.github.io/mcp/). It is one Python file that reads only the site’s public files. It cannot change the site, file issues or merge anything. That makes it a low-risk first extension. `uv run <url>` downloads that file and runs it on your Mac with your user’s permissions, so read the file first. It is short. Or download a copy and run it with `python3`. The command needs [uv](https://docs.astral.sh/uv/).

CLI, for one session:

```bash
goose session --with-extension "site:uv run https://clarkhuang.github.io/mcp/clarkhuang_site_mcp.py"
```

Desktop: Extensions → Add custom extension → Type: Standard IO, Command: `uv run https://clarkhuang.github.io/mcp/clarkhuang_site_mcp.py`.

Ask: “Call site_info, then list the Software Engineering 301 lessons with their URLs.” goose prefixes each tool with its extension name, so the calls show up as `site__site_info`, `site__list_lessons` and so on. Count the tool calls. Then check each URL yourself.

### Step 5. Save the job as a recipe and rerun it

Download [se301-site-study-note.yaml](https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/se301-site-study-note.yaml). It loads only the site extension: no shell and no file writes. It takes two parameters.

```yaml
version: "1.0.0"
title: "SE 301 study note from the site's read-only MCP server"
description: "Look up lessons on clarkhuang.github.io through its read-only MCP server and print a short study note. Read-only: no file writes, no shell."
instructions: |
  You are a study assistant. Answer only from the tools of the "site" extension.
  The site extension is read-only. It cannot change the site, file issues or merge anything.
  Rules:
  - Call site__site_info first, then site__search or site__get_page as needed.
  - Cite every claim with the page URL the tool returned.
  - If a tool fails or returns nothing, say so. Do not guess or invent lessons.
  - Do not ask for, print or store secrets.
parameters:
  - key: topic
    input_type: string
    requirement: optional
    default: "local models"
    description: "What to look up on the site"
  - key: bullets
    input_type: number
    requirement: optional
    default: 5
    description: "How many bullets the note should have"
extensions:
  - type: stdio
    name: site
    cmd: uv
    args:
      - run
      - https://clarkhuang.github.io/mcp/clarkhuang_site_mcp.py
    timeout: 120
    description: "Read-only MCP server for clarkhuang.github.io (public files only)"
prompt: |
  Find what clarkhuang.github.io teaches about "{{ topic }}".
  Return a Markdown study note with a title, {{ bullets }} bullets, and one URL per bullet.
  End with one line that starts "Tools used:" and lists the tool names you called.
```

```bash
goose recipe validate se301-site-study-note.yaml
MODEL='unsloth/gemma-4-26B-A4B-it-GGUF:Q4_K_M'   # use your tier's id from goose local-models list
GOOSE_MODE=auto goose run --recipe se301-site-study-note.yaml --params topic="local models" --params bullets=3 \
  --provider local --model "$MODEL" -q > note-local-models.md
# Rerun the same job with a new topic
GOOSE_MODE=auto goose run --recipe se301-site-study-note.yaml --params topic="secrets" \
  --provider local --model "$MODEL" -q > note-secrets.md
```

`-q` prints only the model’s answer. The recipe has no write tool, so your shell writes the file, not goose. Auto mode is acceptable here only because the recipe’s single extension is read-only.

### What a small model did in our test (Linux, not a Mac)

We ran this recipe on December 7, 2026, with goose CLI v1.61.1, built-in local inference, and Gemma 4 E4B Q4_K_M. The machine was a **CPU-only Linux build box** (8 cores, 15 GB of RAM, no GPU), not a Mac. The model called `site__site_info` and then `site__search` correctly. It returned three bullets, each with a working site URL, and listed the tools it used. Two bullets pointed to the same lesson. The whole run took 7 minutes 12 seconds. The search result was long, and a CPU reads long inputs slowly. Apple silicon can run the model on its GPU, so a MacBook Pro should be faster. That is an expectation, not a measurement. Record your own time, and do not quote ours as a Mac figure.

### Exercise 1 · Laptop finish line

- [ ] Write down the memory tier, the model file and its size, and the permission mode.
- [ ] Run the recipe three times with the same topic. Record the wall time, the tool calls, and whether every URL loads.
- [ ] Run it with a second topic. Note any bullet without a URL, any invented lesson, or a missing “Tools used” line.
- [ ] Try one size smaller and one size larger if memory allows. Keep the model that makes no invented citations, not the fastest one.
- [ ] Keep the recipe, the three notes and your timings in a private folder. Part 2 replays them.

## Part 2 · Scaling to the Mac Studio

Mac Studio configurations on Apple’s spec page on December 7, 2026: M5 Max with 36, 48, 64 or 128 GB, and M5 Ultra with 96, 256 or 512 GB of unified memory. The playbook’s ordered machine is the 512 GB M5 Ultra arriving in February 2027. Nothing below has been measured on it yet.

### What more memory buys

Read the last column as what to measure, not as results.

| Studio memory | What to try | Files (from goose search) | What to measure |
|---|---|---:|---|
| 96–128 GB | Gemma 4 31B at 8-bit, or Qwen3-Coder-Next at 4-bit | 30.4 GB · 45.1 GB | Whether a bigger or less compressed model makes fewer tool mistakes, and how much longer a context fits. |
| 256 GB | Qwen3-Coder-Next at 8-bit next to a second model (needs a model server; see below) | 79.0 GB plus the second model | Whether a coder and a reviewer can both stay loaded with room for context. |
| 512 GB | The playbook’s candidates: Qwen3-Coder-Next for code and GLM-5.3-Flash for review, with room for a media job | See [playbook Lab 1](https://clarkhuang.github.io/software-engineering-301/#1-size-the-model-before-downloading-it) | Contention between several loaded models and parallel recipes. |

Two things to know before you plan:

- **The built-in path is built around one active model.** The goose post says goose unloads the previous model when you switch. To keep a coder and a reviewer loaded together, serve them from a model server such as LM Studio or Ollama, using the endpoint from playbook Lab 2 behind the router from Lab 3. Then point goose at that local endpoint as its provider.
- **Context costs memory.** A longer context needs a larger cache for each active session. Rerun the 4K / 16K / 32K test from playbook Lab 1 on the Studio before you raise it.

### Run more work at once with subagents

goose can split a task into subagents that run in parallel, such as one subagent per lesson or one per file. By default, up to five run at once in a session (`GOOSE_MAX_CONCURRENT_SUBAGENTS`). Extra tasks wait in a queue. Each subagent can use its own model through `GOOSE_SUBAGENT_PROVIDER` and `GOOSE_SUBAGENT_MODEL`, or the recipe’s `settings`. Subagents cannot start more subagents or change extensions. If one fails or times out (five minutes by default), you get results only from the others. On a laptop, keep it to one or two. On the Studio, raise the limit one step at a time and record wall time and memory at each step.

### Make the Studio an always-on agent box

`goose serve` runs goose as an ACP server. goose Desktop on the MacBook can then use it as its backend: Settings → Agent → External Backend (ACP). The docs show TLS, a shared secret (`GOOSE_SERVER__SECRET_KEY`), certificate pinning, and a `launchd` agent that starts it at login and restarts it if it fails. By default `goose serve` listens only on `127.0.0.1`.

Follow the playbook’s rules when you open it to the laptop:

- Bind it to the Studio’s private network or VPN address with `--host <private address>`. Do not forward a port to the internet. The docs’ example uses `0.0.0.0`; narrow that to the private address.
- Always use `--tls`. Generate the secret with `openssl rand -hex 32` and keep it in Keychain or a password manager. Never put it in a repository, a recipe or a chat.
- Keep model inference on the Studio. Built-in inference runs inside goose, so it needs no model-server port. A separate model server stays on loopback.
- Use `goose schedule add --schedule-id … --cron … --recipe-source …` for jobs that run on a clock. `goose serve --enable-scheduler` turns on scheduled recipe runs in the server.

Rehearse on the laptop now, on loopback only. `goose serve` will not start without a secret.

```bash
export GOOSE_SERVER__SECRET_KEY="$(openssl rand -hex 32)"   # throwaway value for this test; never print it
goose serve --tls &
curl -k -o /dev/null -w '%{http_code}\n' https://127.0.0.1:3284/status                        # expect 200
curl -k -o /dev/null -w '%{http_code}\n' -H 'X-Secret-Key: wrong' https://127.0.0.1:3284/acp  # expect 401
kill %1
```

We ran these checks with goose CLI v1.61.1 on December 7, 2026 (on Linux) and got 200 and 401. `-k` skips the certificate check. Use it only for this loopback test with goose’s self-signed certificate. On the Studio’s first day, connect goose Desktop on the MacBook over the private network and pin the certificate fingerprint that `goose serve` logs (`GOOSED_CERT_FINGERPRINT`).

### Hybrid: local by default, cloud for a step you choose

Keep the main session local. When one step is too hard for the local model, there are three documented ways to change models:

- `/model` changes the model mid-session without losing the session.
- A subagent can run on a different provider through recipe `settings` (`goose_provider`, `goose_model`).
- Run one whole recipe with `--provider` and `--model`.

Whatever goes to a cloud provider leaves the machine. Send only steps whose inputs you would paste into a public chat. Note in the run log which steps went out. For scheduled or auto-mode runs that nobody watches, add [adversary mode](https://goose-docs.ai/docs/guides/security/adversary-mode). It is a second reviewer that checks each tool call against rules you write in `~/.config/goose/adversary.md`. It fails open: if the reviewer itself errors, the call goes through. So keep unattended recipes to the tools they need, and use Manual Approval whenever you are at the keyboard.

### Exercise 2 · Studio runbook (before the hardware arrives)

- [ ] Choose the Studio model for each role (interactive coder, reviewer, recipe worker) from the table. Mark each one “candidate, not measured.”
- [ ] Write the `goose serve` launch line, the private address, and where the secret is stored (not the secret itself).
- [ ] Copy Exercise 1’s recipe and timings. On day one, replay them unchanged on the Studio, then with the larger model, then with two and four parallel subagents.
- [ ] List which steps, if any, may use a cloud model, and why.
- [ ] Decide what “better” means before you measure: fewer invented citations, shorter wall time, or more jobs per hour.

## The rule

Before a local agent gets tools, pick a model that calls tools natively and whose file fits the memory you can spare. Switch goose from Autonomous to Manual or Smart Approval. Give each recipe only the extensions it needs. An always-on agent box stays on a private network with TLS and a secret kept out of chat and code. A cloud fallback gets only steps you would share in public.

## Copy-paste prompts

Paste the first one into a terminal agent on the MacBook Pro. It stops before anything that needs your yes.

```text
You are a terminal agent helping me set up goose (https://goose-docs.ai) with a local model on this Mac. Follow https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/index.md.

Hard limits:
- Do not paste or print secrets, API keys, tokens or passwords. Do not read .env files or the keychain.
- Do not configure any cloud provider. Do not send local files off this machine.
- Do not open ports, change the firewall, or bind anything to 0.0.0.0.
- Ask me for a clear yes, naming the action, before: any install (Homebrew or the goose script), any model download over 2 GB, and any change to my shell profile. Silence is not a yes.

Steps:
1. Read-only first: report the macOS version, chip, total unified memory (sysctl hw.memsize), free disk, and whether brew, uv and goose are installed.
2. Using the memory tier table in the lesson, pick ONE Gemma 4 file for my tier. Show its size, the memory left for macOS and my apps, and why. Wait for my yes.
3. Install goose (CLI via Homebrew if brew exists) after my yes. Run goose --version.
4. Tell me to set GOOSE_MODE=approve (or do it after my yes), and confirm the mode.
5. Download the chosen model with goose local-models download after my yes. Run goose local-models list.
6. Download the lesson recipe se301-site-study-note.yaml from the lesson folder and run goose recipe validate. Then run it once with GOOSE_MODE=auto set for that command only (the recipe is read-only), plus --provider local --model <id> -q and topic "local models".
7. Report: wall time, tool calls made, every URL in the note, and whether each one returns HTTP 200. Do not fix or invent missing URLs.
```

Use this one in any chat tool to write your own recipe:

```text
Write a goose recipe (YAML, version "1.0.0") for this repeatable job: <describe the job>. Use https://goose-docs.ai/docs/guides/recipes/recipe-reference as the schema. Rules: list only the extensions the job needs; prefer read-only tools; restrict tools with available_tools where possible; use parameters for anything that changes between runs; tell the model to cite sources and to say when a tool fails instead of guessing. Do not include any secret values; if an extension needs one, name it under env_keys only. Then give me the goose recipe validate and goose run commands, and three checks I can run on the output.
```

Use this one to plan the Studio from your laptop results:

```text
Here are my goose laptop results: <paste the model, file size, memory tier, timings, tool-call counts and errors from Exercise 1>. Using https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/index.md and the SE 301 playbook at https://clarkhuang.github.io/software-engineering-301/index.md, draft a Mac Studio runbook: which model per role, the goose serve launch line bound to a private address with TLS (secret referenced by where it is stored, never its value), a launchd plan, the replay order for my recipe, the parallel-subagent steps to measure, and which steps may use a cloud model. Mark every model choice and figure that I have not measured as a candidate.
```

## What this lesson does not claim

- File sizes come from `goose local-models search` on December 7, 2026 (mostly unsloth GGUF builds; Qwen3-Coder-Next from Qwen’s own repository). They are not memory measurements on a Mac.
- The memory-tier model choices are starting points based on goose’s built-in inference post and Google’s Gemma 4 model card. They are not benchmark results.
- The video primer repeats the plan in short form. It contains no benchmark, no Mac timing and no measured Studio result, and its Studio picks are starting points to test, not results.
- The one recorded run used a CPU-only Linux box. No goose timings on a MacBook Pro or a Mac Studio have been recorded for this lesson.
- Studio rows are plans. The 512 GB Studio has not arrived. Its candidate models are the playbook’s, still unmeasured.
- goose changes quickly. Menu names and defaults are from the docs and the v1.61.1 CLI on December 7, 2026.

## Sources

- goose home and docs: [goose-docs.ai](https://goose-docs.ai/) · [Installation](https://goose-docs.ai/docs/getting-started/installation) · [Providers](https://goose-docs.ai/docs/getting-started/providers) · [CLI commands](https://goose-docs.ai/docs/guides/goose-cli-commands)
- [Built-in local inference post (April 24, 2026)](https://goose-docs.ai/blog/2026/04/24/use-goose-with-built-in-local-inference) · [Repository and README](https://github.com/aaif-goose/goose) · [Releases](https://github.com/aaif-goose/goose/releases)
- [Permission modes](https://goose-docs.ai/docs/guides/managing-tools/goose-permissions) · [Adversary mode](https://goose-docs.ai/docs/guides/security/adversary-mode) · [Using extensions](https://goose-docs.ai/docs/getting-started/using-extensions)
- [Recipe reference](https://goose-docs.ai/docs/guides/recipes/recipe-reference) · [Subagents](https://goose-docs.ai/docs/guides/context-engineering/subagents) · [Remote goose server](https://goose-docs.ai/docs/guides/remote-goose-server) · [Headless mode](https://goose-docs.ai/docs/tutorials/headless-goose)
- [Gemma 4 model card](https://gemma.ai/models/gemma-4/model-card.md) · [Gemma 4 on Hugging Face](https://huggingface.co/blog/gemma4) · [Qwen3-Coder-Next GGUF](https://huggingface.co/Qwen/Qwen3-Coder-Next-GGUF)
- Apple specifications: [MacBook Pro](https://www.apple.com/macbook-pro/specs/) · [Mac Studio](https://www.apple.com/mac-studio/specs/)

## Primer transcript

The primer's narration, scene by scene. It matches the captions. The written lesson above is the full version.

### Meet goose

Meet goose. It's a free, open-source AI agent that runs on your own computer, as a desktop app or in the terminal. It can load a local model inside the app, with no separate model server.

### Start on a MacBook Pro

Start on a MacBook Pro. Install goose, then search for a model and download it. The first request can be slow while the model loads. The goose docs say thirty seconds to two minutes.

### Pick a model by memory

Pick the model by your memory. Try Gemma four, E four B on sixteen gigabytes, the twenty-six B on thirty-six to forty-eight, and the thirty-one B from sixty-four up. In between, take the smaller one. goose depends on tool calls, so choose a model that makes them natively. These are starting points, not test results.

### Ask first. Add one tool.

At the start of a session, type slash mode approve. goose starts in autonomous mode, so this makes it ask before it acts. Then connect one tool server, the one for this site, which only reads public pages. In your recipe, list only the tools the job needs.

### Save it as a recipe

Save the job as a recipe: a small YAML file with instructions, the tools it may use, and parameters. Validate it, run it, then rerun it with a new topic. The lesson runs it hands-off only because its one tool is read-only. Check every link in the answer yourself, and keep your timings.

### Scale to a Mac Studio

A Mac Studio can stay on all day, and it can be configured with more memory. The goose serve command runs goose as a server on a private address, with TLS and a secret key. Keep that key out of chat and out of your code. Your laptop connects over the private network. Never open a port to the internet.

### What more memory buys

More memory lets you try a bigger model and a longer context. goose can split a task across helper agents, which it calls subagents, running in parallel. You can send one hard step to a cloud model. Nothing goes to a cloud model unless you set it up. None of this is measured yet. The Studio picks are plans.

### Now do the lesson

The detailed lesson is right below. Three rules to keep: pick a model that calls tools natively, keep approval on unless every tool in the job is read-only, and give each recipe only the tools it needs.

## For agents

- This page: https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/index.md
- This folder’s agents file: https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/AGENTS.md
- Series index: https://clarkhuang.github.io/software-engineering-301/index.md
- Site index: https://clarkhuang.github.io/llms.txt
- Site agents: https://clarkhuang.github.io/AGENTS.md

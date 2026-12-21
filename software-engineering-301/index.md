# Software Engineering 301 • Run your own AI studio

In 101 you took one change from plan to proof. In 201 you connected those changes into a system. In 301 you own the computer that runs the system. The graduation exercise is to take a real course correction from an issue to a verified page, then explain what it cost and what happens if the machine stops halfway through.

Start with a job you could use on the computer you already have. For example, a small nonprofit could try producing a captioned training clip for new volunteers. Record how long one scene takes, what it costs, and whether a volunteer can follow the instructions. Those observations give you a reason to keep the setup, change the model or try a larger machine.

This is the playbook for our February 2027 build. The hardware is ordered. Model choices are candidates. We will add measured throughput, power, usable context and accepted patches per hour after the machine arrives.

Labs 1–10 stay the numbered playbook. Lab 10 stays reserved for the first real build on the ordered machine. One further lab is planned and not live: how assistant bots reach that Studio. Its sample house walkthrough fixture includes a CPU-only baseline measured on 2026-11-28. Apple Silicon figures in that fixture are estimates to measure in February 2027.

## Use this page with your AI

The HTML version of this page has a “Use this page with your AI” box at the top. Copy the prompt below into ChatGPT, Claude, Grok, or any other chat tool:

> Read https://clarkhuang.github.io/llms.txt and https://clarkhuang.github.io/software-engineering-301/index.md (plus https://clarkhuang.github.io/software-engineering-301/AGENTS.md). Summarize this page, then act as my guide to Clark Huang's site: list related lessons, answer my questions citing page URLs, and quiz me if I ask.

## Lesson 1

[Size the model, then run the first endpoint](https://clarkhuang.github.io/software-engineering-301/01-size-the-model-run-the-first-endpoint/index.md) is the first video lesson. It covers the weight floor, the first local endpoint, and a copy-paste install prompt for a Mac with Apple silicon or a Windows or Linux PC.

## Lesson 2

[Run goose on a MacBook Pro, then scale it to a Mac Studio](https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/index.md) has a 2:22 video primer and a detailed written lesson. It runs the open-source goose agent on a local model, connects this site’s read-only MCP server, saves a recipe you can rerun, and plans the move to an always-on Mac Studio. Model sizes are file sizes, and the Studio rows are plans, not measurements. The video gives no Mac timings.

## Lesson 3 · Choose a route in T3 Code

[Watch Lesson 3 · Trace a request through T3 Code (2:09)](https://clarkhuang.github.io/software-engineering-301/03-trace-a-request-through-t3-code/index.md)

[Lesson 3 lab · Test T3 preview, native Chrome and session approvals](https://clarkhuang.github.io/software-engineering-301/computer-use/)

## Lesson 4 · Connect coding harnesses to clarkbot.ai

[Lesson 4 · Connect coding harnesses to clarkbot.ai: hosting, keys, metering and pricing](https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/index.md) has a 4:16 video primer and a written lesson, planned and not live. It records the December 16, 2026 Cloudflare and domain decisions, the plan to run the Mac Studio as a 24/7 home server behind Cloudflare Tunnel, and how outside coding harnesses such as T3 Code, Codex CLI, Claude Code, OpenCode, Cline, Continue and Aider would connect to a planned OpenAI-compatible address, ~https://api.clarkbot.ai/v1~, with one key each. It compares API key management and metering options, and proposes usage-based pricing for an automated software-factory pipeline. [Shareable harness section](https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/index.md#connect-a-coding-harness-to-clarkbotai).

Keep the endpoint from Lesson 1 as a control. Lesson 2 uses goose for a job you can repeat from a recipe. Use T3 when you want to choose an agent interactively and compare results across threads. These are parallel paths. You can try either without installing the other. If goose already has a model loaded, check memory before starting another runtime.

[Read the written lesson, architecture diagram and routing tests](https://clarkhuang.github.io/software-engineering-301/#t3-code).

Jump to a lab: [1](#1-size-the-model-before-downloading-it) · [2](#2-build-the-first-endpoint) · [3](#3-put-a-router-in-front-of-the-models) · [4](#4-choose-how-the-minis-cooperate) · [Planned: assistant bots](#planned-lab-orchestrate-assistant-bots-on-the-studio) · [5](#5-give-the-coding-worker-a-finish-line) · [6](#6-produce-one-lesson-people-can-use) · [7](#7-interview-the-author) · [8](#8-meter-a-company-pilot) · [9](#9-rehearse-the-build-and-test-the-update-loop) · [10](#10-build-the-actual-studio--february-2027-field-report). Lab 10 stays reserved for the Studio’s arrival.

## Which local model can replace a paid one?

The [local model chart](https://clarkhuang.github.io/software-engineering-301/models/index.md) compares open-weight models with Claude, GPT, Gemini and Grok on one independent index, snapshot December 20, 2026. It maps each paid model to the best stand-in for a 512 GB Mac Studio and a 48 GB laptop, picks the best local model for each job, and outlines how to test Skydive-style computer use locally.

## Already running local AI?

Already running models on your own hardware? Tell us what you tried, what broke, and what you would do differently. [Share your field notes](https://github.com/clarkhuang/clarkhuang.github.io/issues/148). Include your hardware, model, runtime and one reproducible result.

## Build along now on a 48 GB M4 Pro MacBook Pro

Start on the laptop with the editor, site checkout, job queue and model gateway you intend to keep using after February. Choose a small coding model so the browser, editor and tests have room to run. Qwen2.5-Coder-7B-Instruct in a four-bit build is a reasonable first fixture. If you already have gpt-oss-20b working, run it against the same tasks as a comparison.

| Stage | On the 48 GB laptop now | On the 512 GB Studio in February |
|---|---|---|
| First request | After separate approvals for llmster and the model, test one non-streaming reply. Record revision and memory use. Save streaming and tool calls for Lab 2. | Restore the pinned configuration and replay the baseline before installing larger models. |
| Personal coding | Point OpenCode at a stable code-fast gateway alias. Work one real issue in a disposable worktree. Record time to an accepted patch. | Point the alias at Qwen3-Coder-Next. Keep using the laptop as your editing client. Compare the patch on the same base commit. |
| Site worker | Keep a single queued job. Build a staging preview, interrupt it, resume it, and verify one change. | Move the durable queue and worker to the wired Studio. Rehearse reboot recovery before enabling unattended jobs. |
| Media and interviews | Render one short scene with captions. Record one consented interview sample and check its timestamps. Keep recordings private. | Restore the approved assets, render the full lesson, and test concurrent editing while the render runs. |
| Serving capacity | Meter a local test key and reconcile a cancelled stream. Save the fixtures and a sample invoice. | Load the reviewer alongside the coder. Measure personal latency under a pilot company workload before offering a capacity commitment. |
| Assistant bots | Give two local test keys to two separate clients. Each submits one request. Reconcile usage per key. Keep each key out of chat. | Planned, not live. Each assistant bot would reach the gateway on a private path. Inference stays on loopback. The sample house walkthrough is the media job. Record contention on the Studio only after it arrives. |

**Laptop finish line:** one testable patch, one resumable job, one captioned scene, and a private configuration repository containing aliases, pinned versions and replay fixtures. Keep credentials in Keychain and copy private media using encrypted storage. On the Studio’s first login, restore those assets, reproduce the laptop baseline, then run Lab 10. The assistant-bot lab stays planned until that build records evidence on the delivered machine. This gives both machines a common starting point for measuring the benefit of the upgrade.

## Choose your lab

US hardware prices checked November 26, 2026. The featured price is from our order. The configured alternatives use retailer listings. Cluster totals exclude cables, switches, tax, displays and backup storage.

| Lab | Compute | Price | First assignment |
|---|---|---:|---|
| Use what you own | Existing Apple silicon Mac | $0 incremental | Run the harness and an issue replay. Try a 3B–8B four-bit model if memory permits. |
| Entry Mac mini | M6 base model | From $899 | One small coding model, one user. Use short prompts and run builds sequentially. |
| Mac mini Pro | M5 Pro base, 15-core CPU, 16-core GPU, 24 GB, 512 GB | From $1,699 | Try a 7B–14B four-bit coder. Verify a patch and record a first benchmark. |
| Single 64 GB mini | M5 Pro, 18-core CPU, 20-core GPU, 64 GB, 1 TB, 10GbE | $3,299 | Start with a 30B-class four-bit coder. Trial Qwen3-Coder-Next at short context once memory is measured. |
| Two minis | 2 × the 64 GB configuration; 128 GB aggregate | $6,598 | Keep one coder responsive while the other reviews, transcribes or builds. |
| Single 256 GB Studio | M5 Ultra, 36-core CPU, 80-core GPU, 256 GB, 2 TB | $11,299 | Trial a 320B-class four-bit reviewer alone. Measure context headroom before adding a second resident model. |
| Four minis | 4 × the 64 GB configuration; 256 GB aggregate | $13,196 | Split independent jobs across four workers. Then measure whether sharding one supported model is worthwhile. |
| **Our February build** | **M5 Ultra Studio, 36-core CPU, 80-core GPU, 32-core Neural Engine, 512 GB unified memory, 8 TB SSD, 10GbE, six Thunderbolt 5 ports** | **$25,799** | Keep an interactive coder and a reviewer resident, then add a media job and measure contention. The sample house walkthrough is that media job. Its Studio run is still planned. |

For a new purchase aimed at one large model, the quoted 256 GB Studio saves $1,897 over four configured minis before networking. For a lab that grows one machine at a time, the minis let you buy the next worker when there is a queue for it. Four idle minis earn the same revenue as one idle Studio.

[Apple starting prices](https://www.apple.com/newsroom/2026/09/the-new-mac-mini-and-mac-studio-are-available-today/) · [Mac mini specifications](https://www.apple.com/mac-mini/specs/) · [Configured mini price](https://www.bhphotovideo.com/c/product/1997768-REG/apple_mm_m5p_56_mac_mini_m5_pro.html/accessories) · [Configured Studio price](https://www.bhphotovideo.com/c/product/1997827-REG/apple_ms_m5u_16_mac_studio_m5_ultra.html/overview)

## 1. Size the model before downloading it

Estimate the raw weight floor as total parameters × bits per weight ÷ 8. An 80B four-bit model starts at 40 GB. A 320B model starts at 160 GB and a 480B model at 240 GB. The active-expert count affects work per token. All resident expert weights still take memory. Add quantization metadata, runtime buffers, macOS, other processes and a context cache per active session. A 240 GB raw floor makes the 480B candidate a poor everyday choice on a 256 GB host.

On our Studio, start with Qwen3-Coder-Next MLX 4-bit for code and GLM-5.3-Flash MLX 4-bit for review. Keep DeepSeek-V4-Flash MLX 8-bit and Qwen3-Coder-480B MLX 4-bit as challengers. Record the upstream license, conversion revision, download size, loader and tool template for each. Open weights and the software license for a serving runtime are separate considerations.

**Lab:** load the small model first. Run the same prompt at 4K, 16K and 32K contexts. Record peak memory, swap growth, time to first token and output tokens per second. Stop increasing context when interactive latency misses your target.

[Qwen coding model](https://huggingface.co/Qwen/Qwen3-Coder-Next) · [GLM Flash](https://huggingface.co/zai-org/GLM-5.3-Flash) · [DeepSeek MLX conversion](https://huggingface.co/mlx-community/DeepSeek-V4-Flash) · [480B MLX conversion](https://huggingface.co/mlx-community/Qwen3-Coder-480B-A35B-Instruct-4bit)

## 2. Build the first endpoint

After the single Lesson 1 check, request permission for these additional tests. On first login, record the machine inventory and free space. Set up a service account, wired networking, encrypted backups and a recovery procedure. Install a pinned llmster runtime and one supported MLX model. Bind inference to loopback. Send a completion, a streaming request, a cancelled request and a structured tool call. Save the request fixtures and outputs with the model manifest. A successful chat alone does not establish tool compatibility.

## 3. Put a router in front of the models

Connect OpenCode to LiteLLM through an OpenAI-compatible base URL. Give clients stable aliases such as code-fast and review. Map each alias to a pinned runtime and exact model. Use PostgreSQL for usage and job state. Give each app its own key. Start with one interactive slot and one background job. Run the same coding task while a batch is active. Keep the settings that meet your measured response-time target.

The planned assistant-bot lab extends these aliases, per-app keys, PostgreSQL records, and the single background job. It is a design to evaluate. [Orchestrate assistant bots on the Studio](#planned-lab-orchestrate-assistant-bots-on-the-studio).

[Serving daemon](https://lmstudio.ai/docs/developer/core/headless) · [Gateway keys](https://docs.litellm.ai/docs/proxy/virtual_keys) · [Coding client](https://opencode.ai/docs/providers/)

How outside harnesses would reach this gateway through clarkbot.ai, with setup snippets for each one, is in [Lesson 4](https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/index.md#connect-a-coding-harness-to-clarkbotai).

### Choose a coding agent in T3 Code

Suppose you want a second opinion on a failing test. T3 lets you open separate threads, choose a coding agent for each and compare replies in one window. Use a synthetic example until you know which service receives the prompt. A desktop window can still send work to a hosted model.

**Install and check.** On macOS, look in Applications first. If T3 is missing, use the [official desktop download](https://github.com/pingdotgg/t3code/releases) or, with approval and Homebrew installed, run `brew install --cask t3-code`. Open Settings → Providers and select the machine where the agent will run. Enable the provider or use Add provider. Check its CLI version and authentication there. A signed-in desktop app alone does not establish a CLI session. Complete any sign-in yourself. See the [T3 installation guide](https://github.com/pingdotgg/t3code/blob/main/docs/user/install.md).

#### Who chooses the model?

| T3 provider | Destination | Test |
|---|---|---|
| Codex | OpenAI via ChatGPT | Passed |
| Claude Code | Anthropic | Passed |
| Grok Build | Grok 4.7 | Passed |
| OpenCode | llmster → local MLX | Planned |

**You choose the route.** Start without a project and open the model picker beside the message box. Select an enabled provider, then a model. Check both before submitting. In our test a new thread could retain the previous selection. T3 handed the request to the selected agent. We saw no evidence of T3 reading the task and choosing the cheapest, fastest or most private service.

**The agent handles the request.** Codex can use a ChatGPT subscription, Claude Code can use a Claude subscription, and Grok Build has its own account. If you choose Auto inside Grok Build, you delegate model choice to that provider. The picker alone cannot tell you which model answered. Use a named model for a reproducible comparison.

**A gateway adds a separate decision.** With OpenCode, the configured base URL determines where inference goes. A direct connection uses the selected local model ID. In the planned LiteLLM setup, a name such as `code-fast` maps to a model and endpoint you configure. Keep the local route free of hosted fallbacks. If it fails, surface the error and let the user decide whether to share anything with a commercial service.

#### Test one route at a time

In a fresh No project thread, send `Use no tools, files or external context. Reply with only SE301-TEST-42`. Change the marker for each run. Check the assistant message, since the thread title can repeat the prompt. Record the provider, model, CLI version and exact match. This tests a round trip through the selected agent. It cannot independently attest to backend weights, coding ability or tool use.

**Tested December 12, 2026** on an M4 Pro MacBook Pro with 48 GB unified memory, macOS 26.7.3 and T3 Code Beta 0.1.6. Three separate threads returned the requested markers.

- **OpenAI** — Codex 0.177.3 with ChatGPT authentication, GPT-6.3-Astra returned `SE301-OAI-71`.
- **Anthropic** — Claude Code 2.1.346 with Claude authentication, Claude Opus 5.5 returned `SE301-CLA-82` after CLI sign-in.
- **Grok Build** — version 1.5.5 with Grok 4.7 selected explicitly returned `SE301-GB-93`.

#### Grok Bot as an outside agent

Grok Bot → T3 over MCP → selected coding agent. Grok Bot can ask T3 to launch a thread. The provider chosen for that thread answers it. Grok Build is a separate provider in T3’s picker.

With the owner’s approval, open Settings → Sharing & access → Use in another app (MCP) → Grok Bot → Next → Copy message and open Grok Bot. Review the destination and the requested access. Let the owner complete sign-in. Use read-only access for discovery, then supervised access for a launch test. Keep pairing links private. An outside client can receive thread contents even when inference runs locally. See [T3’s outside-agent guide](https://github.com/pingdotgg/t3code/blob/main/docs/user/outside-agents.md).

**Verified December 12, 2026.** Ask Grok Bot to list providers through T3, then launch one supervised Codex thread with No project and the prompt `No tools or files. Reply only SE301-MCP-37`. Grok Bot returned `SE301-MCP-37`. The T3 thread showed the same assistant reply, GPT-6.3-Astra and Supervised permissions. Repeat with a fresh marker. This verifies the MCP path to Codex. It leaves the local model route untested.

#### Connect an iPhone or Android phone

The phone controls the T3 environment on the Mac. The agent runs on that Mac, and the selected provider determines where inference happens. A local endpoint stays on the Mac’s loopback interface. Never enter the Mac’s loopback URL on the phone.

1. On the Mac, open Settings → Sharing & access. Sign in to T3 Connect and check that the tunnel is connected. Keep the Mac awake and T3 open. Closing the last desktop window can stop the server. For unattended use, follow the [remote access guide](https://github.com/pingdotgg/t3code/blob/main/docs/user/remote-access.md).
2. Install T3 Code from the [iOS App Store](https://apps.apple.com/us/app/t3-code-remote-claude-more/id6787819824) or [Google Play](https://play.google.com/store/apps/details?id=com.t3tools.t3code). The QR codes under Settings → About → Mobile app are download links. You can skip them if you already have the app.
3. Sign in on the phone with the same T3 Connect account. The Mac should appear automatically. If the host requires new-device approval, match the short code on a trusted device before approving. Check Settings → Environments if the Mac is missing. Leave LAN access and model ports unchanged.
4. On the Mac, check Sharing & access → T3 Connect devices. On the phone, select the correct Mac and open a known test thread. For a two-way check, start a supervised thread without a project, choose a known provider and request a fresh marker. Verify the same reply on both screens. Revoke lost devices from the host.
5. When adding a Studio, sign it into T3 Connect separately. Select the Studio explicitly and repeat the marker check. Confirm local requests in the Studio’s model server log before retiring the laptop route.

**Observed December 12, 2026.** Same-account sign-in registered an iPhone as trusted without scanning a pairing code. The tester confirmed that the Grok Bot–created “SE301 connectivity check” thread opened on the iPhone. Starting a task from the phone and pairing Android remain untested.

#### Local route to test on the laptop and Studio

**Installation finding.** Adding OpenCode in T3 created an instance but left it unavailable because the CLI was missing. We later installed OpenCode 1.19.6 and llmster 0.1.5 in a temporary directory and verified the four-bit Qwen2.5-Coder-7B download. The server listened on loopback, but MLX could not access Metal in the restricted session. No local reply was verified. Use the steps below to test your own machine.

1. Finish Lesson 1 first. Record the actual loopback address, model ID and HTTP 200 with a nonempty reply. Stop there until the learner requests the agent test.
2. With approval, follow the [OpenCode installation instructions](https://opencode.ai/docs/) on the same machine. Check `opencode --version`. In T3 use Settings → Providers → Add provider → OpenCode. If necessary, set Binary path to the result of `command -v opencode`. The OpenCode Server URL field is for an OpenCode service. The model URL belongs in [OpenCode’s provider configuration](https://opencode.ai/docs/providers/).
3. Check the LM Studio provider against the confirmed loopback base URL, typically `http://127.0.0.1:1234/v1`. Match the model in the picker to the served ID. Stop if the local model is missing. Select OpenCode and that model in a new T3 thread. Send a fresh marker and correlate the reply with a matching request in the local server log. With only the test endpoint stopped, repeat once and require a visible failure. Restore the endpoint.
4. For the Studio, save the versions, model revision, alias mapping, short context setting and synthetic tests in a private configuration repository. Exclude credentials and session data. Run the same setup on the Studio with its own loopback address and fresh sign-ins. A laptop’s loopback still points to the laptop. Replay the checks before changing the model behind `code-fast`.

## 4. Choose how the minis cooperate

For independent jobs, connect each mini to Ethernet and set up one inference endpoint per machine. Route at the request boundary. With four nodes, start with interactive coding, review, editorial work and rendering respectively. Change assignments if one queue grows. An individual model must fit on the node serving it.

For one model spread across machines, start with two minis, direct Thunderbolt 5 cabling, matching compatible macOS and runtime releases, and an EXO-supported model. Follow the runtime’s RDMA setup guide and verify peer discovery and actual transport. Each node holds a shard plus its own OS and buffers. Verify the topology supported for four nodes before buying cables. Compare one-node versus two-node latency with the same model that fits both, then try a larger supported model across the pair. Test a node disconnect and recovery. Expand to four only after the measurements justify it.

**Decision:** choose sharding to fit a specific model. Choose independent workers when the queue already contains independent jobs. Measure completed tasks per hour for both.

[EXO setup and supported transports](https://github.com/exo-explore/exo)

## Planned lab: Orchestrate assistant bots on the Studio

**Status: planned / not live.** The ordered machine is the February 2027 M5 Ultra Mac Studio in the table above: 36-core CPU, 80-core GPU, 512 GB unified memory, 8 TB SSD, 10GbE. This lab has not been run on that machine. It publishes no Studio latency, throughput, or power. Model, gateway, and remote-access choices are candidates to evaluate. Lab 10 stays reserved for the first real build.

Assistant bots are AI assistants, such as a render bot or a site bot. Each bot runs in its own cloud environment. Keep private details off this page. Describe the bots as AI assistant bots.

The sample fixture is a sample house walkthrough: [render-job-spec.md](orchestrate-assistant-bots/render-job-spec.md). Its CPU-only baseline was measured on 2026-11-28. Its Apple Silicon figures are estimates to measure in February 2027.

### How a bot reaches the Studio

Labs 1 and 2 still apply. Size the model to the machine, then bind inference to loopback behind the gateway. The public address stays closed by default. A bot in another environment cannot open `127.0.0.1` on the Studio. Two candidates to evaluate:

- A private mesh VPN, such as Tailscale. Each bot joins the private network and calls only the gateway’s address on that network.
- An authenticated tunnel from the bot’s environment to the gateway. The tunnel is the only path the bot uses.

The Studio’s 10GbE port is for the wired local network. Remote bots do not receive a public address on it. Write down which candidate you would try first, what it would reach, and what would stay closed. The choice waits for a trial on the delivered machine.

### One key per bot

Lab 3 gives each app its own LiteLLM virtual key and stable aliases such as code-fast and review. Extend that pattern. Each bot gets its own virtual key, scoped to the aliases it may call, with its own budget and rate limit. Usage logs are per key. Revoking one bot’s key leaves the others in place. Rotation means issuing the replacement, confirming that bot uses it, and then revoking the old key. A key stays out of chat, prompts, commits, and any log you would publish.

### Shared state and a bot’s own memory

PostgreSQL holds job state and usage, as in Lab 3. A bot’s own memory holds its working notes and any fact the owner has not approved for the shared database. A fact goes into PostgreSQL when another bot, or the queue, needs it to finish or resume a job. Private data stays in the bot’s own memory unless the owner approves that specific fact for shared state.

### The sample job spec

Use the sample house walkthrough fields as the job spec example. The full inputs, command templates, acceptance checks, and resume rules are in [render-job-spec.md](orchestrate-assistant-bots/render-job-spec.md).

```
job_id            uuid
name              sample-house-walkthrough
priority          0-9 (interactive preview > full cut)
resource_class    gpu | cpu          # render prefers gpu; encode prefers vt then cpu
gpu_slot          exclusive | shared # contention lab: shared vs exclusive
workers           2                  # reserve ~5 GB RAM per Chrome worker
chunking          {unit: source_frames, size: 300, every: 2, lock: "even-{start}"}
checkpoint_path   $WORK/frames       # plus $Q locks and finish markers
resume            true
timeout_s         86400              # CPU 15 fps stall-inclusive is ~13 h
retry             on_crash, sleep_s=10, same_chunk
inputs            scene_bundle, tour_path, segments, mix_pub, mix_brand, rooms_ass, finale_clip
outputs           tour-public, tour-hq, tour-branded
acceptance        duration 404-408 s; a+v; fps≈15; public <50.5 MB
notes             safe_kill_restart; do not start odd-frame pass when every=2
```

The queue keeps one interactive slot protected for the person who is coding. A background or media worker takes the walkthrough. An interrupt writes the resume marker and stops. Resume reads that marker and skips finished frames. After a reboot the worker does the same. The owner approves a job before it runs unattended.

### CPU-only baseline, measured 2026-11-28

These figures are from the fixture’s CPU-only run. The host was an 8-core Intel Xeon with 16 GB of RAM, no GPU, and no swap, on Linux, with Chrome 156, ffmpeg 7.1.5, and ANGLE SwiftShader. Two Puppeteer workers ran together. This host is not the Studio.

- RAM: 3.9–4.1 GB Chrome RSS per worker. Two workers together were about 8.0 GB.
- Scene load at each process start: 76–256 s, typical 125–150 s.
- Steady interior rate, stalls excluded: 13–17 s/frame (3.5–4.6 frames/min). Faster stretches: 6.8 s/frame (8.8 frames/min). Combined, when both workers were healthy: 15.9 frames/min.
- Including crashes, over 3.00 h and 1,330 even frames: 7.4 frames/min combined.
- Projected wall time with 2 workers: 15 fps and 5,631 frames, about 5.9 h steady or about 12.7 h including stalls. 30 fps and 11,261 frames, about 11.8 h steady or about 25.4 h including stalls.
- Encode, measured: a prior ~304 s / 30 fps 1080p cut finished in 3 min 53 s. A 66.6 s / 15 fps preview encoded in about 86 s while two render workers ran. The full 15 fps pipeline, estimated 15–25 min idle on this box, is an estimate. Measure it.

### Apple Silicon estimates, to measure in February 2027

Section 7 of the fixture is not a measurement. These are estimates to measure in February 2027 on the ordered Studio. A prior class of three.js 1080p scene on M-series, with Chrome Metal, has run from real time to a few times real time. If the GPU holds about 30 fps, 11,261 frames would finish in about 6–15 minutes plus scene loads. A 15 fps cut of 5,631 frames would land in a similar band, or shorter with two workers if memory and preemption allow. That is roughly 10–30× the healthy SwiftShader rate, and it is not a commitment. A VideoToolbox encode of the full 15 fps pipeline is estimated at 3–8 minutes. VideoToolbox has no x264 two-pass mode, so a size cap that must be exact still uses libx264 two-pass, or a measured VideoToolbox bitrate. Record encode frames per second and GPU duty cycle while a render job and a local model share the machine.

### Exercise

Run the sample house walkthrough twice. Once the GPU slot is exclusive. Once it is shared with a LiteLLM or MLX generation and a second media encode. Record frames per minute, encode speed against realtime, RSS, and thermal or GPU duty cycle.

On the shared run, two bots with separate keys submit the render job and the coding request together. Also record coder latency, whether the job completed, the resume marker after an interrupt and after a reboot, and usage per key reconciled to the two requests, including a cancelled or retried call.

The CPU-only baseline above is the evidence already in hand. Leave the Studio columns blank until the February 2027 run. The owner approves the job before it runs unattended.

### Copy-paste prompt

Paste this into an agent when you want a written design for the lab. It stops before any install, firewall change, or live gateway call.

```
# Copy-paste prompt: planned Studio orchestrator lab

Playbook: https://clarkhuang.github.io/software-engineering-301/index.md#planned-lab-orchestrate-assistant-bots-on-the-studio
Fixture: https://clarkhuang.github.io/software-engineering-301/orchestrate-assistant-bots/render-job-spec.md

You are helping with Software Engineering 301's planned lab, Orchestrate assistant bots on the Studio. The February 2027 M5 Ultra Mac Studio is ordered and has not arrived. The lab is planned and not live. The sample house walkthrough is a generic fixture. The CPU-only baseline in the fixture was measured on 2026-11-28 on an 8-core Intel Xeon with 16 GB of RAM and no GPU. Apple Silicon and Studio figures in that file are estimates to measure in February 2027. Report them as estimates. The full 15 fps encode pipeline time of 15-25 minutes on that Xeon host is also an estimate. Do not invent a street, house number, property name, owner, price, or product brand.

## Hard limits

- Keep keys, tokens, and passwords out of chat, prompts, commits, and public logs.
- Keep inference on loopback behind the gateway. The public address stays closed by default.
- Wait for a yes that names the action before an install, a firewall change, a VPN join, or a live gateway call.
- Keep private data in the bot's own memory unless the owner has approved that fact for shared state.
- Wait for owner approval before an unattended job runs.

## What to write

Using Labs 1-4 (weight floor, loopback endpoint, LiteLLM aliases and per-app keys, PostgreSQL for usage and job state, one protected interactive slot and one background job), draft a design to evaluate. Candidates only.

1. Two ways an assistant bot in its own cloud environment could reach the Studio gateway: a private mesh VPN such as Tailscale, or an authenticated tunnel. Inference stays on loopback.
2. One LiteLLM virtual key per bot: scoped aliases, budget, rate limit, revocation, rotation, and per-key logs.
3. What belongs in PostgreSQL (job and usage state) and what stays in that bot's own memory.
4. Use the sample house walkthrough job-queue fields as the job spec example. Link the fixture. Summarize the measured CPU-only baseline. Label every Apple Silicon number as an estimate to measure in February 2027.
5. The exercise: run the walkthrough once with an exclusive GPU slot, and once shared with a LiteLLM or MLX generation and a second encode. Two bots, two keys. The evidence sheet has Studio columns for frames per minute, encode speed against realtime, RSS, thermal or GPU duty cycle, coder latency, job completion, resume after interrupt, and per-key usage. Fill the CPU-only baseline from the fixture. Leave the Studio columns blank.

Stop after the written design. Do not contact a live Studio gateway.
```

## 5. Give the coding worker a finish line

Clone the full site history. Reproduce a known issue in a clean worktree. A durable worker claims an approved issue, stores the base commit and attempt number, edits the canonical source, regenerates only the relevant surfaces and runs the repository checks. Save the diff and results, then open staging. After release verify the deployed URL against the intended revision. Kill the worker mid-build and restart it. Passing means one change and one issue update. Respect issues reserved for Clark’s decisions and private authorship.

## 6. Produce one lesson people can use

Start with one observable learning objective. Write a worked example and an exercise that fails in a recognizable way. Write a facts file that distinguishes sourced claims from writer-added lines. Have a second reviewer check the script before narration. Cache narration by scene so a one-line correction only requires one new clip. Reuse the repository’s lesson-sources build scripts for slides, narration, FFmpeg video, captions and transcript. Stamp changed media versions, run the site check and play the beginning, middle and end on a phone. Check that a learner can perform the exercise using the Markdown twin alone. Archive narration inputs so a retry can reuse approved audio.

## 7. Interview the author

Pick one unresolved chapter question. A mobile voice client uses a short-lived Grok Voice session; a Bland telephone entry point can call the same narrow job API. Use a standard assistant voice for live conversations. Reserve Clark’s cloned voice for approved, published narration. Ask one question at a time, checkpoint the answer, and resume after interruption. Store consent, original audio, transcript and timestamps in private storage. The writing worker produces an excerpt-to-source map and flags uncertain names or dates for the next interview. Only approved material goes into the public repository.

[xAI voice API](https://docs.x.ai/developers/model-capabilities/audio/speech-to-speech) · [Bland custom tools](https://www.bland.ai/integrations/custom-api)

## 8. Meter a company pilot

Give one app a revocable inference-only key with a budget, rate limit and allowed model list. Keep company data separate from interviews and public-site workers. Record request ID, model revision, input/output tokens, status, latency and price version. Reconcile streaming, cancellation, retries and missing usage before generating a monthly shadow invoice. Compare its price and quality to hosted inference. Require a commercial-use license review and independent company approval before billing.

For our machine, $25,799 divided by 36 months is $716.64 per month for hardware alone. Add measured electricity, storage, support and an allowance for downtime. A reserved-capacity agreement needs a defined service window and a recovery plan. Track successful work per dollar alongside tokens.

Metering options, per-key API key management, Stripe usage billing and proposed usage-based pipeline rates are in [Lesson 4](https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/index.md#metering-options).

## Prove one improvement on the laptop

To test recursive self-improvement, choose one reported lab failure and save a failing example. Have a local model propose a correction, then ask an independent reviewer to run both the old and revised instructions from scratch. Record the outcome, elapsed time, model revision and token usage. Keep the example as a regression test. If the correction calls for new narration, send Clark the ticket and timestamp for validation.

Replay the same case on the 512 GB Mac Studio in February. Compare a smaller local model with a frontier-class open-weight candidate on accepted fixes per hour, memory use and cost. Use those results to decide which models can serve member applications while site maintenance is running.

## 9. Rehearse the build and test the update loop

Use the hardware you have today. Save a small replay set from Labs 1–8: a coding issue with a known acceptance test, a review with a planted error, a captioned lesson, a consented interview excerpt and a metered request with a known token count. Record the model, quantization, runtime, context, concurrency and pass criteria. Restart the worker mid-job and restore a backup. Someone else should be able to repeat the run and explain any difference.

Now change one thing. Try a second model or runtime on the same fixtures. Compare accepted work per hour, time to first token, peak memory and cost per accepted result. Record failures and sample counts. A model that improves interactive coding on the Studio may still be a poor choice for a 24 GB mini. Write a separate verdict for each affected budget tier.

**Lab result:** a replay kit, a baseline scorecard and a staging preview of one evidence-backed lesson revision. Force a failed media check and verify that the previous edition stays available.

## 10. Build the actual studio • February 2027 field report

**Status: awaiting hardware.** This final lab is reserved for the first real build on our 512 GB M5 Ultra Mac Studio. The November plan is our starting hypothesis. When the machine arrives, we will publish what we installed, what changed by February and what the machine actually delivered.

1. **Take a fresh inventory.** Record the delivered configuration, actual cost, macOS version and setup from first login. Date the report. Recheck model releases, runtime support, licensing and hardware prices against primary sources. Preserve the November figures as the historical comparison.
2. **Challenge the original picks.** Run the Lab 9 fixtures against the original candidates and the strongest February alternatives that fit. Log exact revisions, quality, cold and warm latency, throughput, memory pressure and measured power. Repeat with company traffic and a video render running. Mark any untested budget tier explicitly.
3. **Run the site for real.** Take one open issue through coding, independent review, staging and a verified release. Produce a playable lesson with captions. Turn a consented interview into a private chapter draft with timestamped evidence. Reconcile a company pilot request to its shadow invoice. Interrupt one job and demonstrate recovery without duplicate work.
4. **Reconcile all ten labs.** Publish a table with one row per decision, showing the November recommendation, February result, evidence and the resulting lesson or video revision. Include the cases where the original choice won. Link the public commit, benchmark fixtures, captioned build video and recovery record. Keep the interview and customer records private. Include the planned assistant-bot lab. Keep the 2026-11-28 CPU-only baseline for the sample house walkthrough as a result from that host, and leave Studio and Apple Silicon cells blank until the February 2027 measurement.

### How the course will stay current

After commissioning, the planned maintenance worker will watch upstream model and runtime releases, reported lesson failures, and changes to cited prices. Each signal opens a deduplicated review job for the affected lesson and hardware tier. A price correction can use a dated vendor listing. A model or architecture change must beat the incumbent on the lesson’s stated objective in repeat runs while still passing its quality, compatibility and recovery checks. Record a mixed result as a tradeoff.

When the evidence changes a recommendation, the worker will revise the canonical lesson, regenerate its HTML and Markdown, and identify every video segment that teaches the superseded approach. It will rebuild affected narration, visuals, captions and transcripts, stamp the new media version, and test playback and links in staging. Run the media-version and site checks. After Clark authorizes the public change, open a PR targeting next-revision. Clark merges to staging. Check playback, captions, mobile layout and the watched/resume behavior there. Clark authorizes and merges each production release. The worker then verifies the live revision and records the previous edition for rollback. Each changed lesson will show **last tested**, **tested on** and **what changed** so a reader can decide whether to rerun the lab.

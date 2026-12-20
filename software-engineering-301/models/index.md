# Which local model can replace a paid one?

HTML page: https://clarkhuang.github.io/software-engineering-301/models/

The HTML version of this page has a “Use this page with your AI” box at the top. Copy the prompt below into ChatGPT, Claude, Grok, or any other chat tool:

> Read https://clarkhuang.github.io/llms.txt and https://clarkhuang.github.io/software-engineering-301/models/index.md (plus https://clarkhuang.github.io/software-engineering-301/models/AGENTS.md). Summarize this page, then act as my guide to Clark Huang's site: list related lessons, answer my questions citing page URLs, and quiz me if I ask.

Snapshot taken 2026-12-20. Paid models are ahead. On one independent index the best open model, Kimi K3.1 Pro, scores 43 against 62 for Claude Fable 5.2, and it is too large for a Mac. The best open models that fit a 512 GB Mac Studio score 37 to 38. That beats Claude Haiku 5.5 and Grok 4.7 and trails Claude Sonnet 5.5 by about 14 points.

So use local models where they already match, keep a paid model for the hardest steps, and measure both on your own tasks. Every score below is either independent or labelled as the vendor's own.

Software Engineering 301 · Reference · Data: https://clarkhuang.github.io/software-engineering-301/models/models.json

## One index, paid and open

[Artificial Analysis Intelligence Index](https://artificialanalysis.ai/leaderboards/models). Independent composite score, read on 2026-12-20. Each model at its highest reasoning setting. Vendor posts quote other index versions with higher numbers; do not mix them.

| Model | Vendor | Type | Index | Fits / note |
|---|---|---|---|---|
| Claude Fable 5.2 | Anthropic | Paid | 62 |  |
| GPT-6.3 Astra | OpenAI | Paid | 61 |  |
| Gemini 4 Neon | Google | Paid | 59 |  |
| Claude Opus 5.5 | Anthropic | Paid | 55 |  |
| Gemini 4 Carbon | Google | Paid | 55 |  |
| Gemini Helium | Google | Paid | 55 |  |
| GPT-6.2 Sol | OpenAI | Paid | 54 |  |
| Claude Sonnet 5.5 | Anthropic | Paid | 52 |  |
| Gemini 4 Hydrogen | Google | Paid | 50 |  |
| GPT-6.1 Terra | OpenAI | Paid | 47 | runs Skydive |
| Kimi K3.1 Pro | Moonshot | Open weights | 43 | neither (about 1.4 TB) |
| DeepSeek V4.1 Flash | DeepSeek | Open weights | 38 | Studio (432 GB at 4-bit) |
| Mistral 5 Flash | Mistral | Open weights | 37 | Studio (about 211 GB at 4-bit, computed) |
| Claude Haiku 5.5 | Anthropic | Paid | 34 |  |
| Grok 4.7 | xAI | Paid | 34 |  |
| Mistral 5 Nano | Mistral | Open weights | 33 | Studio (about 48 GB at 4-bit, computed) |
| Muse Glimmer 1.5 30B | Meta | Open weights | 31 | laptop (about 15 GB at 4-bit) |
| GLM-5.3-Flash | Z.ai | Open weights | 26 | Studio (about 160 GB at 4-bit, computed) |
| Qwen4-35B-A3B | Alibaba | Open weights | 24 | laptop (about 18 GB at 4-bit, computed) |

## Drop-in map

Studio means a 512 GB Mac Studio. Laptop means a 48 GB M4 Pro MacBook Pro.

| Paid model | Index | Studio stand-in | Laptop stand-in | Verdict | Why |
|---|---|---|---|---|---|
| Claude Fable 5.2 · GPT-6.3 Astra · Gemini 4 Neon | 59–62 | DeepSeek V4.1 Flash (38) | Muse Glimmer 1.5 30B (31) | No local match | The best open model, Kimi K3.1 Pro, scores 43 and needs about 1.4 TB. Keep these for the hardest reasoning, long agent runs and final review. |
| Claude Opus 5.5 · Gemini 4 Carbon · Gemini Helium · GPT-6.2 Sol | 54–55 | DeepSeek V4.1 Flash for terminal coding; Mistral 5 Flash as a lighter all-rounder | Qwen3.8-27B for coding | Partial | About 16 points behind overall. DeepSeek reports 90.6 on Terminal-Bench 2.1, above the 89.1 it lists for Opus 5.0 (vendor). Use local for drafts and repeatable jobs; route hard steps to the paid model. |
| Claude Sonnet 5.5 · Gemini 4 Hydrogen · GPT-6.1 Terra | 47–52 | DeepSeek V4.1 Flash or Mistral 5 Flash | Qwen3.8-27B | Partial | 9 to 14 points behind overall. Close enough for routine coding, summaries and extraction if you check the output against tests. |
| Claude Haiku 5.5 · Grok 4.7 | 34 | DeepSeek V4.1 Flash (38) or Mistral 5 Flash (37) | Muse Glimmer 1.5 30B (31) | Replace | Both Studio picks score higher on the same index. Mistral says Nano 'nearly matches Claude Haiku 5.5' (vendor). Local speed, not quality, is the trade-off. |
| OpenAI Skydive (computer use, runs GPT-6.1 Terra) | 47 | Qwen3.8-27B in a local agent such as Agent S or Freefall | Qwen3.8-27B (4-bit, about 17 GB) | To be measured | Qwen reports 84.3 on OSWorld-Verified (vendor, older benchmark). No open tool has a verified live-video loop like Skydive's. See the Skydive section. |

## Best local pick by job

| Job | Pick | Fits | License | Evidence | Watch for |
|---|---|---|---|---|---|
| Hardest reasoning that fits the Studio | DeepSeek V4.1 Flash | Studio, 432 GB at 4-bit (MLX) | MIT | Index 38, best open model that fits one Mac. Community test: about 6.5 tokens/s on an M3 Ultra. | Leaves little memory for anything else. |
| All-rounder with memory to spare | Mistral 5 Flash (preview) | Studio, about 211 GB at 4-bit (computed) | Mistral 5 Ecosystem Open-Weight License; hosting for others or companies over $1B revenue need a separate agreement | Index 37. Text and image input, 1M context. | Preview released 2026-12-17; little independent testing yet. |
| Agentic terminal coding | DeepSeek V4.1 Flash; GLM-5.3 as a text-only alternative | Studio (GLM-5.3 about 377 GB at 4-bit, computed) | MIT; GLM-5.3 license tag is custom | Terminal-Bench 2.1: 90.6 and 88.2 (vendor). | Vendors now report different Terminal-Bench versions. Compare like with like. |
| Coding on the laptop | Qwen3.8-27B; Devstral Small 2 for pure code edits | Laptop (about 17 GB and 12 GB at 4-bit) | Apache 2.0 (both) | Qwen3.8-27B SWE-bench Pro 61.7; Devstral Small 2 SWE-bench Verified 68.0 (vendor). | Devstral Small 2 scores only 22.5 on Terminal-Bench 2, so it is weak at running tools. |
| Computer use | Qwen3.8-27B | Laptop or Studio | Apache 2.0 | OSWorld-Verified 84.3 (vendor, unverified). Holo4-27B reports 85.2 but is non-commercial (CC-BY-NC-4.0). | No independent OSWorld run of any open model. |
| Screen video and images | Qwen4-35B-A3B or Gemma 4 26B-A4B | Laptop | Apache 2.0 (both) | Both accept video input with about 3–4B parameters active, so they respond quickly. | Lower overall scores (Qwen4-35B-A3B index 24). |
| Best overall on the laptop | Muse Glimmer 1.5 30B | Laptop, about 15 GB at 4-bit | Apache 2.0 | Index 31, highest open laptop-sized score on the index. | Dense, so slower per token than the 3B-active models. |
| Speech in and out | Parakeet or Qwen3-ASR to listen; Kokoro to speak | Laptop | CC-BY-4.0 (Parakeet), Apache 2.0 (Qwen3-ASR, Kokoro) | One open project reports 436 ms from end of speech to first audio on an M1 Max, including a model reply (single source). | Run speech separately from the vision model. |

## Matching Skydive locally

OpenAI says Skydive streams live video of the whole desktop to GPT-6.1 Terra, with your voice sent as audio. It never stops to take a screenshot. Older agents loop: screenshot, wait for the model, act, screenshot again.

A local version does not need 30 frames per second. Apple's screen capture only delivers a frame when something changes, so capture is cheap. The model only needs 1 to 4 frames a second, sent when the screen changes, unless it has to follow a playing video or a drag.

| Claim | Figure | Source |
|---|---|---|
| Sees a live video feed of the whole desktop; voice goes in as audio | Confirmed | [OpenAI](https://openai.com/index/meet-skydive/) |
| Time per OSWorld 2.1 task | About 2 minutes, against 11 for the earlier Computer Use (vendor) | [MacStories](https://www.macstories.net/stories/openais-skydive-redefines-computer-use-again/) |
| Frames sent to OpenAI | 1–4 per second, H.264 at 900 px tall, depending on screen change (unconfirmed) | [AgentConn](https://agentconn.com/blog/openai-skydive-agent-architecture/) |
| Frames the model notices | About 3–5 per second in a flashed-digit test (unconfirmed) | [Boris Tseitlin](https://borisagain.substack.com/p/the-future-is-real-time-action-putting) |
| Accuracy | Not published |  |

### A local design to test

1. **Capture on change.** Use Apple's screen capture. Send a frame, scaled to about 900 px tall, only when the screen changes, at most 1–4 a second.
2. **Keep the model listening.** Add each frame to what the model has already read instead of resending the history. This needs a video-capable model and a server with prefix caching. Keep a rolling window of recent frames.
3. **Answer simple actions locally.** Run clear commands such as “click Save” straight from the app's accessibility labels. Send intent and anything ambiguous to the model.
4. **Talk both ways.** Stream speech-to-text with Parakeet or Qwen3-ASR and speak with Kokoro, all on the Mac.
5. **Check by watching.** After each action, confirm the result in the next frames. Pause before sending messages or deleting files.

Nobody has measured a live local loop on Apple Silicon. Score it with the [SE 301 computer-use lab](https://clarkhuang.github.io/software-engineering-301/computer-use/index.md).

### Open tools to try

Run these in a separate macOS account with no saved passwords.

| Tool | Controls | Local models | Status |
|---|---|---|---|
| [Freefall](https://freefall.run) | Whole Mac desktop, voice and screen | Ollama, LM Studio, vLLM; local speech-to-text | MIT, v0.3.0 (2026-12-17). Not signed by Apple; no OSWorld result. |
| [open-skydive](https://github.com/rikinshah787/open-skydive) | Mac desktop with live voice and screen video | Says it supports Ollama and Qwen-VL | Rust project; claims not yet checked |
| [Agent S3 / S4 (Simular)](https://github.com/simular-ai/Agent-S) | macOS, Windows, Linux | Ollama or vLLM | Apache 2.0. S3: 72.6% OSWorld best of several runs (vendor). |
| [Cua (trycua)](https://github.com/trycua/cua) | Mac apps and macOS or Linux virtual machines | Bring your own model | Mostly MIT; Lume 0.7.0 (2026-11-06) |
| [goose computer controller](https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/) | Mac desktop through accessibility and screenshots | Ollama, LM Studio | Used in SE 301 Lesson 2 |
| [browser-use](https://github.com/browser-use/browser-use) | Browser only | Ollama through an OpenAI-compatible endpoint | MIT |

## Model families

| Family | Current models | Good at | Weak at | Fits |
|---|---|---|---|---|
| DeepSeek | V4.1 Flash (552B backbone, 8–16B active), V4 Pro (1.6T) | Agentic coding and terminal work, 1M context, MIT license | Huge: V4.1 Flash barely fits 512 GB and runs slowly; V4 Pro fits neither machine | Studio (V4.1 Flash only) |
| Mistral | 5 Flash and 5 Nano (previews), Large 4 (1T), Small 4, Devstral 2, Ministral 3 | Efficient mixtures of experts; Large 4 led Artificial Analysis cyber tests; Small 4 combines reasoning, vision and coding | Large 4 does not fit one 512 GB Mac at 4-bit; newer licenses restrict hosting for others; no computer-use scores published | Studio (5 Flash, 5 Nano, Small 4); laptop (Devstral Small 2, Ministral 3) |
| Qwen (Alibaba) | Qwen3.8-27B, Qwen4-35B-A3B, Qwen3-Coder-Next | Best laptop-sized coding and computer-use scores; video input; Apache 2.0 | Mostly self-reported scores; the flagship Qwen4 Max is not open | Laptop and Studio |
| Kimi (Moonshot) | K3.1 Pro (2.8T) | Top open model overall (index 43); web research and tool use | About 1.4 TB, so it runs on neither machine; custom license | Neither |
| GLM (Z.ai) | GLM-5.3 (753B), GLM-5.3-Flash (320B) | Coding agents; GLM-5.3-Flash is MIT and multimodal | GLM-5.3 is text-only and tight on 512 GB; GLM-5.4 weights not released | Studio |
| MiniMax | M3, M3.1-Flash (about 428B, 23B active) | Long-running agent and automation tasks | Trails paid models on Terminal-Bench and OSWorld; reported parameter counts conflict | Studio |
| Meta Muse | Glimmer 1.5 30B, Spark Open (816B) | Glimmer is the strongest open laptop model on the index; official quantized builds and Ollama | Spark Open needs about 700 GB; its license limits large hosting businesses | Laptop (Glimmer) |
| Gemma (Google) | Gemma 4 31B, 26B-A4B, 12B | Strong math and science for the size; 12B hears audio; Apache 2.0 | No agentic coding or computer-use scores published | Laptop |
| gpt-oss (OpenAI) | 120b, 20b (August 2025) | Adjustable reasoning effort; native 4-bit; tool calling | Older; one independent test measured 26% on SWE-bench Verified against 62.4% published | Laptop (20b); Studio (120b) |
| Nemotron (NVIDIA) | 3 Ultra (550B), 3.5 Bolt (74B) | Open license and open training data | Lower scores than the Chinese labs; Ultra targets data-center GPUs | Studio (Bolt) |

## How to read this

- Scores are a snapshot. Models and leaderboards change weekly.
- Vendor numbers come from the vendor's own harness. Benchmark versions differ (Terminal-Bench 2.1, 4.0 and 4.1; OSWorld 2.0, 2.1 and Verified). Compare only like with like.
- Weight sizes marked computed are parameters × 0.5 bytes at 4-bit. Real files are larger, and you need room for context.
- Quantizing to 3 or 4 bits loses some quality. Nobody has published how much for these models on a Mac.
- “Fits” means the weights fit in memory. Speed on Apple Silicon is mostly unmeasured. The Studio rows are plans until the machine arrives in February 2027.
- Read each license before hosting a model for other people. Several newer open-weight licenses restrict that.

## Sources

- [Artificial Analysis leaderboard](https://artificialanalysis.ai/leaderboards/models)
- [Artificial Analysis open-weight models](https://artificialanalysis.ai/models/open-source)
- [Arena text leaderboard (2026-12-17)](https://arena.ai/leaderboard/text)
- [Arena WebDev leaderboard (2026-12-18)](https://arena.ai/leaderboard/code/webdev)
- [Anthropic model docs](https://platform.claude.com/docs/en/models/fable-5-2/overview)
- [OpenAI GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra)
- [Google Gemini 4 Neon model card](https://deepmind.google/models/model-cards/gemini-4-neon/)
- [xAI models](https://docs.grok.com/docs/models)
- [DeepSeek V4.1 Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
- [Mistral 5](https://mistral.ai/news/mistral-5)
- [Mistral 5 Flash preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)
- [Mistral Large 4](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B)
- [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Kimi K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)
- [GLM-5.3](https://huggingface.co/zai-org/GLM-5.3)
- [MiniMax-M3.1-Flash](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash)
- [Muse Glimmer 1.5 30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Gemma 4 31B](https://huggingface.co/google/gemma-4-31B-it)
- [gpt-oss paper](https://arxiv.org/html/2508.10925v1)
- [Independent local coding test (gpt-oss, Devstral)](https://arxiv.org/pdf/2604.00362)
- [Holo4-27B](https://huggingface.co/Hcompany/Holo4-27B)
- [OSWorld-Verified self-reported results](https://llm-stats.com/benchmarks/osworld-verified)
- [DeepSeek V4.1 Flash on a Mac (community)](https://mlx.app/learn/run-deepseek-v4-1-flash-on-mac)

## For agents

- This page: https://clarkhuang.github.io/software-engineering-301/models/index.md
- This folder’s agents file: https://clarkhuang.github.io/software-engineering-301/models/AGENTS.md
- Site index: https://clarkhuang.github.io/llms.txt
- Site agents: https://clarkhuang.github.io/AGENTS.md

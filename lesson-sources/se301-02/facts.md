# Facts for SE 301 Lesson 2

All checked on 2026-12-07 (Europe/Paris), unless noted. Writer-added judgment calls are marked **[judgment]**.

## goose

| Claim | Source |
|---|---|
| Open-source, general-purpose agent; desktop app for macOS, Linux, Windows; full CLI; built in Rust | https://goose-docs.ai/ |
| Apache-2.0 license; repo aaif-goose/goose | GitHub API `repos/aaif-goose/goose` |
| Part of the Agentic AI Foundation at the Linux Foundation | https://goose-docs.ai/ and the repo README |
| Latest release v1.62.0, published 2026-12-04 | GitHub releases API |
| `stable` CLI download installed v1.61.1 | `download_cli.sh` run on the build box, `goose --version` |
| 70+ documented extensions; MCP | https://goose-docs.ai/ |
| Recipes are YAML with instructions, extensions, parameters, subrecipes | https://goose-docs.ai/ and the recipe reference |
| 85+ providers including Anthropic, OpenAI, Gemini, OpenRouter, Amazon Bedrock; local servers including Ollama and LM Studio | https://goose-docs.ai/ , providers page |
| Built-in local inference: llama.cpp in-process, GGUF from Hugging Face, no Ollama or server; desktop Settings → Local Inference | https://goose-docs.ai/blog/2026/04/24/use-goose-with-built-in-local-inference |
| MLX backend on Apple silicon | goose PR #9154 (merged 2026-06-17); `crates/oi-kit-local-inference/README.md` |
| Tool calling native with Gemma 4 ("genuinely good"); emulated models limited to shell commands | built-in local inference post |
| First request 30–120 s to load; local context usually 4K–8K; goose sets context from available memory; goose unloads the previous model on switch | built-in local inference post |
| Models without tool calling can only chat; extensions must be disabled | providers page, "Local LLMs" |
| The recommendation picks the largest cached model that fits available inference memory | `recommend_local_model` in `crates/oi-kit-local-inference/src/lib.rs` |
| Provider name `local` | `PROVIDER_NAME` in the same file; verified by `goose run --provider local` on the build box |
| `goose local-models search/download/list/delete` | CLI commands docs; `goose local-models --help` (v1.61.1) |
| Permission modes Autonomous / Manual Approval / Smart Approval; Autonomous is the default; `/mode approve`; `GOOSE_MODE` values auto, approve, smart_approve | permissions page; environment variables page |
| Prompt-injection detection, tool permissions, sandbox mode, adversary reviewer | https://goose-docs.ai/ ; security pages |
| Adversary mode: `~/.config/goose/adversary.md`, same model, fails open | adversary mode page |
| `brew install --cask block-goose`; `brew install block-goose-cli`; `CONFIGURE=false` | installation page |
| `--with-extension "name:command"` | CLI commands docs and `goose session --help` |
| Desktop: Extensions → Add custom extension, Type Standard IO | using extensions page |
| `goose run --recipe --params --provider --model -q`; `goose recipe validate` | CLI docs; `goose run --help`; validated the recipe with v1.61.1 |
| Subagents parallel; default max concurrent 5 (`GOOSE_MAX_CONCURRENT_SUBAGENTS`); 5-minute default timeout; cannot spawn subagents or change extensions; `GOOSE_SUBAGENT_PROVIDER` / `GOOSE_SUBAGENT_MODEL`; recipe settings take precedence | subagents page; environment variables page |
| Recipe `settings`: goose_provider, goose_model, temperature, max_turns | recipe reference |
| `/model` switches models mid-session | multi-model page |
| `goose serve`: ACP over HTTP; desktop Settings → Agent → External Backend (ACP); TLS; `GOOSE_SERVER__SECRET_KEY`; fingerprint pinning; launchd example; docs example binds 0.0.0.0 port 3000 | remote goose server page |
| `goose serve` defaults: host 127.0.0.1, port 3284; refuses to start without the secret unless `--dangerously-unauthenticated`; `--enable-scheduler` | `goose serve --help` and a run on the build box (v1.61.1) |
| Loopback rehearsal returned 200 for `/status` and 401 for `/acp` with a wrong secret | run on the build box, 2026-12-07 |
| `goose schedule add --schedule-id --cron --recipe-source` | `goose schedule add --help` |
| Subagents run in sequence or in parallel; extra tasks wait until a running subagent finishes; if one fails or times out, results come only from the successful ones | subagents page |
| Desktop path Settings → Chat → Default Mode | permissions page |
| Built-in models download into the shared Hugging Face cache | built-in local inference post |
| goose names a stdio extension's tools with the extension name as a prefix (`name__tool`) | CLI commands docs, `--with-extension`; recorded run's "Tools used" line |
| `-q`: quiet mode, prints only the model response | `goose run --help` |
| `X-Secret-Key` header; 401 on a rejected secret; launchd plist with RunAtLoad and KeepAlive | remote goose server page |
| `--enable-scheduler`: "Enable scheduled recipe execution"; `--host` flag | `goose serve --help` |
| `GOOSED_CERT_FINGERPRINT` is logged at TLS startup | remote goose server page; seen in the loopback run |
| The site MCP server is one Python file, read-only, reads public files only, cannot change the site, file issues or merge; runs with `uv run <url>` or with `python3` | https://clarkhuang.github.io/mcp/ |
| Recipe fields `prompt`, `available_tools`, `env_keys` | recipe reference |

## Models and file sizes

| Claim | Source |
|---|---|
| Gemma 4 sizes: E2B, E4B (4.5B effective, 8B with embeddings), 12B, 31B dense, 26B A4B MoE (25.2B total, 3.8B active); native function calling; 128K / 256K context | https://gemma.ai/models/gemma-4/model-card.md ; https://huggingface.co/blog/gemma4 |
| Q4_K_M files: E4B 4.6 GB, 12B 6.6 GB, 26B A4B 15.8 GB, 31B 17.1 GB; 31B Q8_0 30.4 GB (unsloth builds) | `goose local-models search` on the build box |
| Qwen3-Coder-Next GGUF (Qwen repo): Q4_K_M 45.1 GB, Q8_0 79.0 GB | same |
| Qwen3-Coder-Next and GLM-5.3-Flash as Studio candidates | SE 301 playbook, Lab 1 |

## Hardware

| Claim | Source |
|---|---|
| MacBook Pro memory: M6 16/24/32 GB; M5 Pro 24/48/64 GB; M5 Max 36/48/64/128 GB | https://www.apple.com/macbook-pro/specs/ |
| Mac Studio memory: M5 Max 36/48/64/128 GB; M5 Ultra 96/256/512 GB | https://www.apple.com/mac-studio/specs/ |
| The playbook's ordered machine is a 512 GB M5 Ultra arriving February 2027; the playbook's laptop is 48 GB | SE 301 playbook (already public) |

## The recorded run

goose CLI v1.61.1, `--provider local`, `unsloth/gemma-4-E4B-it-GGUF:Q4_K_M`, the lesson recipe with topic "local models" and bullets=3, `GOOSE_MODE=auto` (the recipe has read-only tools only). Host: CPU-only Linux build box, 8 cores, 15 GB RAM, no GPU. Wall time 431.8 s. Tool calls: `site_info`, `search`. Three bullets, each with a URL that returned HTTP 200 when checked. Two bullets cite the same lesson. See `test-run-2026-12-07.txt`.

## Judgment calls

- **[judgment]** The memory-tier model picks (E4B / 12B / 26B A4B / 31B) are starting points chosen from the file sizes and the goose post's note on Gemma 4 tool calling. They are not benchmark results.
- **[judgment]** "Keep it to one or two subagents on a laptop."
- **[judgment]** All "Plan for" and "What to measure" table notes, including the 256 GB and 512 GB rows.
- **[judgment]** Use `GOOSE_MODE=auto` only for a single `goose run` of a read-only recipe; Manual Approval otherwise. The recorded run used auto with the read-only recipe. Approve mode with redirected, non-interactive output was not tested.
- **[judgment]** Bind `goose serve` to a private or VPN address rather than `0.0.0.0`, and send a cloud model only steps you would share in public. These follow the SE 301 playbook's privacy rules.
- **[judgment]** "Expect a MacBook Pro to be much faster" than the CPU-only run. That Apple silicon runs llama.cpp on the GPU is general knowledge. No Mac timing was recorded.

## Video primer (added December 7, 2026)

The primer (`primer-scenes.json`) repeats claims already in this file. It adds none. Where it is stricter than the lesson:

- Model names on screen: Gemma 4 E4B (16 GB), Gemma 4 26B A4B (36 to 48 GB), Gemma 4 31B (64 GB and up). They are labeled "starting points, not test results". **[judgment]**
- The 30 to 120 second model load time is attributed to the goose docs, not to a test of ours.
- `brew install block-goose-cli`, `goose local-models search gemma-4`, `goose local-models download <id>`, `/mode approve` and `goose serve --tls --host <private ip>` match the lesson's commands. `--host` is listed by `goose serve --help` on v1.61.1.
- The final rule ("pick a model that calls tools natively, keep approval on unless every tool in the job is read-only, and give each recipe only the tools it needs") restates the lesson's rule and the recorded run's read-only recipe.
- No Mac timing, no measured Studio result, and no claim about Clark or any company appears in the narration or on screen.
- Audio was not listened to by the builder. The captions are generated from the same text as the voice.

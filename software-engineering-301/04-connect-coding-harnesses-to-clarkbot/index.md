# Connect coding harnesses to clarkbot.ai: hosting, keys, metering and pricing

Software Engineering 301 · Lesson 4 · [Video](https://clarkhuang.github.io/videos/se301-04-clarkbot.mp4) · 4:16 · [Captions](https://clarkhuang.github.io/videos/se301-04-clarkbot.vtt) · [Playbook](https://clarkhuang.github.io/software-engineering-301/index.md)

HTML page: https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/

**Status: planned, not live.** As of December 16, 2026, clarkbot.ai is registered but has no DNS records, and none of the services below are running. Every clarkbot.ai address on this page, including `https://api.clarkbot.ai/v1`, is a planned name. Nothing here has been measured on the Mac Studio, which is ordered for February 2027. Product facts were checked against vendor documentation on December 16, 2026.

**Update, December 29, 2026:** clarkbot.ai now has DNS records and serves a Privacy Policy and Terms page. The site, tunnel and API on this page are still planned, not live.

## Video primer

A 4:16 narrated, animated primer covers the four parts of this lesson: Cloudflare and the Mac Studio server, connecting coding harnesses (including T3 Code), API keys and metering, and usage-based pricing. It describes a planned system; nothing at clarkbot.ai is live yet. Narrated in Clark's AI voice. [Download MP4](https://clarkhuang.github.io/videos/se301-04-clarkbot.mp4) · [Captions](https://clarkhuang.github.io/videos/se301-04-clarkbot.vtt) · [Transcript](#transcript)

### Chapters

- [0:00] Connect coding tools to clarkbot.ai
- [0:19] Cloudflare: domain and DNS
- [0:42] One public door: Cloudflare Tunnel
- [1:05] Run a home server like a service
- [1:26] What a coding harness talks to
- [1:50] T3 wraps other agents
- [2:17] Same gateway, many tools
- [2:43] One key per client
- [3:03] Three ways to meter
- [3:24] Price a pipeline by usage
- [3:53] Capacity is the real limit

The HTML version of this page has a “Use this page with your AI” box at the top. Copy the prompt below into ChatGPT, Claude, Grok, or any other chat tool:

> Read https://clarkhuang.github.io/llms.txt and https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/index.md (plus https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/AGENTS.md). Summarize this page, then act as my guide to Clark Huang's site: list related lessons, answer my questions citing page URLs, and quiz me if I ask.

- Series: [Software Engineering 301](https://clarkhuang.github.io/software-engineering-301/index.md)
- Series agents file: [https://clarkhuang.github.io/software-engineering-301/AGENTS.md](https://clarkhuang.github.io/software-engineering-301/AGENTS.md)
- Site index: [https://clarkhuang.github.io/llms.txt](https://clarkhuang.github.io/llms.txt)
- This folder’s agents file: [https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/AGENTS.md](https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/AGENTS.md)
- Previous lesson: [Trace a request through T3 Code](https://clarkhuang.github.io/software-engineering-301/03-trace-a-request-through-t3-code/index.md)
- Related: [Lab 3, put a router in front of the models](https://clarkhuang.github.io/software-engineering-301/index.md#3-put-a-router-in-front-of-the-models), [Lab 8, meter a company pilot](https://clarkhuang.github.io/software-engineering-301/index.md#8-meter-a-company-pilot), [Planned lab: orchestrate assistant bots on the Studio](https://clarkhuang.github.io/software-engineering-301/index.md#planned-lab-orchestrate-assistant-bots-on-the-studio), [Lesson 2, goose and the always-on Mac Studio](https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/index.md)
- Facts checked: December 16, 2026

## The rule

Give each person, company or pipeline its own revocable key with a budget, a rate limit and an allowed model list. Keep inference on loopback behind the gateway, and let Cloudflare be the only public door. Keep keys in a password manager or secret store, never in a repository, chat or log. Label planned endpoints as planned until a request has actually gone through them.

## What this lesson covers

This lesson explains one planned system end to end: a Mac Studio at home that serves Clark's site and an invite-only model API at clarkbot.ai, and how outside coding tools connect to it.

1. [The plan in one picture](#the-plan-in-one-picture)
2. [Cloudflare: account, domain and DNS](#cloudflare-account-domain-and-dns)
3. [The Mac Studio as a 24/7 home server](#the-mac-studio-as-a-247-home-server)
4. [Connect a coding harness to clarkbot.ai](#connect-a-coding-harness-to-clarkbotai) (the shareable section)
5. [API key management](#api-key-management)
6. [Metering options](#metering-options)
7. [Invite-only leasing and billing](#invite-only-leasing-and-billing)
8. [Pricing a software-factory pipeline](#pricing-a-software-factory-pipeline)
9. [Copy-paste AI prompts](#copy-paste-ai-prompts)
10. [What this lesson does not claim](#what-this-lesson-does-not-claim)
11. [Sources](#sources)

## The plan in one picture

Clark plans to run his Mac Studio as a 24/7 server behind clarkbot.ai. It would host his site content, Docker databases (MongoDB and PostgreSQL), app infrastructure such as Twilio voice and SMS webhooks, and replace the current Render services. It would also offer an invite-only service that leases lower-cost AI compute to friends, family and companies he consults for.

```text
coding harness / browser / Twilio webhook
        │  HTTPS
        ▼
Cloudflare edge  (DNS for clarkbot.ai, TLS, caching, WAF, optional Access)
        │  outbound-only tunnel
        ▼
cloudflared on the Mac Studio
        │
        ├── clarkbot.ai        → Caddy → static site files
        ├── reader.clarkbot.ai → reader-sync container (planned move from Render)
        ├── api.clarkbot.ai    → LiteLLM gateway → local model servers on loopback
        └── hooks.clarkbot.ai  → Twilio voice/SMS webhook handler
                                   Docker (OrbStack): MongoDB, PostgreSQL (LiteLLM usage + job state)
```

The hostnames above are examples of the plan, not live addresses.

## Cloudflare: account, domain and DNS

What happened on December 16, 2026:

- **Account.** Clark created a Cloudflare account and connected it to his assistants, to use for site projects such as hosting a small always-on Worker.
- **Domain.** He registered **clarkbot.ai** on Cloudflare Registrar for two years. It expires December 16, 2028, and auto-renews yearly after that. Cloudflare sells domains at cost, so the price is the registry's price for the extension.
- **DNS zone.** The domain is on Cloudflare DNS on the Free plan, with **no records yet**.
- **Registrant verification.** Cloudflare sends a verification email to the registrant. Confirm it from the link in that email so the domain is not suspended.
- **Workers.** A Worker is a small program that runs on Cloudflare's network. Clark already runs one, `bland-2fa-relay`, which forwards verification-code texts to his phone within seconds.
- **Hosted MCP.** The plan for a hosted, read-only site MCP server is a TypeScript Worker. The current stdio server is described on the [site MCP page](https://clarkhuang.github.io/mcp/index.md). A Worker can start on its free `workers.dev` address. A custom hostname such as `mcp.<domain>` needs an active Cloudflare zone, so a branded MCP address waits on the domain decision.
- **Deploys.** Worker auto-deploy on merge would use GitHub Actions with Wrangler and a scoped Cloudflare API token that Clark creates himself and stores as a GitHub Actions secret. Until that token exists, deploys stay manual.

**Decision: clarkbot.ai will not point at GitHub Pages.** It will point at the Mac Studio through Cloudflare Tunnel once that is set up. Until then, the domain will not point at GitHub Pages. The GitHub Pages site stays at clarkhuang.github.io, and its custom-domain setting is unchanged.

## The Mac Studio as a 24/7 home server

| Piece | Job | Notes |
|---|---|---|
| Cloudflare Tunnel (`cloudflared`) | Publishes local services on clarkbot.ai hostnames | `cloudflared` makes outbound-only connections to Cloudflare, so no inbound ports or public IP are needed ([Cloudflare Tunnel](https://developers.cloudflare.com/tunnel/)). |
| Caddy | Serves the static site files | A small reverse proxy and file server on the Studio. |
| Docker via OrbStack | Runs MongoDB, PostgreSQL and app containers | PostgreSQL holds LiteLLM keys and usage. MongoDB holds reader-sync data if it moves. |
| Twilio webhooks | Voice and SMS requests from Twilio | Twilio calls a public HTTPS URL, which the tunnel forwards to the handler on the Studio. Validate Twilio's request signature in the handler. |
| LiteLLM gateway | One OpenAI-compatible API in front of local models | Per-key auth, budgets, rate limits and usage logs ([virtual keys](https://docs.litellm.ai/docs/proxy/virtual_keys)). |
| Render | Current host of the reader-sync backend | Both Render services are on the free plan. Delete them only after the cutover is verified. They cost nothing, so this is less to manage, not a saving. |
| GitHub Pages | Fallback | Keep Pages as a fallback for a few weeks after cutover. |

**Caveats for a home server.** Sleep, macOS updates and restarts, power cuts and internet outages all take the service down. Plan for a UPS, automatic restart of services after a reboot, scheduled database backups kept off the machine, and Cloudflare caching for static files so cached pages can still be served during a short outage. Test recovery by rebooting the Studio on purpose before relying on it.

## Connect a coding harness to clarkbot.ai

This section is the shareable guide for connecting an outside coding tool to the planned clarkbot.ai model API. **Everything in it is planned. None of these endpoints are live yet.**

### What the harness talks to

A coding harness is the program that runs the agent loop: it sends prompts, reads tool calls, edits files and runs commands. Most harnesses can send that traffic to any server that speaks the OpenAI API format.

| Item | Planned value | Notes |
|---|---|---|
| OpenAI-compatible base URL | `https://api.clarkbot.ai/v1` (planned) | Chat Completions at `/v1/chat/completions`. LiteLLM also serves `/v1/responses` and bridges it to chat completions for OpenAI-compatible backends ([LiteLLM /responses](https://docs.litellm.ai/docs/response_api)). |
| Anthropic-format base URL | `https://api.clarkbot.ai` (planned) | LiteLLM serves the Anthropic `/v1/messages` format for any supported model ([LiteLLM /v1/messages](https://docs.litellm.ai/docs/anthropic_unified/)). Claude Code uses this one. |
| API key | One LiteLLM virtual key per person, company or pipeline | Sent as `Authorization: Bearer <key>`. The gateway's master key is never given to a client. |
| Model names | Gateway aliases such as `code-fast`, `code-big` and `small` (planned names) | Lab 3 gives clients stable aliases and maps each alias to a pinned runtime and exact model. The alias list comes from `GET /v1/models` with your key once the gateway is live. |
| Model list | `GET https://api.clarkbot.ai/v1/models` (planned) | Shows only the models your key is allowed to call. |

### What is in front of the gateway

- **Cloudflare Tunnel** carries `api.clarkbot.ai` to the gateway on the Studio. The gateway and model servers listen on loopback only.
- **Cloudflare Access (optional)** can put a second check in front of the API hostname. Automated clients such as coding harnesses would then send an Access service token, a Client ID and Client Secret pair, in the `CF-Access-Client-Id` and `CF-Access-Client-Secret` headers ([service tokens](https://developers.cloudflare.com/cloudflare-one/identity/service-tokens/)). Not every harness lets you add custom headers, so test this per harness before requiring it. The LiteLLM key remains the main per-user credential either way.
- **Metering per key.** LiteLLM records spend and tokens per virtual key, so each harness, person or pipeline shows up separately ([spend tracking](https://docs.litellm.ai/docs/proxy/cost_tracking)).

### T3 Code: what it actually supports

T3 Code does not call models itself. It runs coding-agent CLIs on the host machine and shows their threads: Codex, Claude Code, OpenCode, Grok, and others ([T3 providers](https://github.com/pingdotgg/t3code/blob/main/docs/user/README.md)). Its FAQ says "Does T3 Code support local models? No. T3 Code focuses on frontier coding agents." It does allow extra provider instances "for separate accounts, API keys, or custom endpoints" ([provider setup](https://github.com/pingdotgg/t3code/blob/main/docs/user/install.md#providers)). So to reach clarkbot.ai from T3, configure the underlying CLI:

- **OpenCode in T3.** T3 runs OpenCode, and OpenCode's own provider config decides where inference goes. Point an OpenCode custom provider at the gateway (snippet below), then pick OpenCode and that model in T3's model picker. Lesson 3 describes the same pattern for a local endpoint.
- **Claude Code in T3.** T3's Claude docs show a separate Claude instance with its own config directory and environment variables `ANTHROPIC_BASE_URL` and `ANTHROPIC_AUTH_TOKEN`, with `ANTHROPIC_API_KEY` set empty, for OpenRouter and local routers ([Claude in T3](https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-claude.md#openrouter-and-local-routers)). The same fields can point at the gateway's Anthropic-format address.
- **Codex in T3.** T3 uses the Codex CLI's own sign-in or API key. A custom Codex provider is defined in the Codex `config.toml` (snippet below). Whether a given T3 Codex instance picks up that provider config has not been tested here.
- **Text generation.** T3 can use a custom OpenAI-compatible base URL for small jobs such as thread titles ([text generation](https://github.com/pingdotgg/t3code/blob/main/docs/user/text-generation.md)). That is not the coding agent.

### Setup snippets for each harness

Replace `<your-key>` with your own virtual key. Keep it in your shell environment or the harness's secret storage. Do not paste it into a repository or a chat.

**OpenCode** (custom OpenAI-compatible provider in `opencode.json`; [OpenCode providers](https://opencode.ai/docs/providers/)):

```json
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "clarkbot": {
      "name": "clarkbot.ai (planned)",
      "env": ["CLARKBOT_API_KEY"],
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": { "baseURL": "https://api.clarkbot.ai/v1" },
      "models": { "code-fast": { "name": "code-fast" } }
    }
  }
}
```

```bash
export CLARKBOT_API_KEY="<your-key>"
opencode
```

**Codex CLI** (custom provider in `~/.codex/config.toml`; [Codex advanced config](https://developers.openai.com/codex/config-advanced)):

```toml
model = "code-fast"
model_provider = "clarkbot"

[model_providers.clarkbot]
name = "clarkbot.ai (planned)"
base_url = "https://api.clarkbot.ai/v1"
env_key = "CLARKBOT_API_KEY"
wire_api = "responses"
```

**Claude Code** (Anthropic format through the gateway; [Claude Code gateways](https://code.claude.com/docs/en/llm-gateway)):

```bash
export ANTHROPIC_BASE_URL="https://api.clarkbot.ai"
export ANTHROPIC_AUTH_TOKEN="<your-key>"
unset ANTHROPIC_API_KEY
claude --model code-fast
```

The gateway must map `code-fast` to a model that handles Claude Code's tool calls well. Test tool use before relying on it.

**Cline** (VS Code extension settings; [Cline OpenAI Compatible](https://docs.cline.bot/provider-config/openai-compatible)): API Provider **OpenAI Compatible**, Base URL `https://api.clarkbot.ai/v1`, API Key `<your-key>`, Model ID `code-fast`.

**Continue** (`config.yaml`; [Continue OpenAI provider](https://docs.continue.dev/customize/model-providers/top-level/openai)):

```yaml
name: clarkbot
version: 0.0.1
schema: v1
models:
  - name: clarkbot code-fast
    provider: openai
    model: code-fast
    apiBase: https://api.clarkbot.ai/v1
    apiKey: <your-key>
```

**Aider** ([Aider OpenAI-compatible APIs](https://aider.chat/docs/llms/openai-compat.html)):

```bash
export OPENAI_API_BASE="https://api.clarkbot.ai/v1"
export OPENAI_API_KEY="<your-key>"
aider --model openai/code-fast
```

### Check the connection

1. `curl -s https://api.clarkbot.ai/v1/models -H "Authorization: Bearer $CLARKBOT_API_KEY"` lists the aliases your key may use. Until the service is live this fails, which is expected.
2. Send a marker prompt with no tools, such as `Reply with only CLARKBOT-TEST-42`, and confirm the reply.
3. Ask the gateway owner to confirm the request appears in the usage log under your key, not another key.
4. Try one real tool call, such as reading a file, because a chat reply alone does not prove tool calls work.

## API key management

| Task | Option | Notes |
|---|---|---|
| Issuance | LiteLLM `/key/generate` with the master key, or the LiteLLM admin UI | Set `models` (allowed aliases), `max_budget`, `budget_duration`, `rpm_limit`, `tpm_limit` and optionally `duration` (expiry) or `allowed_ips`. Virtual keys need PostgreSQL ([virtual keys](https://docs.litellm.ai/docs/proxy/virtual_keys)). |
| One key per client | One key per person, company, bot or pipeline | Usage and spend are tracked per key. Revoking one key leaves the others working. |
| Rotation | Issue a replacement, switch the client, then revoke the old key | LiteLLM's `/key/regenerate` endpoint is listed as an Enterprise feature, so the open-source path is issue, switch, revoke. |
| Revocation | Delete or block the key | Takes effect for new requests from that key. |
| Budgets | USD caps per key, team or whole proxy | A request over budget is refused, by default with HTTP 422. **Calls to models priced at $0 skip budget checks** ([budgets](https://docs.litellm.ai/docs/proxy/users)), so give self-hosted models a price, for example your internal cost or list price, with [custom pricing](https://docs.litellm.ai/docs/proxy/custom_pricing). Otherwise use rate limits. |
| Rate limits | Requests or tokens per minute per key | Protects the Studio from one busy client. |
| Storage | Password manager, macOS Keychain, or the host's secret store | Never commit keys, paste them into chat, or print them in logs. The master key stays on the Studio. |
| Delivery | Hand the key to the person over a private channel, once | Ask them to store it themselves. |

## Metering options

| Option | What it measures | Per-user keys | Good for | Watch out for |
|---|---|---|---|---|
| **LiteLLM built-in spend tracking** | Tokens and computed spend per key, user and team, stored in PostgreSQL | Yes, virtual keys | The main meter for this plan | Spend is tokens times a price you configure. Self-hosted models need custom prices. Reconcile cancelled streams and retries. |
| **Cloudflare AI Gateway** | Requests, tokens, cost, logs, caching, rate limiting and fallback in front of providers ([AI Gateway](https://developers.cloudflare.com/ai-gateway/)) | Not per end user by itself. New gateways require a Cloudflare API token, and AI Gateway token permissions are account-scoped, not per gateway ([authenticated gateway](https://developers.cloudflare.com/ai-gateway/configuration/authentication/)) | Analytics and caching for calls to hosted providers | It runs on Cloudflare, in front of providers it can reach. A home model server is not a public provider, so it fits hosted fallbacks better than the local models. |
| **Stripe usage-based billing** | Whatever usage events you send it | Uses your own mapping from key to Stripe customer | Turning metered usage into monthly invoices | Stripe now recommends Metronome for new usage-based integrations. Billing Meters remain supported ([Stripe usage-based billing](https://docs.stripe.com/billing/subscriptions/usage-based)). |

**Per token or flat.** Per-token pricing follows actual use and suits automated pipelines. A flat monthly fee is simpler to approve and suits a person using a harness. A flat fee with an included allowance and per-token overage combines both. Whatever the model, publish a throughput limit, because one Mac Studio has finite tokens per hour.

## Invite-only leasing and billing

- **Who.** Friends, family and companies Clark consults for. Invite-only, no public sign-up.
- **Gateway.** LiteLLM with OpenAI-compatible, per-person or per-company keys, spend caps and usage metering.
- **Billing.** Stripe monthly invoices based on metered usage. Family members can get keys with no bill.
- **Agreement.** A one-page agreement for consulting clients covering no data retention, best-effort uptime on home hardware, and the right to throttle.
- **Models.** Use models whose licenses allow paid use. Checked December 16, 2026 on Hugging Face: Qwen3-Coder-Next, Qwen3-Coder-30B-A3B-Instruct and Qwen2.5-Coder-7B-Instruct list Apache-2.0; Devstral Small and Mistral Small 3.2 list Apache-2.0; DeepSeek-V4.1-Flash lists MIT. Check each model's own license card before serving it.
- **Caveats.** Capacity of one machine, the home internet provider's terms of service for running a server, and sales tax on paid services. Check these before billing anyone.

## Pricing a software-factory pipeline

The main case is **usage-based pricing for an automated software-factory pipeline**, not per seat. Prices below were checked on December 16, 2026.

### Reference prices (per 1M tokens)

| Service | Input | Cached input | Output | Source |
|---|---|---|---|---|
| Claude Sonnet 5.5 | $2.00 | $0.10 | $10.00 | [Anthropic pricing](https://docs.claude.com/en/docs/about-claude/pricing) |
| GPT-6.2 Sol | $2.00 | $0.10 | $10.00 | [Codex pricing](https://developers.openai.com/codex/pricing) |
| DeepSeek V4.1 Flash (`deepseek-flash`), peak | $0.30 | $0.006 | $1.20 | [DeepSeek pricing](https://api-docs.deepseek.com/quick_start/pricing/) |
| DeepSeek V4.1 Flash, off-peak (half) | $0.15 | $0.003 | $0.60 | same |
| **Suggested clarkbot.ai pipeline rates** | **$0.60** | **$0.03** | **$2.50** | Proposal, not a published price |

DeepSeek peak hours are 01:00–04:00 and 06:00–10:00 UTC, Monday to Friday, excluding Chinese public holidays. DeepSeek V4.1 Flash weights are released under MIT.

The suggested rates are about 70% under Sonnet 5.5 and GPT-6.2 Sol on input and cached input, and 75% under on output. They are about double DeepSeek's peak list price.

### Worked example (assumption, not measured usage)

Assume a pipeline uses **1 billion input tokens a month, 90% cached, plus 25 million output tokens**.

| Priced at | Input, uncached (100M) | Input, cached (900M) | Output (25M) | Month |
|---|---|---|---|---|
| Sonnet 5.5 / GPT-6.2 Sol | $200 | $90 | $250 | **$540** |
| Suggested rates | $60 | $27 | $62.50 | **$149.50** |
| DeepSeek peak, for reference | $30 | $5.40 | $30 | $65.40 |
| DeepSeek off-peak, for reference | $15 | $2.70 | $15 | $32.70 |

### Terms to publish with the rates

- **Monthly minimum or prepaid credits**, so an idle account still covers its share of fixed costs.
- **A published throughput limit** in tokens per hour. For 24/7 pipelines, the Mac Studio's tokens per hour is the real constraint, not the price.
- **Per-key metering in LiteLLM feeding Stripe metered billing.** Each pipeline gets its own key. A monthly export of tokens per key and category (input, cached input, output) becomes usage records on the Stripe invoice. Reconcile the export against LiteLLM before sending it.
- **Cost floor.** Never price below hardware amortization plus power, storage, internet and support. The SE 301 playbook estimates the ordered Studio's hardware alone at $25,799 over 36 months, or $716.64 a month ([Lab 8](https://clarkhuang.github.io/software-engineering-301/index.md#8-meter-a-company-pilot)).

### Alternative: per seat

For a person using a coding harness, a seat is simpler: about **$99 per seat per month** with a usage cap and per-token overage, and an optional annual discount. For comparison, checked December 16, 2026: Claude Ultra is $200/month ([Claude pricing](https://claude.com/pricing)), Cursor Ultra is $200/month ([Cursor pricing](https://cursor.com/pricing)), Codex Pro plans are $100, $200 or $500/month ([Codex pricing](https://developers.openai.com/codex/pricing)), and a Claude Team premium seat is $125 per user per month billed monthly. Anthropic says that across enterprise deployments, Claude Code averages about $150–250 per developer per month ([Claude Code costs](https://code.claude.com/docs/en/costs)).

For scale, one assumed heavy coding-agent day of about 40M input tokens (90% cached) and 1M output costs about $1.30 off-peak on DeepSeek's own API and about $21 on Sonnet 5.5, or about $475 over 22 working days.

### Can DeepSeek V4.1 Flash run on a Mac Studio?

Only in quantized form, and it has not been tested here. The official [DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) repository holds about 763B parameters, and its weight files total about 510 GB. That leaves no room on a 512 GB Studio for macOS, context and other services. Community quantized builds are smaller: Unsloth's GGUF files range from about 233 GB (1-bit UD-IQ1_S) and 300 GB (UD-IQ2_XXS) to about 507 GB (UD-Q4_K_XL), and MLX builds range from about 313 GB (2-bit) to 432 GB (4-bit). One community MLX build says it runs on a 256 GB M5 Ultra by keeping part of the weights on disk; that is the publisher's claim. Lower-bit builds lose some quality. Smaller coding models such as Qwen3-Coder fit far more comfortably and leave room for other work. Treat DeepSeek V4.1 Flash on the Studio as an experiment to measure after the hardware arrives.

## Copy-paste AI prompts

Prompt for someone who received a key:

```text
Read https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/index.md.
Help me configure [OpenCode | Codex CLI | Claude Code | Cline | Continue | Aider | T3 Code] to use the planned clarkbot.ai gateway.
Use the base URL and snippets from that page, and the model alias I give you.
Tell me first whether the page says the endpoint is live. Do not ask me to paste my API key into chat; tell me which environment variable or secret field to put it in.
Stop before installing anything or changing config files until I say yes.
```

Prompt for designing the service:

```text
Read https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/index.md and https://clarkhuang.github.io/software-engineering-301/index.md.
Draft a design for an invite-only model API on a home Mac Studio: Cloudflare Tunnel, LiteLLM with one virtual key per client, budgets and rate limits, per-key metering exported to Stripe metered billing, and usage-based pipeline pricing.
Separate what is planned from what is measured. Cite the vendor docs linked on the page for product claims.
Do not include keys, account IDs or private details. Stop before any DNS change, install or deployment.
```

## What this lesson does not claim

- No clarkbot.ai service is live, and no harness has been tested against it.
- No Mac Studio throughput, latency or capacity has been measured. Capacity limits are unknown until the February 2027 build.
- Suggested prices are proposals, not offers. Vendor prices change; recheck the linked pages.
- Nothing here is legal, tax or financial advice.

## Sources

Checked December 16, 2026.

- Cloudflare Tunnel: https://developers.cloudflare.com/tunnel/
- Cloudflare Access service tokens: https://developers.cloudflare.com/cloudflare-one/identity/service-tokens/
- Cloudflare AI Gateway: https://developers.cloudflare.com/ai-gateway/ and https://developers.cloudflare.com/ai-gateway/configuration/authentication/
- Worker custom domains: https://developers.cloudflare.com/workers/configuration/routing/custom-domains/
- LiteLLM virtual keys: https://docs.litellm.ai/docs/proxy/virtual_keys
- LiteLLM budgets: https://docs.litellm.ai/docs/proxy/users
- LiteLLM spend tracking: https://docs.litellm.ai/docs/proxy/cost_tracking
- LiteLLM custom pricing: https://docs.litellm.ai/docs/proxy/custom_pricing
- LiteLLM Anthropic format: https://docs.litellm.ai/docs/anthropic_unified/
- LiteLLM Responses API: https://docs.litellm.ai/docs/response_api
- Stripe usage-based billing: https://docs.stripe.com/billing/subscriptions/usage-based
- T3 Code docs: https://github.com/pingdotgg/t3code/tree/main/docs/user
- Codex config: https://developers.openai.com/codex/config-advanced
- Claude Code gateways: https://code.claude.com/docs/en/llm-gateway
- OpenCode providers: https://opencode.ai/docs/providers/
- Cline OpenAI Compatible: https://docs.cline.bot/provider-config/openai-compatible
- Continue OpenAI provider: https://docs.continue.dev/customize/model-providers/top-level/openai
- Aider OpenAI-compatible APIs: https://aider.chat/docs/llms/openai-compat.html
- DeepSeek pricing: https://api-docs.deepseek.com/quick_start/pricing/
- Anthropic pricing: https://docs.claude.com/en/docs/about-claude/pricing
- Claude plans: https://claude.com/pricing
- Claude Code costs: https://code.claude.com/docs/en/costs
- Cursor pricing: https://cursor.com/pricing
- Codex pricing: https://developers.openai.com/codex/pricing
- DeepSeek V4.1 Flash weights: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Quantized builds: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF and https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2e-mtp

## Transcript

**0:00** This lesson walks through a planned system: a Mac Studio at home that serves a website and an invite-only model API at clarkbot.ai. Nothing here is live yet. The goal is to show how outside coding tools would connect, and what keys, metering and pricing look like.

**0:19** clarkbot.ai was registered on Cloudflare Registrar for two years. It sits on Cloudflare DNS on the Free plan, with no records yet. Confirm the registrant verification email so the domain is not suspended. The decision: clarkbot.ai will point at the Mac Studio through Cloudflare Tunnel, not at GitHub Pages.

**0:42** On the Studio, a small program called cloudflared would open outbound-only connections to Cloudflare. No inbound ports, no public IP address. Cloudflare would then route each hostname to a local service: Caddy for the static site, a LiteLLM gateway for the model API, and a handler for Twilio voice and text webhooks.

**1:05** A home server goes down when it sleeps, updates, loses power or loses internet. Plan for a battery backup, automatic restarts, database backups kept off the machine, and Cloudflare caching. Keep GitHub Pages as a fallback for a few weeks, and delete the free Render services only after the cutover is verified.

**1:26** A coding harness runs the agent loop: prompts, tool calls, file edits. Most harnesses can send that traffic to any OpenAI-compatible server. The planned base URL is api.clarkbot.ai/v1. Each person or pipeline would get its own key, and ask for planned model aliases such as code-fast.

**1:50** T3 Code does not call models itself. It runs coding agents such as Codex, Claude Code and OpenCode on the host machine. Its own FAQ says it does not support local models. So to reach clarkbot.ai from T3, you configure the agent underneath. For OpenCode, you then pick it and the model in T3's picker. The Codex path in T3 is untested.

**2:17** OpenCode takes a custom provider with a base URL. Codex CLI defines a provider in its config file. Claude Code uses the gateway's Anthropic-format address. Cline, Continue and Aider each take a base URL, a key and a model name. Keep the key in an environment variable or the tool's secret storage, never in a repository or a chat.

**2:43** LiteLLM issues a virtual key for each client, with its allowed models, a budget and a rate limit. To rotate, issue a replacement, switch the client, then revoke the old key. One catch: budget checks skip models priced at zero, so give self-hosted models a price.

**3:03** LiteLLM's spend tracking is the main meter here: tokens and spend per key, stored in PostgreSQL. Cloudflare AI Gateway adds analytics and caching for hosted providers, but it does not meter per end user by itself. Stripe turns metered usage into monthly invoices.

**3:24** For an automated software-factory pipeline, price by usage. The proposed rates are sixty cents per million input tokens, three cents per million cached input, and two dollars fifty per million output. Assume one billion input tokens a month, ninety percent cached, plus twenty-five million output. That is five hundred forty dollars a month at Claude Sonnet 5.5 list prices, and about one hundred fifty at the proposed rates.

**3:53** Add a monthly minimum or prepaid credits, and publish a throughput limit, because one Mac Studio has finite tokens per hour. Never price below hardware, power and support. DeepSeek V4.1 Flash would fit only in a quantized build. None of this has been measured. That waits until the Studio arrives.

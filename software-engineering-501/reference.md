# SE 501 · Sample reference architecture

[Ten labs](index.md) · [Reference](reference.md) · [Web and mobile](clients.md) · [Identity](identity.md) · [Phone](phone.md) · [Migration](migration.md) · [Hardware](equipment.md)

[![Whole Life reference architecture including an independent controller, local models and policy boundary](reference.svg)](reference.svg)

**Executive decision.** Build a personal assistant that can replace Grok Bot one verified responsibility at a time. Use one Studio for inference and engineering. Put essential local rules on a small independent computer. When someone calls to ask for access, the best outcome may be a single accurate draft and a closed door.

| Project | Teaching contract |
| --- | --- |
| Reference | Sample home · proposed cold-climate build · illustrative equipment counts and simulated events |
| Lead and revision | Clark Huang · 13 December 2026 · v2 design review · [project metadata](project.json) |
| Prerequisites | SE 301 local routing and SE 401 coordinated engineering. First pass requires only a laptop |
| Research question | Can local models design, implement, test and maintain the system? Can the deployed product operate without hosted inference? Score these independently |
| Labs 1–2 and 5 | Produce provenance, a permission matrix, a simulated registry and verified device readback |
| Labs 3–4 and 6–8 | Demonstrate a phone task, a guest grant, private speech and opt-in recognition. Submit denial cases |
| Labs 9–10 | Rehearse a winter outage, a failed release and recovery. Preserve manual controls throughout |
| Boundaries | Hosted planning is outside the assessed implementation. Use fictional people, addresses for fixtures, tickets and sensor events. No real credentials, property plans, logs or biometrics in submissions |

## Deployment order and exit tests

**1 · Site A first.** The Studio lives at the base home. Prepare laptop fixtures and qualify the host. With authorization, commission power, networking, a local controller and one room. Add private voice, a simulated phone line and read-only bot comparisons here before any remote rollout. Require 30 days of stable operation, a Studio-off test, a WAN outage, a restore and a successful guest revocation. Keep the incumbent phone service.

**2 · Site B second.** Repeat the proven controller package at a remote home. Keep inference at Site A. Prove cooling and water alerts, a vendor visit with expiring permissions, local operation without the base and seven days of offline event replay in simulation. Require 30 days of remote observation and an onsite recovery contact before proceeding.

**3 · Site C last.** Start only after Site B passes. Use a separate rental policy, local manager and regionally supported hardware. Rehearse two turnovers with fictional bookings, one in each language, then a connectivity failure and a calendar conflict. Require manager signoff before any guest-facing change.

The 12-month target ends with a recovery drill. If a site misses a gate, extend the schedule. No date authorizes access, purchasing or cutover.

## Schedule by deadline before choosing a model

Published hardware option   /   M5 Ultra · 36 CPU cores · 80 GPU cores · 32 Neural Engine cores · 1.2 TB/s · 512 GB. Verify delivered SSD.

**P0 · local rules** → **P1 · conversational** → **P2 · interactive** → **P3 · engineering** → **P4 · overnight**

### Router contract   /   proposed

Input includes purpose, allowed data domains, context length, deadline, tool schema and permitted backends. Filter by policy and capability first. Select the smallest qualified model meeting the measured deadline. Return a typed failure or queue work if no local model fits.

### Live path   /   warm and interruptible

Start with whisper.cpp small or multilingual base, Piper and a pinned qwen3:4b for short intents. Match common requests to a grammar first. Route ambiguous requests to clarification. Trial qwen3.8:27b (18 GB package) for grounded summaries. Never send a timeout to cloud.

### Engineering   /   default candidate

Qwen3-Coder-Next uses 80B total parameters and about 3B active per token. Start with the 52 GB Q4_K_M package and 16K context. Try Q8_0 at 85 GB for review. Active parameters affect compute. Weight residency still includes the experts.

### Studio memory   /   admission estimates in GB

48 OS, databases and telemetry + 64 speech and interactive inference + 48 staging, compilers and VMs + 256 engineering models and caches + 96 free reserve = 512. Do not preload every budget. Sample peak wired memory, pressure, swap delta and cache growth.

### Large-model experiment   /   off hours only

Qwen3-Coder:480b at about 290 GB is a challenger. Unload the default coder first. Trial 48 system + 64 live + 16 tools + 336 experimental + 48 reserve. Start at 4K. Abort on pressure or service degradation. Size alone earns no production route.

### Overload   /   explicit degradation

Bound prompts and response tokens per class. Let one worker generate while others run tests in parallel. Stop new batch work on speech arrival, cancel long generation at a token boundary and measure actual release time. Fall back to templates and queue research.

**Primary references** · [Apple](https://www.apple.com/mac-studio/specs/) · [Coder Next](https://ollama.com/library/qwen3-coder-next) · [Model card](https://huggingface.co/Qwen/Qwen3-Coder-Next) · [480B](https://ollama.com/library/qwen3-coder%3A480b) · [27B](https://registry.ollama.com/library/qwen3.8%3A27b) · [Ollama](https://docs.ollama.com/faq)

## Prove local authorship and runtime independently

A hosted planning document cannot count as evidence that the assessed implementation was built with local inference.

**M4 Pro** → **T3 project** → **OpenCode** → **Loopback** → **Evaluation ledger**

### Laptop allocation   /   today

Allow 14 GB for macOS and editor, 8 inference, 6 speech, 8 services and 12 reserve. Start with one 4B request at 4K. Benchmark a 7B coder in a separate session. A 7.61B model at 4 bits has a 3.81 GB decimal weight floor before metadata, context or scratch space.

### Verify the entire path

Bind Ollama to loopback, set OLLAMA_NO_CLOUD=1 and configure OpenCode with a local provider at http://127.0.0.1:11434/v1. Select provider and model explicitly in T3. Correlate a unique marker with local logs, tool output and blocked external model traffic. Check title generation too.

### Prove the negative

Stop the endpoint in a disposable lab. Demand an explicit failure, no alternate provider. Disable telemetry and external tools for the test. Goose can call the same constrained MCP surface independently. Exclude Jev automatic effort routing until its external processing is acceptable.

### Benchmark matrix

Replay 30 held-out tasks across extraction, tool arguments, bug fixes, SQL, tests and bilingual replies. Compare Ollama and MLX-LM at 4, 6 where available, and 8 bits. Pin model, tokenizer, chat template, quantizer, runtime, prompt hash, seed and context. Run five cold and ten warm trials.

### Pass criteria   /   proposed

Measure p50 and p95 first audio after speech ends, tokens/s, peak allocation, watts and correctness. Require zero unauthorized calls, 100% schema handling or safe rejection and at least 27/30 task passes. Two simultaneous speech streams during a build must sustain p95 under 2 seconds for short local intents.

### Reproducibility

Start from clean human requirements. Log local agent turns, changes, tool invocations and human edits separately. Pin dependencies in an offline mirror. Keep signed provenance with the release. Check code, weight, voice and training-data rights separately. Open weights alone do not establish open source.

**Primary references** · [T3 adapter](https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-opencode.md) · [OpenCode](https://opencode.ai/docs/providers/) · [MLX-LM](https://github.com/ml-explore/mlx-lm) · [Local service](https://docs.ollama.com/faq) · [Goose](https://goose-docs.ai/docs/getting-started/using-extensions/) · [OSI](https://opensource.org/ai/open-source-ai-definition)

## Build a small core with durable decisions

Reference stack   /   Go services · SQLite at the edge · PostgreSQL centrally · Temporal for long-running work · Flutter for review.

**Adapter** → **Inbox** → **Workflow** → **Authorization** → **Executor**

### One immutable envelope

event_id, source, provider_id, site, observed_utc, received_utc, actor_ref, sensitivity, schema_version, payload_ref and correlation_id. Enforce unique (tenant, source, provider_id, event_kind, version). A duplicate returns the prior receipt. Preserve timestamps across DST.

### From SQL to a workflow

Insert inbox row and outbox item atomically. A dispatcher starts a stable workflow ID and marks delivered after acknowledgement. Put provider I/O in retryable activities. Keep private bodies out of workflow histories. Start the laptop simulator with SQLite and a fake clock.

### Tools expose intent

Offer read_sensor, propose_scene, draft_reply and get_receipt. MCP is an adapter. It has no master credentials. Resolve device aliases in a typed registry. Reject unknown arguments, unscoped targets and tool names supplied by documents. Never offer arbitrary shell access to household agents.

### An action is a state machine

Proposed > validated > awaiting approval > leased > issued > confirmed or unknown. Store a hash of canonical arguments, nonce, lease epoch and expiry. Recheck state immediately before dispatch. An ambiguous timeout goes to reconciliation. Do not retry a non-idempotent unlock, call or message blindly.

### Isolation with a small team

Use separate service identities, databases, encryption keys, OAuth grants and retrieval indexes per domain. A cross-domain view receives only approved claims such as busy_until, provenance, confidence, expiry and correction link. A deletion invalidates derived summaries and embeddings.

### Keep the model replaceable

Use JSON Schema at both sides of the inference gateway. A model may suggest an action but cannot choose its own scope. Deterministic code handles time, permissions and units. Test a malicious email requesting a different property and a forged tool response. Both must leave the outbox empty.

**Primary references** · [Temporal](https://docs.temporal.io/workflow-execution) · [MCP security](https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices) · [Gmail sync](https://developers.google.com/workspace/gmail/api/guides/sync) · [Calendar sync](https://developers.google.com/workspace/calendar/api/guides/sync)

## Keep every site useful during isolation

Proposed topology   /   Internet handoffs feed one UniFi gateway at each site. Wire critical paths. Use wireless sensors and portable interfaces.

**Fiber ONT + dish** → **UniFi gateway** → **PoE switch** → **Pi controller** → **Private tunnel**

### Network segmentation

Use 10.S.V.0/24 with distinct S per site and V for management 10, residents 20, services 30, IoT 40, cameras 50, guest 60 and work 70. Check VPN overlaps first. Gateway .1, reserved service addresses below .50. Apply equivalent IPv6 policy. Map local names under site.home.arpa.

### Policy matrix

Default deny across VLANs. Admin VPN to management only. Residents reach app HTTPS. Guests get isolated internet plus a single HTTPS exception if needed. IoT reaches local DNS, time and its broker. Recorder pulls camera streams. Block camera internet. Work clients have no home permissions.

### Backhaul and outages

Prefer wired APs. A wireless mesh hop needs power and a strong upstream signal. Test fiber first, backup Ethernet in bypass where supported, active probes, failback delay and tunnel recovery. Existing calls can drop. Compare Tailscale private access with Cloudflare Tunnel in the [network lab](network-lab.md).

### Controller design

Run Mosquitto with per-topic ACLs, Zigbee2MQTT, Z-Wave JS where supported and a custom Go registry on Linux. One coordinator per fabric. Use Matter SDK only for tested devices. Thread requires a border router and IPv6. Scope mDNS to commissioning. Avoid broad multicast forwarding.

### Own discovery and state

Pair during a short physical enrollment window. Bind stable hardware ID, site, room, units, capabilities and firmware. Quarantine new devices. Persist desired versus observed state with version and TTL. Use transactional SQLite, bounded retries and non-retained commands. A missing readback is unknown.

### Recovery order

UPS protects modem, gateway, switch and edge within measured runtime. Buffer seven days of metadata locally and coalesce low-priority samples first. Reconnect, verify time and policy epoch, sync event IDs, read actual state and discard expired intents. Never replay an old unlock. Retain independent life-safety devices.

**Primary references** · [WAN](https://help.ui.com/hc/en-us/articles/360052548713-WAN-Failover-Load-Balancing-and-Port-Remapping-on-UniFi-Gateways) · [DNS](https://help.ui.com/hc/en-us/articles/15179064940439-UniFi-DNS-Records-and-Local-Hostnames) · [Isolation](https://help.ui.com/hc/en-us/articles/18965560820247-Implementing-Network-and-Client-Isolation-in-UniFi) · [RFC 8375](https://www.rfc-editor.org/rfc/rfc8375) · [Radios](https://www.zigbee2mqtt.io/guide/adapters/) · [Matter](https://github.com/project-chip/connectedhomeip) · [WireGuard](https://www.wireguard.com/)

## Sample home   /   build one reliable room first

Fictional cold-climate design   /   Proposed quantities for a main floor, lower level and garage. Field survey and ownership approval precede installation.

**Fiber* + Starlink*** → **UCG Fiber** → **3 wired U7 Pro** → **Independent Pi 5** → **Studio**

### Cable and power budget

Allow three APs, six video endpoints, Studio, edge, recorder and two desks = 14 copper ports. Three 21 W AP allowances plus six 12 W endpoints = 135 W of 180 W. Measure peak infrared loads. Use separate UPS units for network and Studio. Survey garage walls and interference before adding radios.

### Start with one room

Laptop plus coordinator, S31 Lite ZB lamp plug and T1 humidity sensor. Confirm actual model support, pair, read, actuate, power-cycle and recover with internet disconnected. Then pilot two dimmers. Have an electrician verify loads, boxes, neutrals, multiway compatibility and manual control.

### Winter and water

Trend heating demand, indoor temperature slope and outdoor conditions. Start fuel planning with manual tank readings and supplier lead time. Correlate leak points with independent high-water alarms. Use wet-rated hardware where needed. Treat stale telemetry as unknown. No automatic fuel orders or valve closure.

### Comfort and workshop

Use paired humidity readings near the piano and a reference room. Ask the technician for limits. Track gym CO2 and appliance temperatures. Report overhead-door position only. Keep lifts, sauna, powered machinery and vehicle movement on manufacturer controls. Thermostats retain local authority.

### Privacy and retention

Camera option uses local RTSP and verified ONVIF support, masked views and audio off. Six streams at 4 Mb/s each use about 259 GB/day, or 3.63 TB in 14 days. Start with local stream copy on the Studio, isolate recorder I/O and validate deletion. Add a Linux recorder for independent Frigate analytics.

### Commissioning gate

Confirm fiber by written serviceability and install date. Check sky obstruction and actual backup service. Test internet loss, Studio shutdown, cold boot, sensor removal and a dead battery. A local wall switch must work in all five cases. Log failures before buying the remaining hardware.

**Primary references** · [Gateway](https://store.ui.com/us/en/products/ucg-fiber) · [Switch](https://store.ui.com/us/en/products/usw-pro-max-16-poe) · [AP](https://store.ui.com/us/en/products/u7-pro) · [Bypass](https://starlink.com/support/article/0b372c01-c692-8920-8396-ffb7f429aab1) · [Frigate](https://docs.frigate.video/)

## Revised materials for the independent controller

[Network worksheet and Amazon searches](network-lab.md) · [Network CSV](network-lab.csv)

This replaces the [original hardware exercise](equipment.md) for v2. Never add the two totals. Dollar figures are US planning amounts rounded for teaching. U means UniFi US store, R a retail listing, V a vendor listing and A an allowance. Recheck stock, variants, voltage, approval and total installed price. No labor, tax, Studio purchase, carrier plans or installation included.

| Candidate | Qty | Unit USD | Extended | Basis | Check |
| --- | ---: | ---: | ---: | --- | --- |
| [Cloud Gateway Fiber](https://store.ui.com/us/en/products/ucg-fiber) | 1 | 307 | 307 | U | Primary gateway, 10G LAN |
| [Pro Max 16 PoE 180W](https://store.ui.com/us/en/products/usw-pro-max-16-poe) | 1 | 439 | 439 | U | SFP+ uplink, 4 multigig ports |
| [U7 Pro Wi-Fi 7](https://store.ui.com/us/en/products/u7-pro) | 3 | 208 | 624 | U | Main, basement, garage |
| UACC-DAC-SFP10-0.5M | 1 | 13 | 13 | U | Switch uplink |
| Cat6 copper, rack, patch bundle | 2 | 300 | 600 | A | Two sample lots |
| [Starlink Standard + mount](https://starlink.com/residential) | 1 | 470 | 470 | A | Conditional on sky, HOA and service |
| [APC BR1500MS2](https://www.bhphotovideo.com/c/product/1596645-REG/apc_br1500ms2_back_ups_pro_uninterruptible.html) | 2 | 300 | 600 | R | Network and Studio separately |
| [CanaKit Pi 5 4GB starter](https://www.microcenter.com/product/676833/canakit-raspberry-pi-5-starter-kit-pro-turbine-black-(4gb)) | 1 | 205 | 205 | R | Site rules, radio and queue |
| USB SSD 500GB | 1 | 70 | 70 | A | Local event spool, adapter |
| [SONOFF ZBDongle-P](https://sonoff.tech/products/sonoff-zigbee-3-0-usb-dongle-plus-zbdongle-p) | 1 | 25 | 25 | V | Zigbee coordinator |
| [Zooz ZST39 800LR US](https://www.di-techo.com/products/zst39-800lr) | 1 | 53 | 53 | R | US only, regional radio |
| USB extension 1m | 2 | 10 | 20 | A | Radio separation |
| [Inovelli Blue VZM31-SN](https://www.di-techo.com/products/vzm31-sn) | 18 | 67 | 1206 | R | Pilot two, confirm loads and neutral |
| [SONOFF S31 Lite ZB US](https://sonoff.tech/en-us/products/sonoff-s31-lite-zb-smart-plug-us-type-zigbee-version) | 5 | 13 | 65 | V | Lamp loads and mesh routing |
| Zigbee scene button SNZB-01P | 5 | 15 | 75 | A | Manual scene shortcuts |
| [Aqara T1 temperature RH](https://www.wellbots.com/products/aqara-smart-home-temperature-and-humidity-sensor-t1) | 8 | 21 | 168 | R | Indoor dry locations |
| [SONOFF motion SNZB-03P](https://www.lowes.com/pd/SONOFF-SNZB-03P-Zigbee-Motion-Sensor-3-Years-Battery-Life-for-Alert-System-and-Automations-Wireless-Motion-Detector/5019557241) | 6 | 15 | 90 | R | Shared spaces only |
| [SONOFF contact SNZB-04P](https://sonoff.tech/products/sonoff-zigbee-door-window-sensor-snzb-04p) | 12 | 16 | 192 | A | Check mounting clearance |
| [Zooz ZSE42 water detector](https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-xs-water-leak-sensor-zse42) | 10 | 26 | 260 | R | Basins and leak points |
| ESP32 SCD41 CO2 kit | 2 | 65 | 130 | A | Office and gym |
| ESP32 DS18B20 probe kit | 2 | 30 | 60 | A | Appliance trend only |
| [Schlage Connect BE469ZP](https://www.wayfair.com/Schlage--Schlage-Connect-ZWave-Plus-Smart-Deadbolt-with-Camelot-Trim-BE469ZPCAM605-L7400-K~XSJ10674.html) | 2 | 247 | 494 | R | Fit, egress and user-code checks |
| [Zooz ZSE43 tilt](https://www.di-techo.com/products/zse43-800lr) | 3 | 51 | 153 | R | Overhead door status only |
| [Reolink RLC-810A](https://reolink.com/product/rlc-810a/) | 5 | 100 | 500 | V | Outdoor. No audio |
| [Reolink D340P PoE](https://www.bhphotovideo.com/c/product/1959836-REG/reolink_vdb2k01wd_d340p_smart_2k_wired.html/reviews) | 1 | 129 | 129 | R | Cable and chime check |
| 8TB surveillance HDD + enclosure | 1 | 270 | 270 | A | Retention test before expansion |
| [reSpeaker Lite kit + power](https://www.seeedstudio.com/ReSpeaker-Lite-Voice-Assistant-Kit-Full-Kit-of-2-Mic-Array-pre-soldered-XIAO-ESP32S3-Mono-Enclosed-Speaker-and-Enclosure.html) | 4 | 65 | 260 | A | Verify mute, audio and enclosures |
| AC runtime / dry contact input | 1 | 95 | 95 | A | Monitor only. Verify installer options |
| Independent high-water alarm | 2 | 45 | 90 | A | Local audible alarm |

**Provisional total = USD 7,663.** One radio, lamp plug and climate sensor cost about $59. Add an independent backup before retaining real data. Budget separately for encrypted offsite storage, broadband, satellite service, a relay, local electricity and backup batteries.

## Repeat the design at two other kinds of property

A seasonal home needs humidity and cooling trends, independent condensate alarms, a scoped service visit and an owner heartbeat. A rental needs calendar conflict detection, bilingual maintenance, local equipment telemetry and voluntary guest support. Omit ambient microphones and cameras there. Keep a manager-run checkout and printed instructions. Use separate credentials and offline queues per site.

[Ten labs](index.md) · [Reference](reference.md) · [Web and mobile](clients.md) · [Identity](identity.md) · [Phone](phone.md) · [Migration](migration.md) · [Hardware](equipment.md)

## One request across the entire stack

“Set the reading lamp to 30 percent.” The Flutter client and voice adapter both create the same proposal. Use a simulated dimmable lamp here. A basic relay plug supports on and off only.

1. The client posts a request ID, fixture site, device alias, desired brightness and last observed revision to `POST /v1/proposals`. Derive identity from the session. Reject client-supplied roles.
2. Look up a dimmable device and the permitted brightness range. For a relay, return unsupported without silently translating 30 percent to on.
3. Check the room grant, revision, expiry and override state. Persist the proposal, decision and outbox record together.
4. Deliver a signed command once to the controller. The controller checks scope and revision, then translates to the device-specific brightness scale.
5. Subscribe to `GET /v1/events` as a scoped event stream. Confirm only after a matching observation. If the device times out, show unknown. Reconcile by reading state before another attempt.
6. Replay the original request ID and then reuse it with different arguments. Return the old receipt in the first case and a conflict in the second. Neither produces another device operation.

**Submit** a diagram, the six redacted event records, the unsupported-device case, the failed duplicate test before your fix and a passing replay. Include the measured response time with a build running.

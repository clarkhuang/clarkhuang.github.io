# SE501 build sheet · A local-first household

[Course plan](index.md) · Planning estimates in US dollars, December 2026. Quantities are starting allowances for a two-level cold-climate home with a large attached garage. Verify wiring, radio coverage, heating equipment and door hardware before ordering. Each lab can start with simulated devices.

## Buy one working room first

Start on a laptop with simulated devices. For the first room, attach a Zigbee coordinator to the runtime host, pair a lamp plug and temperature sensor, and add a USB microphone with physical mute and speaker. Test pairing, latency and recovery before buying more. No commercial home hub is required.

Open-source software and interoperable devices are different promises. Home Assistant, ESPHome, Mosquitto and Frigate give you inspectable software. A Zigbee dimmer or Z-Wave lock can still have proprietary firmware. Ask for offline operation after setup, local updates, replaceable parts, a published protocol, configuration export and a manual fallback. Test each before buying multiples.

## Reference installation

| Area | Candidate equipment and quantity | Verify on site |
| --- | --- | --- |
| Network | OPNsense router, managed 24-port PoE+ switch, three wired access points, UPS and labeled patch panel | Survey each floor and garage, measure PoE draw and battery runtime, leave spare ports |
| Home control | Mac mini, Zigbee coordinator, optional US Z-Wave stick | Test radio placement, reconnect and restart. Use a Thread border router only for Thread accessories |
| Lighting | Pilot two Inovelli Blue Zigbee switches, expand to 12–20 circuits, add scene buttons | Electrician checks load type, neutral, dimming, multiway wiring and manual operation |
| Entry | One or two compatible US Z-Wave deadbolts such as Schlage Connect BE469ZP, physical keys, 8–12 contacts | Check door fit and battery access. Retain owner-only control and local egress |
| Garage | One status sensor per door, temperature sensor, optional ratgdo after identifying each opener | Start read-only. Retain manufacturer controls and independent safety features |
| Comfort | Six temperature and humidity sensors, four motion or presence sensors, two CO₂ monitors | Confirm HVAC staging, humidifier and proprietary communicating controls before changing thermostats |
| Water | 8–12 leak sensors, sump high-water alarm if applicable, monitored shutoff with manual override | Have a plumber identify domestic branches and review well, pressure tank, irrigation and fire protection before any valve installation |
| Video | One PoE doorbell and four to six PoE cameras with local RTSP and ONVIF, separate Intel iGPU Linux recorder with Frigate and 8 TB usable storage | Test the exact camera firmware and night image, mask neighboring areas, disable audio by default |
| Voice | USB conference microphone and speaker first, then ESP32-S3 satellites with physical mute | Test speech over music and HVAC noise. No continuous audio archive |
| Appliances | Two appropriately rated energy monitors or installed circuit monitors, two independent temperature probes | Observe laundry, fridge and freezer. No generic smart plugs on high-current, heated or motor loads |
| Energy | Read-only utility or inverter telemetry where supported, UPS management and shutdown scripts | Verify equipment API access with installer. Simulate power loss without operating transfer equipment |

**Full build allowance.** Network, rack and UPS $1,200–2,800. Radios and accessories $250–600. Lighting and entry $1,200–3,000. Environmental sensors, water and monitoring $800–2,200. Video and recorder $1,500–3,500. Voice $150–500. Total $5,100–12,600 including the pilot. Excludes labor, Mac mini, Studio, internet, telephone services, solar, batteries, HVAC replacements and major electrical or plumbing work. Request local quotes after the survey.

**Storage math.** Six streams averaging 4 Mb/s each consume roughly 259 GB per day or 3.63 TB in 14 days before overhead. Choose retention deliberately and measure a week of actual traffic. A camera drive is not a backup of your house configuration.

## Where each workload runs

1. **Always-on Mac mini.** Run our device registry, event log, deterministic rules and permissions. Start with Zigbee2MQTT, Mosquitto and one lamp. Add Z-Wave JS and Matter.js only when a device requires them. Use a Linux guest for drivers where necessary. Test USB passthrough or a network radio and recovery after restart.
2. **Network and video.** Give cameras local time and a path to the recorder. Deny unnecessary internet access. Isolate guests and employer devices. Keep Matter controllers and accessories within a tested IPv6 and multicast domain. Do not publish the controller, broker, camera feeds or model port to the internet.
3. **Voice on the Mini.** Try a local wake word, voice activity detection, Whisper, a constrained intent parser and Piper or Kokoro. Benchmark a small open-weight model for ambiguous requests. Prioritize live audio over batch summaries. Screen access, cloud speech and the Studio must be unnecessary for ordinary commands.
4. **Studio builder.** Use the planned 512 GB Studio for local engineering. Begin with Qwen3-Coder-Next as a candidate. Benchmark correctness, memory and time before selecting a model. Use separate workspaces for personal publishing. Keep employer data and credentials in an employer-managed environment.

## Local build protocol

1. Start with a human brief and an empty product repository. Prepare pinned open-source dependencies, documentation, compilers and model weights separately. Note licenses for code, weights and voices. Apple SDKs and the telephone carrier are external dependencies.
2. Disable hosted providers, remote embeddings, model-based title generators and online coding assistants. Block outbound internet from the build environment before planning. Permit only the local inference endpoint. Verify a request to an external test destination fails. Keep a network audit and record model digest, prompt ID, local request ID and commit for each task.
3. Have the local model produce a design decision, implementation, tests, review and repairs. Humans supply acceptance criteria and independent holdouts. Record interventions. If a hosted model supplies a fix, mark the run assisted and restart that task from the clean checkpoint.
4. Stop inference and submit a fresh nonce. A new answer is a failure. Restore the runtime, repeat, and correlate the response with local logs. Run offline build and holdout tests. Release a signed artifact only after review. Verify it on the Mini and retain the previous version for rollback.
5. Disconnect the Studio. Test room commands, phone screening with carrier connectivity and app updates. Disconnect the internet separately. Local controls must continue. External phone service cannot. Stop the Mini last to test manual fallbacks.

**Exploratory result, outside the scored run.** On a 48 GB laptop a Qwen3 4B call took about 100 seconds to design and write a small callback function and three tests. All three passed. A separate check found null and integer events raised exceptions instead of returning a rejection. Require malformed-input tests before any live integration. This was a local inference sample with hosted supervision, not an offline build certificate.

## Replace the hosted voice assistant

A spare Twilio number receives the call. A public HTTPS endpoint validates Twilio signatures and returns TwiML with Connect and Stream. A small relay accepts the signed secure WebSocket handshake. The Mini connects outbound over an authenticated channel. Keep the relay out of the home network and discard audio after processing.

Decode 8 kHz mu-law audio and resample for local speech recognition. Interpret the transcript as untrusted input, route to a narrow phone tool, then synthesize and encode the reply locally. Clear queued playback when the caller interrupts. Keep the greeting and fallback available without a model. Handle SMS separately and deduplicate by message ID. For a transfer, redirect the live call to server-controlled Dial instructions with a fixed destination. Test busy, no answer and dropped media separately.

A TwiML app supplies routing instructions. It does not replace the telephone network. The provider and relay process call audio. Keep synthetic tests offline and disable recording by default. Before a live pilot, review consent, messaging registration, emergency access and number portability. A spare line is enough for graduation.

## Interface contract

| Input | Allowed result | Failure behavior |
| --- | --- | --- |
| Public call or text | Message or callback draft | No home access, no codes in task logs |
| Authenticated owner approval | One matching, unexpired callback | Reject replay or changed destination |
| Shared-room voice | Named lighting scene or room comfort | Ask for clarification, then stop |
| Doorbell event | Notification with a private local link | No automatic entry |
| Power event | Pause discretionary compute | Preserve local controls and physical alarms |

For a hosted phone service, confirm event delivery, identity verification, retries, transfer support, SMS behavior, retention and plan limits before replacing the simulator. Where there is no supported event interface, use a reviewed message summary as the handoff. Never put a Home Assistant credential on the phone endpoint. Never feed raw messages into a shell or automation template.

## References for the build

- [Twilio Media Streams](https://www.twilio.com/docs/voice/media-streams), [audio messages](https://www.twilio.com/docs/voice/media-streams/websocket-messages) and [webhook verification](https://www.twilio.com/docs/usage/webhooks/webhooks-security)
- [Model card](https://huggingface.co/Qwen/Qwen3-Coder-Next), [Zigbee2MQTT](https://www.zigbee2mqtt.io/), [Z-Wave JS](https://zwave-js.github.io/node-zwave-js/) and [Matter.js](https://github.com/matter-js/matter.js)

### Optional comparisons

- [Home Assistant Green](https://www.home-assistant.io/green/), [ZBT-2](https://www.home-assistant.io/connect/zbt-2), [Z-Wave adapters](https://www.home-assistant.io/docs/z-wave/controllers) and [Matter networking](https://www.home-assistant.io/integrations/matter/)
- [Voice hardware](https://www.home-assistant.io/voice-pe/), [Ollama integration](https://www.home-assistant.io/integrations/ollama/) and [MCP tool exposure](https://www.home-assistant.io/integrations/mcp_server/)
- [Frigate setup](https://docs.frigate.video/guides/getting_started/), [Reolink integration](https://www.home-assistant.io/integrations/reolink/) and [opener compatibility](https://ratcloud.llc/pages/frequently-asked-questions)
- [Goose extensions](https://goose-docs.ai/docs/getting-started/using-extensions/), [Grok Bot](https://x.ai/bot), [Bland documentation](https://docs.bland.ai/) and [T3 outside agents](https://github.com/pingdotgg/t3code/blob/main/docs/user/outside-agents.md)

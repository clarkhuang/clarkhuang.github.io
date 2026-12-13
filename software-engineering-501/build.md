# SE501 build sheet · A local-first household

[Course plan](index.md) · Planning estimates in US dollars, December 2026. Quantities are starting allowances for a two-level cold-climate home with a large attached garage. Verify wiring, radio coverage, heating equipment and door hardware before ordering. Each lab can start with simulated devices.

## Buy one working room first

Pilot a wired Home Assistant Green, a Connect ZBT-2 set to Zigbee, a compatible plug-in lamp controller, one temperature sensor, a leak sensor and a Voice Preview Edition endpoint. Budget $350–650 before tax and wiring. Test offline control, mute, backups and recovery. If many cameras or complex speech are planned, put those workloads on separate hosts. Keep the controller simple.

Open-source software and interoperable devices are different promises. Home Assistant, ESPHome, Mosquitto and Frigate give you inspectable software. A Zigbee dimmer or Z-Wave lock can still have proprietary firmware. Ask for offline operation after setup, local updates, replaceable parts, a published protocol, configuration export and a manual fallback. Test each before buying multiples.

## Reference installation

| Area | Candidate equipment and quantity | Verify on site |
| --- | --- | --- |
| Network | OPNsense router, managed 24-port PoE+ switch, three wired access points, UPS and labeled patch panel | Survey each floor and garage, measure PoE draw and battery runtime, leave spare ports |
| Home control | Home Assistant OS on Green or dedicated x86 SSD host, Zigbee ZBT-2, US ZWA-2 for Z-Wave | Place radios away from metal and interference. Add a separate Thread border router only for Thread devices |
| Lighting | Pilot two Inovelli Blue Zigbee switches, expand to 12–20 circuits, add scene buttons | Electrician checks load type, neutral, dimming, multiway wiring and manual operation |
| Entry | One or two compatible US Z-Wave deadbolts such as Schlage Connect BE469ZP, physical keys, 8–12 contacts | Check door fit and battery access. Retain owner-only control and local egress |
| Garage | One status sensor per door, temperature sensor, optional ratgdo after identifying each opener | Start read-only. Retain manufacturer controls and independent safety features |
| Comfort | Six temperature and humidity sensors, four motion or presence sensors, two CO₂ monitors | Confirm HVAC staging, humidifier and proprietary communicating controls before changing thermostats |
| Water | 8–12 leak sensors, sump high-water alarm if applicable, monitored shutoff with manual override | Have a plumber identify domestic branches and review well, pressure tank, irrigation and fire protection before any valve installation |
| Video | One PoE doorbell and four to six PoE cameras with local RTSP and ONVIF, separate Intel iGPU Linux recorder with Frigate and 8 TB usable storage | Test the exact camera firmware and night image, mask neighboring areas, disable audio by default |
| Voice | Two Home Assistant Voice Preview Edition units to start, expand to four shared spaces | Test with music, ventilation and workout noise. Use physical mute and exclude private spaces by default |
| Appliances | Two appropriately rated energy monitors or installed circuit monitors, two independent temperature probes | Observe laundry, fridge and freezer. No generic smart plugs on high-current, heated or motor loads |
| Energy | Read-only utility or inverter telemetry where supported, UPS management and shutdown scripts | Verify equipment API access with installer. Simulate power loss without operating transfer equipment |

**Full build allowance.** Network, rack and UPS $1,200–2,800. Controller and radios $250–600. Lighting and entry $1,200–3,000. Environmental sensors, water and monitoring $800–2,200. Video and recorder $1,500–3,500. Voice $150–500. Total $5,100–12,600 including the pilot. Excludes labor, Studio, internet, telephone services, solar, batteries, HVAC replacements and major electrical or plumbing work. Request local quotes after the survey.

**Storage math.** Six streams averaging 4 Mb/s each consume roughly 259 GB per day or 3.63 TB in 14 days before overhead. Choose retention deliberately and measure a week of actual traffic. A camera drive is not a backup of your house configuration.

## Where each workload runs

1. **Always-on controller.** Local scenes, schedules, device state, deterministic alerts and manual override. Start with built-in automations. Add MQTT for devices that need it, with per-client permissions. Use ESPHome for noncritical custom sensors.
2. **Network and video.** Give cameras local time and a path to the recorder. Deny unnecessary internet access. Isolate guests and employer devices. Keep Matter controllers and accessories within a tested IPv6 and multicast domain. Do not publish the controller, broker, camera feeds or model port to the internet.
3. **Personal compute.** Start on a 48 GB Apple Silicon laptop with Ollama and a small model. Repeat on a planned 512 GB Studio. Compare Goose with a managed assistant on the same synthetic tasks. Use speech-to-phrase or Whisper for recognition and Piper for replies. Keep a simple local intent path for common scenes.
4. **Engineering.** T3 routes explicitly selected coding agents. Use separate checkouts, credentials, queues and approval rules for the learning site. Use an employer-managed environment for company code and data. Share only synthetic test fixtures between domains.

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

- [Home Assistant Green](https://www.home-assistant.io/green/), [ZBT-2](https://www.home-assistant.io/connect/zbt-2), [Z-Wave adapters](https://www.home-assistant.io/docs/z-wave/controllers) and [Matter networking](https://www.home-assistant.io/integrations/matter/)
- [Voice hardware](https://www.home-assistant.io/voice-pe/), [Ollama integration](https://www.home-assistant.io/integrations/ollama/) and [MCP tool exposure](https://www.home-assistant.io/integrations/mcp_server/)
- [Frigate setup](https://docs.frigate.video/guides/getting_started/), [Reolink integration](https://www.home-assistant.io/integrations/reolink/) and [opener compatibility](https://ratcloud.llc/pages/frequently-asked-questions)
- [Goose extensions](https://goose-docs.ai/docs/getting-started/using-extensions/), [Grok Bot](https://x.ai/bot), [Bland documentation](https://docs.bland.ai/) and [T3 outside agents](https://github.com/pingdotgg/t3code/blob/main/docs/user/outside-agents.md)

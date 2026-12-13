# Whole Life · Architecture atlas

[SE501 course](index.md) · [Hardware and prices](equipment.md) · [Local build protocol](build.md)

Six baseline diagrams and two simulated lab diagrams. Open any plate for a full-size view. All network examples are fictional. These are design targets pending hardware and failure testing.

## 01 · One Studio, three ways in

[![A resident speaks locally, a phone app supplies private approvals and external callers can only request a callback.](whole-life.svg)](whole-life.svg)

The planned M5 Ultra Studio hosts three isolated environments. Use separate service identities, storage and network rules. In the original single-host exercise only production holds device credentials. In the [v2 reference build](reference.md) the independent controller holds them and checks every production request again. Run the language model on the host with a per-environment proxy that prevents cross-project conversation history. T3 and OpenCode are engineering tools. Goose or a local runner coordinates personal tasks. A hosted Grok Bot connection is an optional comparison outside the local-only trial.

## 02 · Voice and trust

[![A lighting request gets device confirmation at home and a denial on a public call.](voice-path.svg)](voice-path.svg)

A room endpoint sends wake-word-gated audio. Whisper transcribes it. A simple intent parser handles common scenes. A small local model can propose more complex tasks through narrowly scoped MCP tools. Piper or Kokoro reads back the observed result. Twilio uses a separate signed stream through an external relay. Never infer identity from voice or caller ID. Try the same request during a build and record time to first audio, dropped frames and interruptions.

## 03 · Device integration

[![Zigbee, Z-Wave, IP sensors and cameras feed a registry with timestamped observations and permissions.](device-map.svg)](device-map.svg)

Start with two lamp controls and one sensor. Normalize device ID, capability, source, time and freshness. Keep the last confirmed value separate from a pending command. Add the piano-area humidity trend, leak alerts, three overhead-door state sensors and scenes for the gym and theater. Read existing equipment telemetry where supported. Keep high-current equipment, lift, heat, spa and vehicle controls outside generic relays. Use manual controls during a host outage.

## 04 · Engineering, staging and production

[![Development sends a signed candidate through simulated household tests, then owner review and rollback checks.](release-map.svg)](release-map.svg)

One scheduler owns the queue. OpenCode runs the selected local model. Staging receives synthetic data and simulated hardware. Require a reviewed, signed build before production. Keep the previous release and compatible data backup. The 290 GB example is a large-model stress case. The initial [Coder-Next candidate](https://ollama.com/library/qwen3-coder-next) uses a different footprint from [Coder 480B](https://ollama.com/library/qwen3-coder:480b). Download size does not guarantee usable context or simultaneous performance. Measure memory pressure and suspend builds if voice service suffers.

**Availability decision.** Powering off the Studio stops custom services in all three environments. Add a second host only if maintenance downtime or measured resource contention warrants it. Keep the learning site in a separate publishing workspace. Keep employer data and credentials on approved infrastructure.

## 05 · UniFi and two providers

[![Fiber and Starlink feed one failover gateway. Three wired access points serve the living floor, lower floor and garage.](network.svg)](network.svg)

Use the fiber operator’s ONT Ethernet handoff as primary. Assign Starlink to a remapped secondary WAN with failover and recovery checks. For a Standard kit with Router 3 use its documented bypass setup. Check obstructions before committing to a dish location. Prefer one roaming Wi-Fi network with wired AP uplinks. If cable is impractical, test one wireless mesh hop from a wired parent and supply local PoE+ power. Check roaming on both sides of the garage wall and measure coverage outdoors before adding access points.

**Port and power check.** Use one SFP+ port for the gateway link. Three APs use three multigigabit ports. Five cameras plus the doorbell use six ports. One Studio, a recorder if needed and two wired desks bring the total to 13 of 16 copper ports. Three APs at 21 W plus six illustrative 12 W camera loads give 135 W against the 180 W switch budget. Confirm actual maximum camera consumption, including infrared, and UPS runtime under load. The gateway and switch remain common failure points. Active calls may drop during a WAN change. Test a fresh call and outbound relay reconnection.

### Private addressing and DNS

Use UniFi DHCP reservations for infrastructure and a client pool such as .100–.219. Each illustrative /24 uses .1 for the gateway. Check VPN subnet overlap first. Apply equivalent IPv4 and IPv6 restrictions. Default to denying traffic between zones. Add only documented exceptions, including required DHCP, DNS and time services.

| Zone | Example subnet | Permitted use |
| --- | --- | --- |
| 10 · Management | 10.75.10.0/24 | Admin devices and UniFi management |
| 20 · Residents | 10.75.20.0/24 | Trusted phones and computers to authenticated app |
| 30 · Services | 10.75.30.0/24 | Studio .10, app proxy .20 and optional recorder .30 |
| 40 · IoT | 10.75.40.0/24 | Sensors to approved brokers or adapters |
| 50 · Cameras | 10.75.50.0/24 | Recorder to camera streams, no general internet |
| 60 · Guests | 10.75.60.0/24 | Internet and isolated clients. Only app proxy HTTPS as a local exception |
| 70 · Lab | 10.75.70.0/24 | Isolated staging VM and simulated devices |

Create local DNS records for studio.home.arpa and, if installed, recorder.home.arpa. Use a real domain you own for the HTTPS guest app, with split DNS pointing its app hostname to the proxy on the LAN and a trusted certificate obtained through DNS validation. Register its exact HTTPS callback with Google. A GitHub Pages path cannot host the private backend. Do not use a private .home.arpa name for Google's public OAuth client registration. Keep the proxy on a distinct network identity such as a small VM. Do not give guests access to the Studio itself. Test the exception against UniFi isolation rules and client DNS behavior. Use private VPN access for remote administration. Limit discovery relays to required devices.

## 06 · Invite someone without sharing the house

[![Owner invites a Gmail account. A matching account gets only specified actions until expiry, with car access handled separately.](guest-access.svg)](guest-access.svg)

Use Google OpenID Connect for personal accounts. Ask for identity and email only. Create a one-time invitation with a random token, store its hash and expire unused invites. Use the authorization code flow with PKCE, state and nonce. Check the Google signature, issuer, audience, expiry and nonce server-side. Require the verified Gmail address to match the invitation, then bind the local identity to issuer and subject. A forwarded link alone grants nothing. Google authenticates the account. Our service grants each permission.

| Example role | Allowed | Excluded by default |
| --- | --- | --- |
| Gym visitor | Gym lighting and music during a booked window | Entry, overhead doors, lift, sauna, cars, cameras |
| Overnight guest | Selected room scenes and one explicitly approved entry | Other locks, office, camera history, admin |
| Contractor | One appointment and a request to notify the owner | Independent access unless separately approved |
| Vehicle borrower | No vehicle authority from the home app | Owner must separately invite and remove in Tesla |
| Resident | Own private data and assigned home controls | Other residents’ private records |

For any entry permission, require an explicit grant for the named device and a fresh device-bound passkey challenge. A garage side door, a motorized overhead door and a gym light are three different capabilities. Keep motorized operation disabled until separately commissioned. Time-limit grants using explicit local time zone plus stored UTC instants. Recheck at execution, revoke live sessions, reject queued commands after expiry and log actor, action, device and outcome. Keep emergency egress independent.

**Outage drill.** New Google sign-ins need internet. Existing local sessions can continue for low-risk scenes within a short lifetime. Deny guest entry if policy, revocation or time cannot be checked. Retain physical owner access. Do not assume revoking an app session removes independent lock codes, keys or Tesla permissions. Verify each separately.

### Implementation references

[UniFi failover](https://help.ui.com/hc/en-us/articles/360052548713-WAN-Failover-Load-Balancing-and-Port-Remapping-on-UniFi-Gateways) · [UniFi DNS](https://help.ui.com/hc/en-us/articles/15179064940439-UniFi-DNS-Records-and-Local-Hostnames) · [Isolation](https://help.ui.com/hc/en-us/articles/18965560820247-Implementing-Network-and-Client-Isolation-in-UniFi) · [Starlink router](https://starlink.com/support/article/0b372c01-c692-8920-8396-ffb7f429aab1) · [Home DNS](https://www.rfc-editor.org/rfc/rfc8375.html) · [Google identity](https://developers.google.com/identity/openid-connect/reference) · [Tesla driver permissions](https://www.tesla.com/support/how-add-or-remove-drivers)

## Lab extension · Remote access and failover

[![Three exercises comparing Tailscale, Cloudflare and UniFi](transport-lab.svg)](transport-lab.svg)

[Compare a private client, an invited visitor and a change of ISP](network-lab.md). Time a fresh request when the primary link fails.

## Lab extension · Camera selection

[![One chart seen by three different camera types](lens-lab.svg)](lens-lab.svg)

[Camera exercise and sample prices](network-lab.md). Compare a ceiling fisheye to two fixed lenses before deciding what to buy.

# SE 501 · Compare private access, mesh Wi-Fi and camera coverage

[Ten labs](index.md) · [Architecture](architecture.md) · [Shopping CSV](network-lab.csv) · [Original equipment exercise](equipment.md)

Use simulated traffic and a synthetic scene. No account, carrier or network changes are required. Report simulated and measured results separately.

## Lab 6 · Which client needs a private connection?

[![Tailscale, Cloudflare and UniFi test cases](transport-lab.svg)](transport-lab.svg)

**Tailscale.** Model an enrolled laptop, phone and test server. Replace permissive defaults with explicit grants for the intended service. Verify that an approved device can reach that port and an unauthorized device cannot. Where a legacy device needs a subnet router, scope the route to the required destination. Compare direct and relayed connections.

**Cloudflare Tunnel.** A connector establishes outbound connections. A changing residential IP does not require inbound port forwarding or DNS updates. Put Cloudflare Access in front of a fictional visitor service. Verify the Access token and expire the application grant independently. An active Google session must not extend the invitation.

**Signed callbacks.** Compare browser access with the [phone simulator](phone.md). A provider cannot answer a browser sign-in challenge. Validate the canonical URL and signature and reject replay. WebSocket proxying and WebRTC media negotiation are distinct. Keep the admin console and camera streams private.

[Grant examples](https://tailscale.com/docs/reference/examples/grants) · [Tailscale pricing](https://tailscale.com/pricing) · [Tunnel fundamentals](https://developers.cloudflare.com/tunnel/concepts/) · [Access](https://developers.cloudflare.com/cloudflare-one/access-controls/applications/http-apps/self-hosted-public-app/)

## Lab 8 · How much detail survives a wider view?

[![Compare a synthetic test chart and power needs](lens-lab.svg)](lens-lab.svg)

Use one [indoor FE-W](https://support.reolink.com/articles/17722780832153-FAQS-FE-W/) and two [C120 cameras](https://tapo.com/us/product/tapo-c120-security-camera/v2/specs) as a sample basket. The FE-W is a genuine 360° fisheye using 12 V DC. C120 uses USB-C. The G100 is a 140° diagonal alternative with 5 V input. Verify the connector, regional hardware version, operating temperatures and RTSP behavior.

Compare chart legibility at the edge, night image, local playback following restart and loss of internet. Isolate cameras on a separate VLAN. The recorder should pull local streams. Disable audio recording and check that recordings contain no audio track. Use only synthetic speech to test microphone capture. [Tapo ONVIF Profile S](https://www.tp-link.com/us/support/faq/2680/) does not provide talkback. Keep a separate speech endpoint with a physical mute.

**Storage exercise.** A continuous 4 Mb/s stream uses 43.2 GB per day. Multiply by stream count and retention days. Allow for filesystem overhead and measured bitrate spikes. Compare centralized PoE backup power with a wireless camera whose outlet loses power.

## Lab 9 · What happens when a provider drops?

The [Cloud Gateway Fiber](https://techspecs.ui.com/unifi/cloud-gateways/ucg-fiber) supports up to six WAN ports. The default two are 10G SFP+ and 10 GbE RJ45. For multiple copper handoffs, remap available Ethernet ports and retain a LAN path. Confirm the required modem, ONT and Ethernet adapters for each provider.

Simulate fiber or Spectrum as primary and Starlink as backup. With three links, test fiber, Spectrum and then Starlink. [UniFi priority failover](https://help.ui.com/hc/en-us/articles/360052548713-WAN-Failover-Load-Balancing-and-Port-Remapping-on-UniFi-Gateways) returns to the preferred healthy connection. Load balancing distributes new sessions across providers. A single call cannot combine their speeds.

Start a request, disconnect the simulated primary and time a fresh response. Existing calls may drop. Repeat after restoration. Disconnect every WAN and verify local controls. Submit a redacted timeline with selected WAN, interruption duration and permission results.

## Shopping worksheet

Sample US prices for December 2026. UniFi amounts include displayed surcharges where applicable. Amazon links search by model. Verify seller, variant, stock and current price. Compare these options with the [reference bill of materials](reference.md) before adding any hardware. The core network is already included there.

<!-- generated prices -->

| Package | Product | Qty | Each | Extended | Compare |
| --- | --- | ---: | ---: | ---: | --- |
| Core | [Ubiquiti UCG-Fiber](https://store.ui.com/us/en/products/ucg-fiber) | 1 | $307 | $307 | [Amazon](https://www.amazon.com/s?k=Ubiquiti+UCG-Fiber) |
| Core | [Ubiquiti USW-Pro-Max-16-PoE](https://store.ui.com/us/en/products/usw-pro-max-16-poe) | 1 | $439 | $439 | [Amazon](https://www.amazon.com/s?k=Ubiquiti+USW-Pro-Max-16-PoE) |
| Core | [Ubiquiti U7-Pro](https://store.ui.com/us/en/products/u7-pro) | 3 | $208 | $624 | [Amazon](https://www.amazon.com/s?k=Ubiquiti+U7-Pro) |
| Core | [Ubiquiti UACC-DAC-SFP10-0.5M](https://store.ui.com/us/en/products/10gbps-direct-attach-cable?variant=uacc-dac-sfp10-05m) | 1 | $13 | $13 | [Amazon](https://www.amazon.com/s?k=Ubiquiti+UACC-DAC-SFP10-0.5M) |
| Optional | [Ubiquiti U-PoE+ 30W](https://store.ui.com/us/en/products/u-poe-plus) | 0 | $15 | $0 | [Amazon](https://www.amazon.com/s?k=Ubiquiti+U-PoE%2B+30W) |
| Optional | [Ubiquiti U7 Outdoor](https://store.ui.com/us/en/products/u7-outdoor) | 0 | $219 | $0 | [Amazon](https://www.amazon.com/s?k=Ubiquiti+U7+Outdoor) |
| Pilot | [Reolink FE-W](https://www.walmart.com/ip/5638226340) | 1 | $180 | $180 | [Amazon](https://www.amazon.com/s?k=Reolink+FE-W) |
| Pilot | [Tapo C120](https://www.tp-link.com/us/home-networking/cloud-camera/tapo-c120/fb01/) | 2 | $35 | $70 | [Amazon](https://www.amazon.com/s?k=Tapo+C120) |
| Optional | [Aqara G100](https://us.aqara.com/products/camera-g100) | 0 | $40 | $0 | [Amazon](https://www.amazon.com/s?k=Aqara+G100) |

**Core network $1,383. Camera pilot $250. Combined $1,633.** Optional items have zero baseline quantity. Budget separately for cabling, backup power, recorder, ISP service, domain and paid service tiers. Check commercial-use terms separately.

Use wired PoE backhaul for the three roaming APs where possible. To compare [wireless meshing](https://help.ui.com/hc/en-us/articles/360012622613-UniFi-Device-Adoption), model one wireless hop to a wired parent. Each unwired AP still needs a local injector or another PoE+ source. Two injectors add $30. Test capacity with camera traffic before expanding.

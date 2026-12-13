# Rehearse an internet outage

What survives a change of provider?

[Video](/videos/se501-09.mp4) · [English captions](/videos/se501-09.vtt) · 1:58

## Practice

Complete the [multi-WAN drill](../network-lab.md). Simulate a leak, a cold room, a stale sensor and power loss. Keep independent alarms. Pause inference first. Reboot the host and recover service without a desktop login where supported. Back up configuration and restore on a spare system.

**Pass when** local alerts work without internet, queued events reconcile once after restart and restored pairing data can operate a test light.

## Transcript

### Break one link

It’s easy to draw a second internet connection. The difficult question is how long a person actually loses service when the first one fails. Start a clock, make a test request and disconnect the simulated primary link. Keep the failed request in your results.

### Choose the uplinks

A UniFi Cloud Gateway Fiber can use multiple internet connections. In this example, fiber comes first. Cable is an optional second terrestrial link, and satellite is the last resort. Check the modem or fiber terminal and the handoff for each service. Reserve a local connection to the switch.

### Decide what moves

Priority failover selects the next healthy connection. Load balancing spreads new sessions across available connections. It doesn’t turn one call into a faster combined connection. An existing session can break when the external address changes. Compare the time to a new request with the fate of the original one.

### Test both remote paths

Open a new private session over Tailscale, then a visitor page through Cloudflare. Record how long each takes to recover. A tunnel reconnecting through the backup provider shouldn’t require a manual public address update. Repeat the expired invitation test. Changing networks must not change authorization.

### Check the radio path

Three access points can offer the same wireless network while each has a cable back to the switch. That’s our starting point. If one location cannot be wired, compare a wireless uplink. It still needs local power. Repeat the test with camera traffic and measure the extra delay.

### Remove every WAN

Now disconnect every internet link. The local switch and independent alarms should continue. Store events locally. When connectivity returns, reconcile what actually happened and discard expired commands. A reconnect is a good reason to refresh the state of a door. It is never a reason to replay an old entry request.

[Previous lesson](../08/) · [Course](../) · [Next lesson](../10/)

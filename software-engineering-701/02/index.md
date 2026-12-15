# Give each observation an expiry time

[SE 701](../) · Video lab 02 of 12 · Simulation

[Video](/videos/se701-02.mp4) · [English captions](/videos/se701-02.vtt) · 1:27

The kitchen reported a dry floor at 07:00. Its next update never arrived. Can the dashboard still show green at 07:10?

**Rule.** Preserve the observation time, source and expiry of every reading.

## Build an event contract

Use one fictional record per observation. Include a site, device, event ID, quantity, units where relevant, observation time and arrival time. Include the expected maximum age. Keep an explicit unknown state. Different devices can have different reporting intervals.

A sensor can reconnect and deliver an old observation. If you sort by arrival time alone, a delayed dry reading can replace a newer wet one. Store both in the history. Only the newest valid observation should update the current view. Handle a device clock that jumps ahead as a fault.

## Try it

Use a two-minute lifetime for this exercise. Event A says dry at 07:00. Event B says wet at 07:01. A arrives again at 07:02. At 07:04 no further readings have arrived. Draw the current reading and the incident record after each step.

## Check your reasoning

The display goes from dry to wet, stays wet through the duplicate and becomes unknown when B expires. The incident stays open. Deduplicating a packet, expiring a measurement and resolving an incident are three separate operations.

## Transcript

### The missing reading

The kitchen reported a dry floor at 07:00. Its next update never arrived. Can the dashboard still show green at 07:10? Preserve the observation time, source and expiry of every reading.

### Two clocks

Use one fictional record per observation. Include a site, device, event ID, quantity, units where relevant, observation time and arrival time. Include the expected maximum age. Keep an explicit unknown state. Different devices can have different reporting intervals.

### A late delivery

A sensor can reconnect and deliver an old observation. If you sort by arrival time alone, a delayed dry reading can replace a newer wet one. Store both in the history. Only the newest valid observation should update the current view. Handle a device clock that jumps ahead as a fault.

### Replay the timeline

Use a two-minute lifetime for this exercise. Event A says dry at 07:00. Event B says wet at 07:01. A arrives again at 07:02. At 07:04 no further readings have arrived. Draw the current reading and the incident record after each step.

### Two separate states

The display goes from dry to wet, stays wet through the duplicate and becomes unknown when B expires. The incident stays open. Deduplicating a packet, expiring a measurement and resolving an incident are three separate operations.

[Previous lab](../01/) · [All labs](../) · [Next lab](../03/)

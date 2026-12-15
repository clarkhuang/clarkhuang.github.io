# Coordinate devices without conflicting commands

[SE 701](../) · Video lab 09 of 12 · Simulation

[Video](/videos/se701-09.mp4) · [English captions](/videos/se701-09.vtt) · 1:24

Apple Home requests a light change. A Google Home routine changes the same light. Someone then uses the wall switch. Which instruction should survive?

**Rule.** Assign one automation owner per behavior and respect manual overrides.

## Follow the physical device

Give the light one stable identity. Map any authorized Matter, Home Assistant, Apple Home or Google Home endpoints to that identity. Different interfaces may expose different capabilities. Keep a capability register for each one. Sharing a device does not automatically synchronize independent routines.

Record a desired state, the most recent observed state and the owner of any temporary override. When a request times out, read the current state before retrying. A permission denial ends the request across every interface.

## Try it

Request 40 percent brightness. Let a second routine request 80 percent. Apply a manual off command before either acknowledgement arrives. Deliver both old acknowledgements out of order. Then present a vacuum request for a zone whose occupancy reading has expired.

## Check your reasoning

The manual override remains in force. An old acknowledgement cannot restart a light. Cleaning waits for a fresh, permitted zone. Compare with the [SE 501 controller lab](/software-engineering-501/05/) and identify which rules must survive a Studio restart.

## Transcript

### Three competing requests

Apple Home requests a light change. A Google Home routine changes the same light. Someone then uses the wall switch. Which instruction should survive? Assign one automation owner per behavior and respect manual overrides.

### One physical light

Give the light one stable identity. Map any authorized Matter, Home Assistant, Apple Home or Google Home endpoints to that identity. Different interfaces may expose different capabilities. Keep a capability register for each one. Sharing a device does not automatically synchronize independent routines.

### Who owns the change?

Record a desired state, the most recent observed state and the owner of any temporary override. When a request times out, read the current state before retrying. A permission denial ends the request across every interface.

### Late acknowledgements

Request 40 percent brightness. Let a second routine request 80 percent. Apply a manual off command before either acknowledgement arrives. Deliver both old acknowledgements out of order. Then present a vacuum request for a zone whose occupancy reading has expired.

### Respect the override

The manual override remains in force. An old acknowledgement cannot restart a light. Cleaning waits for a fresh, permitted zone. Compare with the SE 501 controller lab and identify which rules must survive a Studio restart.

[Previous lab](../08/) · [All labs](../) · [Next lab](../10/)

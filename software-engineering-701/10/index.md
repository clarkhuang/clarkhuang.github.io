# Make privacy a working control

[SE 701](../) · Video lab 10 of 12 · Simulation

[Video](/videos/se701-10.mp4) · [English captions](/videos/se701-10.vtt) · 1:26

A guest asks for microphones to be turned off. The dashboard changes to “private.” How would the guest know whether collection actually stopped?

**Rule.** Enforce consent at collection, storage and playback, and test withdrawal.

## Specify each room

Build a permission sheet with one row per room and sensor. Record the purpose, people affected, collection period, retention, allowed readers and physical control. Default optional collection to off until everyone affected has agreed. Give guests an obvious way to request privacy. Leave cameras out of private rooms.

A private mode should stop optional capture at the source, discard pending buffers and prevent background jobs from reusing them. Preserve independent alarms. Make the difference between a requested stop and a confirmed stop visible.

## Try it

Use three fictional events. Start a kitchen sound classification, withdraw permission before it finishes and then disconnect the sensor. Try to read its temporary data from a different household role. Restart the controller while guest mode is active.

## Check your reasoning

The pending result is discarded. The unauthorized read fails. A disconnected sensor cannot confirm its mute state. Show “unverified” and use the physical control. The restart must not silently restore collection. Keep only the minimum evidence needed to audit consent.

## Transcript

### A guest asks for privacy

A guest asks for microphones to be turned off. The dashboard changes to “private.” How would the guest know whether collection actually stopped? Enforce consent at collection, storage and playback, and test withdrawal.

### Map each room

Build a permission sheet with one row per room and sensor. Record the purpose, people affected, collection period, retention, allowed readers and physical control. Default optional collection to off until everyone affected has agreed. Give guests an obvious way to request privacy. Leave cameras out of private rooms.

### Stop at the source

A private mode should stop optional capture at the source, discard pending buffers and prevent background jobs from reusing them. Preserve independent alarms. Make the difference between a requested stop and a confirmed stop visible.

### Withdraw consent

Use three fictional events. Start a kitchen sound classification, withdraw permission before it finishes and then disconnect the sensor. Try to read its temporary data from a different household role. Restart the controller while guest mode is active.

### A disconnected sensor

The pending result is discarded. The unauthorized read fails. A disconnected sensor cannot confirm its mute state. Show “unverified” and use the physical control. The restart must not silently restore collection. Keep only the minimum evidence needed to audit consent.

[Previous lab](../09/) · [All labs](../) · [Next lab](../11/)

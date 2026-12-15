# Detect presence without identifying people

[SE 701](../) · Video lab 05 of 12 · Simulation

[Video](/videos/se701-05.mp4) · [English captions](/videos/se701-05.vtt) · 1:20

A reading chair is occupied, but the person sitting there has hardly moved. Should the lights turn off?

**Rule.** Separate occupancy, movement and identity in both the data model and the interface.

## Use the least intrusive sensor

A motion event records movement at a particular instant. A presence sensor may also report a stationary occupant. A door contact reports a transition. None of these records alone identifies a resident. A room can also be occupied by more than one person.

Use simulated radar observations for spaces where cameras would be intrusive. Start with a camera-free bedroom and bathroom. For a possible fall, keep a dedicated assistance path available. An absence of movement alone cannot establish that someone fell or is well.

## Try it

Replay an entry, a positive presence reading, ten quiet minutes and a missing heartbeat. Then press the simulated wall switch. Record occupancy, light state and confidence independently. Repeat with two people entering and only one leaving.

## Check your reasoning

Quiet time does not prove vacancy. A stale presence feed becomes unknown. The switch still works. One exit cannot establish an empty room when another person might remain. Use a fresh observation before resuming automatic changes.

## Transcript

### The quiet chair

A reading chair is occupied, but the person sitting there has hardly moved. Should the lights turn off? Separate occupancy, movement and identity in both the data model and the interface.

### Three different signals

A motion event records movement at a particular instant. A presence sensor may also report a stationary occupant. A door contact reports a transition. None of these records alone identifies a resident. A room can also be occupied by more than one person.

### Choose the least intrusive view

Use simulated radar observations for spaces where cameras would be intrusive. Start with a camera-free bedroom and bathroom. For a possible fall, keep a dedicated assistance path available. An absence of movement alone cannot establish that someone fell or is well.

### Try two people

Replay an entry, a positive presence reading, ten quiet minutes and a missing heartbeat. Then press the simulated wall switch. Record occupancy, light state and confidence independently. Repeat with two people entering and only one leaving.

### When readings expire

Quiet time does not prove vacancy. A stale presence feed becomes unknown. The switch still works. One exit cannot establish an empty room when another person might remain. Use a fresh observation before resuming automatic changes.

[Previous lab](../04/) · [All labs](../) · [Next lab](../06/)

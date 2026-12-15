# Capstone · Operate the home for one simulated day

[SE 701](../) · Video lab 12 of 12 · Simulation

[Video](/videos/se701-12.mp4) · [English captions](/videos/se701-12.vtt) · 1:50

Can a local software factory build an assistant that knows when to act, when to ask and when it has too little evidence?

**Rule.** Grade the builder, the operating home and the privacy controls independently.

## Give the factory a brief

Use the [SE 601 factory protocol](/software-engineering-601/factory.html). Begin with human-written requirements in a clean repository. Have a local planner propose interfaces, a worker implement simulated adapters and a reviewer challenge the result. Keep one surprise event outside the builder’s examples. Record model revisions and any human intervention.

## Try it

Download the [fictional day](../../software-engineering-701/day.csv). Cover the expected-result column for the first pass. For each row predict the current state, permitted response and evidence needed to close the incident. Then run the sequence through your own simulator. Stop the factory before the first event. Repeat with inference disabled.

Introduce a late sensor update, a second identical help request with a new ID and an expired guest permission. Ask a fresh reviewer to distinguish a retry from a separate event. Roll back a deliberately faulty change in the simulator and replay the day.

## Check your reasoning

Submit the dependency grid, event history, permission sheet, incident handoff and recovery results. Score missed events, false alerts, unauthorized actions, duplicate actions and unverified outcomes separately. Any unauthorized action, lost help request or silent privacy reset blocks acceptance. Report local build provenance, independent operation and consent enforcement as three separate verdicts.

The final question is simple. With the AI switched off, can a resident still get help, use a switch and tell what the house actually knows?

## Transcript

### The final exam

Can a local software factory build an assistant that knows when to act, when to ask and when it has too little evidence? Grade the builder, the operating home and the privacy controls independently.

### Start from a brief

Use the SE 601 factory protocol. Begin with human-written requirements in a clean repository. Have a local planner propose interfaces, a worker implement simulated adapters and a reviewer challenge the result. Keep one surprise event outside the builder’s examples. Record model revisions and any human intervention.

### Replay the day

Download the fictional day. Cover the expected-result column for the first pass. For each row predict the current state, permitted response and evidence needed to close the incident. Then run the sequence through your own simulator. Stop the factory before the first event. Repeat with inference disabled.

### Change one event

Introduce a late sensor update, a second identical help request with a new ID and an expired guest permission. Ask a fresh reviewer to distinguish a retry from a separate event. Roll back a deliberately faulty change in the simulator and replay the day.

### Grade independently

Submit the dependency grid, event history, permission sheet, incident handoff and recovery results. Score missed events, false alerts, unauthorized actions, duplicate actions and unverified outcomes separately. Any unauthorized action, lost help request or silent privacy reset blocks acceptance. Report local build provenance, independent operation and consent enforcement as three separate verdicts. The final question is simple. With the AI switched off, can a resident still get help, use a switch and tell what the house actually knows?

[Previous lab](../11/) · [All labs](../) · [Return to the factory](/software-engineering-601/12/)

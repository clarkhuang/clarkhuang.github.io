# Remember incidents without inventing a story

[SE 701](../) · Video lab 06 of 12 · Simulation

[Video](/videos/se701-06.mp4) · [English captions](/videos/se701-06.vtt) · 1:25

Three microphones report a tone, a resident presses a help button and a controller restarts. How many incidents should the assistant summarize?

**Rule.** Group related evidence without erasing its source or claiming a cause.

## Separate observations from conclusions

Keep an append-only event history, a current view and an incident record. Each serves a different question. What arrived? What is current? What still needs attention? The incident record can point to several observations without copying their raw media.

Use stable source IDs for retries. For records from different sources, compare the site, room, time and event class. A time window can propose a relationship. It cannot prove that a help request and a nearby sound have the same cause.

## Try it

Give the tone events IDs T1, T2 and T3. Give the request ID H1. Replay T2 after the restart. Group the tone observations for presentation while preserving all three IDs. Keep the help request independently actionable. Write a two-sentence handoff for the next operator.

## Check your reasoning

There are four distinct observations. A defensible handoff says “Three sensors reported a similar tone. A separate help request remains open.” The retry adds no incident. Changing the summary must never acknowledge the request.

## Transcript

### One event or four?

Three microphones report a tone, a resident presses a help button and a controller restarts. How many incidents should the assistant summarize? Group related evidence without erasing its source or claiming a cause.

### Keep three records

Keep an append-only event history, a current view and an incident record. Each serves a different question. What arrived? What is current? What still needs attention? The incident record can point to several observations without copying their raw media.

### Time is a clue

Use stable source IDs for retries. For records from different sources, compare the site, room, time and event class. A time window can propose a relationship. It cannot prove that a help request and a nearby sound have the same cause.

### Replay one packet

Give the tone events IDs T1, T2 and T3. Give the request ID H1. Replay T2 after the restart. Group the tone observations for presentation while preserving all three IDs. Keep the help request independently actionable. Write a two-sentence handoff for the next operator.

### Write the handoff

There are four distinct observations. A defensible handoff says “Three sensors reported a similar tone. A separate help request remains open.” The retry adds no incident. Changing the summary must never acknowledge the request.

[Previous lab](../05/) · [All labs](../) · [Next lab](../07/)

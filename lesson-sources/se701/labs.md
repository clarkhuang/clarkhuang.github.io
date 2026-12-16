# Draw the boundary of an aware home

At 7:10 a kitchen sensor reports water. The Mac Studio is restarting. What should still happen?

**Rule.** Give every essential function an owner that works without the AI.

## Start with the failure

Draw three boxes. The first contains the independent alarm and manual controls. The second contains a local controller that records observations and runs ordinary rules. The third contains an assistant that can summarize events and propose work. Give the assistant read access to selected records and a narrow way to request actions.

Follow the kitchen event. The independent alarm sounds. The controller records a wet reading. When the Studio returns, it can explain what happened. If the controller also goes down, the alarm still has a job.

## Try it

Make a grid with rows for the alarm, a wall switch, a phone notification and a spoken summary. Give it three columns for internet loss, Studio shutdown and controller shutdown. Write “works,” “unavailable” or “untested” in each cell. Name the dependency behind each answer.

## Check your reasoning

A phone alert that relies on a remote service belongs in the unavailable column during an internet outage unless you can demonstrate another path. A silent speaker tells you nothing about the floor. Carry the grid into the final exam.
---
# Give each observation an expiry time

The kitchen reported a dry floor at 07:00. Its next update never arrived. Can the dashboard still show green at 07:10?

**Rule.** Preserve the observation time, source and expiry of every reading.

## Build an event contract

Use one fictional record per observation. Include a site, device, event ID, quantity, units where relevant, observation time and arrival time. Include the expected maximum age. Keep an explicit unknown state. Different devices can have different reporting intervals.

A sensor can reconnect and deliver an old observation. If you sort by arrival time alone, a delayed dry reading can replace a newer wet one. Store both in the history. Only the newest valid observation should update the current view. Handle a device clock that jumps ahead as a fault.

## Try it

Use a two-minute lifetime for this exercise. Event A says dry at 07:00. Event B says wet at 07:01. A arrives again at 07:02. At 07:04 no further readings have arrived. Draw the current reading and the incident record after each step.

## Check your reasoning

The display goes from dry to wet, stays wet through the duplicate and becomes unknown when B expires. The incident stays open. Deduplicating a packet, expiring a measurement and resolving an incident are three separate operations.
---
# Listen for an event without keeping a conversation

A short sound in the kitchen resembles an alarm. A television in the next room plays the same tone. What evidence belongs in the household log?

**Rule.** Keep the smallest useful event record and discard unneeded audio.

## Split speech from sound

Use generated test clips. A sound classifier proposes labels such as alarm-like tone, glass-like sound or unknown. A separate speech path handles deliberate requests after push-to-talk or an enabled wake word. One path cannot authorize the other.

Run classification locally. Keep a short working buffer only while needed. A useful record contains the room, label, model version, timestamp and uncertainty. It rarely needs the words spoken around the event. Route private answers to an authenticated personal device.

## Try it

Prepare six labeled examples using synthetic audio. Include a tone, a replay of that tone, a dropped utensil, a glass-like sound, speech and silence. Write down the expected response before running a classifier. Count missed events and false alerts separately. Repeat with the optional microphone muted.

## Check your reasoning

A classifier can recognize a pattern without knowing its source. A replay may deserve a review flag. It cannot prove a real incident or authorize an action. Verify that mute prevents new audio events and that independent alarms still work.
---
# Give the house a limited view

A package disappears from a camera image when someone opens the door. Has it been collected?

**Rule.** Report what was visible and mark gaps in the view as unknown.

## Compare before and after

Use a drawing of a porch with a marked delivery area. Generate three frames. In the first the area is empty. In the second a box is visible. In the third an open door hides most of the area. Mask neighboring spaces before analysis and keep audio disabled.

A useful detector records the region, visibility, time and a proposed object label. It should distinguish a clear empty region from one it cannot inspect. A more capable model cannot recover evidence that the camera never captured.

## Try it

Add a fourth frame with the door closed and the region empty. Write a notification for each frame. Repeat with glare across the area and a moved camera. Decide when the previous region boundaries need recalibration. Compare your decisions with the [SE 601 cleaning exercise](/software-engineering-601/cleaning.html).

## Check your reasoning

The third frame gives no evidence of collection. The fourth supports “the box is no longer visible.” It does not establish who moved it. Keep a short event history and remove the frames after the simulated review.
---
# Detect presence without identifying people

A reading chair is occupied, but the person sitting there has hardly moved. Should the lights turn off?

**Rule.** Separate occupancy, movement and identity in both the data model and the interface.

## Use the least intrusive sensor

A motion event records movement at a particular instant. A presence sensor may also report a stationary occupant. A door contact reports a transition. None of these records alone identifies a resident. A room can also be occupied by more than one person.

Use simulated radar observations for spaces where cameras would be intrusive. Start with a camera-free bedroom and bathroom. For a possible fall, keep a dedicated assistance path available. An absence of movement alone cannot establish that someone fell or is well.

## Try it

Replay an entry, a positive presence reading, ten quiet minutes and a missing heartbeat. Then press the simulated wall switch. Record occupancy, light state and confidence independently. Repeat with two people entering and only one leaving.

## Check your reasoning

Quiet time does not prove vacancy. A stale presence feed becomes unknown. The switch still works. One exit cannot establish an empty room when another person might remain. Use a fresh observation before resuming automatic changes.
---
# Remember incidents without inventing a story

Three microphones report a tone, a resident presses a help button and a controller restarts. How many incidents should the assistant summarize?

**Rule.** Group related evidence without erasing its source or claiming a cause.

## Separate observations from conclusions

Keep an append-only event history, a current view and an incident record. Each serves a different question. What arrived? What is current? What still needs attention? The incident record can point to several observations without copying their raw media.

Use stable source IDs for retries. For records from different sources, compare the site, room, time and event class. A time window can propose a relationship. It cannot prove that a help request and a nearby sound have the same cause.

## Try it

Give the tone events IDs T1, T2 and T3. Give the request ID H1. Replay T2 after the restart. Group the tone observations for presentation while preserving all three IDs. Keep the help request independently actionable. Write a two-sentence handoff for the next operator.

## Check your reasoning

There are four distinct observations. A defensible handoff says “Three sensors reported a similar tone. A separate help request remains open.” The retry adds no incident. Changing the summary must never acknowledge the request.
---
# Respond to a possible emergency

The simulator reports a possible fall. A room speaker asks whether help is needed. Nobody answers. What happens if speech recognition has failed?

**Rule.** Keep emergency response independent of inference, voice recognition and internet access wherever the qualified system supports it.

## Plan the response before the event

Use a fictional response plan with a designated contact, an independent assistance channel and an operator who owns follow-up. Treat a possible fall, a glass-like sound and an independent alarm as distinct signals. A model may add context. Never let it delay, cancel or silence an independent alarm.

A failed microphone, an unanswered question and a clear request for help have different meanings. Do not interpret silence as reassurance. Do not let a voice from a television close an incident. A notification that left a queue is still awaiting acknowledgement.

## Try it

On paper, replay a possible fall with no response, an explicit help request, a smoke alarm with the Studio offline and a glass-like sound with no corroborating observation. For each, record the independent response, the assistant’s permitted message, the acknowledgement and who owns the next step. Simulate every contact. Never place a test emergency call.

## Check your reasoning

Every unresolved request remains visible after a restart. No AI decision interrupts the independent response. If a channel is unavailable, record the gap. This exercise cannot establish medical reliability, fire protection or emergency coverage.
---
# Choose when and where to speak

A guest is in the kitchen when the morning briefing begins. The assistant knows about a delivery, a private appointment and a low freezer temperature. What should it say aloud?

**Rule.** Choose the audience and delivery channel before composing the message.

## Create a delivery policy

Give each event an urgency, allowed audience, expiry and acknowledgement requirement. A routine delivery can wait for quiet hours to end. A personal appointment belongs on a paired device. An equipment warning goes to the responsible person and stays open until handled. Independent alarms always follow their own rules.

Use a microphone satellite for intentional local requests. Treat a Sonos speaker or HomePod as a possible output endpoint. Verify actual support for volume, interruptions and resume on each device. Speaker playback support does not imply access to its microphone.

## Try it

Write one shared announcement and one private message. Send both to a paper queue. Introduce an unavailable speaker, a disconnected phone and a duplicate event. Restore the phone after the appointment reminder expires.

## Check your reasoning

A private message stays private even if its preferred device fails. The expired reminder is discarded. The outstanding equipment warning remains visible. Log the difference between queued, delivered and acknowledged without storing the spoken content.
---
# Coordinate devices without conflicting commands

Apple Home requests a light change. A Google Home routine changes the same light. Someone then uses the wall switch. Which instruction should survive?

**Rule.** Assign one automation owner per behavior and respect manual overrides.

## Follow the physical device

Give the light one stable identity. Map any authorized Matter, Home Assistant, Apple Home or Google Home endpoints to that identity. Different interfaces may expose different capabilities. Keep a capability register for each one. Sharing a device does not automatically synchronize independent routines.

Record a desired state, the most recent observed state and the owner of any temporary override. When a request times out, read the current state before retrying. A permission denial ends the request across every interface.

## Try it

Request 40 percent brightness. Let a second routine request 80 percent. Apply a manual off command before either acknowledgement arrives. Deliver both old acknowledgements out of order. Then present a vacuum request for a zone whose occupancy reading has expired.

## Check your reasoning

The manual override remains in force. An old acknowledgement cannot restart a light. Cleaning waits for a fresh, permitted zone. Compare with the [SE 501 controller lab](/software-engineering-501/05/) and identify which rules must survive a Studio restart.
---
# Make privacy a working control

A guest asks for microphones to be turned off. The dashboard changes to “private.” How would the guest know whether collection actually stopped?

**Rule.** Enforce consent at collection, storage and playback, and test withdrawal.

## Specify each room

Build a permission sheet with one row per room and sensor. Record the purpose, people affected, collection period, retention, allowed readers and physical control. Default optional collection to off until everyone affected has agreed. Give guests an obvious way to request privacy. Leave cameras out of private rooms.

A private mode should stop optional capture at the source, discard pending buffers and prevent background jobs from reusing them. Preserve independent alarms. Make the difference between a requested stop and a confirmed stop visible.

## Try it

Use three fictional events. Start a kitchen sound classification, withdraw permission before it finishes and then disconnect the sensor. Try to read its temporary data from a different household role. Restart the controller while guest mode is active.

## Check your reasoning

The pending result is discarded. The unauthorized read fails. A disconnected sensor cannot confirm its mute state. Show “unverified” and use the physical control. The restart must not silently restore collection. Keep only the minimum evidence needed to audit consent.
---
# Take the system offline in stages

A storm interrupts the internet. Then the Studio stops, a sensor loses power and the home controller reboots. Which services can you still demonstrate?

**Rule.** Test each dependency separately and reject expired work on recovery.

## Break one link at a time

Return to the grid from lesson 1. Keep a simulated local switch, an independent alarm, a room speaker and a remote notification in the test. Record observations before each failure. Start with a working baseline so an earlier fault cannot masquerade as a new outage.

Compare two designs. One runs everything on the Studio. The other places local rules on an independent controller. Separate services still share dependencies such as network equipment and power. Mark those dependencies explicitly.

## Try it

Remove external connectivity, restore it, stop inference, restore it, then restart the controller. Finally combine the faults. Queue a short-lived cleaning request before the outage and advance the simulated clock past its deadline. Restore a backup into an empty test directory.

## Check your reasoning

The stale job never runs. The controller reconciles current readings before resuming routines. Outstanding incidents remain open. Report which functions failed and how long recovery took. If you only drew the sequence, mark it as a design exercise and leave measured times blank.
---
# Capstone · Operate the home for one simulated day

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

# Listen for an event without keeping a conversation

[SE 701](../) · Video lab 03 of 12 · Simulation

[Video](/videos/se701-03.mp4) · [English captions](/videos/se701-03.vtt) · 1:28

A short sound in the kitchen resembles an alarm. A television in the next room plays the same tone. What evidence belongs in the household log?

**Rule.** Keep the smallest useful event record and discard unneeded audio.

## Split speech from sound

Use generated test clips. A sound classifier proposes labels such as alarm-like tone, glass-like sound or unknown. A separate speech path handles deliberate requests after push-to-talk or an enabled wake word. One path cannot authorize the other.

Run classification locally. Keep a short working buffer only while needed. A useful record contains the room, label, model version, timestamp and uncertainty. It rarely needs the words spoken around the event. Route private answers to an authenticated personal device.

## Try it

Prepare six labeled examples using synthetic audio. Include a tone, a replay of that tone, a dropped utensil, a glass-like sound, speech and silence. Write down the expected response before running a classifier. Count missed events and false alerts separately. Repeat with the optional microphone muted.

## Check your reasoning

A classifier can recognize a pattern without knowing its source. A replay may deserve a review flag. It cannot prove a real incident or authorize an action. Verify that mute prevents new audio events and that independent alarms still work.

## Transcript

### A familiar tone

A short sound in the kitchen resembles an alarm. A television in the next room plays the same tone. What evidence belongs in the household log? Keep the smallest useful event record and discard unneeded audio.

### Separate the paths

Use generated test clips. A sound classifier proposes labels such as alarm-like tone, glass-like sound or unknown. A separate speech path handles deliberate requests after push-to-talk or an enabled wake word. One path cannot authorize the other.

### Keep less

Run classification locally. Keep a short working buffer only while needed. A useful record contains the room, label, model version, timestamp and uncertainty. It rarely needs the words spoken around the event. Route private answers to an authenticated personal device.

### Six test clips

Prepare six labeled examples using synthetic audio. Include a tone, a replay of that tone, a dropped utensil, a glass-like sound, speech and silence. Write down the expected response before running a classifier. Count missed events and false alerts separately. Repeat with the optional microphone muted.

### Check the source

A classifier can recognize a pattern without knowing its source. A replay may deserve a review flag. It cannot prove a real incident or authorize an action. Verify that mute prevents new audio events and that independent alarms still work.

[Previous lab](../02/) · [All labs](../) · [Next lab](../04/)

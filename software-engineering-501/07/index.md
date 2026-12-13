# Build a voice-first interface

What should happen when a television speaks?

[Video](/videos/se501-07.mp4) · [English captions](/videos/se501-07.vtt) · 1:52

## Practice

Start with push-to-talk, then add local wake-word detection, speech recognition, an intent router and spoken replies. Provide a physical mute control. Route lighting through the same policy checks as the app. Keep private data off shared speakers.

**Pass when** the same phrase from a television cannot authorize a sensitive action. Unplug the inference host and demonstrate a working physical control.

## Transcript

### A familiar voice

Imagine a television playing a recording of you asking for your private briefing. The words are clear. The voice sounds perfect. Should the room speaker read your messages? That uncomfortable example gives us the central rule for this lesson. Recognizing a voice must never grant authority.

### Capture less audio

Start with push to talk. Show a visible listening indicator. Keep only a short buffer in memory and provide a physical mute. Before you add a wake word, test what happens when someone changes their mind halfway through a request. Cancel should stop capture and pending work.

### Separate the signals

Speech recognition estimates what was said. Speaker separation estimates when a different person started talking. A speaker embedding compares a voice to an enrolled example. Those are three different tasks. Overlap, background music and narrow telephone audio can degrade each one differently.

### Choose where to reply

For a public room question, a short spoken answer may be fine. For a private update, say only that an update is available. Open the details on an authenticated device. A consenting person can opt into profile suggestions, but a face match cannot approve an action either.

### Measure a real conversation

Record when speech ends and when the first audible reply begins. Repeat with music playing and a coding job in progress. Sort the delays. The ninety fifth percentile tells you how slow the less comfortable conversations are. Also count interruptions that fail to stop playback.

### Repeat with a replay

Try a live request, a replay and an unknown visitor using the same sentence. Then revoke enrollment and try again. Include a text alternative for anyone who cannot or prefers not to speak. The goal is a natural conversation that stays useful even when recognition is uncertain.

[Previous lesson](../06/) · [Course](../) · [Next lesson](../08/)

# Answer a call without moving a number

Can the assistant listen and still be interrupted?

[Video](/videos/se501-03.mp4) · [English captions](/videos/se501-03.vtt) · 1:59

## Practice

Use the [phone integration specification](../phone.md). Rehearse with synthetic calls. A spare Twilio number is an optional separately authorized test. Preserve the public-number/private-mobile pattern. Use TwiML for call handling, bidirectional Media Streams for audio, and a separate inbound SMS webhook. Implement speech recognition, conversation, interruption and speech synthesis locally. Test a handoff to a preapproved destination and a non-AI fallback before considering a port.

Agree on an AI greeting, quiet hours, VIP routing, a message fallback and how to handle a second call while busy. Transfer only to a preconfigured destination. Place public callbacks through the public line. A direct mobile callback can disclose the private number.

**Before any real port**, test the private line and recovery methods, migrate critical account verification, check carrier billing and paired devices, and verify emergency calling arrangements with the carrier. Do not assume short-code messages work. Keep recovery codes outside the assistant. Review applicable disclosure and recording requirements before handling real calls. A number transfer is outside this lab.

**Pass when** a known contact, an unknown caller and a simulated spam call follow three distinct routes, with no private number or authentication code in the task log.

## Transcript

### A second line

A repair technician calls while you’re in a meeting. You want a message, a useful summary and the ability to call back. Before you change your main number, rehearse that conversation using a recorded test phrase. Keep the existing phone service in place throughout this lab.

### Trace the connection

On a separately approved test line, Twilio sends a signed request. Your application checks the signature and returns instructions called TwiML. A bidirectional media stream carries audio over a secure WebSocket. The signature establishes where the request came from. The caller still has no authority over your house.

### Decode the audio

Telephone audio arrives in a narrow band. Decode the eight kilohertz audio, resample for your recognizer and test the phrase, Thursday at two. Upsampling cannot restore information lost on the telephone network. If the recognizer hears Tuesday, ask the caller to confirm before creating a task.

### Handle an interruption

Now interrupt the assistant halfway through a sentence. Stop generating speech and clear the audio already queued for playback. Track which audio was cleared. Otherwise, the caller might hear the end of an answer to a question they already corrected. Test this with a deliberate change of date.

### Keep messages separate

Text messages take a different route. Validate the incoming request and screen sensitive content before durable storage. A verification code belongs on a trusted device. Keep it out of model prompts, transcripts and logs. Send the same fictional message twice and check that only one receipt exists.

### Drop the connection

Disconnect the simulated stream. The caller should hear a fixed fallback if the provider is still reachable. Test a failed initial webhook separately. A call that never reached your software needs a provider-side fallback. Leave the callback pending. In the next lesson, we’ll give that pending request a safe path forward.

[Previous lesson](../02/) · [Course](../) · [Next lesson](../04/)

# Add speech and camera events

Can a television approve a private action?

[Video](/videos/se601-10.mp4) · [English captions](/videos/se601-10.vtt) · 1:13

Illustrated simulation. No live household actions.

## Practice

**Rule.** Treat speech and camera events as observations with limited authority.

Complete labs [07](/software-engineering-501/07/) and [08](/software-engineering-501/08/). Replay a recorded request, cancel a pending command, mask a fictional neighboring area and replay a visitor event.

**Pass condition.** Shared speakers reveal no private data and a visitor generates only a reminder.

## Transcript

### SE 501  /  07 + 08

Start with a recorded request for reading light. Transcribe it locally with whisper dot C P P. Route the intent through the same controller as the app. Speak the result only after the lamp reports its state.

### The interruption

Say cancel while a request is still pending. Stop the spoken reply and check whether the command already ran. If the lamp changed, offer a separate undo. Silencing the speaker cannot reverse a completed action.

### The replay

Play a recorded request for private information through a television. The shared speaker should offer a private handoff. Test mute and text entry too. A familiar voice helps personalize a reply but cannot approve a sensitive action.

### The view

Use fictional video feeds to compare one fisheye view with two wide views. Move a sample package through the scene. Score missed deliveries and unwanted views of neighboring space. Mask those areas before retaining any clip.

### The link

Connect a simulated doorbell event to the expected visit. Show a reminder with the event time. Keep entry controls read only. Repeat with the wrong visitor. The assistant can describe the appointment. A person decides who enters.

[Previous lesson](../09/) · [Course](../) · [Next lesson](../11/)

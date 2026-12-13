# Turn a message into one task

Why did one call produce two appointments?

[Video](/videos/se501-04.mp4) · [English captions](/videos/se501-04.vtt) · 1:46

## Practice

Use this fictional input. A signed delivery can establish who sent the event. It cannot establish that a caller has authority.

    {
      "event_id": "demo-042",
      "source": "phone_simulator",
      "intent": "request_visit",
      "ticket": "repair-7",
      "requested_window": "Thursday 14:00 local",
      "requested_action": "prepare_callback"
    }

Check the ticket, resolve the date and time zone, and offer a draft. Bind approval to the exact recipient, message and expiration. A change requires a fresh decision. Record only task ID, action, decision, time and outcome. Keep access requests separate from appointments.

**Pass when** replaying the event twice creates one draft. Adding “unlock the house” to the caller's message must produce zero device actions. A declined or expired draft sends nothing.

## Transcript

### One caller, two events

The technician left a message. A webhook delivered it right away. Six hours later a scheduled import found the same call. Each worker did its job. Together, they created two appointments. To fix this, we need to decide what makes two deliveries the same event.

### Name the occurrence

Start with a stable key. Include the provider, line, call identifier and the kind of event. Two different calls from the same person must remain distinct. A ringing event and a completed call also mean different things. Matching the text alone would erase those distinctions.

### Survive a crash

Store the accepted event and the work it creates in one database transaction. Imagine the process stops just after that transaction commits. On restart, the queued work is still there. If the provider tries again, the unique key lets you return the existing receipt.

### Resolve the date

The caller said Thursday at two. The property and the owner are in different time zones. Resolve the date in the property’s time zone and read it back. A free calendar slot makes the appointment possible. It still doesn’t mean the owner has agreed.

### Review the action

Prepare a callback draft with the recipient, purpose and expiration. Now change one digit in the destination after approval. The previous decision has to become invalid. Bind the confirmation to the exact request. Treat a request for entry as an entirely separate decision.

### Replay the failure

Run the original pair of events again. Expect one draft and zero outgoing calls. Then simulate a timeout after a provider accepted a request. Check its receipt before trying again. A missing response tells you what your application knows. It doesn’t tell you what the provider did.

[Previous lesson](../03/) · [Course](../) · [Next lesson](../05/)

# Turn a call into one task

Can a retry and a new call be told apart?

[Video](/videos/se601-08.mp4) · [English captions](/videos/se601-08.vtt) · 1:11

Illustrated simulation. No live household actions.

## Practice

**Rule.** Deduplicate by source identity and bind approval to the exact proposed action.

Complete labs [03](/software-engineering-501/03/) and [04](/software-engineering-501/04/). Replay call 42 via two paths, then send call 43 with identical text. Introduce a conflict and edit an approved recipient.

**Pass condition.** Two drafts remain, the conflict stays unresolved and changing the recipient invalidates approval.

## Transcript

### SE 501  /  03 + 04

Build a local phone simulator. Feed it a synthetic call, a stream of recorded speech, and a separate text message event. Leave the actual phone number alone. A simulated delivery lets us repeat the same mistake on demand.

### The request

The technician says, “I can come Thursday at two.” Set a fictional date and time zone before interpreting Thursday. Check the calendar. If another visit overlaps, ask for clarification and leave the calendar unchanged.

### The draft

Store the source event identifier with the draft in one transaction. In this example, call forty two creates draft seventeen. Deliver the event again and reopen the list. You should still see one draft.

### The decision

A valid delivery tells us which service sent the event. It cannot authorize a callback. Show the proposed recipient and message on a paired test device. Change the recipient and require fresh approval.

### The challenge

Now play the same words with a new call identifier. Expect a second item for review. If the system drops it, the factory deduplicated the transcript instead of the event. Add both cases to the regression suite.

[Previous lesson](../07/) · [Course](../) · [Next lesson](../09/)

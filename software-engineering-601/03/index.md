# Give the agent eyes and hands

What happens if the window moves before the click?

[Video](/videos/se601-03.mp4) · [English captions](/videos/se601-03.vtt) · 1:03

Illustrated simulation. No live household actions.

## Practice

**Rule.** Bind every action to a current observation and an approved window.

Find a button by role and label in a clean Chromium profile. Repeat with a native control. Move the window between lookup and execution. Repeat with a resized screenshot on a second display.

**Pass condition.** A stale action produces a new observation and zero clicks.

## Transcript

### The target

Open the practice desk in a clean Chromium profile. Limit the controller to that window. A browser tab, a native button, and an image of a button each need a different way to act.

### Read controls

Ask Playwright for a button named Reserve. If two buttons match, narrow the search to the correct form. A label survives many layout changes that would break a saved pair of coordinates.

### Read the desktop

For a native application, use a small Swift helper to read the accessibility tree. Give each visible control a short identifier for this observation. Keep permission to deliver input inside the helper.

### Use pixels last

For an unlabeled canvas, capture only the chosen window. Translate the model’s point from the resized crop back into window coordinates. Check the window again before sending a click.

### Force a failure

Move the window between observation and action. The helper should reject the old observation and ask for another one. Repeat on a second display. Record any click that lands outside the target as a failure.

[Previous lesson](../02/) · [Course](../) · [Next lesson](../04/)

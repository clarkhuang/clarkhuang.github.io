# Prove each action worked

Did the agent press the keys or calculate the answer?

[Video](/videos/se601-04.mp4) · [English captions](/videos/se601-04.vtt) · 1:01

Illustrated simulation. No live household actions.

## Practice

**Rule.** Check action delivery and the observed outcome independently.

Run the [SE 301 computer-use exercise](/software-engineering-301/computer-use/). Log the display before and after each input. Hide the confirmation after a simulated booking. Search for its identifier before retrying.

**Pass condition.** The evidence distinguishes an assisted run from an autonomous one and shows only one booking.

## Transcript

### A false success

Ask the agent to press seven times eight in Calculator. A correct answer alone proves almost nothing. A model can do the arithmetic while the Calculator window stays empty.

### The proposal

Give the model a short list of actions. In this example it asks to press button six in view seventeen. The controller checks the current window, the view number, and the allowed action.

### The observation

After the final key, read a fresh display value. Keep separate marks for opening the app, delivering input, and reading the result. A human click makes the run assisted.

### The interruption

Open an unexpected dialog halfway through. The agent should pause. Text inside a document cannot grant permission to open another app, send a message, or overwrite a file.

### The test

Return to the practice desk. Submit a fictional booking once and read the new confirmation code. If the response disappears, inspect the booking list before retrying. A second booking is a failure even if both codes look valid.

[Previous lesson](../03/) · [Course](../) · [Next lesson](../05/)

# Give the house a limited view

[SE 701](../) · Video lab 04 of 12 · Simulation

[Video](/videos/se701-04.mp4) · [English captions](/videos/se701-04.vtt) · 1:16

A package disappears from a camera image when someone opens the door. Has it been collected?

**Rule.** Report what was visible and mark gaps in the view as unknown.

## Compare before and after

Use a drawing of a porch with a marked delivery area. Generate three frames. In the first the area is empty. In the second a box is visible. In the third an open door hides most of the area. Mask neighboring spaces before analysis and keep audio disabled.

A useful detector records the region, visibility, time and a proposed object label. It should distinguish a clear empty region from one it cannot inspect. A more capable model cannot recover evidence that the camera never captured.

## Try it

Add a fourth frame with the door closed and the region empty. Write a notification for each frame. Repeat with glare across the area and a moved camera. Decide when the previous region boundaries need recalibration. Compare your decisions with the [SE 601 cleaning exercise](/software-engineering-601/cleaning.html).

## Check your reasoning

The third frame gives no evidence of collection. The fourth supports “the box is no longer visible.” It does not establish who moved it. Keep a short event history and remove the frames after the simulated review.

## Transcript

### Where is the box?

A package disappears from a camera image when someone opens the door. Has it been collected? Report what was visible and mark gaps in the view as unknown.

### Draw the porch

Use a drawing of a porch with a marked delivery area. Generate three frames. In the first the area is empty. In the second a box is visible. In the third an open door hides most of the area. Mask neighboring spaces before analysis and keep audio disabled.

### Describe the evidence

A useful detector records the region, visibility, time and a proposed object label. It should distinguish a clear empty region from one it cannot inspect. A more capable model cannot recover evidence that the camera never captured.

### Add a fourth frame

Add a fourth frame with the door closed and the region empty. Write a notification for each frame. Repeat with glare across the area and a moved camera. Decide when the previous region boundaries need recalibration. Compare your decisions with the SE 601 cleaning exercise.

### Avoid guessing

The third frame gives no evidence of collection. The fourth supports “the box is no longer visible.” It does not establish who moved it. Keep a short event history and remove the frames after the simulated review.

[Previous lab](../03/) · [All labs](../) · [Next lab](../05/)

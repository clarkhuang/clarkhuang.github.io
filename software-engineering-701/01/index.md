# Draw the boundary of an aware home

[SE 701](../) · Video lab 01 of 12 · Simulation

[Video](/videos/se701-01.mp4) · [English captions](/videos/se701-01.vtt) · 1:21

At 7:10 a kitchen sensor reports water. The Mac Studio is restarting. What should still happen?

**Rule.** Give every essential function an owner that works without the AI.

## Start with the failure

Draw three boxes. The first contains the independent alarm and manual controls. The second contains a local controller that records observations and runs ordinary rules. The third contains an assistant that can summarize events and propose work. Give the assistant read access to selected records and a narrow way to request actions.

Follow the kitchen event. The independent alarm sounds. The controller records a wet reading. When the Studio returns, it can explain what happened. If the controller also goes down, the alarm still has a job.

## Try it

Make a grid with rows for the alarm, a wall switch, a phone notification and a spoken summary. Give it three columns for internet loss, Studio shutdown and controller shutdown. Write “works,” “unavailable” or “untested” in each cell. Name the dependency behind each answer.

## Check your reasoning

A phone alert that relies on a remote service belongs in the unavailable column during an internet outage unless you can demonstrate another path. A silent speaker tells you nothing about the floor. Carry the grid into the final exam.

## Transcript

### A wet floor

At 7:10 a kitchen sensor reports water. The Mac Studio is restarting. What should still happen? Give every essential function an owner that works without the AI.

### Three owners

Draw three boxes. The first contains the independent alarm and manual controls. The second contains a local controller that records observations and runs ordinary rules. The third contains an assistant that can summarize events and propose work. Give the assistant read access to selected records and a narrow way to request actions.

### During restart

Follow the kitchen event. The independent alarm sounds. The controller records a wet reading. When the Studio returns, it can explain what happened. If the controller also goes down, the alarm still has a job.

### Remove one dependency

Make a grid with rows for the alarm, a wall switch, a phone notification and a spoken summary. Give it three columns for internet loss, Studio shutdown and controller shutdown. Write “works,” “unavailable” or “untested” in each cell. Name the dependency behind each answer.

### What survives?

A phone alert that relies on a remote service belongs in the unavailable column during an internet outage unless you can demonstrate another path. A silent speaker tells you nothing about the floor. Carry the grid into the final exam.

[All labs](../) · [Next lab](../02/)

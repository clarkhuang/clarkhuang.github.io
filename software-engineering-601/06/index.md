# Scale to the Mac Studio

When does a larger model earn its memory?

[Video](/videos/se601-06.mp4) · [English captions](/videos/se601-06.vtt) · 1:08

Illustrated simulation. No live household actions.

## Practice

**Rule.** Compare identical tasks and include failures and waiting time.

Run the [hardware trials](../../software-engineering-601/architecture.md) on the laptop. Keep the inputs and scoring fixed for the Studio. Introduce a render while a voice request is pending. Queue desktop access so two workers cannot type at once.

**Pass condition.** A comparison records both error counts and latency, with unrun trials marked pending.

## Transcript

### A fair comparison

Save the laptop trials before changing machines. Use the same practice forms, window sizes, and failure cases on the Studio. Change one variable at a time so a better score tells you something.

### The fast path

On the planned five hundred twelve gigabyte Studio with eighty GPU cores, keep the small model for routine controls. Run the original trial first. More memory gives you options. It cannot guarantee a faster click.

### The harder case

Try a thirty two billion parameter vision model on a crowded editor. Ask it to find the selected clip after a panel moves. Measure correct selections and waiting time against the smaller model.

### The planner

Test the larger mixture of experts model on a difficult design review. Budget for weights, image processing, context, and the editor itself. Keep it only if it finds important errors that the smaller model missed.

### One desktop

Build and test separate changes in parallel checkouts. Queue visible desktop actions behind a single lock. Start a render during a voice request. If speech stalls, pause background work and repeat the trial.

[Previous lesson](../05/) · [Course](../) · [Next lesson](../07/)

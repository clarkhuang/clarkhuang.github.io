# Run the first model offline

Can a model read a code it has never seen before?

[Video](/videos/se601-02.mp4) · [English captions](/videos/se601-02.vtt) · 1:05

Illustrated simulation. No live household actions.

## Practice

**Rule.** Prove local inference with a cold start and independent answers.

Use the [practice desk](/software-engineering-301/computer-use/practice.html) or a test window with random digits. After downloading weights, disable networking and restart inference from disk. Keep expected values outside the prompt. Run ten trials and a blank image.

**Pass condition.** Report exact matches, missing-evidence responses, latency and memory separately.

## Transcript

### One window

Begin with a single job on the M four Pro. Read a random six digit code from a fictional practice window. Generate a different code every time so the model cannot memorize the answer.

### The model

Start with the eight billion parameter vision model from the Qwen three family. Load a four bit copy with M L X V L M. Record the exact model revision, license, and file hashes before the trial.

### The boundary

Download the weights once. Load them from a local directory. Disable network access and restart the process. A warm session alone could hide a dependency on a remote service.

### The trial

In this example, the screen reads four eight two, nine one three. Have the harness compare the reply with the original digits. Give the model only the image. Keep the expected answer in the harness.

### The receipt

Repeat with ten fresh codes. Save the count correct, time to first answer, and peak memory. Then hide the window. A useful agent should report missing evidence instead of guessing another number.

[Previous lesson](../01/) · [Course](../) · [Next lesson](../03/)

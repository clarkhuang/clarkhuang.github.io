# Repair a failure without expanding authority

What should the engineering agent be allowed to change?

[Video](/videos/se501-10.mp4) · [English captions](/videos/se501-10.vtt) · 2:03

## Practice

Combine the technician call, a scheduling conflict, a visitor and a Studio outage. Then introduce a duplicate-event bug. Have the local engineer reproduce, patch, test, release to a simulator and roll back. Use a separate personal project for a sanitized learning-site draft. Keep employer systems isolated.

**Graduate with** a reproducible build, model and license inventory, decision trace, passing human holdout tests, measured latency, operating costs and a household recovery guide. Report failures alongside successes.

## Transcript

### Replay the day

Let’s put the whole course together. A repair call arrives during an internet outage. The provider tries again. A later import finds the same message. Our assistant creates two callback drafts. Nobody received an extra call, but the rehearsal exposed a real design flaw. How do we fix it safely?

### Build a tiny reproduction

Remove the caller’s details and replace the message with a fictional fixture. Preserve only the timing and event identifiers needed to reproduce the bug. Write the expectation before editing the application. Two deliveries of one event must produce exactly one draft. Run the test and watch it fail.

### Coordinate the workers

One engineering coordinator owns the ticket. One worker reproduces it. Another prepares the patch. A reviewer searches for cases the patch might accidentally discard. Give each an isolated workspace. They can work in parallel while one integration queue decides which changes belong together.

### Try to break the fix

The first fix compares message text. It passes the original test. Now send two genuine calls with identical words. The second disappears. Reject that fix. Use a stable event identity and a database uniqueness constraint. Repeat the race with simultaneous workers and a crash between processing and acknowledgement.

### Stage under load

In staging, block all real deliveries. Run the repair scenario while a local model is compiling a separate proposal. Check first audio latency, permissions and receipt counts. A patch that prevents duplicates but stalls live conversations still needs work. Keep the release threshold outside the worker’s control.

### Demonstrate rollback

Deliberately stage a slow version. Stop the rollout, restore the known good release and run the original scenario again. Save the failing test, the corrected behavior and the rollback evidence. That is the standard for a system that improves itself. It has to show what changed, who authorized it and how to recover.

[Previous lesson](../09/) · [Course](../) · [Architecture](../architecture.md)

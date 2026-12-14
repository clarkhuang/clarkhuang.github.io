# Repair the system under failure

Can the factory repair a bug without more privileges?

[Video](/videos/se601-11.mp4) · [English captions](/videos/se601-11.vtt) · 1:14

Illustrated simulation. No live household actions.

## Practice

**Rule.** Reproduce with synthetic inputs and test rollback before promotion.

Complete labs [09](/software-engineering-501/09/) and [10](/software-engineering-501/10/). Disconnect the simulated network, inject a stale reading and replay the duplicate import. Capture a failing test, patch it, stage the change and restore the prior package.

**Pass condition.** Independent alerts survive, records remain readable and the repair needs no new permissions.

## Transcript

### SE 501  /  09 + 10

Disconnect the simulated internet link. Inject a leak, a cold room, and an expired sensor reading. Check which local alerts still arrive. Keep independent alarms available and treat an old reading as unknown.

### The restart

Pause inference first. Reboot the test host and check which services recover before desktop login. Restore a configuration backup into a spare test directory. Compare device identifiers and rules before reconnecting any simulator.

### The bug

During the outage the phone service retries. Later, an import delivers the same call through a second path. Two drafts appear. Give the factory a minimal fictional reproduction that preserves the original event identifier.

### The patch

Watch the test fail before accepting a patch. Ask the reviewer to send two genuinely different calls as well. A fix that drops every second message would pass the first test and fail the second.

### The rollback

Release the patch to the simulator. Restore the previous package and verify that the data remains readable. Repeat the repair without granting the engineer access to private messages. Record the rollback time and any missing events.

[Previous lesson](../10/) · [Course](../) · [Next lesson](../12/)

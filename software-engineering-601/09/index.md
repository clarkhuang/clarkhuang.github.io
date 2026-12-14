# Build the controller and clients

What does a successful request prove about a lamp?

[Video](/videos/se601-09.mp4) · [English captions](/videos/se601-09.vtt) · 1:09

Illustrated simulation. No live household actions.

## Practice

**Rule.** Keep requested, observed and stale state separate.

Complete labs [05](/software-engineering-501/05/) and [06](/software-engineering-501/06/). Freeze a fictional lamp, request 40 percent brightness, expire the observation and compare the web and Flutter views. Apply a manual override.

**Pass condition.** Both clients show unknown during the gap and agree after the manual update.

## Transcript

### SE 501  /  05 + 06

Ask the factory to build a simulated lamp, a web console, and a Flutter room view. Give the lamp a stable identifier. Discovery adds a candidate. An explicit pairing step decides whether the controller trusts it.

### The contract

Publish the lamp’s supported operations. Have the web client request forty percent brightness. Try an unsupported command as well. The controller should reject it before the device driver receives anything.

### The delay

Freeze the simulator before it reports back. Show the pending request beside the last observed value. Let the observation expire. Both screens should now say unknown. A successful network response cannot prove the room got brighter.

### The override

Release the simulator and start an evening scene. Then use the simulated wall switch. The manual change wins. Watch the event reach both clients and check that the scene does not immediately undo it.

### The proof

Turn off the model server and disconnect the internet. Repeat the switch test. Save the event order and both screen readings. This is why the controller owns ordinary rules and the model only proposes requests.

[Previous lesson](../08/) · [Course](../) · [Next lesson](../10/)

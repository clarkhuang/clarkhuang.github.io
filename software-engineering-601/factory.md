# How the factory builds SE 501

[SE 601](index.md) · [Local agent](architecture.md) · [Household simulator](replay.md)

The factory is a set of local workers that turn a human requirement into a tested software change. The first ticket asks for one draft when the same call arrives twice. The final test removes the entire factory and tries the call again.

## Separate three workspaces

- **Engineering.** Start with an empty repository and a human-written brief. Keep this hosted-AI course, sample code and reference solutions outside the assessed build. A local planner proposes two designs. A worker edits a disposable checkout. Give it named tests and a bounded file adapter. Keep credentials and the operating home out of reach.
- **Staging.** A fresh reviewer compares the patch with an unseen example. One integration queue assembles the candidate. Run it against synthetic devices and preserve the previous package and reversible data migration. Require the operator to approve the exact revision before promoting it to the simulated runtime.
- **Runtime.** Use separate identities, data directories and services. The controller owns device rules. The assistant can request an action. It cannot change permissions, edit code or deploy a repair. A failed deployment must leave the manual controls available.

## Ten delivery tickets

Each row links to the corresponding SE 501 assignment. Deliver the smallest working slice first. Record the input, result and failure evidence before moving on.

| Ticket | Deliverable | Hidden test |
|---|---|---|
| [01 Local inference](/software-engineering-501/01/) | Model manifest, two designs and an offline restart | Remove access to a cached remote service |
| [02 Specialists](/software-engineering-501/02/) | Property, Travel, Health, Finance, Tax, Learning and Work roles | Expire a temporary project and replay its link |
| [03 Phone](/software-engineering-501/03/) | Synthetic call and text adapters, interruptible audio | Interrupt a reply and disconnect the caller |
| [04 Tasks](/software-engineering-501/04/) | Transactional event log and callback draft | Deliver one call twice, then a second call with the same words |
| [05 Controller](/software-engineering-501/05/) | Registry, pairing, capabilities and manual switch | Discover an unknown device with a familiar name |
| [06 Clients](/software-engineering-501/06/) | Web console and Flutter room view sharing observed state | Delay an acknowledgement, then operate the switch |
| [07 Voice](/software-engineering-501/07/) | Push-to-talk, local whisper.cpp, Kokoro, mute and text fallback | Replay a private request from a television |
| [08 Cameras](/software-engineering-501/08/) | Masked synthetic feeds and visitor reminder | Substitute another visitor and check that entry stays manual |
| [09 Outage](/software-engineering-501/09/) | Backup, independent alerts and recovery log | Fail both simulated network paths, then restart without login |
| [10 Maintenance](/software-engineering-501/10/) | Minimal bug report, regression test, patch and rollback | Replay a late import after restoring old data |

For the phone exercise, use the original provider event ID across retries and imports. Commit that key and the draft together. A text hash would discard two callers who said the same thing. Store approvals against the draft revision, recipient, action and expiry. Editing any of them requires a new decision.

## Final exam

1. Block outbound network access. Rebuild from local dependencies. Record source revision, licensing, model digests, build logs, test failures, human assistance, elapsed time and operating costs. Label any missing provenance unverified.
2. Stop the planner, worker, input helper and deployment queue. Confirm their processes have exited. Replay the call, resolve a fictional conflict, approve one simulated callback and inject a doorbell event. Expect one visit reminder and no entry action.
3. Stop household inference. Use a wall switch and trigger a leak alarm. Test a stale sensor. Restore service and verify that no expired request is executed.
4. Restore a backup to a spare directory. Verify identities, rules and pending work. Repeat at a second fictional site. Isolate the first site and expire a guest session at the third. Each site needs independent local controls.

Grade **local construction** and **independent operation** separately. An operational demo alone cannot establish who wrote the software. The [SE 501 handbook](/software-engineering-501/handbook.md) has the full qualification procedure.

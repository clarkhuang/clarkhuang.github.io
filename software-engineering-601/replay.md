# Run a household simulation

[SE 601](index.md) · [Final exam](factory.md#final-exam) · [Inventory](inventory.md) · [Camera exercise](cleaning.md)

**Simulation only.** This browser exercise uses fictional events and in-memory rules. Nothing connects to a model, appliance, scanner or message service. Reloading clears the exercise. It illustrates expected behavior, without providing evidence that an independent factory has passed the exam.

1. Stop the factory. Deliver call 42 twice. Add call 43 with the same words. Expect two drafts.
2. The receipt lists two cartons. Scan A, retry A and scan B. Expect two confirmed units. The receipt adds no extra stock.
3. Try a spill, then dry crumbs. A spill must leave the vacuum idle. Only a fresh, clear simulated zone is eligible.
4. Disable inference. Try dry crumbs again and trigger a leak. The cleaning proposal pauses and the independent alarm still works. Expire the temperature reading. The display must report unknown.

The HTML version has interactive buttons. For a paper exercise, write the expected state after each event and compare it with the four outcomes above.

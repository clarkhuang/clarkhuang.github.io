# Take the system offline in stages

[SE 701](../) · Written lab 11 of 12 · Simulation

A storm interrupts the internet. Then the Studio stops, a sensor loses power and the home controller reboots. Which services can you still demonstrate?

**Rule.** Test each dependency separately and reject expired work on recovery.

## Break one link at a time

Return to the grid from lesson 1. Keep a simulated local switch, an independent alarm, a room speaker and a remote notification in the test. Record observations before each failure. Start with a working baseline so an earlier fault cannot masquerade as a new outage.

Compare two designs. One runs everything on the Studio. The other places local rules on an independent controller. Separate services still share dependencies such as network equipment and power. Mark those dependencies explicitly.

## Try it

Remove external connectivity, restore it, stop inference, restore it, then restart the controller. Finally combine the faults. Queue a short-lived cleaning request before the outage and advance the simulated clock past its deadline. Restore a backup into an empty test directory.

## Check your reasoning

The stale job never runs. The controller reconciles current readings before resuming routines. Outstanding incidents remain open. Report which functions failed and how long recovery took. If you only drew the sequence, mark it as a design exercise and leave measured times blank.

[Previous lab](../10/) · [All labs](../) · [Next lab](../12/)

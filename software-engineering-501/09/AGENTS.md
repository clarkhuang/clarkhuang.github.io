# SE 501 · Rehearse an internet outage

Use synthetic exercises only. Read ../AGENTS.md and index.md.

Now disconnect every internet link. The local switch and independent alarms should continue. Store events locally. When connectivity returns, reconcile what actually happened and discard expired commands. A reconnect is a good reason to refresh the state of a door. It is never a reason to replay an old entry request.

# SE 501 · Answer a call without moving a number

Use synthetic exercises only. Read ../AGENTS.md and index.md.

Disconnect the simulated stream. The caller should hear a fixed fallback if the provider is still reachable. Test a failed initial webhook separately. A call that never reached your software needs a provider-side fallback. Leave the callback pending. In the next lesson, we’ll give that pending request a safe path forward.

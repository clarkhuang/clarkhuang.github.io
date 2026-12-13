# SE501 · Build locally, operate by voice

[Course](../../software-engineering-501/index.md) · [Build protocol](../../software-engineering-501/build.md)

## Opening sequence

Ask for a voice briefing, disconnect the builder, then change a light. Show a phone caller requesting a visit and the owner's private approval for a callback. End with a denied door request.

```mermaid
flowchart TD
    B[Human brief] --> S[Mac Studio local coding model]
    S --> T[Offline tests and review]
    T -->|Signed release| M[Mac mini runtime]
    W[Room microphone] --> V[Local speech pipeline]
    C[Public caller] --> P[Twilio media relay]
    P --> V
    V --> M
    M --> A[Local assistant]
    A --> G[Policy and MCP tools]
    I[Private iPhone approvals] --> G
    G --> H[Home rules and drivers]
    G --> D[Personal task queue]
    H --> R[Observed device state]
    R --> V
```

Speech, policy, assistant, queue and home services run on the Mini. Separate caller and resident permissions. No caller path to device commands. Record failure drills with fictional data. Never put real household details in course media.

Run `python3 lesson-sources/se501/publish_page.py` with Python-Markdown installed and `python3 sitegen/check_site.py .` from the repository root. Keep unlisted pending review.

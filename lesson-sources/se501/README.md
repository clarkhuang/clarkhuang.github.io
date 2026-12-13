# SE501 · Design and recording outline

[Ten lessons](../../software-engineering-501/index.md) · [Build sheet](../../software-engineering-501/build.md)

## Opening animation storyboard

Follow one fictional call. Highlight only the path that is active. Pause at the approval decision. Replay the event after the Studio goes offline, then operate the wall control.

```mermaid
flowchart TD
    C[Public caller] --> B[Bland or simulated call]
    B --> D[Message intake]
    D --> G[Grok Bot]
    D -. alternative .-> O[Goose]
    O --> M[Local model]
    G --> Q[Household task queue]
    O --> Q
    Q --> R[Owner review on private phone]
    R -->|One callback| B
    R -->|Approved scene| P[Household policy service]
    P --> H[Home Assistant]
    W[Wall controls] --> H
    H --> L[Lights]
    H --> N[Status notification]
    N --> R
```

The two assistant routes are alternatives. External call intake can only create a draft. A scene requires a separate trusted request. No access control action is exposed. Show a different color for a human approval and a device observation. Use synthetic data for all recordings.

## Production checklist

- Before filming, verify the phone plan and call transfer features with a spare line. If unavailable, label the demo as simulated throughout.
- Record manual, network-down and assistant-down paths in each physical lab.
- Capture metrics on actual hardware and distinguish the model processing time from tool and approval time.
- Review transcripts and stills for identifying details before release.
- Run `python3 lesson-sources/se501/publish_page.py` and `python3 sitegen/check_site.py .` after editing the Markdown. Keep previews unlisted until editorial review.

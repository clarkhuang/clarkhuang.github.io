# AI Tips 30 render source

- scenes.json: six scenes, each [title, label, line, line, line, narration].
- chapters.json: chapter titles, one per scene. Start times come from the rendered VTT.
- build.py: reuses ../ai-tips-19/render.py (same layout, xAI TTS voice, speed 0.95, 1280x720 25 fps, AAC 48 kHz mono, fast-start). The six chapters are then embedded in the MP4 from the VTT scene starts.

Run from the repo root with VIDEO_FONT_DIR pointing at Arial, Arial Bold, Georgia and Courier New Bold, and XAI_API_KEY in the environment:

    VIDEO_FONT_DIR=/path/to/fonts python3 lesson-sources/ai-tips-30/build.py

The script was cold-reviewed twice with Claude (fable) before narration; round 1's unbelievable example, two-sentences mismatch and on-screen alignment fixes and round 2's pronoun, long-distance movers, quoted-prompt and sentence-or-two fixes were applied. Tip 26 ("Don't Let It Guess") is about details the AI fills in; this tip is about a misreading the AI may not know it made, caught by asking for a short say-back before the long answer.

# AI Tips 25 render source

- scenes.json: six scenes, each [title, label, line, line, line, narration].
- chapters.json: chapter titles, one per scene. Start times come from the rendered VTT.
- build.py: reuses ../ai-tips-19/render.py (same layout, xAI TTS voice, speed 0.95, 1280x720 25 fps, AAC 48 kHz mono, fast-start).

Run from the repo root with VIDEO_FONT_DIR pointing at Arial, Arial Bold, Georgia and Courier New Bold, and XAI_API_KEY in the environment:

    VIDEO_FONT_DIR=/path/to/fonts python3 lesson-sources/ai-tips-25/build.py

The script was cold-reviewed twice with Claude (fable) before narration; the first round needed fixes, the second returned clean, and one optional wording fix was applied. Tip 13 ("Open the Source") is about citations that may be invented; this tip is about real links whose pages do not support the answer.

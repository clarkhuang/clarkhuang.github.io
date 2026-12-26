# AI Tips 28 render source

- scenes.json: six scenes, each [title, label, line, line, line, narration].
- chapters.json: chapter titles, one per scene. Start times come from the rendered VTT.
- build.py: reuses ../ai-tips-19/render.py (same layout, xAI TTS voice, speed 0.95, 1280x720 25 fps, AAC 48 kHz mono, fast-start). The six chapters are then embedded in the MP4 from the VTT scene starts.

Run from the repo root with VIDEO_FONT_DIR pointing at Arial, Arial Bold, Georgia and Courier New Bold, and XAI_API_KEY in the environment:

    VIDEO_FONT_DIR=/path/to/fonts python3 lesson-sources/ai-tips-28/build.py

The script was cold-reviewed twice with Claude (fable) before narration; round 1's on-screen, "use an example" and summary fixes and round 2's optional wording polish were applied. Tip 27 ("Show One Good Example") is about matching a sample's tone and format; this tip is about naming who will read the answer.

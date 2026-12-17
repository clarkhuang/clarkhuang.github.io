# SE 301 Lesson 4 video primer — build notes

Output: `videos/se301-04-clarkbot.mp4` (1280x720, 25 fps, H.264 High yuv420p, AAC 48 kHz mono, faststart), `videos/se301-04-clarkbot.vtt`, `videos/posters/se301-04-clarkbot.jpg`, and `chapters.json` here.

- `scenes.json`: one entry per scene. `say` is the caption and transcript text; `tts` (optional) is the same sentence spelled for the voice (for example "clarkbot dot A I", "Lite L L M"). `kind` picks the animated diagram in `render.py`.
- `render.py`: draws every frame with PIL (boxes fade in, packets move along arrows, code types, bars grow) and pipes raw frames to ffmpeg per scene with the narration, then concatenates scenes. Captions are timed per sentence from the measured clip length.
- Narration: xAI TTS, Clark's AI voice, speed 0.95, language en. The key is read by `../xai_narration.py` (XAI_API_KEY or macOS Keychain) and never written. Clips are cached by text hash in `TTS_CACHE`.
- Script review: an independent model review checked every line against the lesson (fixes applied: FAQ wording, planned-not-live tense, AI Gateway wording, TTS spellings). A video review flagged the "cloudflared" pronunciation, fixed via the `tts` spelling.

Rebuild:

```
VIDEO_FONT_DIR=/path/to/fonts TTS_CACHE=/tmp/se301-04-tts python3 lesson-sources/se301-04/render.py
python3 sitegen/stamp_versions.py
```

Preview one frame: `python3 lesson-sources/se301-04/render.py --frame <scene> <0..1> out.png`.

After a re-render, update the duration, chapters and transcript on the lesson page, lesson.json, lessons.json, llms-full.txt, my-learning and search-index.json, then run `python3 sitegen/check_site.py .`.

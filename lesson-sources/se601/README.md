# SE 601 · Build the builder

A standalone production package. Start with a local computer-use agent, use it to build a software factory and have that factory implement the ten [SE 501 labs](../../software-engineering-501/index.md) from human requirements. This is instructional material prepared with hosted AI. Keep it out of the assessed implementation. The narrated examples are simulations. No live devices, carrier changes or measured Studio claims.

## Lesson plan

| Film | Deliverable | Test |
|---|---|---|
| 01 | Dependency diagram | Cross out the factory and trace the remaining services |
| 02 | Offline vision baseline | Read ten random codes and abstain on a hidden window |
| 03 | Chromium and native control adapters | Move the window between observation and click |
| 04 | Action receipts | Verify Calculator input and prevent a duplicate booking |
| 05 | Local software factory | Check a patch against an unseen case |
| 06 | Studio comparison | Replay the laptop trials, including foreground contention |
| 07 | SE 501 labs 1–2, local engineering and specialist bots | Deny cross-role reads and expire a project |
| 08 | Labs 3–4, calls and task creation | Deduplicate retries while preserving distinct calls |
| 09 | Labs 5–6, controller and clients | Observe stale state, manual override and model loss |
| 10 | Labs 7–8, voice and cameras | Reject replayed approval and minimize captured views |
| 11 | Labs 9–10, outage and repair | Reproduce a bug, stage a patch and restore a prior build |
| 12 | Independent home runtime | Stop the builder, then stop inference and grade separately |

## Production

Use Python 3.12, Pillow, FFmpeg with libx264, ffprobe and the [Inter variable font](https://github.com/google/fonts/tree/main/ofl/inter). From this directory run `python render.py OUTPUT --font PATH_TO_INTER_TTF` for review boards. Add `--record` with XAI_API_KEY in the environment or the project narration key in macOS Keychain for Clark narration. Only public scripts go to xAI. Use a private output directory outside the checkout. Keep the audio cache to resume interrupted recordings. Captions divide each clip by word count and need a listening pass before publication. Do not publish this working directory. For site integration follow the repository media stamping and validation steps.

## Model trials

Use [MLX-VLM](https://github.com/Blaizzy/mlx-vlm) with Apache-2.0 Qwen3-VL weights. Compare [8B](https://huggingface.co/mlx-community/Qwen3-VL-8B-Instruct-4bit), [32B](https://huggingface.co/mlx-community/Qwen3-VL-32B-Instruct-4bit) and [235B](https://huggingface.co/mlx-community/Qwen3-VL-235B-A22B-Instruct-4bit). Freeze revisions before running. The macOS host and native APIs are platform dependencies. Use open-source tools and local inference for the experiment. Hosted narration is a separate production step.

After recording, run `python package.py OUTPUT DESTINATION` with a fresh destination outside the checkout. It checks codecs, duration, decodability, audio level, cue timing and transcript coverage before creating an offline index and ZIP.

## Site build

From the repository root in a disposable copy with git history, use Python-Markdown, ffprobe and Node. The publisher reads the twelve existing MP4/VTT/JPG sets in videos/. No API key, re-recording or model download is needed. The course guide Markdown, exercises and simulator are source files. The publisher derives all 60 scene boundaries from caption text and fails if it differs from course.txt.

```sh
python3 lesson-sources/se601/publish_page.py
python3 sitegen/stamp_versions.py
python3 sitegen/about_state.py
SITE="$PWD" python3 sitegen/my_learning.py
python3 scripts/build_ai_index.py --search-only
node lesson-sources/se601/test.cjs
python3 sitegen/check_discovery.py
python3 sitegen/check_site.py .
```

Compare the catalog against the original checkout before copying back changes. Do not mix recording cache files with the site. The December 14 recording date is the fallback until the media appears in git history. Repeat the publisher after landing to pick up git dates.

For an offline edition, run `python3 lesson-sources/se601/offline.py /path/to/new-course-directory` after publishing. Use a fresh folder outside the repository. It packages the lessons, captions, worksheets and guides as a folder and ZIP. External references still require internet access.

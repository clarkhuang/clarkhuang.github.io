# SE 401 • Employee app platform

Review recordings for Lessons 2–10. Each 1080p MP4 has six chapters and selectable English captions. These are fictional teaching examples. The Google Cloud and live T3 exercises still require an authorized environment.

| Lesson | Time | Review files |
| --- | --- | --- |
| 02 · Rehearse provisioning | 1:52 | [Video](review/videos/SE401-02.mp4) · [Script and exercise](review/scripts/SE401-02.md) · [Diagram](review/diagrams/SE401-02-architecture.png) · [Captions](review/captions/SE401-02.vtt) |
| 03 · Organize one repository | 1:47 | [Video](review/videos/SE401-03.mp4) · [Script and exercise](review/scripts/SE401-03.md) · [Diagram](review/diagrams/SE401-03-architecture.png) · [Captions](review/captions/SE401-03.vtt) |
| 04 · Encode the rules | 1:53 | [Video](review/videos/SE401-04.mp4) · [Script and exercise](review/scripts/SE401-04.md) · [Diagram](review/diagrams/SE401-04-architecture.png) · [Captions](review/captions/SE401-04.vtt) |
| 05 · Prepare Google Cloud | 1:57 | [Video](review/videos/SE401-05.mp4) · [Script and exercise](review/scripts/SE401-05.md) · [Diagram](review/diagrams/SE401-05-architecture.png) · [Captions](review/captions/SE401-05.vtt) |
| 06 · Build the employee console | 1:56 | [Video](review/videos/SE401-06.mp4) · [Script and exercise](review/scripts/SE401-06.md) · [Diagram](review/diagrams/SE401-06-architecture.png) · [Captions](review/captions/SE401-06.vtt) |
| 07 · Connect a data source | 2:02 | [Video](review/videos/SE401-07.mp4) · [Script and exercise](review/scripts/SE401-07.md) · [Diagram](review/diagrams/SE401-07-architecture.png) · [Captions](review/captions/SE401-07.vtt) |
| 08 · Verify a release | 1:50 | [Video](review/videos/SE401-08.mp4) · [Script and exercise](review/scripts/SE401-08.md) · [Diagram](review/diagrams/SE401-08-architecture.png) · [Captions](review/captions/SE401-08.vtt) |
| 09 · Operate by exception | 2:02 | [Video](review/videos/SE401-09.mp4) · [Script and exercise](review/scripts/SE401-09.md) · [Diagram](review/diagrams/SE401-09-architecture.png) · [Captions](review/captions/SE401-09.vtt) |
| 10 · Hand it to another team | 2:03 | [Video](review/videos/SE401-10.mp4) · [Script and exercise](review/scripts/SE401-10.md) · [Diagram](review/diagrams/SE401-10-architecture.png) · [Captions](review/captions/SE401-10.vtt) |

Run the [offline provisioning exercise](../../software-engineering-401/platform_lab.py) from the repository root with `python3 -I software-engineering-401/platform_lab.py`.

## Reproduce the review

The [narration run](https://github.com/clarkhuang/clarkhuang.github.io/actions/runs/49009096261) used the project's Grok voice. The original numbered MP3 files are in the temporary GitHub artifact. Preserve the delivered MP4s after that expires. Fresh synthesis requires authorization and incurs charges.

On macOS with Avenir Next, Pillow, ffmpeg and ffprobe, run these commands from this directory in a disposable checkout.

1. Run `python3 render.py --frames` to inspect the script and diagrams without any API calls.
2. Extract the 54 numbered MP3 files into `audio/`. Run `python3 render.py` to build from them. Each scene is timed to its recorded audio. Caption times within scenes are estimates based on phrase length.
3. Run `python3 verify.py` to check media, chapters, caption text and volume. Run `python3 package.py` to add exercises and produce the standalone review archive. Open its extracted index.html locally.

These media are for review. Integrating the recordings into the live lesson catalog, including media dates and watched versions, is a separate release step.

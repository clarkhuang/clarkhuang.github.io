# Sample house walkthrough — GPU / media job spec

SE 301 Studio lab (media-contention). Reproducible three.js frame render + ffmpeg encode,
from a real 1080p narrated tour but fully generic — no address, names, prices, or product
brands. Measure Chrome GPU render and VideoToolbox encode against other Studio work (local LLM, a second media job).

## 1. Purpose

A long, resumable GPU (or CPU-fallback) job that (a) writes deterministic
1920×1080 JPEGs from headless Chrome / Puppeteer stepping a three.js walkthrough,
and (b) encodes a 15 or 30 fps program with an aerial cross-fade, ASS room titles,
mixed narration+music, and a two-pass size-capped public cut. Tests chunking, crash restart, checkpoints, and GPU/CPU contention.

## 2. Inputs

| Asset | Role | Measured size |
|---|---|---|
| Scene bundle | Static three.js app (three 0.180.0): JS, KTX2 textures, one HDR env, vendored three + Draco. No large glTF. | 74 MB app + 89 MB node_modules (textures 51 MB, HDR 5.2 MB, stills 12 MB, vendor 4.8 MB) |
| `tour_path.json` + `segments.json` | Camera path and 23 timed segments | 22 KB + 8 KB |
| Audio stems | Pre-mixed public and branded beds (AAC 48 kHz stereo, 406.4 s); source music WAV 480 s | 10.1 MB + 10.1 MB; WAV 81 MB |
| Captions | ASS room titles; VTT narration (public / branded) | 6.4 KB; 7.4 KB / 7.4 KB |
| Finale clip | Aerial tail, 1920×1080 H.264, 30 fps, 32.00 s (960 frames) | 19.9 MB |

Timing from `segments.json`: walkthrough **375.371 s**, finale **32.00 s**,
xfade **1.5 s**, program **405.871 s**. Authored at **30 fps** → **11,261**
source frames (`0..11260`). A 15 fps cut uses even frames only → **5,631**
JPEGs. Stills are 1920×1080 JPEG (quality “high”, ~0.95): mean **430 KB**,
median 381 KB, range 145–833 KB. Disk budget **~2.3 GB** (15 fps) or **~4.6 GB**
(30 fps).

## 3. Steps and command templates

Stack: Chrome 156, Node 24, puppeteer-core 24, `record.js` (frame-stepped, not realtime).
CPU baseline: ANGLE SwiftShader. Apple Silicon: `--gpu --angle metal`.

```bash
# Claim a 300-index chunk (atomic mkdir). 15 fps: EVERY=2; 30 fps: EVERY=1.
A=0; B=300; EVERY=2
lock=$Q/even-$A; mkdir "$lock" || exit 0
node record.js --from-frame $A --to-frame $B --every $EVERY --q high --out $FRAMES \
  --gpu --angle metal    # omit these two flags for the SwiftShader baseline
touch "$lock/done"
```

Chrome flags: `--no-sandbox --hide-scrollbars --mute-audio --disable-background-timer-throttling
--disable-renderer-backgrounding --window-size=1920,1080`, plus either
`--enable-unsafe-swiftshader --use-angle=swiftshader` or `--enable-gpu`. Wrapper retries the same chunk on crash (`sleep 10`). Recorder skips existing JPEGs unless `--no-resume`.

```bash
# Encode at 15 fps. WT=375.371 TOT=405.871 XF=1.5; FO=TOT-4; OFF=WT-XF.
# Build a dense symlink sequence even/g%05d.jpg from even-numbered stills first.
ffmpeg -y -framerate 15 -i $EVEN/g%05d.jpg -vf format=yuv420p \
  -c:v libx264 -preset fast -crf 14 -r 15 $WORK/tour_master.mp4
# Apple Silicon alternative: -c:v h264_videotoolbox -b:v 20M  (master)
#   or -b:v 820k -maxrate 1800k -bufsize 3600k                 (public)
ffmpeg -y -i $WORK/tour_master.mp4 -i $FINALE -filter_complex \
  "[0:v]settb=AVTB,fps=15,format=yuv420p[t];\
   [1:v]settb=AVTB,fps=15,crop=1888:1062:0:9,scale=1920:1080:flags=lanczos,format=yuv420p[a];\
   [t][a]xfade=transition=fade:duration=1.5:offset=373.871[x];[x]ass=$ROOMS_ASS[v]" \
  -map "[v]" -c:v libx264 -preset fast -crf 14 -r 15 -t 405.871 $WORK/picture.mp4
# Two-pass public cut, target under 50 MB
ffmpeg -y -i $WORK/picture.mp4 -c:v libx264 -preset slow -b:v 820k -maxrate 1800k \
  -bufsize 3600k -r 15 -pass 1 -passlogfile $WORK/x264_final -an -f mp4 /dev/null
ffmpeg -y -i $WORK/picture.mp4 -i $MIX_PUB -map 0:v -map 1:a -c:v libx264 -preset slow \
  -b:v 820k -maxrate 1800k -bufsize 3600k -r 15 -pass 2 -passlogfile $WORK/x264_final \
  -af afade=t=out:st=401.871:d=4 -c:a aac -b:a 128k -movflags +faststart \
  -t 405.871 $OUT/tour-public.mp4
ffmpeg -y -i $WORK/picture.mp4 -i $MIX_PUB  -map 0:v -map 1:a -c:v libx264 -preset slow \
  -crf 21 -r 15 -af afade=t=out:st=401.871:d=4 -c:a aac -b:a 192k -movflags +faststart -t 405.871 $OUT/tour-hq.mp4
ffmpeg -y -i $WORK/picture.mp4 -i $MIX_BRAND -map 0:v -map 1:a -c:v libx264 -preset slow \
  -crf 23 -r 15 -af afade=t=out:st=401.871:d=4 -c:a aac -b:a 160k -movflags +faststart -t 405.871 $OUT/tour-branded.mp4
```

## 4. Outputs and acceptance

`tour-public.mp4` (size-capped), `tour-hq.mp4` (CRF 21), `tour-branded.mp4` (CRF 23),
optional poster JPEG from the master at t=40 s.

ffprobe (all three cuts): duration **404 < t < 408** s; streams **video + audio** only;
video fps **≈ 15** (±0.05). Public cut only: **size < 50.5 MB**. 30 fps variant: same duration window, fps ≈ 30, `EVERY=1`, `-framerate 30 -r 30`.

## 5. Resumability

- **Per-frame files** `frames/f%05d.jpg` are restart-safe; already-written stills are skipped.
- **Queue locks** `$Q/even-$A/` via `mkdir` (claim) and `$Q/even-$A/done` (complete).
  A crash leaves a lock without `done`; delete that empty lock to re-queue, or
  rerun the same `--from-frame` (existing JPEGs are kept).
- **Finish markers** `encode`, `qa`, `done`: skip completed stages on rerun.
- Safe to kill workers and the encode, then restart. Do not wipe in-progress
  JPEGs; delete a short or corrupt file before retry.
- For a 15 fps-only run, pre-create odd-frame / all-frame locks as skipped so a
  later worker cannot start a 30 fps pass by accident.

## 6. Measured CPU-only baseline (2026-11-28, America/Detroit)

Host: 8-core Intel Xeon, 16 GB RAM, **no GPU / no swap**, Linux, Chrome 156,
ffmpeg 7.1.5. Log: `ANGLE (Google, Vulkan 1.3.0, SwiftShader Device (Subzero))`.
Two concurrent Puppeteer workers.

- **RAM:** 3.9–4.1 GB Chrome RSS per worker (SwiftShader `gpu-process` 2.0–2.5 GB)
  + ~90 MB Node. Two workers ≈ **8.0 GB** — near the safe ceiling on 16 GB.
- **Scene load** (each process start): 76–256 s, typical **125–150 s**.
- **Steady per-worker rate** (150-frame chunks, trailing average, excluding
  multi-minute crash stalls): typical interior **13–17 s/frame (3.5–4.6
  frames/min)**; faster stretches **6.8 s/frame (8.8 frames/min)**. Combined when
  both healthy (inter-arrival, gaps >30 s dropped): **15.9 frames/min**.
- **Observed including crashes** (Target closed / frame detached, then retry)
  over 3.00 h (1,330 even frames): **7.4 frames/min** combined.
- **Projected wall time, 2 workers:** 15 fps / 5,631 frames → **~5.9 h** steady
  / **~12.7 h** stall-inclusive. 30 fps / 11,261 frames → **~11.8 h** / **~25.4 h**.
- **Encode (CPU libx264):** a prior ~304 s / 30 fps 1080p cut finished in **3 min
  53 s** wall (including a size recompress). A 66.6 s / 15 fps preview encoded
  in **~86 s** while two render workers ran (`nice 10`). Full 15 fps pipeline
  (fast master, xfade + ASS, two-pass public, HQ, branded) estimated **15–25 min**
  idle on this box; longer if contended. Measure.

## 7. Expected on Apple Silicon GPU (estimate — measure)

Not yet measured. Prior for this class of three.js 1080p scene on M-series
(Chrome Metal / ANGLE, `--gpu --angle metal`): **real-time to a few× real-time**.
If the GPU holds ~30 fps, 11,261 frames finish in **~6–15 min** plus scene loads
(expect faster loads than SwiftShader). A 15 fps / 5,631-frame cut should land in
a similar band, or shorter with two workers if memory and preemption allow.
That is roughly **10–30×** the healthy SwiftShader rate; not a commitment.

ffmpeg `-c:v h264_videotoolbox`: estimate **3–8 min** for the full 15 fps pipeline.
VideoToolbox has no x264 two-pass/CRF — keep libx264 two-pass if the 50 MB cap must be
exact, or use VT `-b:v 820k -maxrate 1800k`. Measure encode fps and GPU duty cycle while a render job and a local LLM share the Studio.

## 8. Suggested job-queue fields

```
job_id            uuid
name              sample-house-walkthrough
priority          0-9 (interactive preview > full cut)
resource_class    gpu | cpu          # render prefers gpu; encode prefers vt then cpu
gpu_slot          exclusive | shared # contention lab: shared vs exclusive
workers           2                  # reserve ~5 GB RAM per Chrome worker
chunking          {unit: source_frames, size: 300, every: 2, lock: "even-{start}"}
checkpoint_path   $WORK/frames       # plus $Q locks and finish markers
resume            true
timeout_s         86400              # CPU 15 fps stall-inclusive is ~13 h
retry             on_crash, sleep_s=10, same_chunk
inputs            scene_bundle, tour_path, segments, mix_pub, mix_brand, rooms_ass, finale_clip
outputs           tour-public, tour-hq, tour-branded
acceptance        duration 404-408 s; a+v; fps≈15; public <50.5 MB
notes             safe_kill_restart; do not start odd-frame pass when every=2
```
Lab hook: run once exclusive, once shared with a LiteLLM / MLX generation and a second
media encode; record frames/min, encode ×realtime, RSS, and thermal/GPU duty cycle.

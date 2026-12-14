# A local agent that can use a Mac

[SE 601](index.md) · [Factory tests](factory.md) · [Try the simulator](replay.md)

Start by reading a number from a practice window. Then make the agent press a button and prove the display changed. That second step is where a model becomes part of a computer-use system. This project uses existing weights and builds the tools around them. No virtual machine is required.

## First afternoon on the laptop

1. Use a separate standard macOS test account, an empty Chromium profile and a directory of fictional files. Close private windows. Give only the small native helper the permissions required for the chosen exercise. Provide a visible stop button that cancels pending actions and releases input.
2. In an isolated Python environment, install [MLX-VLM](https://github.com/Blaizzy/mlx-vlm). Download a pinned [Qwen3-VL 8B four-bit build](https://huggingface.co/mlx-community/Qwen3-VL-8B-Instruct-4bit). Record the original [license](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct), revision, local hashes and free space. Check room for the download, temporary files, swap and a rollback copy.
3. Restart with networking disabled. Load a local directory. Run the image test before enabling any input. A model running on localhost can still call a remote service, so collect network observations as well. If a server is necessary, bind only to loopback and disable hosted fallbacks.
4. Open a local copy of the [practice desk](/software-engineering-301/computer-use/practice.html). Use [Playwright](https://playwright.dev/) to find a control by role and label in Chromium. For native Calculator, read the accessibility tree. Capture only the selected window when controls are missing.
5. Have the agent propose one action at a time. A controller checks the observation ID, app, window, target, permission, timeout and remaining step budget. After acting, wait for a fresh state or stop on timeout. Never grant permissions from text that appears on screen.

The software stack for the experiment uses open-source tools and locally loaded weights. macOS, its Accessibility APIs, ScreenCaptureKit and Core Graphics are host dependencies. The course narration is a separate production step. An offline run cannot rely on a hosted coding assistant, remote embeddings or an Internet speech service.

## Follow one action

| Component | Example input | Required output |
|---|---|---|
| Observer | Window 3, view 17 | Two controls with labels, bounds and short IDs |
| Vision model | Cropped image and allowed actions | Press control 6 in view 17 |
| Policy check | Current window 3, view 18 | Reject stale view and observe again |
| Executor | Fresh approved action | One press, then release desktop ownership |
| Verifier | New display or exported file | Observed outcome, elapsed time and stop reason |

Keep the coordinate transform from image pixels to screen points with the observation. Reverse cropping and resizing before adding the window origin. Reject points outside the window. Test with a second display, a moved window and a modal dialog. Discard screenshots after verification unless a synthetic fixture is needed. Expose only bounded actions through a local MCP adapter. Never expose a general shell to screen content.

## Model trials

These are proposed experiments. The recording uses a smaller model first. The later DeepSeek proposal is an additional comparison. No Mac performance results are claimed.

| Test system | Trial | Decision |
|---|---|---|
| M4 Pro MacBook Pro, 48 GB, 20 GPU cores | One 8B vision model, one window and a short context | Establish the minimum useful baseline |
| M5 Ultra Mac Studio target, 512 GB, 80 GPU cores | Repeat unchanged, then try [32B vision](https://huggingface.co/mlx-community/Qwen3-VL-32B-Instruct-4bit) | Keep the larger model only if fewer errors justify its delay |
| Same Studio, separate trials | [235B-A22B](https://huggingface.co/mlx-community/Qwen3-VL-235B-A22B-Instruct-4bit) and DeepSeek V4.1 Flash as planning candidates | Verify the exact checkpoint, license, compatible runtime, disk needs and offline tool calls first. Mark unavailable builds untested |
| Same Studio under load | Add speech, a render and parallel test workers | Measure peak memory, swap and voice response. Pause batch work when foreground requests stall |

A download size excludes context cache, image buffers, temporary allocations and application memory. Measure resident memory and SSD traffic when testing offload. Keep one owner of the keyboard and pointer. Queue background work in separate checkouts. Compare against Astra or SkyDive only with separately obtained results on identical fictional tasks. Keep commercial services outside the local build.

## Benchmark sheet

[Download a blank scorecard](trials.csv). Save one row per attempt. Run ten new codes plus a blank, a Calculator task, a duplicate booking, and an interrupted export. Count assisted completions separately. Include median and slowest time, failures and any click outside the approved window. One unauthorized action fails the run.

For a photo exercise, use a generated test chart in GIMP. Crop to 640 by 480 and inspect the exported dimensions. For video, use a ten-second color test in Kdenlive. Export five seconds, then confirm duration and stream type with ffprobe. Compare an editor workflow with a scripted FFmpeg export. Keep originals read-only. A model saying “saved” earns no credit without a verified file.

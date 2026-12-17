"""Render the SE 301 Lesson 4 primer: narrated, animated diagrams for clarkbot.ai hosting, keys, metering and pricing.

Usage:  VIDEO_FONT_DIR=/path/to/fonts python3 lesson-sources/se301-04/render.py
Fonts:  Arial.ttf, Arial Bold.ttf, Georgia.ttf, Courier New Bold.ttf (macOS Supplemental names).
Voice:  xAI TTS (Clark's AI voice, speed 0.95). The key comes from lesson-sources/xai_narration.py
        (XAI_API_KEY or the macOS Keychain) and is never written anywhere. TTS clips are cached in TTS_CACHE.
Output: videos/se301-04-clarkbot.mp4 (1280x720, 25 fps, H.264 High, AAC 48 kHz mono), .vtt captions,
        videos/posters/se301-04-clarkbot.jpg, and chapters.json next to this script.
Scene "say" is the caption and transcript text; optional "tts" is the same sentence spelled for the voice.
"""
import json, math, os, re, subprocess, sys, tempfile, urllib.request
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent))
STEM = "se301-04-clarkbot"
W, H, FPS = 1280, 720, 25
FONT = Path(os.environ.get("VIDEO_FONT_DIR", "/System/Library/Fonts/Supplemental"))
CACHE = Path(os.environ.get("TTS_CACHE", HERE / ".tts-cache"))
SCENES = json.loads((HERE / "scenes.json").read_text())

BG, INK, MUTED, ACC, ACC2, CARD, LINE, WARN = "#0E1A2B", "#F4F1E8", "#9FB1C7", "#6FD3B5", "#F2B66D", "#16263C", "#2C415E", "#F08A7E"
_fonts = {}
def F(size, family="Arial"):
    k = (size, family)
    if k not in _fonts:
        _fonts[k] = ImageFont.truetype(str(FONT / (family + ".ttf")), size)
    return _fonts[k]

def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

def mix(c1, c2, a):
    a = max(0.0, min(1.0, a))
    p = [int(c1[i:i+2], 16) for i in (1, 3, 5)]; q = [int(c2[i:i+2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(p[i] + (q[i]-p[i]) * a):02X}" for i in range(3))

def text(d, xy, s, size, color, family="Arial", anchor="la"):
    f = F(size, family)
    if anchor == "la": assert xy[0] + d.textlength(s, font=f) < W - 20, s
    d.text(xy, s, font=f, fill=color, anchor=anchor)

def box(d, xy, label, a, color=ACC, sub=None, fill=CARD, size=26):
    if a <= 0: return
    x0, y0, x1, y1 = xy
    d.rounded_rectangle(xy, 18, fill=mix(BG, fill, a), outline=mix(BG, color, a), width=3)
    cy = (y0 + y1) / 2 - (12 if sub else 0)
    text(d, ((x0+x1)/2, cy), label, size, mix(BG, INK, a), "Arial Bold", "mm")
    if sub: text(d, ((x0+x1)/2, cy + 32), sub, 19, mix(BG, MUTED, a), "Arial", "mm")

def arrow(d, p, q, a, color=LINE, width=4, dash=False):
    if a <= 0: return
    (x0, y0), (x1, y1) = p, q
    xe, ye = x0 + (x1-x0) * a, y0 + (y1-y0) * a
    if dash:
        n = int(math.hypot(xe-x0, ye-y0) // 18)
        for i in range(n):
            s, e = i/ max(n,1), (i+0.55)/max(n,1)
            d.line((x0+(xe-x0)*s, y0+(ye-y0)*s, x0+(xe-x0)*e, y0+(ye-y0)*e), fill=color, width=width)
    else:
        d.line((x0, y0, xe, ye), fill=color, width=width)
    if a >= 1:
        ang = math.atan2(y1-y0, x1-x0)
        pts = [(x1, y1), (x1-16*math.cos(ang-0.45), y1-16*math.sin(ang-0.45)), (x1-16*math.cos(ang+0.45), y1-16*math.sin(ang+0.45))]
        d.polygon(pts, fill=color)

def packets(d, p, q, t, color=ACC, n=3, speed=0.6, on=True):
    if not on: return
    (x0, y0), (x1, y1) = p, q
    for i in range(n):
        f = (t * speed + i / n) % 1.0
        x, y = x0 + (x1-x0) * f, y0 + (y1-y0) * f
        d.ellipse((x-7, y-7, x+7, y+7), fill=color)

def frame_base(d, n, scene, a):
    text(d, (60, 38), "SOFTWARE ENGINEERING  /  301", 22, ACC, "Arial Bold")
    text(d, (W-60, 38), "LESSON 04", 22, MUTED, "Arial Bold", "ra")
    tag = scene.get("tag", "")
    if tag:
        tw = d.textlength(tag, font=F(17, "Arial Bold")) + 28
        d.rounded_rectangle((W-60-tw, 74, W-60, 104), 15, outline=ACC2, width=2)
        text(d, (W-60-tw/2, 89), tag, 17, ACC2, "Arial Bold", "mm")
    dy = round((1 - ease(a * 3)) * 18)
    text(d, (60, 112 + dy), scene["title"], 50, mix(BG, INK, ease(a*3)), "Georgia")
    text(d, (62, 180 + dy), scene["sub"], 25, mix(BG, MUTED, ease(a*3 - 0.3)))
    step = (W - 120) / len(SCENES)
    for i in range(len(SCENES)):
        x = 60 + i * step
        fill = ACC if i < n else (mix(LINE, ACC, a) if i == n else LINE)
        d.rounded_rectangle((x, 668, x + step - 10, 675), 3, fill=fill)

def stagger(i, count, t, start=0.06, end=0.72):
    s = start + (end - start) * i / max(count, 1)
    return ease((t - s) / 0.06)

def draw_list(d, sc, t, T, mono=False):
    items = sc["items"]
    d.rounded_rectangle((60, 236, W-60, 630), 22, fill=CARD)
    for i, it in enumerate(items):
        a = stagger(i, len(items), t)
        y = 262 + i * (360 / max(len(items), 4))
        dx = round((1 - a) * 30)
        d.ellipse((96+dx, y+12, 112+dx, y+28), fill=mix(CARD, ACC, a))
        text(d, (134 + dx, y + 2), it, 31 if not mono else 26, mix(CARD, INK, a), "Courier New Bold" if mono else "Arial")

def draw_code(d, sc, t, T):
    d.rounded_rectangle((60, 236, W-60, 630), 18, fill="#08111D", outline=LINE, width=2)
    for i, c in enumerate(("#F08A7E", "#F2B66D", "#6FD3B5")):
        d.ellipse((86 + i*28, 256, 102 + i*28, 272), fill=c)
    items = sc["items"]; total = sum(len(s) for s in items)
    typed = int(total * ease(min(1, t / 0.75)) * 1.0)
    for i, it in enumerate(items):
        shown = it[:max(0, typed)]; typed -= len(it)
        y = 300 + i * 78
        text(d, (92, y), "$", 26, ACC, "Courier New Bold")
        if shown: text(d, (124, y), shown, 25, INK, "Courier New Bold")
        if 0 < len(shown) < len(it) and int(T * 2) % 2 == 0:
            x = 124 + d.textlength(shown, font=F(25, "Courier New Bold"))
            d.rectangle((x+2, y, x+14, y+28), fill=ACC)

def draw_intro(d, sc, t, T):
    a1, a2, a3 = stagger(0, 3, t, 0.02, 0.4), stagger(1, 3, t, 0.02, 0.4), stagger(2, 3, t, 0.02, 0.4)
    box(d, (90, 330, 380, 470), "Coding harness", a1, ACC, "T3, Codex, OpenCode...")
    box(d, (495, 330, 785, 470), "clarkbot.ai", a2, ACC2, "planned gateway")
    box(d, (900, 330, 1190, 470), "Mac Studio", a3, ACC, "models at home")
    arrow(d, (380, 400), (495, 400), ease((t-0.2)/0.1), LINE)
    arrow(d, (785, 400), (900, 400), ease((t-0.3)/0.1), LINE)
    packets(d, (380, 400), (495, 400), T, ACC, 2, 0.5, t > 0.35)
    packets(d, (785, 400), (900, 400), T + 0.3, ACC2, 2, 0.5, t > 0.4)
    for i, w in enumerate(("Keys", "Metering", "Pricing")):
        a = stagger(i, 3, t, 0.55, 0.85)
        x = 330 + i * 230
        d.rounded_rectangle((x, 530, x + 190, 580), 25, outline=mix(BG, ACC, a), width=2)
        text(d, (x + 95, 555), w, 24, mix(BG, INK, a), "Arial Bold", "mm")

def draw_tunnel(d, sc, t, T):
    box(d, (60, 300, 280, 420), "Visitors and", stagger(0, 6, t, 0.0, 0.3), MUTED, "coding tools")
    box(d, (370, 290, 620, 430), "Cloudflare", stagger(1, 6, t, 0.0, 0.3), ACC2, "edge + DNS")
    a = stagger(2, 6, t, 0.0, 0.3)
    d.rounded_rectangle((720, 236, W-60, 630), 22, outline=mix(BG, ACC, a), width=3)
    text(d, (750, 252), "Mac Studio (home)", 22, mix(BG, ACC, a), "Arial Bold")
    box(d, (760, 300, 960, 400), "cloudflared", stagger(2, 6, t, 0.0, 0.3), ACC, "outbound only", size=22)
    arrow(d, (280, 360), (370, 360), ease((t-0.08)/0.08), LINE)
    tub = ease((t - 0.12) / 0.15)
    arrow(d, (760, 350), (620, 350), tub, ACC, 4, dash=True)
    packets(d, (760, 372), (620, 372), T, ACC, 3, 0.7, t > 0.2)
    packets(d, (620, 328), (760, 328), T + 0.5, ACC2, 3, 0.7, t > 0.45)
    if t > 0.2:
        text(d, (690, 455), "no inbound ports", 19, mix(BG, WARN, ease((t-0.2)/0.08)), "Arial Bold", "mm")
    svc = [("Caddy", "static site"), ("LiteLLM", "model API"), ("Twilio", "webhooks")]
    for i, (n, s) in enumerate(svc):
        aa = stagger(i, 3, t, 0.5, 0.85)
        y = 420 + i * 68
        box(d, (1000, y, 1200, y + 58), n, aa, ACC2, None, size=21)
        text(d, (990, y + 29), s, 17, mix(BG, MUTED, aa), "Arial", "rm")
        if aa > 0: arrow(d, (860, 400), (1000, y + 29), aa, LINE, 3)

def draw_t3(d, sc, t, T):
    box(d, (60, 360, 290, 480), "T3 Code", stagger(0, 5, t, 0.0, 0.3), ACC2, "runs agents")
    names = [("Codex", "untested via T3"), ("Claude Code", "Anthropic format"), ("OpenCode", "custom baseURL")]
    for i, (n, s) in enumerate(names):
        a = stagger(i, 3, t, 0.12, 0.35)
        y = 250 + i * 135
        box(d, (440, y, 720, y + 105), n, a, WARN if i == 0 else ACC, s, size=25)
        arrow(d, (290, 420), (440, y + 52), a, LINE, 3)
    ag = stagger(0, 1, t, 0.45, 0.5)
    box(d, (880, 360, 1210, 480), "clarkbot.ai/v1", ag, ACC2, "planned gateway", size=27)
    for i in range(3):
        y = 250 + i * 135 + 52
        arrow(d, (720, y), (880, 420), ag, LINE if i == 0 else ACC, 3, dash=(i == 0))
    packets(d, (720, 520), (880, 420), T, ACC, 3, 0.6, t > 0.7)
    if t > 0.32:
        a = ease((t - 0.32) / 0.08)
        text(d, (175, 525), "FAQ: no local models", 19, mix(BG, WARN, a), "Arial Bold", "mm")
        text(d, (175, 552), "configure the CLI underneath", 18, mix(BG, MUTED, a), "Arial", "mm")

def draw_keys(d, sc, t, T):
    steps = [("Issue", "models, budget, rate limit"), ("Switch", "client uses the new key"), ("Revoke", "old key stops working")]
    hl = -1
    for i, (n, s) in enumerate(steps):
        a = stagger(i, 3, t, 0.04, 0.5)
        x = 80 + i * 380
        active = 0.12 + i * 0.18 < t
        box(d, (x, 260, x + 320, 380), n, a, ACC if active else LINE, s, size=30)
        if i < 2: arrow(d, (x + 320, 320), (x + 380, 320), a, LINE)
    k = ease((t - 0.1) / 0.5)
    kx = 120 + k * 760
    d.rounded_rectangle((kx, 410, kx + 200, 460), 25, fill=mix(BG, ACC2, ease(t*8)))
    text(d, (kx + 100, 435), "virtual key", 21, BG, "Arial Bold", "mm")
    a = ease((t - 0.68) / 0.08)
    if a > 0:
        d.rounded_rectangle((80, 500, W - 80, 610), 18, outline=mix(BG, WARN, a), width=3)
        text(d, (110, 520), "Catch: budget checks skip $0 models", 28, mix(BG, WARN, a), "Arial Bold")
        text(d, (110, 565), "Give self-hosted models a price so caps apply.", 24, mix(BG, INK, a))

def draw_meter(d, sc, t, T):
    cols = [("LiteLLM", ["tokens + spend per key", "PostgreSQL", "MAIN METER"], ACC, 0.02),
            ("AI Gateway", ["analytics + caching", "hosted providers", "not per end user"], MUTED, 0.38),
            ("Stripe", ["monthly invoices", "usage-based billing", "fed by LiteLLM"], ACC2, 0.7)]
    for i, (n, lines, c, s) in enumerate(cols):
        a = ease((t - s) / 0.08)
        x = 70 + i * 390
        if a <= 0: continue
        d.rounded_rectangle((x, 250, x + 350, 600), 20, fill=mix(BG, CARD, a), outline=mix(BG, c, a), width=3 if i != 1 else 2)
        text(d, (x + 175, 295), n, 32, mix(BG, INK, a), "Arial Bold", "mm")
        for j, l in enumerate(lines):
            col = c if j == 2 else MUTED
            text(d, (x + 175, 370 + j * 60), l, 23 if j < 2 else 21, mix(BG, col, a), "Arial Bold" if j == 2 else "Arial", "mm")
    if t > 0.75:
        arrow(d, (420, 560), (850, 560), ease((t - 0.75) / 0.1), ACC, 3, dash=True)
        packets(d, (420, 560), (850, 560), T, ACC, 3, 0.5, t > 0.85)

def draw_bars(d, sc, t, T):
    rates = [("Input", "$0.60"), ("Cached input", "$0.03"), ("Output", "$2.50")]
    for i, (n, v) in enumerate(rates):
        a = stagger(i, 3, t, 0.05, 0.3)
        x = 60 + i * 300
        d.rounded_rectangle((x, 232, x + 270, 312), 16, fill=mix(BG, CARD, a), outline=mix(BG, ACC2, a), width=2)
        text(d, (x + 20, 244), n + " / 1M", 19, mix(BG, MUTED, a))
        text(d, (x + 20, 270), v, 30, mix(BG, INK, a), "Arial Bold")
    a = ease((t - 0.35) / 0.08)
    text(d, (980, 246), "Assumption, not measured:", 17, mix(BG, MUTED, a), "Arial Bold")
    text(d, (980, 270), "1B input/mo, 90% cached", 17, mix(BG, MUTED, a))
    text(d, (980, 292), "+ 25M output", 17, mix(BG, MUTED, a))
    bars = [("Claude Sonnet 5.5 list", 540.00, WARN, 0.6), ("Proposed rates", 149.50, ACC, 0.78), ("DeepSeek V4.1 Flash peak", 65.40, MUTED, 0.86)]
    for i, (n, v, c, s) in enumerate(bars):
        g = ease((t - s) / 0.1)
        y = 350 + i * 92
        if g <= 0: continue
        text(d, (60, y + 14), n, 22, mix(BG, INK, g), "Arial Bold")
        wmax = 640
        bw = wmax * v / 540 * g
        d.rounded_rectangle((380, y + 4, 380 + max(bw, 8), y + 56), 10, fill=c)
        text(d, (395 + bw, y + 30), "$" + f"{v * g:,.2f}/mo", 26, mix(BG, INK, g), "Arial Bold", "lm")
    if t > 0.9:
        text(d, (60, 628), "DeepSeek row is a reference API price, not a quote.", 18, mix(BG, MUTED, ease((t-0.9)/0.05)))

KINDS = {"intro": draw_intro, "tunnel": draw_tunnel, "t3": draw_t3, "keys": draw_keys, "meter": draw_meter,
         "bars": draw_bars, "code": draw_code, "list": draw_list, "endpoint": lambda d, sc, t, T: draw_list(d, sc, t, T, True)}

def render_frame(n, t, T):
    sc = SCENES[n]
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    frame_base(d, n, sc, t)
    KINDS[sc["kind"]](d, sc, t, T)
    return img

def probe(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]))

def tts(n, sc):
    import hashlib
    spoken = sc.get("tts", sc["say"])
    CACHE.mkdir(parents=True, exist_ok=True)
    out = CACHE / (hashlib.sha256(spoken.encode()).hexdigest()[:16] + ".mp3")
    if not out.exists():
        from xai_narration import narration_key
        payload = {"text": spoken, "voice_id": "4lbl0krw73vf", "speed": 0.95, "language": "en"}
        req = urllib.request.Request("https://api.x.ai/v1/tts", data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json", "Authorization": "Bearer " + narration_key()})
        with urllib.request.urlopen(req, timeout=120) as r:
            out.write_bytes(r.read())
    return out

def stamp(s):
    ms = round(s * 1000)
    return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02}.{ms%1000:03}"

def cues_for(say, start, dur):
    parts = [p.strip() for p in re.split(r"(?<=[.?!:])\s+", say) if p.strip()]
    chunks = []
    for p in parts:
        words = p.split()
        while len(words) > 14:
            cut = 12; chunks.append(" ".join(words[:cut])); words = words[cut:]
        chunks.append(" ".join(words))
    total = sum(len(c) for c in chunks); out = []; t = start
    for c in chunks:
        e = t + dur * len(c) / total
        out.append((t, e, c)); t = e
    return out

def main():
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td); parts = []; elapsed = 0.0; cues = ["WEBVTT", ""]; chapters = []
        for n, sc in enumerate(SCENES):
            audio = tts(n, sc); dur = probe(audio)
            lead, hold = 0.35, (2.2 if n == len(SCENES) - 1 else 0.6)
            total = lead + dur + hold
            frames = round(total * FPS)
            part = tmp / f"{n:02}.mp4"
            ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                "-i", str(audio), "-filter_complex", f"[1:a]aresample=48000,adelay={int(lead*1000)},loudnorm=I=-16:TP=-1.5:LRA=11,apad[a]",
                "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-profile:v", "high", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "1", "-frames:v", str(frames), "-t", f"{frames / FPS:.3f}", str(part)], stdin=subprocess.PIPE)
            for f in range(frames):
                T = f / FPS
                t = min(1.0, max(0.0, (T - lead) / max(dur, 0.1)))
                ff.stdin.write(render_frame(n, t, T).tobytes())
                if n == 0 and f == frames - 1:
                    render_frame(n, 1.0, T).convert("RGB").save(ROOT / "videos/posters" / (STEM + ".jpg"), quality=88)
            ff.stdin.close(); assert ff.wait() == 0
            measured = probe(part)
            chapters.append([round(elapsed, 2), sc["title"]])
            for s, e, c in cues_for(sc["say"], elapsed + lead, dur):
                cues += [f"{stamp(s)} --> {stamp(e)}", c, ""]
            elapsed += measured; parts.append(f"file '{part}'")
            print(f"scene {n}: {measured:.2f}s", flush=True)
        lst = tmp / "parts.txt"; lst.write_text("\n".join(parts))
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", "-movflags", "+faststart",
                        str(ROOT / "videos" / (STEM + ".mp4"))], check=True)
        (ROOT / "videos" / (STEM + ".vtt")).write_text("\n".join(cues))
        (HERE / "chapters.json").write_text(json.dumps(chapters, indent=2) + "\n")
        print("total", round(elapsed, 2))

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--frame":
        n, t = int(sys.argv[2]), float(sys.argv[3]); render_frame(n, t, t * 10).save(sys.argv[4])
    else:
        main()

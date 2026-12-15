"""Build SE 601 review boards or narrate them with the site’s Clark voice."""
import argparse
import hashlib
import html
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from xai_narration import narration_key
import subprocess
import urllib.request

from captions import scene
from PIL import Image, ImageDraw, ImageFont

source = Path(__file__).parent
lines = (source / 'course.txt').read_text().splitlines()
assert len(lines) == 72
parser = argparse.ArgumentParser()
parser.add_argument('output', type=Path)
parser.add_argument('--font', required=True)
parser.add_argument('--record', action='store_true')
args = parser.parse_args()
out = args.output.resolve()
out.mkdir(parents=True, exist_ok=True)
ink, mint, white = '#102839', '#72e2b5', '#f2f6ee'


def font(size, weight=550):
    f = ImageFont.truetype(args.font, size)
    f.set_variation_by_axes([24, weight])
    return f


def board(number, title, step, label, example, path):
    im = Image.new('RGB', (1600, 900), ink)
    d = ImageDraw.Draw(im)
    def write(x, y, text, size, color=white, weight=550, width=1430):
        while d.textlength(text, font(size, weight)) > width:
            size -= 1
        assert size >= 25
        d.text((x, y), text, font=font(size, weight), fill=color, anchor='lt')
    write(84, 68, f'SE 601    /    {number:02}     +     {title}', 34, mint)
    for k in range(5):
        x = 86 + 288*k
        d.rectangle((x, 143, x+272, 150), mint if k <= step else '#355061')
    write(82, 221, label, 85, weight=720)
    cells = example.split(' → ')
    if len(cells) == 1:
        cells = example.split('  /  ')
    gap = 90
    width = (1430-gap*(len(cells)-1))//len(cells)
    for i, cell in enumerate(cells):
        x = 85+i*(width+gap)
        d.rounded_rectangle((x, 386, x+width, 635), 24, mint if i==len(cells)-1 else white)
        write(x+34, 478, cell, 62, ink, 680, width-68)
        if i:
            write(x-70, 483, '→' if ' → ' in example else '/', 46, mint)
    write(86, 733, 'ILLUSTRATED LAB     /     SIMULATION', 25, mint)
    write(1415, 733, f'{step+1}  /  5', 25)
    im.save(path)


def duration(path):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries',
        'format=duration','-of','csv=p=0',path]))


def record(stem, text):
    payload = json.dumps(dict(text=text, voice_id='4lbl0krw73vf', speed=0.95,
                              language='en')).encode()
    digest = hashlib.sha256(payload).hexdigest()[:20]
    clip = out / f'clark-{digest}.mp3'
    if not clip.exists():
        request = urllib.request.Request('https://api.x.ai/v1/tts', data=payload,
            headers={'Content-Type':'application/json',
                     'Authorization':'Bearer '+narration_key()})
        tmp = clip.with_suffix('.partial.mp3')
        with urllib.request.urlopen(request, timeout=120) as response:
            tmp.write_bytes(response.read())
        if duration(tmp) < 2:
            raise ValueError('Short narration')
        tmp.replace(clip)
    seconds = duration(clip)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-loop','1','-framerate','24',
        '-i',out/f'{stem}.png','-i',clip,'-af','apad','-t',str(seconds+0.6),
        '-c:v','libx264','-preset','veryfast','-tune','stillimage','-pix_fmt','yuv420p',
        '-c:a','aac','-ar','48000','-b:a','160k',out/f'{stem}.mp4'],check=True)
    return seconds


def assemble(num, scenes):
    cues = ['WEBVTT','']
    elapsed = 0
    entries = []
    for stem, text in scenes:
        seconds = record(stem, text)
        entries.append(f"file '{stem}.mp4'")
        cues.extend(scene(text, elapsed, seconds))
        elapsed += duration(out/f'{stem}.mp4')
    base = out/f'se601-{num:02}'
    base.with_suffix('.vtt').write_text('\n'.join(cues))
    listing = base.with_suffix('.txt')
    listing.write_text('\n'.join(entries))
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','1','-i',
        listing,'-c','copy','-movflags','+faststart',base.with_suffix('.mp4')],check=True)
    assert abs(duration(base.with_suffix('.mp4'))-elapsed)<0.5


page = ['''<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>SE 601 • Build the builder</title><style>
body{max-width:960px;margin:auto;padding:4%;background:#f2f6ee;color:#102839;font:18px/1.55 system-ui}
h1,h2{line-height:1.14;letter-spacing:-.035em}h1{font-size:clamp(36px,6vw,72px)}
h2{margin-top:3em;border-top:2px solid;padding-top:1em}a{color:#14664f}
article{display:grid;grid-template-columns:1fr 1fr;gap:4%;align-items:center;margin:2em 0}
img,video{width:100%;border-radius:8px} @media(max-width:670px){article{display:block}}
</style><b id="top">SE 601 &nbsp; / &nbsp; PRODUCTION REVIEW</b><h1>Build the builder.<br>Then build the home assistant.</h1>
<p>Illustrated simulations. The Studio trials and the SE 501 implementation are assignments. No live household systems or measured Studio results appear here.</p>''']
for i in range(12):
    page.append(f'<a href="#l{i+1}">{i+1:02} &nbsp; {html.escape(lines[6*i])}</a><br>')
for i in range(12):
    num = i+1
    title = lines[6*i]
    page.append(f'<h2 id="l{num}">{num:02} &nbsp; {html.escape(title)}</h2>')
    scenes = []
    if args.record:
        page.append(f'<video controls preload="none" src="se601-{num:02}.mp4"><track default kind="captions" srclang="en" src="se601-{num:02}.vtt"></video>')
    for j in range(5):
        label, example, text = lines[6*i+j+1].split('|')
        stem = f'{num:02}-{j+1}'
        board(num,title,j,label,example,out/f'{stem}.png')
        scenes.append((stem,text))
        page.append(f'<article><img src="{stem}.png" alt="{html.escape(example)}"><div><b>{html.escape(label)}</b><p>{html.escape(text)}</p></div></article>')
    if args.record:
        assemble(num,scenes)
    page.append('<a href="#top">Back to lessons ↑</a>')
(out/'index.html').write_text('\n'.join(page))

"""Validate a completed render and assemble a portable offline course."""
from pathlib import Path
import json
import re
import shutil
import subprocess
import sys
import zipfile

work, dest = map(lambda s: Path(s).resolve(), sys.argv[1:])
dest.mkdir(exist_ok=True)
page = (work/'index.html').read_text()
assert page.count('<video') == 12
lines = Path(__file__).with_name('course.txt').read_text().splitlines()
text = ['# SE 601 · Build the builder', '', 'Illustrated simulations and proposed trials. Narrated with the xAI Clark voice.', '']
total = 0
files = []
for i in range(12):
    name = f'se601-{i+1:02}'
    mp4 = work/(name+'.mp4')
    vtt = mp4.with_suffix('.vtt')
    streams = json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',mp4]))['streams']
    video, audio = streams
    assert video['codec_name']=='h264' and audio['codec_name']=='aac'
    seconds = float(video['duration'])
    assert abs(seconds-float(audio['duration']))<0.2
    check = subprocess.run(['ffmpeg','-hide_banner','-nostats','-xerror','-i',mp4,
        '-af','volumedetect','-f','null','-'],capture_output=True,text=True,check=True)
    volume = float(re.search(r'mean_volume: ([-.0-9]+)',check.stderr)[1])
    assert -45 < volume < 0
    data = vtt.read_text()
    cues = data.strip().split('\n\n')[1:]
    def secs(t):
        h,m,s = t.split(':')
        return 3600*int(h)+60*int(m)+float(s)
    last = 0
    for cue in cues:
        a,b = map(secs,cue.splitlines()[0].split(' --> '))
        assert last<=a<b<=seconds
        last = b
    assert seconds-last<1
    script = [s.split('|') for s in lines[i*6+1:i*6+6]]
    assert ' '.join(c.splitlines()[1] for c in cues)==' '.join(s[-1] for s in script)
    print(name,round(seconds,2),volume,len(cues),flush=True)
    total += seconds
    title = lines[i*6]
    text.extend([f'## {i+1:02} · {title} ({int(seconds)//60}:{int(seconds)%60:02})',''])
    for label, example, words in script:
        text.extend(['### '+label,'',words,''])
    page = page.replace(f'src="{name}.vtt"', f'id="track{i}"')
    page += f'<script>document.getElementById("track{i}").src=URL.createObjectURL(new Blob([{json.dumps(data)}],{{type:"text/vtt"}}))</script>'
    files.extend([mp4,vtt])
    files.extend(work/f'{i+1:02}-{j}.png' for j in range(1,6))
for f in files:
    shutil.copyfile(f,dest/f.name)
page = page.replace('PRODUCTION REVIEW','VIDEO COURSE').replace('<p>Illustrated',f'<p>12 films · {round(total)//60}:{round(total)%60:02} · <a href="transcripts.md">Transcripts</a></p><p>Illustrated')
(dest/'index.html').write_text(page)
(dest/'transcripts.md').write_text('\n'.join(text))
with zipfile.ZipFile(dest.with_suffix('.zip'),'w',compression=zipfile.ZIP_DEFLATED) as archive:
    for filename in [f.name for f in files]+['index.html','transcripts.md']:
        archive.write(dest/filename,filename)
print('Total seconds',total)

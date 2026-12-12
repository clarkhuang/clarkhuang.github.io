from pathlib import Path
import json, subprocess, re, hashlib, html, zipfile, math
data=json.loads(Path('lessons.json').read_text())
out=Path('review')
total=0
rows=[]
for n in sorted(data):
    name='SE401-'+n
    v=out/'videos'/(name+'.mp4')
    lesson=data[n]
    report=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_chapters','-show_format','-show_streams','-of','json',v]))
    streams={s['codec_type']:s for s in report['streams']}
    assert streams['video']['width']==1920 and streams['video']['height']==1080
    assert streams['audio']['codec_name']=='aac' and streams['subtitle']['codec_name']=='mov_text'
    duration=float(report['format']['duration'])
    assert abs(float(streams['video']['duration'])-float(streams['audio']['duration']))<0.3
    assert [ch['tags']['title'] for ch in report['chapters']]==[s[0] for s in lesson['scenes']]
    cap=subprocess.check_output(['ffmpeg','-v','error','-i',v,'-map','0:s','-f','webvtt','-']).decode()
    words=' '.join(x for x in cap.splitlines() if x and '-->' not in x and x!='WEBVTT')
    assert words==' '.join(s[4] for s in lesson['scenes']),n
    vol=subprocess.run(['ffmpeg','-hide_banner','-i',v,'-af','volumedetect,silencedetect=n=-55dB:d=3','-f','null','-'],capture_output=True,text=True).stderr
    peak=float(re.search(r'max_volume: ([-.0-9]+)',vol)[1])
    assert -15<peak<0 and 'silence_start' not in vol
    total+=duration
    seconds=round(duration)
    length=f'{seconds//60}:{seconds%60:02}'
    print(n,length,peak,len(report["chapters"]),cap.count('-->'))
    rows.append([n,lesson['title'],length,lesson['question'],hashlib.sha256(v.read_bytes()).hexdigest()])
print('total',total)
(out/'manifest.json').write_text(json.dumps([dict(lesson=n,title=t,duration=d,question=q,sha256=h) for n,t,d,q,h in rows],indent=2))

"""Render the series from the reviewed script and matching numbered xAI audio.
Requires macOS Avenir Next, Pillow, Python 3, ffmpeg and ffprobe.
Run python3 render.py --frames first. Put numbered MP3s in audio/ and run python3 render.py.
"""
import json, math, os, re, subprocess, sys, wave
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

os.chdir(Path(__file__).resolve().parent)
lessons=json.loads(Path("lessons.json").read_text())
work=Path("work")
out=Path("review")
for p in (work,out,out/"diagrams",out/"scripts",out/"captions",out/"videos"):
    p.mkdir(parents=True,exist_ok=True)
bg="#091728"
white="#F3F7FA"
dim="#B1C5D9"
mint="#77E1C3"
gold="#F9C47D"
blue="#A9BEFF"
@lru_cache(None)
def font(size,weight):
    return ImageFont.truetype("/System/Library/Fonts/Avenir Next.ttc",size,index=weight)

def label(x,y,s,size,color=white,weight=0,width=1720,anchor="lm"):
    while font(size,weight).getlength(s)>width:
        size-=1
    assert size>=21,s
    draw.text((x,y),s,font=font(size,weight),fill=color,anchor=anchor)
def box(x,y,w,h,fill,border=None):
    draw.rounded_rectangle((x,y,x+w,y+h),radius=24,fill=fill,outline=border,width=3)
def arrow(x,y,c):
    draw.line((x,y,x+73,y),fill=c,width=5)
    draw.polygon([(x+71,y-13),(x+91,y),(x+71,y+13)],fill=c)
def wrap(s,limit,size):
    lines=['']
    for word in s.split():
        test=(lines[-1]+' '+word).strip()
        if font(size,0).getlength(test)>limit:lines.append(word)
        else:lines[-1]=test
    return lines

def scene(num,k,phase):
    global draw
    lesson=lessons[num]
    title,path,first,second,line=lesson['scenes'][k]
    nodes=path.split('>')
    assert len(nodes)==3
    im=Image.new("RGB",(1920,1080),bg)
    draw=ImageDraw.Draw(im)
    accent=[mint,blue,gold][(int(num)-2)%3]
    label(92,71,'SE 401    /    '+num+'     '+lesson['title'].upper(),29,accent)
    label(1828,71,f'{k+1:02}   /   06',29,dim,2,200,'rm')
    draw.line((92,121,1828,121),fill='#30475D',width=2)
    label(88,213,title,78)
    label(93,297,lesson['question'],38,dim,5)
    for j,node in enumerate(nodes):
        x=92+j*616
        c=[mint,blue,gold][j]
        box(x,395,504,192,'#122941',c if phase==0 else '#314B64')
        label(x+32,438,'0'+str(j+1),26,c)
        label(x+252,511,node,45,white,0,449,'mm')
        if j<2:arrow(x+513,491,c)
    for j,item in enumerate([first,second]):
        y=660+j*120
        key,value=item.split(' / ',1)
        active=phase==j+1
        box(92,y,1736,102,'#1A3852' if active else '#11253A',accent if active else None)
        label(132,y+51,key.upper(),28,accent,0,385)
        draw.line((555,y+22,555,y+80),fill='#375069',width=2)
        label(602,y+51,value,40,white if active else '#D2E2F1',2,1180)
    for j in range(6):
        draw.rectangle((92+290*j,972,366+290*j,979),fill=accent if j<=k else '#263B53')
    label(92,1024,'REFERENCE DESIGN    /    FICTIONAL EXERCISE',23,dim,2)
    label(1828,1024,'CLARKHUANG.GITHUB.IO',23,dim,2,540,'rm')
    return im

def overview(num):
    global draw
    lesson=lessons[num]
    im=Image.new('RGB',(1920,1440),bg)
    draw=ImageDraw.Draw(im)
    label(82,68,'SOFTWARE ENGINEERING 401     /     LESSON '+num,29,mint)
    label(78,160,lesson['title'],76)
    label(82,247,lesson['question'],40,dim,5)
    for k,(title,path,*_) in enumerate(lesson['scenes']):
        y=322+k*180
        label(84,y+18,f'0{k+1}    '+title,32)
        for j,node in enumerate(path.split('>')):
            x=82+j*622
            col=[mint,blue,gold][j]
            box(x,y+55,512,92,'#152B42')
            label(x+256,y+100,node,36,col,0,468,'mm')
            if j<2:arrow(x+520,y+101,col)
    return im

def frames(num):
    lesson=lessons[num]
    overview(num).save(out/'diagrams'/f'SE401-{num}.png')
    script=[f"# SE 401 • {num} • "+lesson['title'],lesson['question'],f"![Lesson map](../diagrams/SE401-{num}.png)"]
    for k,(title,path,a,b,line) in enumerate(lesson['scenes']):
        script.extend(['## '+title,line,'- '+a+'\n- '+b])
        for phase in range(3):
            scene(num,k,phase).save(work/f'{num}-{k}-{phase}.png')
    (out/'scripts'/f'SE401-{num}.md').write_text('\n\n'.join(script)+'\n')

# The top path is the normal operation. The lower branch is a separate decision or constraint.
maps={
'02':(2,'Recover an interrupted request',['Save intent','Find build-042','Resume existing job'],'No match yet','Reconcile before retrying'),
'03':(3,'Find every affected application',['Access package','Impact analysis','Gift review tests'],'Also affected','Follow-up tests'),
'04':(3,'Enforce policy outside the model',['Agent or portal','Policy check','Allowed operation'],'Restricted export','Deny and record why'),
'05':(4,'Protect the portal on Google Cloud',['Work identity','IAP group check','Cloud Run portal'],'Outside pilot','Deny at the front door'),
'06':(3,'Isolate each build session',['Approved spec','T3 workspace','GitHub App broker'],'Model access','Approved provider only'),
'07':(3,'Authorize each viewer separately',['Shared app','Data gateway','Both funds · $200'],'Fund A only','One allowed gift · $60'),
'08':(5,'Bind test results to one release',['Built artifact','Digest check','Promote tested version'],'Different digest','Block the release'),
'09':(3,'Limit the impact of a failed release',['Gift review v4','Health check','Keep serving v4'],'Failed save','Hold and restore v3'),
'10':(2,'Reuse controls across departments',['Employee portal','Shared controls','Gift review'],'Separate scope','Supply requests')
}
def architecture(num):
    global draw
    k,title,nodes,reason,other=maps[num]
    im=Image.new('RGB',(1920,1080),bg)
    draw=ImageDraw.Draw(im)
    label(92,72,'SE 401    /    '+num+'     ARCHITECTURE',30,mint)
    label(90,191,title,71)
    label(92,287,lessons[num]['question'],39,dim,5)
    for j,s in enumerate(nodes):
        x=92+616*j
        box(x,412,504,178,'#152B42',[mint,blue,mint][j])
        label(x+252,501,s,43,white,0,457,'mm')
        if j<2:arrow(x+513,501,mint)
    draw.line([(960,590),(960,811),(1217,811)],fill=gold,width=5)
    arrow(1218,811,gold)
    label(997,743,reason,32,gold,0,435)
    box(1324,722,504,178,'#312A28',gold)
    label(1576,811,other,38,white,0,459,'mm')
    label(92,1010,'REFERENCE DESIGN    /    '+lessons[num]['title'].upper(),26,dim)
    return im

def stamp(t):
    ms=round(t*1000)
    return f'00:{ms//60000:02}:{ms//1000%60:02}.{ms%1000:03}'
def ff(*args):
    subprocess.run(['ffmpeg','-v','error','-y','-xerror',*args],check=True)

def video(num):
    lesson=lessons[num]
    architecture(num).save(out/'diagrams'/f'SE401-{num}-architecture.png')
    architecture(num).save(work/f'{num}-map.png')
    vtt=['WEBVTT','']
    meta=[';FFMETADATA1','title=SE 401 • '+lesson['title']]
    rate=48000
    samples=bytearray()
    playlist=[]
    for k,(title,path,a,b,line) in enumerate(lesson['scenes']):
        mp3=Path('audio')/f'{num}-{k+1}.mp3'
        raw=subprocess.check_output(['ffmpeg','-v','error','-xerror','-i',mp3,'-ac','1','-ar',str(rate),'-f','s16le','-'])
        duration=len(raw)/2/rate
        assert 5<duration<55,(mp3,duration)
        start=len(samples)/2/rate
        samples.extend(bytes(int(rate*.24))+raw+bytes(int(rate*1.44)))
        end=len(samples)/2/rate
        meta.extend(['[CHAPTER]','TIMEBASE=1/1000',f'START={round(start*1000)}',f'END={round(end*1000)}','title='+title])
        if k==maps[num][0]:
            pieces=[(f'{num}-map',.56),(f'{num}-{k}-1',.21),(f'{num}-{k}-2',.23)]
        else:
            pieces=[(f'{num}-{k}-0',.29),(f'{num}-{k}-1',.32),(f'{num}-{k}-2',.39)]
        for name,share in pieces:
            playlist.extend([f"file '{name}.png'",f'duration {(end-start)*share:.6f}'])
        words=line.split()
        # Weight longer words and sentence boundaries when approximating phrase timing.
        weights=[max(3,len(w))+1+int(w[-1] in '.?!')*3 for w in words]
        pos=0
        while pos<len(words):
            stop=min(pos+10,len(words))
            if len(words)-stop in (1,2):stop-=2
            while stop>pos+4 and len(' '.join(words[pos:stop]))>70:stop-=1
            cut=next((i+1 for i in range(pos+4,stop) if words[i][-1] in '.?!' and len(words)-i>3),stop)
            times=[stamp(start+.12+duration*sum(weights[:j])/sum(weights)) for j in (pos,cut)]
            vtt.extend([' --> '.join(times),' '.join(words[pos:cut]),''])
            pos=cut
    playlist.append(playlist[-2])
    listing=work/f'{num}.txt'
    listing.write_text('\n'.join(playlist)+'\n')
    info=work/f'{num}.meta'
    info.write_text('\n'.join(meta)+'\n')
    sub=out/'captions'/f'SE401-{num}.vtt'
    sub.write_text('\n'.join(vtt)+'\n')
    speech=work/f'{num}.wav'
    with wave.open(str(speech),'wb') as w:
        w.setparams((1,2,rate,0,'NONE','NONE'))
        w.writeframes(samples)
    movie=out/'videos'/f'SE401-{num}.mp4'
    ff('-f','concat','-safe','0','-i',listing,'-i',speech,'-i',sub,'-f','ffmetadata','-i',info,
       '-map','0:v','-map','1:a','-map','2:s','-map_chapters','3','-map_metadata','3',
       '-vf','fps=5,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17',
       '-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ar','48000','-ac','1','-c:a','aac','-b:a','144k',
       '-c:s','mov_text','-metadata:s:s:0','language=eng','-movflags','+faststart','-t',str(end),movie)
    ff('-i',movie,'-map','0:v','-map','0:a','-f','null','-')
    print(num, round(end,2),movie.stat().st_size,flush=True)
if __name__=='__main__':
    for n in sorted(lessons):
        if '--reuse' not in sys.argv:frames(n)
        if '--frames' not in sys.argv:video(n)

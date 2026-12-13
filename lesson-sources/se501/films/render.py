"""Render local 16:9 motion graphics with reviewed numbered narration."""
from pathlib import Path
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
import json, subprocess as sp, sys, math, tempfile, wave, re, textwrap
from concurrent.futures import ThreadPoolExecutor
src=Path(__file__).resolve().parent
site=src.parents[2]
data=json.loads((src/'lessons.json').read_text())
audio=Path(sys.argv[1]).resolve()
video=site/'videos'
fps=12
bg='#091728'
white='#F3F7FA'
dim='#A9BED3'
mint='#77E1C3'
gold='#F9C47D'
blue='#A9BEFF'
muted='#34516B'
colors=[mint,blue,gold]
@lru_cache(None)
def font(n,w):
    return ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',n,index=w)
def txt(d,x,y,s,n,c=white,w=0,width=1160,anchor='lm'):
    while font(n,w).getlength(s)>width:n-=1
    assert n>=15,(s,n)
    d.text((x,y),s,font=font(n,w),fill=c,anchor=anchor)
def panel(d,coords,col='#142D46',edge=None):
    d.rounded_rectangle(coords,16,col,edge,2)
def dot(d,x,y,r,c):
    d.ellipse((x-r,y-r,x+r,y+r),fill=c)
def line(d,pts,col=muted,w=3):
    d.line(pts,fill=col,width=w,joint='curve')
def illustration(d,N,k,t):
    # Left-hand scope. Each instrument is a simulated trace.
    x,y=324,391
    a=2*math.pi*t
    if N==1:
        for i in range(3):
            xx=125+i*139
            panel(d,(xx,301,xx+118,457),'#10263C',colors[i])
            for j in range(6):
                h=9+int(4*math.sin(a+i+j))
                line(d,[(xx+20,329+j*19),(xx+45+4*h,329+j*19)],colors[i] if j<=int(t*6) else muted,6)
        line(d,[(140,493),(515,493)])
        dot(d,140+375*t,493,8,mint)
    elif N==2:
        for j in range(9):
            xx=163+j%3*116; yy=279+j//3*85
            panel(d,(xx,yy,xx+95,yy+66),'#193A4F' if j==k else '#132A40',mint if j==k else muted)
            for z in range(3):line(d,[(xx+20,yy+19+14*z),(xx+70-8*z,yy+19+14*z)],mint if j==k else muted,4)
        dot(d,210+k%3*116+40*math.sin(a),311+k//3*85,7,gold)
    elif N in (3,7):
        for i in range(77):
            xx=113+i*5.5
            h=4+abs(math.sin(i*.49+a)*math.cos(i*.173-a*.5))*94*(.6+.4*math.sin(i*.043))
            line(d,[(xx,y-h),(xx,y+h)],colors[(i//26)%3] if i/77<t else muted,3)
        line(d,[(113+t*420,280),(113+t*420,500)],white,2)
        if N==7:
            for rad in [31,46,61]:d.arc((x-rad,262-rad,x+rad,262+rad),34,146,blue,3)
    elif N in (4,10):
        for j in range(2 if N==4 else 3):
            yy=(311+j*150) if N==4 else 295+j*95
            p=[(137,yy),(260,yy),(374,y),(505,y)]
            line(d,p,colors[j],3)
            f=min(.999,t)*3;i=int(f);f-=i
            dot(d,*[p[i][m]*(1-f)+p[i+1][m]*f for m in [0,1]],9,white)
            dot(d,137,yy,10,colors[j])
        dot(d,505,y,23,mint);dot(d,505,y,12,bg)
    elif N==5:
        h=int(94+30*math.sin(a))
        dot(d,x,365,h,'#253841');dot(d,x,365,76,'#494335');dot(d,x,365,49,gold)
        for j in range(3):line(d,[(292,447+j*12),(356,447+j*12)],gold,5)
        for j in range(9):
            theta=math.radians(150+j*30)
            line(d,[(x+128*math.cos(theta),365+107*math.sin(theta)),(x+153*math.cos(theta),365+123*math.sin(theta))],gold,5)
    elif N==6:
        panel(d,(120,297,401,472),'#112941',blue)
        panel(d,(356,269,502,505),bg,mint)
        for j in range(3):
            line(d,[(146,333+44*j),(310,333+44*j)],colors[j] if t*3>=j else muted,7)
            dot(d,429,334+j*53,14,colors[j] if t*3>=j else muted)
        line(d,[(406,481),(452,481)],dim,3)
    elif N==8:
        for xx in [223,438]:
            d.ellipse((xx-96,y-96,xx+96,y+96),outline=muted,width=2)
            for j in range(-3,4):
                s=j*22;b=math.sqrt(96**2-s*s)
                line(d,[(xx+s*(1-.6*(1-u*u) if xx==223 else 1),y+u*b) for u in [z/30 for z in range(-30,31)]],blue,2)
                line(d,[(xx+u*b,y+s*(1-.6*(1-u*u) if xx==223 else 1)) for u in [z/30 for z in range(-30,31)]],blue,2)
            dot(d,xx+79*math.sin(a),y+24*math.cos(a),9,gold)
    elif N==9:
        for j in range(3):
            yy=299+90*j;col=colors[j] if j==int(t*3)%3 else muted
            line(d,[(152,yy),(265,yy),(372,y),(492,y)],col,5)
            dot(d,152,yy,13,col)
        dot(d,492,y,21,white);dot(d,492,y,13,bg)
@lru_cache(6)
def base(num,k,phase):
    lesson=data[num];N=int(num)
    title,nodes,note,_=lesson['scenes'][k]
    im=Image.new('RGB',(1280,720),bg);d=ImageDraw.Draw(im)
    txt(d,56,45,'SE 501    /    '+num+'     '+lesson['title'].upper(),20,mint,width=1035)
    txt(d,1220,45,f'{k+1:02}   /   06',20,dim,2,125,'rm')
    line(d,[(56,79),(1224,79)],muted,2)
    txt(d,54,135,title,51,width=1170)
    txt(d,57,196,lesson['question'],26,dim,5)
    panel(d,(57,245,592,534),'#0D2034','#203C55')
    for xx in range(80,584,22):
        for yy in range(260,530,22):dot(d,xx,yy,1,'#1C344B')
    for j,item in enumerate(nodes.split('>')):
        yy=245+101*j;col=colors[j]
        panel(d,(627,yy,1223,yy+87),'#193750' if j==phase else '#11273E',col if j==phase else None)
        txt(d,654,yy+44,'0'+str(j+1),22,col)
        txt(d,715,yy+44,item,33,white if j==phase else dim,2,481)
    txt(d,57,582,'LAB NOTE',18,gold);txt(d,205,582,note,27,white,2,997)
    for j in range(6):line(d,[(57+j*196,634),(239+j*196,634)],mint if j<k else muted,4)
    txt(d,57,678,'SIMULATION    /    REFERENCE DESIGN',16,dim,2)
    txt(d,1223,678,'CLARKHUANG.GITHUB.IO',16,dim,2,370,'rm')
    return im
def frame(num,k,t,seconds):
    im=base(num,k,min(2,int(t*3))).copy();d=ImageDraw.Draw(im)
    illustration(d,int(num),k,(seconds/5)%1)
    line(d,[(57+k*196,634),(57+k*196+182*t,634)],mint,4)
    dot(d,57+k*196+182*t,634,5,mint)
    return im
def stamp(t):
    ms=round(t*1000)
    return f'00:{ms//60000:02}:{ms//1000%60:02}.{ms%1000:03}'
def render(num):
    prefix='se501-'+num
    vtt=['WEBVTT',''];meta=[';FFMETADATA1','title=SE 501 - '+data[num]['title']]
    raw=bytearray();counts=[];rate=24000
    for i,(title,_,_,text) in enumerate(data[num]['scenes']):
        pcm=sp.check_output(['ffmpeg','-loglevel','error','-xerror','-i',audio/f'{num}-{i+1}.mp3','-ac','1','-ar',str(rate),'-f','s16le','-'])
        start=len(raw)/(rate*2)
        dur=len(pcm)/(rate*2)
        assert 5<dur<60
        raw.extend(bytes(12000)+pcm+bytes(28800))
        raw.extend(bytes((-len(raw))%(rate*2//fps)))
        end=len(raw)/(rate*2);counts.append(round((end-start)*fps))
        meta.extend(['[CHAPTER]','TIMEBASE=1/1000',f'START={round(start*1000)}',f'END={round(end*1000)}','title='+title])
        # Estimate cue boundaries by word length, with extra weight for sentence pauses.
        words=text.split();w=[max(4,len(v)+1)+3*(v[-1] in '.?!') for v in words]
        pos=0
        while pos<len(words):
            j=min(len(words),pos+10)
            while len(' '.join(words[pos:j]))>69:j-=1
            j=next((h+1 for h in range(pos+4,j) if words[h][-1] in '.?!' and len(words)-h>3),j)
            tt=[stamp(start+.25+dur*sum(w[:h])/sum(w)) for h in (pos,j)]
            vtt+=[' --> '.join(tt),' '.join(words[pos:j]),''];pos=j
    assert end<900
    (video/(prefix+'.vtt')).write_text('\n'.join(vtt))
    frame(num,0,.15,2).save(video/(prefix+'.jpg'),quality=90)
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)
        (p/'c.txt').write_text('\n'.join(meta)+'\n')
        with wave.open(str(p/'a.wav'),'wb') as wav:
            wav.setparams((1,2,rate,0,'NONE','NONE'));wav.writeframes(raw)
        proc=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r',str(fps),'-i','-','-i',p/'a.wav','-i',p/'c.txt','-map','0:v','-map','1:a','-map_chapters','2','-map_metadata','2','-c:v','libx264','-threads','3','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-g','36','-c:a','aac','-b:a','96k','-movflags','+faststart',video/(prefix+'.mp4')],stdin=sp.PIPE)
        for k,count in enumerate(counts):
            for j in range(count):proc.stdin.write(frame(num,k,j/count,j/fps).tobytes())
        proc.stdin.close();assert proc.wait()==0
    print(prefix,round(end,1),flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(3) as pool:list(pool.map(render,sys.argv[2:] or sorted(data)))

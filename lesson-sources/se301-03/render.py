"""SE 301 Lesson 3 review cut. Run python3 render.py in this folder on macOS.
Requires Pillow, Avenir Next, node and ffmpeg with libx264. Put the GPL
eSpeak generator from https://github.com/kripken/speak.js/blob/master/speakGenerator.js
in build/speakGenerator.js first. This review voice is not the Lesson 1 voice.
Only the diagrams and synthetic prompts are reproduced. No account data is needed.
"""
import os,hashlib
from pathlib import Path
import subprocess
root=Path(__file__).resolve().parent
os.chdir(root/'build')
gen=Path('speakGenerator.js').read_bytes()
if hashlib.sha256(gen).hexdigest()!='d83ce9905647988e7496fed48f897564cab264580c77de4d3191cb794dd29898':
 raise ValueError('Unexpected eSpeak generator version')
Path('scenes.json').write_bytes((root/'scenes.json').read_bytes())
Path('synth.js').write_bytes(gen+"\nlet list=require('./scenes.json')\nlist.forEach((s,i)=>s.slice(3).forEach((line,j)=>{\nlet str=line.replaceAll('T3','T three').replaceAll('OpenCode','Open Code').replaceAll('llmster','ell ell em ster').replaceAll('MCP','em see pee').replaceAll('Codex','Code ex').replaceAll('iPhone','eye phone')\nrequire('fs').writeFileSync(i+'-'+j+'.wav',generateSpeech(str,{speed:157,pitch:46,amplitude:92}))\n}))\n".encode())
subprocess.run(['node','synth.js'],check=True)
import json,math,subprocess,wave,functools
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
sc=json.load(open('scenes.json'))
@functools.lru_cache(None)
def font(size,i):
 return ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',size,index=i)
def txt(x,y,s,z=28,c='#F7FAFF',i=2,anchor='lm',w=1150):
 while font(z,i).getlength(s)>w:z-=1
 d.text((x,y),s,font=font(z,i),fill=c,anchor=anchor)
def box(x,y,r,b,color,outline=None):
 d.rounded_rectangle((x,y,r,b),radius=16,fill=color,outline=outline,width=2)
def stamp(t):
 ms=round(t*1000);return f'00:{ms//60000:02}:{ms//1000%60:02}.{ms%1000:03}'
green='#60E5C4';gray='#B3C5D9';dark='#0A1729';yellow='#FFD080'
vtt=['WEBVTT',''];audio=bytearray();slides=[];chap=[];rate=22050
for i,(title,subtitle,items,*speech) in enumerate(sc):
 labels=items.split('|');chap.append((len(audio)/2/rate,title))
 for j,line in enumerate(speech):
  with wave.open(f'{i}-{j}.wav') as src:
   assert src.getframerate()==rate and src.getnchannels()==1
   samples=src.readframes(src.getnframes())
  start=len(audio)/2/rate;audio+=bytes(2*int(.20*rate))+samples+bytes(2*int(.40*rate));end=len(audio)/2/rate
  vtt.extend([stamp(start)+' --> '+stamp(end),line,''])
  im=Image.new('RGB',(1280,720),dark);d=ImageDraw.Draw(im)
  col=yellow if i in (7,8) else green
  txt(66,54,'SOFTWARE ENGINEERING   /   301      +      LESSON 03',20,col,0)
  txt(1214,54,f'{i+1:02}    /    10',20,gray,2,'rm')
  d.line((66,93,1214,93),fill='#31445D',width=2)
  txt(64,157,title,57,i=0)
  txt(68,223,subtitle,30,gray,5)
  if i in [0,2,5,7]:
   n=len(labels);step=1152/n
   for k,l in enumerate(labels):
    x=66+step*(k+.5);y=392;sel=(k<n/2)==(j==0)
    if k<n-1 and not (i==0 and k==2):
     a=x+step/2
     d.line((a-24,y,a+19,y),fill=col,width=3);d.polygon([(a+19,y-7),(a+19,y+7),(a+29,y)],fill=col)
    box(x-step/2+33,315,x+step/2-33,472,'#153F46' if sel and i!=7 else '#182C46',col if sel else '#304963')
    txt(x,351,['ORIGIN','RELAY','AGENT','REVIEW'][k] if i==0 else (['CLIENT','SERVICE','HOST'] if i==2 else ['CLIENT','CONTROL','AGENT'] if i==5 else ['AGENT','SERVER','WEIGHTS'])[k],17,col,0,'mm')
    txt(x,410,l,32,i=0,anchor='mm',w=step-83)
   if i==0:
    d.line([(1065,315),(1065,275),(497,275),(497,307)],fill=col,width=3)
    d.polygon([(489,301),(505,301),(497,314)],fill=col)
    txt(780,257,'VIEW THREAD',14,col,0,'mm')
  else:
   n=len(labels);h=65 if n==4 else 82;top=401-h*n/2
   for k,l in enumerate(labels):
    y=top+h*k;sel=(k<n/2)==(j==0)
    box(68,y,1212,y+h-9,'#1C3652' if sel else '#13263E')
    txt(99,y+h/2-5,f'{k+1:02}' if i!=1 else '→',22,col,0)
    txt(168,y+h/2-5,l,29,i=2,w=665)
    tag={3:['ChatGPT','Anthropic','Grok','CLI missing'],4:['SE301-OAI-71','SE301-CLA-82','SE301-GB-93'],6:['SE301-MCP-37']*2}.get(i)
    if tag:txt(1170,y+h/2-5,tag[k],25,yellow if i==3 and k==3 else green,0,'rm')
  txt(66,581,['FIELD TEST','COURSE MAP','iOS CONNECTED   /   ANDROID UNTESTED','MODEL PICKER','3 OF 3 MATCHED','OUTSIDE AGENT','MATCHED   /   GPT-6.3-ASTRA','PLANNED   /   CLI REQUIRED','PROPOSED CHECK','STUDIO REPLAY PLAN'][i],18,col,0)
  txt(1214,581,'12 DEC 2026     /     CLARKHUANG.GITHUB.IO',17,gray,2,'rm')
  d.rectangle((0,614,1280,719),fill='#040D19')
  words=line.split();cut=min(range(1,len(words)),key=lambda k:abs(len(' '.join(words[:k]))-len(line)/2))
  for row,s in enumerate([' '.join(words[:cut]),' '.join(words[cut:])]):txt(640,649+row*34,s,25,'white',5,'mm',1130)
  for k in range(10):d.rectangle((k*128,0,k*128+124,5),fill=col if k<=i else '#253C55')
  name=f'frame{i}{j}.png';im.save(name);slides.append(f"file '{name}'\nduration {end-start:.6f}")
with wave.open('speech.wav','wb') as out:out.setparams((1,2,rate,0,'NONE','NONE'));out.writeframes(audio)
Path('lesson.vtt').write_text('\n'.join(vtt)+'\n')
Path('chapters.json').write_text(json.dumps(chap,indent=2))
Path('slides.txt').write_text('\n'.join(slides)+"\nfile 'frame91.png'\n")
print(end)
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i','slides.txt','-i','speech.wav','-vf','fps=24,format=yuv420p','-af','highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=9','-ar','44100','-c:a','aac','-b:a','128k','-c:v','libx264','-preset','veryfast','-crf','17','-t',str(end),'-movflags','+faststart','lesson.mp4'],check=True)

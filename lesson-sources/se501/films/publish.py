"""Run from publish_page.py after rendering."""
import json, subprocess, hashlib, re
from pathlib import Path
from html import escape
import gen,markdown

root=Path('software-engineering-501')
course='/'+root.name+'/'
films=json.loads(Path(__file__).with_name('lessons.json').read_text())
catalog=Path('lessons.json')
all_courses=json.loads(catalog.read_text())
base=gen.BASE+course
series=dict(id='se501',title='Software Engineering 501',subtitle='Personal assistants and home automation',page=base,markdown_url=base+'index.md',agents_url=base+'AGENTS.md',status='available',summary='Build and test a voice-first personal assistant using synthetic events, local models and independent controls.',lessons=[])
cards=[]
rows=[]
def clock(s):
    t=round(s)
    return f'{t//60}:{t%60:02}'
d='2026-12-13'
stamp=d+'T14:00:00-05:00'
lab_text=(root/'handbook.md').read_text()
labs=re.findall(r'^### (\d\d) · [^\n]+\n(.*?)(?=^###? |\Z)',lab_text,re.S|re.M)
assert len(labs)==10
for num,lesson in films.items():
    n=int(num);stem=f'se501-{num}';ident=f'se501/{num}'
    dest=root/num; dest.mkdir(exist_ok=True)
    v='/videos/'+stem
    movie=Path(v[1:]+'.mp4')
    version=hashlib.sha256(movie.read_bytes()).hexdigest()[:8]
    info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_chapters','-show_format','-of','json',movie]))
    duration=float(info['format']['duration'])
    chapters=[dict(title=chapter['tags']['title'],start_seconds=float(chapter['start_time'])) for chapter in info['chapters']]
    assert len(chapters)==6 and duration<=900
    title=lesson['title'];question=lesson['question']
    rule=lesson['scenes'][-1][-1]
    series['lessons'].append(dict(id=ident,number=n,title=title,status='available',summary=question,rule=rule,page_url=base+num+'/',video_url=gen.BASE+v+'.mp4',video_version=version,watched_key=ident+'@'+version,poster_url=gen.BASE+v+'.jpg',markdown_url=base+num+'/index.md',agents_url=base+num+'/AGENTS.md',duration_seconds=round(duration,2),published=d,chapters=chapters,captions_url=gen.BASE+v+'.vtt',source_url='https://github.com/clarkhuang/clarkhuang.github.io/tree/main/lesson-sources/se501/films'))
    rows.append(f'{num}. [{title}]({num}/) · {clock(duration)}')
    cards.append(f'<a href="{num}/" data-lesson-link="{ident}" data-watch-id="{ident}" data-video-version="{version}"><span>{num}</span><strong>{escape(title)}</strong><time>{clock(duration)}</time></a>')
    transcript='\n\n'.join('### '+t+'\n\n'+s for t,_,_,s in lesson['scenes'])
    practice=labs[n-1][1].strip().replace('](network-lab.md)','](../network-lab.md)').replace('](phone.md)','](../phone.md)').replace('](architecture.md','](../architecture.md')
    nav=' · '.join(([f'[Previous lesson](../{n-1:02}/)'] if n>1 else [])+['[Course](../)']+([f'[Next lesson](../{n+1:02}/)'] if n<10 else ['[Architecture](../architecture.md)']))
    md=f'# {title}\n\n{question}\n\n[Video]({v}.mp4) · [English captions]({v}.vtt) · {clock(duration)}\n\n## Practice\n\n{practice}\n\n## Transcript\n\n{transcript}\n\n{nav}\n'
    (dest/'index.md').write_text(md)
    (dest/'AGENTS.md').write_text('# SE 501 · '+title+'\n\nUse synthetic exercises only. Read ../AGENTS.md and index.md.\n\n'+rule+'\n')
    links=''.join(f'<li><a data-seek="{c["start_seconds"]}" data-target="lesson-video" href="{v}.mp4#t={c["start_seconds"]}">{clock(c["start_seconds"])} · {escape(c["title"])}</a></li>' for c in chapters)
    def html(s):
        rendered = markdown.markdown(s.replace('.md)', '.html)').replace('.md#', '.html#'))
        return rendered.replace('<pre><code>', '<pre tabindex="0"><code>')
    body=f"""<p class="label"><a href="../">Software Engineering 501</a> / Lesson {num} of 10</p>
<h1>{escape(title)}</h1><p>{escape(question)}</p>
<div class="player"><video id="lesson-video" controls playsinline preload="metadata" width="1280" height="720" poster="{v}.jpg" data-lesson-id="{ident}" data-video-version="{version}" aria-label="{escape(title)}"><source src="{v}.mp4" type="video/mp4"><track kind="captions" srclang="en" label="English" src="{v}.vtt" default></video></div>
<div class="lesson-meta" data-status-scope data-watch-id="{ident}" data-video-version="{version}"><span>{clock(duration)}</span><span data-published="{d}" data-new-at="{stamp}">Published December 13, 2026 <span class="badge" data-new hidden>New</span></span><a href="{v}.vtt">English captions</a><a href="{v}.mp4" download>Download video</a><span class="watch-state"><span class="badge dim unwatched-badge">Not watched</span><span class="badge watched-badge"><span class="check" aria-hidden="true">✓</span>Watched</span><button type="button" class="linkish" data-toggle-watched="{ident}" data-video-version="{version}" aria-pressed="false" hidden>Mark as watched</button></span><span class="status" role="status" data-status></span></div>
<p class="resume" data-resume="lesson-video" hidden><button type="button" class="btn" data-go>Resume</button><button type="button" class="linkish" data-dismiss>Start from the beginning</button></p>
<nav class="film-links" aria-label="Lessons">{html(nav)}</nav>
<h2>Jump to a scene</h2><ol class="scene-list">{links}</ol>
<h2>Practice</h2>{html(practice)}
<details><summary>Read the full transcript</summary>{html(transcript)}</details>
<nav class="film-links" aria-label="Continue">{html(nav)}</nav>"""
    video=gen.video_ld(title,question,v+'.mp4',v+'.jpg',round(duration),None,v+'.vtt')
    video['uploadDate']=stamp
    gen.page(str(dest/'index.html'),title+' — SE 501 — Clark Huang',question,body,root.name,main_class='lesson',video=video)
all_courses['series']=[s for s in all_courses['series'] if s['id']!='se501']+[series]
catalog.write_text(json.dumps(all_courses,ensure_ascii=False,indent=2)+'\n')

"""Regenerate the T3 page from its recorded scenes, chapter times and playbook."""
from pathlib import Path
import json,os,sys,html
here=Path(__file__).resolve().parent
root=here.parents[1]
os.environ['SITE']=str(root)
sys.path.insert(0,str(root/'sitegen'))
import gen,media_dates,ai_friendly as af
base='https://clarkhuang.github.io'
course=root/'software-engineering-301'
dest=course/'03-trace-a-request-through-t3-code'
dest.mkdir(exist_ok=True)
page=str(dest.relative_to(root))+'/index.html'
url=base+'/'+page[:-10]
video='/videos/se301-03-t3-code.mp4'
captions=video[:-3]+'vtt'
poster='/videos/posters/se301-03-t3-code.jpg'
source='https://github.com/clarkhuang/clarkhuang.github.io/tree/next-revision/lesson-sources/se301-03'
title='Trace a request through T3 Code'
summary='Follow a supervised request from Grok Bot through T3 Code to Codex. Check the reply on a phone and learn how to verify a local route.'
rule='Before sharing project files, identify the host, provider, model and permissions. Test a fresh marker in a project-free thread. For local inference, verify the server log and test what happens when the server stops.'
chapters=json.loads((here/'chapters.json').read_text())
scenes=json.loads((here/'scenes.json').read_text())
dur=round(gen.probe(str(root/video[1:])))
dates=media_dates.dates_for(video[1:],repo=str(root),site=str(root))
vld=gen.video_ld(title,summary,video,poster,dur,dates,captions=captions)
assert len(chapters)==len(scenes)==10
text=(course/'index.html').read_text().split('<h3 id="t3-code">')[1].split('<h2 id="4-choose')[0].split('</h3>',1)[1]
text=text.replace('<h4','<h3').replace('</h4>','</h3>').replace('min-width:470px;','')
md=(course/'index.md').read_text().split('### Choose a coding agent in T3 Code')[1].split('## 4. Choose')[0].replace('#### ','### ')
links=transcript=mdchap=mdtrans=''
for (t,label),scene in zip(chapters,scenes):
    assert label==scene[0]
    stamp=gen.mmss(t)
    line=' '.join(scene[3:])
    links+=f'<li><a href="{video}#t={t:.2f}" data-seek="{t:.2f}" data-target="lesson-video"><span class="ts">{stamp}</span><span>{html.escape(label)}</span></a></li>'
    transcript+=f'<p><strong>{stamp}</strong> {html.escape(line)}</p>'
    mdchap+=f'- [{stamp}] {label}\n'
    mdtrans+=f'**{stamp}** {line}\n\n'
body=f"""<p class="crumbs"><a href="/">Home</a> / <a href="/software-engineering-301/">Software Engineering 301</a> / Lesson 3</p>
<h1>{title}</h1>
<div class="player"><video id="lesson-video" controls preload="metadata" playsinline width="1280" height="720" poster="{poster}" data-lesson-id="se301/03" aria-label="{title}">
<source src="{video}" type="video/mp4">
<track kind="captions" srclang="en" label="English" src="{captions}" default>
</video></div>
<div class="lesson-meta" data-watch-id="se301/03" data-status-scope><span>{gen.mmss(dur)}</span><span class="dates" {media_dates.attrs(dates)}>{media_dates.label_html(dates)}</span><span>Narrated in Clark's AI voice</span><a href="{video}" download>Download MP4</a><a href="{captions}">Captions</a><a href="#transcript">Transcript</a>{gen.watch_state('se301/03')}<span class="status" role="status" data-status></span></div>
<p class="resume" data-resume="lesson-video" hidden><button type="button" class="btn" data-go>Resume</button><button type="button" class="linkish" data-dismiss>Start from the beginning</button></p>
<div class="grid2"><section><h2 class="label">The lesson</h2><p>{summary}</p><div class="rulecard" data-status-scope><p class="label">The rule · for your agents</p><p id="rule-se301-03">{rule}</p><p class="tools"><button type="button" class="btn ghost" data-copy="rule-se301-03" hidden>Copy rule</button><span class="status" role="status" data-status></span></p></div><p><a href="#t3-mobile">Connect your phone</a></p></section>
<aside><h2 class="label">Chapters</h2><ol class="chapters">{links}</ol></aside></div>
<p><a href="/software-engineering-301/computer-use/">Lesson 3 lab · Test T3 preview, native Chrome and session approvals</a></p>
<h2>Choose a coding agent</h2>{text}
<h2 id="transcript">Transcript</h2>{transcript}
<nav class="pager" aria-label="Lesson navigation"><a class="prev" href="/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/"><small>Previous</small>Lesson 2: Run goose on a MacBook Pro, then scale it to a Mac Studio</a><a class="next" href="/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/"><small>Next</small>Lesson 4: Connect coding harnesses to clarkbot.ai</a></nav>"""
gen.page(page,title+' — Software Engineering 301 — Clark Huang',summary,body,'software-engineering-301',main_class='lesson',video=vld)
(dest/'index.md').write_text(f"""# {title}

Software Engineering 301 · Lesson 3 · [Video]({base+video}) · {gen.mmss(dur)} · [Captions]({base+captions}) · [Playbook]({base}/software-engineering-301/index.md)

{af.md_prompt_blurb(page)}
## The lesson

{summary}

## The rule

{rule}

## Chapters

{mdchap}
[Lesson 3 lab · Test T3 preview, native Chrome and session approvals](https://clarkhuang.github.io/software-engineering-301/computer-use/)

## Choose a coding agent
{md}
## Transcript

{mdtrans.rstrip()}

## Lesson navigation

- Previous: [Lesson 2: Run goose on a MacBook Pro, then scale it to a Mac Studio](https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/index.md)
- Next: [Lesson 4: Connect coding harnesses to clarkbot.ai](https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/index.md)
""")
(dest/'AGENTS.md').write_text(f'# {title}\n\nRead {url}index.md and {base}/software-engineering-301/AGENTS.md. {rule}\n\nDistinguish the verified hosted routes and iPhone viewing from the pending local inference and Android tests. Never publish private connection links or credentials.\n')
path=root/'lessons.json'
data=json.loads(path.read_text())
series=next(s for s in data['series'] if s['id']=='se301')
items=series['lessons']
entry=dict(id='se301/03',number=3,title=title,status='available',summary=summary,rule=rule,page_url=url,video_url=base+video,poster_url=base+poster,markdown_url=url+'index.md',agents_url=url+'AGENTS.md',facts_checked='2026-12-12',source_url=source,duration_seconds=round(dur,1),chapters=[dict(start_seconds=round(t,2),title=c) for t,c in chapters],captions_url=base+captions,format='written lesson with a video primer')
entry.update(gen.catalog_dates(dates))
series['lessons']=[l for l in items if l['id']!='se301/03']+[entry]
path.write_text(json.dumps(data,ensure_ascii=False,indent=2))

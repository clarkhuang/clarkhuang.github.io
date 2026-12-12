from pathlib import Path
import json, html, zipfile
out=Path('review')
import shutil
(out/'software-engineering-401').mkdir(exist_ok=True)
lab=Path('../../software-engineering-401/platform_lab.py')
if lab.exists():shutil.copyfile(lab,out/'software-engineering-401/platform_lab.py')
lessons=json.loads(Path('lessons.json').read_text())
manifest=json.loads((out/'manifest.json').read_text())
prompts=[
'Simulate a timeout after a preview exists. Retry twice with the same operation ID, then try the same ID as another owner. Show resource counts and access decisions.',
'Create a dependency map for two apps importing one access package. Compare the test plan for a label edit with a change to the shared permission check.',
'Build a table of allow and deny cases. Test a read grant, a restricted export and a revoked grant through two simulated assistant sessions.',
'Prepare a read-only cloud readiness report. Mark unknown permissions and missing approvals. Simulate sign-in as a pilot member, an excluded colleague and an anonymous visitor.',
'Design the browser flow to extend gift review. Use a saved model response, simulate cancellation and restore the previous preview. Identify the proof still needed for a real T3 session.',
'Use three fictional gifts worth $60, $40 and $100. Limit the first to Fund A, the second to Fund B and the third to both. Test a warm cache and a revoked grant across the screen, export and scheduled refresh.',
'Compare a $600 and $400 instruction with a $650 and $350 entry. Show both differences. Disable draft persistence in a test copy, prove the browser check fails and restore it.',
'Simulate a 99% target over 1,000 requests with eight failures. Add two failures. Show which promotions must pause and how to restore a compatible earlier build.',
'Build a fictional supply request for 12 boxes with 7 available. Import request 17 twice. Export, restore, revoke and retire the sample. Confirm no duplicate or purchase occurred.']
header="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>SE 401 · Employee app platform</title>
<style>
*{box-sizing:border-box}body{margin:0 auto;max-width:1060px;padding:4vw;background:#091728;color:#f3f7fa;font:17px/1.55 system-ui}h1,h2{line-height:1.12;letter-spacing:-.04em}h1{font-size:clamp(36px,6vw,74px)}h2{font-size:clamp(28px,4vw,44px)}small,a{color:#77e1c3}small{font-weight:700;letter-spacing:.13em}nav{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(235px,1fr))}nav a,aside{background:#152b42;padding:18px;border-radius:10px}nav a{text-decoration:none}nav a:hover{background:#244465}section{margin:64px 0;padding-top:28px;border-top:1px solid #375069}video,img{width:100%;border-radius:10px}summary{cursor:pointer;color:#a9beff;padding:12px 0}aside{margin:20px 0}strong{color:#f9c47d}p{max-width:75ch}code{overflow-wrap:anywhere}a{overflow-wrap:anywhere}</style>
<header id="top"><small>SOFTWARE ENGINEERING 401 &nbsp; / &nbsp; LESSONS 02–10</small>
<h1>Build an employee<br>app platform</h1>
<p>Follow a fictional gift through a private build, access checks and a release. Finish by giving a second team the same tools. Each exercise uses sample data. Start locally and obtain separate authorization before connecting real services or spending money.</p><p>For Lesson 2, open a terminal in the extracted folder and run <code>python3 -I software-engineering-401/platform_lab.py</code>. Both checks should pass.</p></header><nav>"""
items=[]; toc=[]
for i,m in enumerate(manifest):
 n=m['lesson'];name='SE401-'+n;lesson=lessons[n]
 title=html.escape(m['title'])
 toc.append(f'<a href="#s{n}"><small>{n} &nbsp; / &nbsp; {m["duration"]}</small><br>{title}</a>')
 transcript=''.join('<h3>'+html.escape(row[0])+'</h3><p>'+html.escape(row[-1])+'</p>' for row in lesson['scenes'])
 items.append(f"""<section id="s{n}"><small>LESSON {n} &nbsp; / &nbsp; {m['duration']}</small>
<h2>{title}</h2><p>{html.escape(m['question'])}</p>
<video controls preload="none" poster="diagrams/{name}-architecture.png" src="videos/{name}.mp4"><track kind="captions" label="English" srclang="en" src="captions/{name}.vtt"></video>
<aside><strong>Try it with your agent</strong><br>{prompts[i]}</aside>
<details><summary>Architecture and exercise map</summary><img loading="lazy" src="diagrams/{name}-architecture.png" alt="{title} architecture"><img loading="lazy" src="diagrams/{name}.png" alt="Six steps for {title}"></details>
<details><summary>Read the script</summary>{transcript}</details>
<a href="videos/{name}.mp4">Open MP4</a> · <a href="scripts/{name}.md">Script</a> · <a href="captions/{name}.vtt">Captions</a> · <a href="#top">All lessons</a></section>""")
 script=out/'scripts'/(name+'.md')
 body=script.read_text()
 if '## Try it with your agent' not in body:
  body=body.replace('![Lesson map]',f'![Architecture](../diagrams/{name}-architecture.png)\n\n![Lesson map]')
  script.write_text(body+'\n## Try it with your agent\n\n'+prompts[i]+'\n')
(out/'index.html').write_text(header+''.join(toc)+'</nav>'+''.join(items)+'</html>')
with zipfile.ZipFile('SE401-Lessons-02-10.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in sorted(out.rglob('*')):
  if f.is_file() and not f.name.startswith('.'): z.write(f,f.relative_to(out))
with zipfile.ZipFile('SE401-Lessons-02-10.zip') as z:
 assert z.testzip() is None and len(z.namelist())==48
 print('Verified',len(z.namelist()),'files')

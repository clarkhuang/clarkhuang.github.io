"""Run from repo root with Python-Markdown installed. Render the SE501 draft."""
import os
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
os.chdir(root)
os.environ['SITE'] = str(root)
sys.path.insert(0, str(root / 'sitegen'))
import gen,markdown
base=Path('software-engineering-501')
for name,title in [('index','Personal assistants and whole-home automation'),('build','A local-first household build sheet')]:
 s=(base/(name+'.md')).read_text().replace('](build.md)','](build.html)').replace('](index.md)','](./)')
 body=markdown.markdown(s,extensions=['tables','toc']).replace('<table>','<div style="overflow-x:auto"><table>').replace('</table>','</table></div>')
 gen.page(str(base/(name+'.html')),title+' — Software Engineering 501 — Clark Huang','Plan a personal AI assistant, phone handoff and a home that works offline. Draft course and test plan.', '<p class="label">SE 501 · Course design preview</p>'+body,'software-engineering-501',main_class='lesson',noindex=True)

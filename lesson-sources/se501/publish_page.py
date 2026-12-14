"""Run from repo root with Python-Markdown installed. Render the SE501 draft."""
import os
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
os.chdir(root)
os.environ['SITE'] = str(root)
sys.path.insert(0, str(root / 'sitegen'))
import gen
import markdown
import runpy, re

runpy.run_path(str(Path(__file__).with_name("figures.py")))
runpy.run_path(str(Path(__file__).with_name("equipment.py")),run_name="__main__")
runpy.run_path(str(Path(__file__).with_name("network.py")))
base = Path("software-engineering-501")
pages = {
    "handbook": "Project handbook",
    "network-lab": "Remote access, UniFi and wireless cameras",
    "storyboards": "Ten video storyboards",
    "clients": "Studio web admin and Flutter calling",
    "reference": "Sample reference architecture",
    "identity": "Voice, face recognition and guest identity",
    "phone": "From Bland to a Twilio test line",
    "migration": "Replacing Grok Bot and improving the system",

    "index": "Personal assistants and whole-home automation",
    "build": "A local-first household build sheet",
    "architecture": "Whole Life architecture atlas",
    "equipment": "Home equipment and purchasing worksheet",
}
films = runpy.run_path(str(Path(__file__).parent/"films"/"publish.py"))
from landing import publish_overview
publish_overview(base, films)

for name, title in pages.items():
    if name == "index":
        continue
    s = (base / (name + ".md")).read_text().replace("](index.md)", "](./)")
    for key in pages:
        s = s.replace(f"]({key}.md", f"]({key}.html")
    body = markdown.markdown(s, extensions=["tables", "toc"])
    body = body.replace("<table>", '<div tabindex="0" style="overflow-x:auto"><table>').replace("</table>", "</table></div>")
    body = body.replace('<pre><code>', '<pre tabindex="0"><code>')
    body = body.replace("<img ", '<img style="width:100%;height:auto" width="1440" height="900" ')
    gen.page(str(base / (name + ".html")), title + " — Software Engineering 501 — Clark Huang",
             "A voice-first home on one Mac Studio. Local engineering, dual internet connections and guest access.",
             '<p class="label">SE 501 · Personal assistants and home automation</p>' + body,
             "software-engineering-501", main_class="lesson", noindex=False)

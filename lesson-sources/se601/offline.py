"""Make a portable copy of the course. Run after publish_page.py."""

import json
import re
import shutil
import sys
from pathlib import Path

repo = Path(__file__).resolve().parents[2]
course = repo / "software-engineering-601"
out = Path(sys.argv[1]).resolve()
out.mkdir(parents=True, exist_ok=True)
shutil.copyfile(repo / "styles.css", out / "styles.css")
for media in (repo / "videos").glob("se601-*"):
    shutil.copyfile(media, out / media.name)
for file in course.rglob("*"):
    if not file.is_file():
        continue
    dest = out / file.relative_to(course)
    dest.parent.mkdir(exist_ok=True)
    if file.suffix != ".html":
        shutil.copyfile(file, dest)
        continue
    parent = "" if file.parent == course else "../"
    original = file.read_text()
    title = re.search(r"<title>.*?</title>", original)[0]
    body = re.search(r"<main .*?</main>", original, re.S)[0]
    body = re.sub(r'<details class="ai-use">.*?</details>', "", body, flags=re.S)
    body = body.replace('"/videos/', '"' + parent).replace(
        'href="/', 'href="https://clarkhuang.github.io/'
    )
    body = re.sub(r'href="((?:\.\./|\./)?(?:\d\d/)?)"', r'href="\1index.html"', body)
    if parent:
        vtt = (out / f"se601-{file.parent.name}.vtt").read_text()
        body = re.sub(r'(<track [^>]+) src="[^"]+"', r"\1", body)
        body += """<script>
const video = document.querySelector("video");
document.querySelector("track").src = URL.createObjectURL(new Blob([%s], {type:"text/vtt"}));
document.querySelectorAll("[data-seek]").forEach(link => link.onclick = event => {
  event.preventDefault();
  video.currentTime = Number(link.dataset.seek);
  video.play();
});
</script>""" % json.dumps(vtt)
    dest.write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">{title}
<link rel="stylesheet" href="{parent}styles.css"></head><body>
<header class="wrap"><p><a href="{parent}index.html">SE 601 · Course home</a> · Offline edition</p></header>
{body}</body></html>''')
shutil.make_archive(str(out), "zip", out)

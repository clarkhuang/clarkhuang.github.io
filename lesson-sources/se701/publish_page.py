"""Publish recorded SE 701 labs from labs.md without rebuilding recorded courses."""

import json
import subprocess
import hashlib
from scenes import films, labs
import os
from pathlib import Path
import sys
from html import escape
import markdown

source = Path(__file__).resolve().parent
repo = source.parents[1]
os.chdir(repo)
os.environ["SITE"] = str(repo)
sys.path.insert(0, str(repo / "sitegen"))
import gen

root = Path("software-engineering-701")
base = gen.BASE + "/" + root.name + "/"


def clock(seconds):
    minutes, seconds = divmod(round(seconds), 60)
    return f"{minutes}:{seconds:02}"


def chapters_for(path, scenes):
    cues = path.read_text().strip().split("\n\n")
    assert cues.pop(0) == "WEBVTT"
    chapters = []
    for label, _, words in scenes:
        heard = []
        while len(heard) < len(words.split()):
            timing, *text = cues.pop(0).splitlines()
            if not heard:
                hours, mins, secs = timing.split()[0].split(":")
                start = int(hours) * 3600 + int(mins) * 60 + float(secs)
                chapters.append(dict(title=label, start_seconds=start))
            heard.extend(" ".join(text).split())
        assert heard == words.split(), (path, label)
    assert not cues
    return chapters


summary = "Build a simulated home that notices changes, respects privacy and keeps essential functions independent of AI."
series = dict(
    id="se701",
    title="Software Engineering 701",
    subtitle="Ambient intelligence",
    format="video",
    status="available",
    summary=summary,
    page=base,
    markdown_url=base + "index.md",
    agents_url=base + "AGENTS.md",
    lessons=[],
)
intro = """# SE 701 · Build an aware home

The kitchen floor sensor reports water while the Mac Studio is restarting. What still works? What can the house tell you with confidence?

**12 video labs · TOTAL · English captions and transcripts · Fictional events · No hardware required**

Ambient intelligence means using the surroundings to decide when to help and when to stay quiet. Start with a paper diagram. Finish by replaying a day of household events with the AI switched off. Every outcome here is an exercise, not a measured safety claim.

Use the [SE 501 home](/software-engineering-501/) as the system under test and the [SE 601 software factory](/software-engineering-601/) as its builder. Work through the examples on paper or ask a local agent to implement the same requirements in a simulator.
"""
body = (
    markdown.markdown(intro)
    + '<p><a class="btn" href="01/">Start lab 1</a> · <a href="day.csv" download>Download the fictional day (CSV)</a></p>METER'
)
index = intro + "\n[Download the fictional day (CSV)](day.csv)\n"
links = [f"## [SE 701 · Ambient intelligence]({base}index.md)"]
urls = [base]
for i, lab in enumerate(labs, 1):
    num = f"{i:02}"
    title, question, rule = lab.split("\n\n")[:3]
    title = title.removeprefix("# ")
    rule = rule.removeprefix("**Rule.** ")
    dest = root / num
    dest.mkdir(exist_ok=True)
    path = base + num + "/"
    urls.append(path)
    n = i
    film_title, scenes = films[i - 1]
    assert film_title == title
    ident = "se701/" + num
    v = "/videos/se701-" + num
    movie = Path(v[1:] + ".mp4")
    dates = gen.media_dates.dates_for(str(movie), repo=str(repo), site=str(repo))
    d = dates["published"] if dates else "2026-12-14"
    stamp = dates["published_at"] if dates else d + "T21:00:00-05:00"
    label = (
        "Published " + gen.media_dates.display(d) if dates else "Recorded Dec 14, 2026"
    )
    version = hashlib.sha256(movie.read_bytes()).hexdigest()[:8]
    duration = float(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-select_streams",
                "v:0",
                "-show_entries",
                "stream=duration",
                "-of",
                "csv=p=0",
                movie,
            ]
        )
    )
    chapters = chapters_for(movie.with_suffix(".vtt"), scenes)
    assert chapters[-1]["start_seconds"] < duration
    series["lessons"].append(
        dict(
            id=ident,
            number=n,
            title=title,
            status="available",
            summary=question,
            rule=rule,
            page_url=base + num + "/",
            video_url=gen.BASE + v + ".mp4",
            video_version=version,
            watched_key=ident + "@" + version,
            poster_url=gen.BASE + v + ".jpg",
            markdown_url=base + num + "/index.md",
            agents_url=base + num + "/AGENTS.md",
            duration_seconds=round(duration, 2),
            published=d,
            chapters=chapters,
            captions_url=gen.BASE + v + ".vtt",
            source_url="https://github.com/clarkhuang/clarkhuang.github.io/tree/main/lesson-sources/se701",
        )
    )
    nav = ["[All labs](../)"]
    if i > 1:
        nav.insert(0, f"[Previous lab](../{i - 1:02}/)")
    if i < len(labs):
        nav.append(f"[Next lab](../{i + 1:02}/)")
    else:
        nav.append("[Return to the factory](/software-engineering-601/12/)")
    heading = f"[SE 701](../) · Video lab {num} of 12 · Simulation"
    heading += f"\n\n[Video]({v}.mp4) · [English captions]({v}.vtt) · {clock(duration)}"
    transcript = "\n\n".join("### " + t + "\n\n" + words for t, _, words in scenes)
    footer = " · ".join(nav)
    (dest / "index.md").write_text(
        lab.replace("\n\n", "\n\n" + heading + "\n\n", 1)
        + "\n\n"
        + "## Transcript\n\n"
        + transcript
        + "\n\n"
        + footer
        + "\n"
    )
    (dest / "AGENTS.md").write_text(
        f"# SE 701 · {title}\n\nRead ../AGENTS.md and index.md. Use synthetic examples only.\n\n{rule}\n"
    )
    jumps = "".join(
        f'<li><a data-seek="{c["start_seconds"]}" data-target="lesson-video" href="{v}.mp4#t={c["start_seconds"]}">{clock(c["start_seconds"])} · {escape(c["title"])}</a></li>'
        for c in chapters
    )
    content = f"""<p class="label"><a href="../">SE 701</a> · Lab {num} of 12 · Simulation</p>
<h1>{escape(title)}</h1><p>{escape(question)}</p>
<div class="player"><video id="lesson-video" controls playsinline preload="metadata" width="1280" height="720" poster="{v}.jpg" data-lesson-id="{ident}" data-video-version="{version}" aria-label="{escape(title)}"><source src="{v}.mp4" type="video/mp4"><track kind="captions" srclang="en" label="English" src="{v}.vtt" default></video></div>
<div class="lesson-meta" data-status-scope data-watch-id="{ident}" data-video-version="{version}"><span>{clock(duration)}</span><span data-published="{d}" data-new-at="{stamp}">{label} <span class="badge" data-new hidden>New</span></span><a href="{v}.vtt">English captions</a><a href="{v}.mp4" download>Download video</a><span class="watch-state"><span class="badge dim unwatched-badge">Not watched</span><span class="badge watched-badge"><span class="check" aria-hidden="true">✓</span>Watched</span><button type="button" class="linkish" data-toggle-watched="{ident}" data-video-version="{version}" aria-pressed="false" hidden>Mark as watched</button></span><span class="status" role="status" data-status></span></div>
<p class="resume" data-resume="lesson-video" hidden><button type="button" class="btn" data-go>Resume</button><button type="button" class="linkish" data-dismiss>Start from the beginning</button></p>
<nav class="film-links" aria-label="Lessons">{markdown.markdown(footer)}</nav>
<h2>Jump to a scene</h2><ol class="scene-list">{jumps}</ol>
<details><summary>Read the full transcript</summary>{markdown.markdown(transcript)}</details>
<h2>Practice</h2>{markdown.markdown(lab.split("\n\n", 2)[2])}
<nav class="film-links" aria-label="Continue">{markdown.markdown(footer)}</nav>"""
    video = gen.video_ld(
        title, question, v + ".mp4", v + ".jpg", round(duration), None, v + ".vtt"
    )
    video["uploadDate"] = stamp
    gen.page(
        str(dest / "index.html"),
        title + " — SE 701 — Clark Huang",
        question,
        content,
        root.name,
        main_class="lesson",
        video=video,
    )
    if i in (1, 5, 9):
        part = ["Observe the home", "Decide when to help", "Test the whole system"][
            (i - 1) // 4
        ]
        body += f'<h2>{part}</h2><div class="film-index">'
        index += "\n## " + part + "\n\n"
    body += f'<a href="{num}/" data-lesson-link="{ident}" data-watch-id="{ident}" data-video-version="{version}"><span>{num}</span><strong>{escape(title)}</strong><time>{clock(duration)}</time></a>'
    if i % 4 == 0:
        body += "</div>"
    index += f"- [{num} · {title}]({num}/) · {clock(duration)}\n"
    links.append(f"- [{num} · {title}]({path}index.md) — {question}")
links.append(f"- [Fictional day (CSV)]({base}day.csv): synthetic household events for the SE 701 labs")
total = clock(sum(item["duration_seconds"] for item in series["lessons"]))
# The meter is hidden until site.js counts this browser's watched labs.
watched_meter = (
    f'<div class="meter" data-progress="{",".join(x["id"] for x in series["lessons"])}"'
    f' data-video-versions="{",".join(x["video_version"] for x in series["lessons"])}" hidden>'
    f'<progress max="{len(series["lessons"])}" value="0" aria-label="SE 701 labs watched">0 of {len(series["lessons"])}</progress>'
    f'<span class="count">0 of {len(series["lessons"])} watched</span></div>'
)
body = "<section data-status-scope>" + body.replace("TOTAL", total).replace("METER", watched_meter) + "</section>"
(root / "index.md").write_text(index.replace("TOTAL", total))
gen.page(
    str(root / "index.html"),
    "SE 701 · Ambient intelligence — Clark Huang",
    summary,
    body,
    root.name,
    main_class="lesson",
)
catalog = Path("lessons.json")
data = json.loads(catalog.read_text())
data["series"] = [s for s in data["series"] if s["id"] != "se701"] + [series]
catalog.write_text(json.dumps(data, indent=2, ensure_ascii=False))
for name in ("llms.txt", "llms-full.txt"):
    p = Path(name)
    old = [
        line
        for line in p.read_text().splitlines()
        if not (
            (line.startswith("## [SE 701") and base in line)
            or (line.startswith("- [") and f"{base}" in line and "/index.md)" in line)
            or (f"{base}day.csv" in line)
        )
    ]
    p.write_text("\n".join(old).rstrip() + "\n\n" + "\n".join(links) + "\n")
p = Path("sitemap.xml")
old = [
    line
    for line in p.read_text().splitlines()
    if base not in line and "</urlset>" not in line
]
p.write_text(
    "\n".join(old + [f"  <url><loc>{url}</loc></url>" for url in urls] + ["</urlset>"])
    + "\n"
)

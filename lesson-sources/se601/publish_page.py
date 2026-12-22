"""Publish the twelve recorded lessons from the checked-in media and scripts."""

import hashlib
import json
import os
import subprocess
import sys
from html import escape
from pathlib import Path

import markdown

source = Path(__file__).resolve().parent
repo = source.parents[1]
os.chdir(repo)
os.environ["SITE"] = str(repo)
sys.path.insert(0, str(repo / "sitegen"))
import gen

root = Path("software-engineering-601")
root.mkdir(exist_ok=True)
base = gen.BASE + "/" + root.name + "/"
catalog = Path("lessons.json")
all_courses = json.loads(catalog.read_text())
series = dict(
    id="se601",
    title="Software Engineering 601",
    subtitle="Build the builder",
    page=base,
    markdown_url=base + "index.md",
    agents_url=base + "AGENTS.md",
    status="available",
    summary="Build a local computer-use agent and use it to engineer the simulated SE 501 home.",
    lessons=[],
)
cards, rows = [], []
lines = (source / "course.txt").read_text().splitlines()
labs = (source / "labs.txt").read_text().splitlines()
assert len(lines) == 72 and len(labs) == 12
guides = {
    "architecture": "Local computer use and model trials",
    "factory": "Build all ten SE 501 labs",
    "inventory": "Scan purchases and track food",
    "systems": "Connect home equipment",
    "cleaning": "Dispatch a vacuum from camera evidence",
    "replay": "Run the household simulator",
}


def clock(seconds):
    minutes, seconds = divmod(round(seconds), 60)
    return f"{minutes}:{seconds:02}"


def html(text):
    text = text.replace("](index.md)", "](./)")
    for name in guides:
        text = text.replace("/" + name + ".md", "/" + name + ".html").replace(
            "](" + name + ".md", "](" + name + ".html"
        )
    body = markdown.markdown(text, extensions=["tables", "toc"])
    return body.replace(
        "<table>", '<div tabindex="0" style="overflow-x:auto"><table>'
    ).replace("</table>", "</table></div>")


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


for i, lab in enumerate(labs):
    n = i + 1
    num = f"{n:02}"
    title = lines[6 * i]
    scenes = [row.split("|") for row in lines[6 * i + 1 : 6 * i + 6]]
    question, rule, task, test = lab.split("|")
    practice = f"**Rule.** {rule}\n\n{task}\n\n**Pass condition.** {test}"
    ident = "se601/" + num
    dest = root / num
    dest.mkdir(exist_ok=True)
    v = "/videos/se601-" + num
    movie = Path(v[1:] + ".mp4")
    dates = gen.media_dates.dates_for(str(movie), repo=str(repo), site=str(repo))
    d = dates["published"] if dates else "2026-12-14"
    stamp = dates["published_at"] if dates else d + "T17:00:00-05:00"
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
            source_url="https://github.com/clarkhuang/clarkhuang.github.io/tree/main/lesson-sources/se601",
        )
    )
    rows.append(f"{num}. [{title}]({num}/) · {clock(duration)}")
    cards.append(
        f'<a href="{num}/" data-lesson-link="{ident}" data-watch-id="{ident}" data-video-version="{version}"><span>{num}</span><strong>{escape(title)}</strong><time>{clock(duration)}</time></a>'
    )
    transcript = "\n\n".join("### " + t + "\n\n" + s for t, _, s in scenes)
    nav = " · ".join(
        ([f"[Previous lesson](../{n - 1:02}/)"] if n > 1 else [])
        + ["[Course](../)"]
        + (
            [f"[Next lesson](../{n + 1:02}/)"]
            if n < 12
            else ["[Run the simulator](../replay.md)"]
        )
    )
    md = f"# {title}\n\n{question}\n\n[Video]({v}.mp4) · [English captions]({v}.vtt) · {clock(duration)}\n\nIllustrated simulation. No live household actions.\n\n## Practice\n\n{practice}\n\n## Transcript\n\n{transcript}\n\n{nav}\n"
    (dest / "index.md").write_text(md)
    (dest / "AGENTS.md").write_text(
        "# SE 601 · "
        + title
        + "\n\nUse synthetic exercises only. These videos are illustrated simulations. Read ../AGENTS.md and index.md.\n\n"
        + rule
        + "\n"
    )
    links = "".join(
        f'<li><a data-seek="{c["start_seconds"]}" data-target="lesson-video" href="{v}.mp4#t={c["start_seconds"]}">{clock(c["start_seconds"])} · {escape(c["title"])}</a></li>'
        for c in chapters
    )
    body = f"""<p class="label"><a href="../">Software Engineering 601</a> / Lesson {num} of 12</p>
<h1>{escape(title)}</h1><p>{escape(question)}</p>
<div class="player"><video id="lesson-video" controls playsinline preload="metadata" width="1280" height="720" poster="{v}.jpg" data-lesson-id="{ident}" data-video-version="{version}" aria-label="{escape(title)}"><source src="{v}.mp4" type="video/mp4"><track kind="captions" srclang="en" label="English" src="{v}.vtt" default></video></div>
<div class="lesson-meta" data-status-scope data-watch-id="{ident}" data-video-version="{version}"><span>{clock(duration)}</span><span data-published="{d}" data-new-at="{stamp}">{label} <span class="badge" data-new hidden>New</span></span><a href="{v}.vtt">English captions</a><a href="{v}.mp4" download>Download video</a><span class="watch-state"><span class="badge dim unwatched-badge">Not watched</span><span class="badge watched-badge"><span class="check" aria-hidden="true">✓</span>Watched</span><button type="button" class="linkish" data-toggle-watched="{ident}" data-video-version="{version}" aria-pressed="false" hidden>Mark as watched</button></span><span class="status" role="status" data-status></span></div>
<p class="resume" data-resume="lesson-video" hidden><button type="button" class="btn" data-go>Resume</button><button type="button" class="linkish" data-dismiss>Start from the beginning</button></p>
<nav class="film-links" aria-label="Lessons">{html(nav)}</nav>
<h2>Jump to a scene</h2><ol class="scene-list">{links}</ol>
<p class="section-note">Illustrated simulation · No live household actions</p><h2>Practice</h2>{html(practice)}
<details><summary>Read the full transcript</summary>{html(transcript)}</details>
<nav class="film-links" aria-label="Continue">{html(nav)}</nav>"""
    video = gen.video_ld(
        title, question, v + ".mp4", v + ".jpg", round(duration), None, v + ".vtt"
    )
    video["uploadDate"] = stamp
    gen.page(
        str(dest / "index.html"),
        title + " — SE 601 — Clark Huang",
        question,
        body,
        root.name,
        main_class="lesson",
        video=video,
    )

all_courses["series"] = [s for s in all_courses["series"] if s["id"] != "se601"] + [
    series
]
catalog.write_text(json.dumps(all_courses, ensure_ascii=False, indent=2) + "\n")
total = clock(sum(x["duration_seconds"] for x in series["lessons"]))
intro = f"""# SE 601 · Build the builder

A technician calls twice. Can your assistant save one reminder, even after you shut down the software that built it?

Build a local agent that can use a Mac. Give it a development workspace, then use the resulting software factory to implement [all ten SE 501 labs](/software-engineering-501/). Start with one window and finish with a home that runs independently.

**12 videos · {total} · English captions and transcripts.** The films illustrate simulations. The Mac Studio trials and the household build are exercises. You can [try the simulator](replay.md) without installing anything.
"""
resources = "## Project guides\n\n" + "\n".join(
    f"- [{title}]({key}.md)" for key, title in guides.items()
)
resources += "\n\n[SE 301 computer-use lab](/software-engineering-301/computer-use/) · [SE 501 handbook](/software-engineering-501/handbook.md)\n"
# The meter is hidden until site.js counts this browser's watched lessons.
watched_meter = (
    f'<div class="meter" data-progress="{",".join(x["id"] for x in series["lessons"])}"'
    f' data-video-versions="{",".join(x["video_version"] for x in series["lessons"])}" hidden>'
    f'<progress max="{len(series["lessons"])}" value="0" aria-label="SE 601 lessons watched">0 of {len(series["lessons"])}</progress>'
    f'<span class="count">0 of {len(series["lessons"])} watched</span></div>'
)
body = html(intro) + '<p><a class="btn" href="01/">Start lesson 1</a></p>' + watched_meter
md = intro
for title, a, b in [
    ("Build the local agent", 0, 4),
    ("Build the factory", 4, 6),
    ("Build and test the home", 6, 12),
]:
    md += f"\n## {title}\n\n" + "\n".join(rows[a:b]) + "\n"
    body += f'<h2>{title}</h2><div class="film-index">' + "".join(cards[a:b]) + "</div>"
(root / "index.md").write_text(md + "\n" + resources)
gen.page(
    str(root / "index.html"),
    "SE 601 · Build the builder — Clark Huang",
    series["summary"],
    "<section data-status-scope>" + body + html(resources) + "</section>",
    root.name,
    main_class="lesson",
)
for name, title in guides.items():
    body = html((root / (name + ".md")).read_text())
    if name == "replay":
        body += (source / "simulator.html.in").read_text()
    gen.page(
        str(root / (name + ".html")),
        title + " — SE 601 — Clark Huang",
        title + ". A simulated SE 601 project.",
        body,
        root.name,
        main_class="lesson",
    )

# Preserve other publishers' sections, including unpublished edits.
links = [f"## [SE 601 · Build the builder]({base}index.md)", ""]
links += [
    f"- [{x['number']:02} · {x['title']}]({x['markdown_url']}) — {x['summary']}"
    for x in series["lessons"]
]
links += [f"- [{title}]({base}{key}.md)" for key, title in guides.items()]
for file in ["llms.txt", "llms-full.txt"]:
    path = Path(file)
    previous = "\n".join(
        line
        for line in path.read_text().splitlines()
        if not line.startswith(("## [SE 601 · Build the builder](", "- ["))
        or base not in line
    )
    path.write_text(previous.rstrip() + "\n\n" + "\n".join(links) + "\n")
sitemap = Path("sitemap.xml")
urls = (
    [base]
    + [x["page_url"] for x in series["lessons"]]
    + [base + k + ".html" for k in guides]
)
existing = [
    line
    for line in sitemap.read_text().splitlines()
    if base not in line and "</urlset>" not in line
]
sitemap.write_text(
    "\n".join(
        existing + [f"  <url><loc>{url}</loc></url>" for url in urls] + ["</urlset>"]
    )
    + "\n"
)

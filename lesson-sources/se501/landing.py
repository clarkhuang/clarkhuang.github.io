"""Course overview and Markdown from one set of lessons and resources."""
import gen

GUIDES = {
    "Plan the system": [
        ("handbook", "Project handbook and tests"),
        ("architecture", "Architecture diagrams"),
        ("reference", "Reference home"),
        ("build", "Local build protocol"),
    ],
    "Build the assistant": [
        ("clients", "Web console and mobile app"),
        ("phone", "Twilio test line"),
        ("identity", "Voice, face and guest access"),
        ("migration", "Migrate existing routines"),
    ],
    "Equip the home": [
        ("network-lab", "Networking and cameras"),
        ("equipment", "Equipment and prices"),
        ("network-lab.csv", "Network worksheet (CSV)"),
        ("equipment.csv", "Equipment worksheet (CSV)"),
    ],
}


def publish_overview(root, films):
    duration = films["clock"](sum(item["duration_seconds"] for item in films["series"]["lessons"]))
    title = "Build a local AI assistant for your home"
    intro = ("Turn a phone call into a reminder, check who can control a light "
             "and test what still works when the internet goes down.")
    setup = "Start with a laptop and simulated devices. You can complete the first pass without buying hardware."
    heading = f"10 video labs · {duration} total · English captions and transcripts"
    md = [f"# SE 501 · {title}", intro, setup, heading, "## Lessons", "\n".join(films["rows"]), "## Project guides"]
    lessons = films["series"]["lessons"]
    # The meter is hidden until site.js counts this browser's watched lessons.
    meter = (f'<div class="meter" data-progress="{",".join(x["id"] for x in lessons)}"'
             f' data-video-versions="{",".join(x["video_version"] for x in lessons)}" hidden>'
             f'<progress max="{len(lessons)}" value="0" aria-label="SE 501 lessons watched">0 of {len(lessons)}</progress>'
             f'<span class="count">0 of {len(lessons)} watched</span></div>')
    groups = []
    for group, links in GUIDES.items():
        md.append("### " + group)
        md.append("\n".join(f"- [{name}]({key if '.' in key else key+'.md'})" for key, name in links))
        items = "".join(f'<li><a href="{key if "." in key else key+".html"}">{name}</a></li>' for key, name in links)
        groups.append(f'<div><h3>{group}</h3><ul>{items}</ul></div>')
    md.append("[Video storyboards](storyboards.md) · [SE 301](/software-engineering-301/) · [SE 401](/software-engineering-401/)")
    (root / 'index.md').write_text("\n\n".join(md)+"\n")
    body = f"""
<section class="course-intro" aria-labelledby="course-title">
  <div>
    <p class="edition">Software Engineering 501</p>
    <h1 id="course-title">{title}</h1>
    <p>{intro}</p>
    <div class="course-actions"><a class="btn" href="01/">Start lesson 1</a><a href="#guides">Project guides</a></div>
  </div>
  <a class="course-still" href="01/" aria-label="Watch lesson 1, Prove the model is local">
    <img src="/videos/se501-01.jpg" alt="" width="1280" height="720" fetchpriority="high">
  </a>
</section>
<section class="course-lessons" aria-labelledby="lessons">
  <h2 id="lessons">Lessons</h2>
  <p>{heading}</p>
  {meter}
  <div class="film-index">{"".join(films["cards"])}</div>
  <p class="course-setup">{setup}</p>
</section>
<section class="course-guides" aria-labelledby="guides">
  <h2 id="guides">Project guides</h2>
  <div class="guide-list">{"".join(groups)}</div>
  <p>Related material · <a href="storyboards.html">Video storyboards</a> · <a href="/software-engineering-301/">SE 301</a> · <a href="/software-engineering-401/">SE 401</a></p>
</section>"""
    gen.page(str(root/'index.html'), title+" — SE 501 — Clark Huang", intro,
             body, root.name, main_class="course-overview")

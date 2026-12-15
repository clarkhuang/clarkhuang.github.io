"""Publish written SE 701 labs from labs.md without rebuilding recorded courses."""

import json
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
labs = (source / "labs.md").read_text().strip().split("\n---\n")
assert len(labs) == 12
summary = "Build a simulated home that notices changes, respects privacy and keeps essential functions independent of AI."
series = dict(
    id="se701",
    title="Software Engineering 701",
    subtitle="Ambient intelligence",
    format="written",
    status="available",
    summary=summary,
    page=base,
    markdown_url=base + "index.md",
    agents_url=base + "AGENTS.md",
    lessons=[],
)
intro = """# SE 701 · Build an aware home

The kitchen floor sensor reports water while the Mac Studio is restarting. What still works? What can the house tell you with confidence?

**12 written labs · Fictional events · No hardware required**

Ambient intelligence means using the surroundings to decide when to help and when to stay quiet. Start with a paper diagram. Finish by replaying a day of household events with the AI switched off. Every outcome here is an exercise, not a measured safety claim.

Use the [SE 501 home](/software-engineering-501/) as the system under test and the [SE 601 software factory](/software-engineering-601/) as its builder. Work through the examples on paper or ask a local agent to implement the same requirements in a simulator.
"""
body = (
    markdown.markdown(intro)
    + '<p><a class="btn" href="01/">Start lab 1</a> · <a href="day.csv" download>Download the fictional day (CSV)</a></p>'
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
    series["lessons"].append(
        dict(
            id="se701/" + num,
            number=i,
            title=title,
            summary=question,
            rule=rule,
            format="written",
            status="available",
            page_url=path,
            markdown_url=path + "index.md",
            agents_url=path + "AGENTS.md",
        )
    )
    nav = ["[All labs](../)"]
    if i > 1:
        nav.insert(0, f"[Previous lab](../{i - 1:02}/)")
    if i < len(labs):
        nav.append(f"[Next lab](../{i + 1:02}/)")
    else:
        nav.append("[Return to the factory](/software-engineering-601/12/)")
    heading = f"[SE 701](../) · Written lab {num} of 12 · Simulation"
    footer = " · ".join(nav)
    (dest / "index.md").write_text(
        lab.replace("\n\n", "\n\n" + heading + "\n\n", 1) + "\n\n" + footer + "\n"
    )
    (dest / "AGENTS.md").write_text(
        f"# SE 701 · {title}\n\nRead ../AGENTS.md and index.md. Use synthetic examples only.\n\n{rule}\n"
    )
    content = (
        f'<p class="label"><a href="../">SE 701</a> · Written lab {num} of 12 · Simulation</p>'
        + markdown.markdown(lab)
        + '<nav class="film-links" aria-label="Continue">'
        + markdown.markdown(footer)
        + "</nav>"
    )
    gen.page(
        str(dest / "index.html"),
        title + " — SE 701 — Clark Huang",
        question,
        content,
        root.name,
        main_class="lesson",
    )
    if i in (1, 5, 9):
        part = ["Observe the home", "Decide when to help", "Test the whole system"][
            (i - 1) // 4
        ]
        body += f'<h2>{part}</h2><div class="film-index">'
        index += "\n## " + part + "\n\n"
    body += f'<a href="{num}/"><span>{num}</span><strong>{escape(title)}</strong><span aria-hidden="true">→</span></a>'
    if i % 4 == 0:
        body += "</div>"
    index += f"- [{num} · {title}]({num}/)\n"
    links.append(f"- [{num} · {title}]({path}index.md) — {question}")
(root / "index.md").write_text(index)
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
        if not (line.startswith(("## [SE 701", "- [")) and base in line)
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

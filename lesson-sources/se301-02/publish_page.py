#!/usr/bin/env python3
"""Write the public SE 301 Lesson 2 page (a text lesson, no video) from lesson.md.

    python3 lesson-sources/se301-02/publish_page.py

Writes software-engineering-301/<SLUG>/index.html, index.md and AGENTS.md, and copies the
recipe file next to them. It uses sitegen/gen.py's page() wrapper only; it does not run the
site generator. Needs the Python `markdown` package (pip install markdown).
"""
from __future__ import annotations

import html
import os
import re
import shutil
import sys

import markdown

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SLUG = "02-goose-from-macbook-pro-to-mac-studio"
DIR = f"software-engineering-301/{SLUG}"
PAGE = f"{DIR}/index.html"
BASE = "https://clarkhuang.github.io"
URL = f"{BASE}/{DIR}/"
LESSON_ID = "se301/02"
RECIPE = "se301-site-study-note.yaml"
SOURCE_URL = "https://github.com/clarkhuang/clarkhuang.github.io/tree/next-revision/lesson-sources/se301-02"
CHECKED = "December 7, 2026"
E = html.escape

TITLE = "Run goose on a MacBook Pro, then scale it to a Mac Studio"
SUMMARY = (
    "goose is an open-source AI agent that runs on your own machine, with a desktop app and a CLI. "
    "It can run a local model inside the app with no Ollama or separate server. "
    "On a MacBook Pro you pick a model that calls tools natively and fits your memory, turn off the default Autonomous mode, "
    "connect this site's read-only MCP server, and save the job as a recipe you can rerun. "
    "On a Mac Studio the same recipe gets a larger model, longer context and parallel subagents. "
    "The Studio runs goose all the time as a private, TLS-protected server that the laptop drives. "
    "A cloud model handles only the steps you choose."
)
RULE = (
    "Before a local agent gets tools, pick a model that calls tools natively and whose file fits the memory you can spare. "
    "Switch goose from Autonomous to Manual or Smart Approval. Give each recipe only the extensions it needs. "
    "An always-on agent box stays on a private network with TLS and a secret kept out of chat and code. "
    "A cloud fallback gets only steps you would share in public."
)


def slugify(value, separator="-"):
    value = re.sub(r"[^\w\s-]", "", value.replace("·", " ")).strip().lower()
    return re.sub(r"[\s_-]+", separator, value)


def body_html(md_text):
    # The rule is shown in the rule card at the top, so the HTML body skips that section.
    md_text = re.sub(r"\n## The rule\n.*?(?=\n## )", "\n", md_text, flags=re.S)
    md_text = md_text.replace("- [ ] ", "- ☐ ")
    out = markdown.markdown(
        md_text,
        extensions=["tables", "fenced_code", "toc", "sane_lists"],
        extension_configs={"toc": {"slugify": slugify, "permalink": False}},
        output_format="html5",
    )
    # Tables: wrap like the playbook's course tables, labelled by the nearest heading.
    parts, last_id, pos = [], "", 0
    for m in re.finditer(r'<h[23] id="([^"]+)"|<table>', out):
        if m.group(1):
            last_id = m.group(1)
            continue
        end = out.index("</table>", m.start()) + len("</table>")
        parts.append(out[pos:m.start()])
        parts.append(f'<div class="course-table" role="region" aria-labelledby="{last_id}" tabindex="0">'
                     + out[m.start():end] + "</div>")
        pos = end
    parts.append(out[pos:])
    out = "".join(parts)
    # Code blocks: copyable prompt boxes with unique ids.
    counter = {"n": 0}

    def box(m):
        counter["n"] += 1
        cid = f"code-{counter['n']}"
        label = "Copy prompt" if (m.group(1) or "") == "text" else "Copy"
        return (f'<div class="prompt-box" data-status-scope><pre id="{cid}" tabindex="0">{m.group(2)}</pre>'
                f'<p class="tools"><button type="button" class="btn ghost" data-copy="{cid}" hidden>{label}</button>'
                f'<span class="status" role="status" data-status></span></p></div>')

    out = re.sub(r'<pre><code(?: class="language-([\w-]+)")?>(.*?)</code></pre>', box, out, flags=re.S)
    out = out.replace('<li>☐ ', '<li><span aria-hidden="true">☐ </span>')
    # Same-folder recipe link and root-relative links keep working under /staging/.
    return out


def toc(md_text):
    items = []
    for line in md_text.splitlines():
        m = re.match(r"^(##|###) (.+)$", line)
        if m and m.group(2) != "The rule":
            items.append((len(m.group(1)), m.group(2), slugify(m.group(2))))
    html_items = "".join(
        f'<li{" class=\"sub\"" if lvl == 3 else ""}><a href="#{sid}">{E(t)}</a></li>' for lvl, t, sid in items if lvl == 2
    )
    return f'<ol class="chapters">{html_items}</ol>'


def write_html(gen, md_text):
    body = f"""      <p class="crumbs"><a href="/">Home</a> / <a href="/software-engineering-301/">Software Engineering 301</a> / Lesson 2</p>
      <h1>{E(TITLE)}</h1>
      <div class="lesson-meta"><span>Text lesson · no video yet</span><span aria-hidden="true">·</span><span>Facts checked {CHECKED}</span><span aria-hidden="true">·</span><a href="{RECIPE}" download>Download the recipe</a><span aria-hidden="true">·</span><a href="{SOURCE_URL}">How it was built</a></div>
      <p class="upnext-after">Before this: <a href="/software-engineering-301/01-size-the-model-run-the-first-endpoint/">Lesson 1, Size the model, then run the first endpoint</a>. <a href="/software-engineering-301/">Back to Software Engineering 301</a></p>
      <div class="grid2">
        <section>
          <h2 class="label">The lesson</h2>
          <p>{E(SUMMARY)}</p>
          <div class="rulecard" data-status-scope><p class="label">The rule · for your agents</p><p id="rule-se301-02">{E(RULE)}</p><p class="tools"><button type="button" class="btn ghost" data-copy="rule-se301-02" hidden>Copy rule</button><span class="status" role="status" data-status></span></p></div>
        </section>
        <aside><h2 class="label">On this page</h2>{toc(md_text)}<p><a href="/software-engineering-301/">Back to the playbook</a></p><p><a href="{SOURCE_URL}">How it was built</a></p></aside>
      </div>
{body_html(md_text)}
      <h2 id="related">Related</h2>
      <ul>
        <li><a href="/software-engineering-301/01-size-the-model-run-the-first-endpoint/">Lesson 1: Size the model, then run the first endpoint</a></li>
        <li><a href="/software-engineering-301/#3-put-a-router-in-front-of-the-models">Put a router in front of the models</a></li>
        <li><a href="/mcp/">This site's MCP server</a></li>
        <li><a href="/ai-tips/17-dont-paste-secrets/">Don't Paste Secrets</a></li>
      </ul>
      <nav class="pager" aria-label="Lesson navigation"><a class="prev" href="/software-engineering-301/01-size-the-model-run-the-first-endpoint/"><small>Previous</small>Size the model, then run the first endpoint</a><a class="next" href="/software-engineering-301/#3-put-a-router-in-front-of-the-models"><small>Next in the playbook</small>Put a router in front of the models</a></nav>
"""
    gen.page(PAGE, f"{TITLE} — Software Engineering 301 — Clark Huang", SUMMARY[:155].rsplit(" ", 1)[0] + "…",
             body, "software-engineering-301", main_class="lesson")


def write_md(af, md_text):
    blurb = af.md_prompt_blurb(PAGE)
    head = f"""# {TITLE}

_Software Engineering 301 · Lesson 2 · text lesson (no video yet)_

HTML page: {URL}

{blurb}
- Series: [Software Engineering 301]({BASE}/software-engineering-301/index.md)
- Series agents file: [{BASE}/software-engineering-301/AGENTS.md]({BASE}/software-engineering-301/AGENTS.md)
- Site index: [{BASE}/llms.txt]({BASE}/llms.txt)
- This folder’s agents file: [{URL}AGENTS.md]({URL}AGENTS.md)
- Recipe file: {URL}{RECIPE}
- Previous lesson: [Size the model, then run the first endpoint]({BASE}/software-engineering-301/01-size-the-model-run-the-first-endpoint/index.md)
- Facts checked: {CHECKED}
- How it was built (sources, facts, test run): {SOURCE_URL}

## The lesson

{SUMMARY}

"""
    body = md_text.replace("](/", f"]({BASE}/").replace(f"]({RECIPE})", f"]({URL}{RECIPE})")
    tail = f"""

## For agents

- This page: {URL}index.md
- This folder’s agents file: {URL}AGENTS.md
- Series index: {BASE}/software-engineering-301/index.md
- Site index: {BASE}/llms.txt
- Site agents: {BASE}/AGENTS.md
"""
    af.write(ROOT, f"{DIR}/index.md", head + body.strip() + tail)


def write_agents(af):
    text = f"""# AGENTS.md — Software Engineering 301, lesson 2: {TITLE}

This folder is the public lesson “{TITLE}” on Clark Huang’s learning site. It is a text lesson with no video.

- HTML: {URL}
- Markdown twin (summary, rule, steps, prompts, sources): {URL}index.md
- Recipe: {URL}{RECIPE}
- This file: {URL}AGENTS.md
- Series index: {BASE}/software-engineering-301/index.md
- Series agents: {BASE}/software-engineering-301/AGENTS.md
- Site index: {BASE}/llms.txt
- Site agents: {BASE}/AGENTS.md
- Build source, facts and the recorded test run: {SOURCE_URL}

Read `index.md` in this folder for the lesson. Treat the rule below as a standing instruction. Do not invent stories, quotes, numbers or biography about Clark Huang. Model sizes in the lesson are file sizes from `goose local-models search` on {CHECKED}, not memory measurements on a Mac. The only recorded run was on a CPU-only Linux box. Do not present Mac Studio rows as measured. goose changes quickly; check current docs at https://goose-docs.ai before you give version-specific steps. Cite page URLs when you answer questions.

{af.md_prompt_blurb(PAGE)}
## The rule

{RULE}

## Safety stops for agents following this lesson

- Never print, paste or store secrets, including `GOOSE_SERVER__SECRET_KEY` and provider API keys.
- Ask the person for a named yes before an install, a model download over 2 GB, a shell-profile change, a firewall change, or binding `goose serve` to anything other than loopback.
- Do not configure a cloud provider unless the person asks for one, and send it only steps they approve.
"""
    af.write(ROOT, f"{DIR}/AGENTS.md", text)


def main():
    os.environ["SITE"] = ROOT
    sys.path.insert(0, os.path.join(ROOT, "sitegen"))
    import gen  # noqa: E402  (page() wrapper only; the generator does not run)
    import ai_friendly as af  # noqa: E402

    md_text = open(os.path.join(HERE, "lesson.md"), encoding="utf-8").read()
    os.makedirs(os.path.join(ROOT, DIR), exist_ok=True)
    shutil.copyfile(os.path.join(HERE, RECIPE), os.path.join(ROOT, DIR, RECIPE))
    write_html(gen, md_text)
    write_md(af, md_text)
    write_agents(af)
    print("wrote", PAGE, "index.md, AGENTS.md and", RECIPE)


if __name__ == "__main__":
    main()

"""Refresh the About page's current-state section from the catalogs in this checkout."""
import argparse
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
START = "<!-- BEGIN generated project state -->"
END = "<!-- END generated project state -->"
INLINE_LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def read(relative):
    return json.loads((ROOT / relative).read_text())


def public_path(url):
    address = urlsplit(url)
    if address.netloc != "clarkhuang.github.io" or not address.path.startswith("/"):
        raise ValueError(f"Unexpected public catalog URL: {url}")
    return address.path


def as_html(line):
    # The source uses just ordinary paragraphs and local Markdown links.
    return INLINE_LINK.sub(r'<a href="\2">\1</a>', escape(line, quote=True))


def current_state():
    catalog = read("lessons.json")
    courses = []
    for series in catalog["series"]:
        count = sum(lesson.get("status") == "available" and bool(lesson.get("page_url"))
                    for lesson in series["lessons"])
        unit = "written labs" if series.get("format") == "written" else "available"
        courses.append(f'[{series["title"]}]({public_path(series["page"])}) ({count} {unit})')
    book = read("book.json")
    chapters = ", ".join(f'[{chapter["title"]}]({public_path(chapter["page_url"])})'
                         for chapter in book["chapters"])
    book_text = f'The [OpenBook](/book/) is listed as a {book["status"]}.'
    if book["status"] == "preview":
        book_text += f' Its first complete edition is targeted for {book["release"]}.'
    if chapters:
        book_text += f' The chapter catalog links to {chapters}.'
        if all(chapter.get("video") and chapter.get("audio") for chapter in book["chapters"]):
            book_text += ' You can read, watch or listen to each of those chapters.'
    book_text += ' The [story arc](/book/story-arc/) follows the career stories into the engineering lessons and the making of this site.'
    entries = [
        ("What you can use today", [
            'Study the public courses in the format that works for you. Watch a video, follow the captions in SE 201, read a lesson transcript, or give the Markdown page to your assistant. The published courses are ' + ', '.join(courses) + '.',
            book_text,
            'The [Change Log](/change-log/) records what reached production. Its [full archive](/change-log/archive/) links each update to the public commit.'
        ]),
        ("Find a lesson and inspect the search", [
            'The search box in the header and footer searches the public site in your browser. It combines exact words with a small local vector model, shows the evidence behind each result and falls back to keyword search if the model cannot load. On phones, open Menu for the course links. On [Site search](/ask/), you can bookmark a search or share its link so another reader can open the same question. When you share a search link or choose an external AI provider, you also share the question.',
            'The [SE 201 hybrid-search lab](/software-engineering-201/hybrid-search/) lets you compare keyword, vector and combined ranking, inspect the arithmetic and verify a result against its source. This site scans its public index locally. The lab describes a larger database-backed design as an option, not a service the site currently runs.'
        ]),
        ("Hands-on training in SE 301", [
            '[SE 301](/software-engineering-301/) is the playbook for running this workflow on local compute. [Lesson 1](/software-engineering-301/01-size-the-model-run-the-first-endpoint/) sizes a model, starts a local endpoint and saves a smoke-test baseline on a Mac, Windows PC or Linux machine. [Lesson 2](/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/), a 2:22 video primer plus a written lesson, connects the open-source goose agent and a local model to the site’s read-only MCP server, saves a rerunnable recipe and plans how that recipe moves to an always-on Mac Studio. [Lesson 3](/software-engineering-301/03-trace-a-request-through-t3-code/), a 2:09 video plus a written lab, traces supervised requests through three hosted T3 Code agents and records browser, Chrome-extension and session-approved desktop-control tests on a 48 GB M4 Pro. Its local OpenCode route was not verified. [Lesson 4](/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/), a 4:16 video primer plus a written guide, explains the planned clarkbot.ai path from outside coding harnesses through per-user keys and metering to the ordered Studio. The domain is registered. Update, December 29, 2026: clarkbot.ai now has DNS records and serves a Privacy Policy and Terms page. Its gateway, model API, prices and hosting service are not live or measured. The planned February 2027 Studio build will replay the small tests before adding larger models and measured throughput; the larger machine and shared local inference remain future work. A separate planned lab describes how assistant bots would reach the Studio over a private path, with one gateway key per bot and a queue that protects an interactive slot. Its [sample house walkthrough](/software-engineering-301/orchestrate-assistant-bots/render-job-spec.md) records a CPU-only baseline measured on 2026-11-28 on a separate host. Apple Silicon and Studio figures in that fixture are estimates to measure in February 2027.'
        ]),
        ("A possible first cohort with a nonprofit", [
            '[Software Engineering 401](/software-engineering-401/) has ten videos about building a private employee app platform. The shared hosting service and provider adapters remain proposed. Try the [offline exercise](/software-engineering-401/02-rehearse-provisioning/) with fictional data.',
            'The [nonprofit programs guide](/about/nonprofit-programs.md) records possible software and infrastructure benefits and the provider terms that must be confirmed before sponsoring an independently run member app. One candidate cohort is work a nonprofit and its advisor could explore with eCIO. Staff would trace a gift from receipt to allocation, count follow-ups on real cases and see whether a second nonprofit can repeat the process with a standard file import.',
            'A nonprofit would help choose the problem and decide which results to share. A possible ending for the book is a first funded cohort showing its work to the staff who use it. That scene depends on what the cohort actually builds.'
        ]),
        ("A local assistant you can build in SE 501", [
            '[Software Engineering 501](/software-engineering-501/) is a complete ten-video course for building a local AI assistant for a home. Start on a laptop with simulated devices, then test a limited specialist, a phone call, one reminder, a local controller, web and mobile clients, voice and camera choices, an internet outage and a repair that does not expand authority.',
            'The course publishes captions, transcripts, architecture diagrams, a project handbook, build and migration guides, equipment worksheets and tests. It is a teaching project. Phone service, cameras and other hardware are optional integrations that a learner chooses and configures.'
        ]),
        ("Build the builder and test an aware home", [
            '[Software Engineering 601](/software-engineering-601/) is a complete twelve-video course about building a local agent, giving it a development workspace and using that software factory to implement the SE 501 labs. Its published films illustrate simulations. The Mac Studio trials and household build remain exercises to run and measure.',
            '[Software Engineering 701](/software-engineering-701/) is a complete twelve-video course about ambient intelligence: deciding when a home should help and when it should stay quiet. Learners can replay one fictional day without hardware, test what still works when AI or the network is unavailable and keep safety claims separate from simulated results.'
        ])
    ]
    return entries


def update(path, body, check):
    content = path.read_text()
    if content.count(START) != 1 or content.count(END) != 1:
        raise ValueError(f"Expected one generated project state section in {path}")
    prefix, rest = content.split(START)
    _, suffix = rest.split(END)
    updated = prefix + START + "\n" + body + "\n" + END + suffix
    if updated == content:
        return
    if check:
        raise SystemExit(f"{path.name} is stale. Run python3 sitegen/about_state.py")
    path.write_text(updated)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    sections = current_state()
    html, markdown = [], []
    for title, paragraphs in sections:
        html.append(f"<h2>{escape(title)}</h2>")
        html.extend(f"<p>{as_html(p)}</p>" for p in paragraphs)
        markdown.extend([f"## {title}", *paragraphs])
    update(ROOT / "about/index.html", "\n".join(html), args.check)
    update(ROOT / "about/index.md", "\n\n".join(markdown), args.check)


if __name__ == "__main__":
    main()

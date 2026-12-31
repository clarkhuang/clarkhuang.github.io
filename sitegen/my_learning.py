"""Render a public Pages learning directory from this checkout's published catalogs."""
import json
import re
import sys
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

import ai_friendly
import gen

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "integrations/reader-sync"))
from catalog import load_catalog  # Same versioned player keys used by the reader.


def catalog(name):
    return json.loads((ROOT / name).read_text())


def path(url):
    parsed = urlsplit(url)
    if parsed.scheme != "https" or parsed.netloc != "clarkhuang.github.io":
        raise ValueError(f"Unexpected public catalog URL: {url}")
    return parsed.path


def shown_length(page_url, seconds):
    """Return the length the lesson page shows, so this list never differs from it by a second."""
    if seconds is None:
        return ""
    page = ROOT / path(page_url).strip("/") / "index.html"
    found = re.search(r'"duration":\s*"PT(\d+)M(\d+)S"', page.read_text(encoding="utf-8")) if page.is_file() else None
    if found:
        return f"{int(found[1])}:{int(found[2]):02d}"
    return gen.mmss(seconds)


def render():
    desc = "Read and watch on the learning site, resume on this device, or open your private reader account."
    html = ['<h1>My learning</h1>',
            '<p class="lede">Choose a lesson or chapter. Open a lab or play a recording with its transcript.</p>',
            '<section data-learning-local hidden><h2>Continue on this device</h2><ul></ul></section>',
            '<section><h2>Your reader account</h2>',
            '<p data-learning-identity>Use GitHub sign-in to access your private profile and account bookmarks.</p>',
            '<p class="muted">Sign-ins are counted in Google Analytics with an anonymous ID, never your GitHub handle. '
            '<a href="/book/editorial-policy/#analytics">Privacy note</a>.</p>',
            '<p data-learning-account-links hidden></p>',
            '<p>Playback on these public pages saves your place in this browser. '
            'Use the account player to save a position across devices.</p></section>',
            '<h2>Browse courses and book chapters</h2>']
    md = [desc, '## Your reader account',
          'Public lesson playback saves progress on this device. Use the account player for cross-device positions. '
          'Open the private profile to manage preferences and agent permissions. '
          'Sign-ins are counted in Google Analytics with an anonymous ID, never your GitHub handle.',
          '## Browse courses and book chapters']
    def group(title, entries):
        # Videos carry "<lesson id>@<version>" keys. site.js marks the watched ones and counts them per course.
        keys = [key.split("@") for *_, key, _ in entries if key]
        count = (f' <span class="learning-count" data-progress="{escape(",".join(k[0] for k in keys), quote=True)}"'
                 f' data-video-versions="{escape(",".join(k[1] for k in keys), quote=True)}" hidden>'
                 f'<span class="count">0 of {len(keys)} watched</span></span>') if keys else ""
        html.append(f'<details><summary>{escape(title)} ({len(entries)}){count}</summary><ul>')
        md.append("### " + title)
        for label, url, markdown_url, key, duration in entries:
            href = path(url)
            # The "Continue on this device" row names the course: eight courses each have a lesson 3.
            attr = (f' data-local-key="{escape(key, quote=True)}"'
                    f' data-local-label="{escape(title + " · " + label, quote=True)}"') if key else ""
            watch = (f' data-watch-id="{escape(key.split("@")[0], quote=True)}"'
                     f' data-video-version="{escape(key.split("@")[1], quote=True)}"') if key else ""
            timing = shown_length(url, duration)
            suffix = f' <span class="muted">({timing})</span>' if timing else ""
            html.append(f'<li{watch}><a href="{escape(href, quote=True)}"{attr}>{escape(label)}</a>{suffix}</li>')
            md.append(f'- [{label}]({markdown_url})' + (f' ({timing})' if timing else ""))
        html.append('</ul></details>')
    for series in catalog("lessons.json")["series"]:
        group(series["title"], [(f'{l["number"]}. {l["title"]}', l["page_url"], l["markdown_url"],
                                l.get("watched_key"), l.get("duration_seconds"))
                               for l in series["lessons"] if l["status"] == "available"])
    book = catalog("book.json")
    group(book["title"], [(c["title"], c["page_url"], c["markdown_url"], None, None) for c in book["chapters"]])
    # Book video and audio have independent positions. Keep the public directory
    # grouped by work while mapping saved playback to the matching player.
    for key, track in load_catalog(ROOT).items():
        if path(track["page"]).startswith("/book/"):
            title = f'{track["title"]} ({track["kind"]})'
            html.append(f'<span hidden data-local-key="{escape(key)}" data-local-path="{escape(path(track["page"]))}"'
                        f' data-local-label="{escape(title, quote=True)}"></span>')
    html.append('<p><a href="/book/">Book preview and audiobook</a> · '
                '<a href="/software-engineering-301/">SE 301 local-compute playbook</a> · '
                '<a href="/software-engineering-401/">SE 401 lessons</a> · <a href="/software-engineering-501/">SE 501 lessons</a> · <a href="/software-engineering-601/">SE 601 lessons</a> · <a href="/software-engineering-701/">SE 701 labs</a></p>')
    md.append('[Book preview and audiobook](/book/) · [SE 301 playbook](/software-engineering-301/) · '
              '[SE 401 lessons](/software-engineering-401/) · [SE 501 lessons](/software-engineering-501/) · [SE 601 lessons](/software-engineering-601/) · [SE 701 labs](/software-engineering-701/)')
    gen.page("my-learning/index.html", "My learning — Clark Huang", desc, "\n".join(html), current="my-learning")
    ai_friendly.write_prose_twins(str(ROOT), "my-learning/index.html", "My learning", "\n\n".join(md), desc)


if __name__ == "__main__":
    render()

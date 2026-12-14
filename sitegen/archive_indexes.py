"""Add navigable destinations for directory links in immutable preview editions."""
from html import escape
from pathlib import Path
import os

from gen import analytics_head


def build(root):
    source = root / "book-source"
    archive = source / "preview/archive"
    editions = [archive / f"book-v0.{i}" for i in (1, 2, 3)]

    def index(folder, title, targets):
        folder.mkdir(parents=True, exist_ok=True)
        links, lines = [], []
        for label, target in targets:
            if not target.is_file():
                raise FileNotFoundError(target)
            href = os.path.relpath(target, folder)
            links.append(f'<li><a href="{escape(href)}">{escape(label)}</a></li>')
            lines.append(f"- [{label}]({href})")
        if not links:
            raise ValueError(f"Empty index at {folder}")
        (folder / "index.md").write_text(f"# {title}\n\n" + "\n".join(lines) + "\n")
        (folder / "AGENTS.md").write_text(
            f"# {title}\n\nFollow [the source index](index.md). Cite the original file and edition. "
            "Keep archived material distinct from the current preview.\n")
        (folder / "index.html").write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{escape(title)} — Clark Huang</title>
<link rel="stylesheet" href="/styles.css">
<link rel="alternate" type="text/markdown" href="index.md">
<link rel="help" href="AGENTS.md">
{analytics_head()}
</head>
<body>
<main class="wrap">
<p><a href="/book/">Silicon Valley C Players</a></p>
<h1>{escape(title)}</h1>
<ul>
{chr(10).join(links)}
</ul>
<p><a href="index.md">Markdown</a> · <a href="AGENTS.md">Agent instructions</a></p>
</main>
</body>
</html>
""")

    def scene_title(path):
        heading = path.read_text().splitlines()[0].removeprefix("# ")
        return f"{path.name[:2]} · {heading}"

    for i, edition in enumerate(editions):
        scenes = edition / "scenes"
        index(scenes, f"{edition.name} scene scripts",
              [(scene_title(p), p) for p in sorted(scenes.glob("[0-9]*.md"))])
        for prior in editions[:i]:
            index(edition / "archive" / prior.name, f"{prior.name} preview",
                  [("Transcript", prior / "transcript.md"), ("Script", prior / "script.md"),
                   ("Scene scripts", prior / "scenes/index.html"), ("Rebuild guide", prior / "REBUILD.md")])
    first = editions[0]
    index(first, f"{first.name} preview", [("Overview", first / "README.md"),
          ("Transcript", first / "transcript.md"), ("Script", first / "script.md"),
          ("Scene scripts", first / "scenes/index.html"), ("Rebuild guide", first / "REBUILD.md")])
    (archive / "NAMING-POLICY.md").write_text(
        "# Naming policy\n\nRead the [book naming policy](../../NAMING-POLICY.md).\n")
    guest = source / "guest"
    index(guest, "Guest story sources", [("Submission guide", guest / "README.md"),
          ("Published guest stories", root / "book/guest/index.html")])


if __name__ == "__main__":
    build(Path(__file__).resolve().parents[1])

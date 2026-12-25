"""Put each Markdown table in a scroll region that a keyboard and a screen reader can use.

The region takes its name from the nearest heading above it, so it is announced as
"<heading>, region" instead of as an unnamed tab stop. ``site.css`` styles
``.table-scroll`` and ``site.js`` adds ``.can-scroll`` while the table is wider than the region.
"""
import re

_TOKEN = re.compile(r'<h[1-6]\b[^>]*\bid="([^"]+)"[^>]*>|<table>|</table>')


def wrap_tables(body):
    heading = ""

    def swap(match):
        nonlocal heading
        token = match.group(0)
        if token == "</table>":
            return "</table></div>"
        if token != "<table>":
            heading = match.group(1)
            return token
        name = f'aria-labelledby="{heading}"' if heading else 'aria-label="Table"'
        return f'<div class="table-scroll" role="region" {name} tabindex="0"><table>'

    return _TOKEN.sub(swap, body)

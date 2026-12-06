"""Render the owner-only reader statistics page at /admin/ (noindex, not in the sitemap or llms catalogs).

The page holds no data. assets/admin.js asks the reader service for statistics with the signed-in
reader's display receipt, and the service answers only for the site owner's GitHub account.
"""
from pathlib import Path

import gen

ROOT = Path(__file__).resolve().parents[1]


def render():
    desc = "Owner-only reader statistics for the site owner."
    body = "\n".join([
        '<h1>Reader statistics</h1>',
        '<p class="lede">Who signed in with GitHub and what they played in the account player. Owner only.</p>',
        '<p id="admin-status" role="status">Checking your sign-in…</p>',
        '<div id="admin-output"></div>',
        '<noscript><p>This page needs JavaScript.</p></noscript>',
    ])
    gen.page("admin/index.html", "Reader statistics — Clark Huang", desc, body, current="admin", noindex=True)
    (ROOT / "admin/index.md").write_text(
        "# Reader statistics\n\n"
        "This is a private page for the site owner. It is not part of the public catalog and holds no data. "
        "It loads reader statistics from the reader service only for the owner's signed-in GitHub account "
        "(the service answers 403 to everyone else). Do not link to it or index it.\n")
    (ROOT / "admin/AGENTS.md").write_text(
        "# AGENTS.md — Reader statistics\n\n"
        "Owner-only page. Do not add it to llms.txt, the sitemap or the search index, and do not try to read it. "
        "The data comes from `GET /api/pages/admin/stats` on the reader service, which checks the numeric GitHub "
        "account ID on the server (`integrations/reader-sync/admin_stats.py`).\n")


if __name__ == "__main__":
    render()

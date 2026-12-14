"""Render the SE 201 practical lab from its Markdown source."""
import os
from pathlib import Path
import markdown

ROOT = Path(__file__).resolve().parents[1]
os.environ['SITE'] = str(ROOT)
import gen

path = 'software-engineering-201/hybrid-search/index.html'
demo = """
<section class="ask-book rank-lab" data-ask-book="lab" data-ask-book-page aria-label="Ranking experiment">
  <h2>Compare the rankings</h2>
  <form class="ask-book-form" action="/ask/" role="search">
    <label for="ask-book-q">Search the public site</label>
    <input id="ask-book-q" type="search" autocomplete="off" data-ask-q maxlength="300" placeholder="Describe a problem in your own words">
    <label for="rank-method">Rank results by</label>
    <select id="rank-method" data-search-mode>
      <option value="hybrid">Hybrid</option><option value="keyword">Keyword</option><option value="vector">Vector</option>
    </select>
  </form>
  <div class="example-queries">
    <button type="button" data-example>T3 Code</button>
    <button type="button" data-example>Temporary visitor access</button>
    <button type="button" data-example>Network blackout</button>
  </div>
  <p class="ask-book-status" data-ask-status role="status"></p>
  <ol class="ask-book-results" data-ask-results></ol>
</section>
"""
source = (ROOT / path).with_suffix(".md").read_text()
body = markdown.markdown(source, extensions=["tables", "fenced_code", "toc"])
body = body.replace("<!-- demo -->", demo).replace("<table>",'<div class="course-table" tabindex="0" role="region" aria-label="Rank calculation"><table>').replace("</table>", "</table></div>")
body = body.replace('<pre><code class="language-python">',
                    '<pre tabindex="0" role="region" aria-label="Python example"><code class="language-python">')
gen.page(path, "Hybrid search with keywords and vectors — SE 201 — Clark Huang",
         "Compare keyword, vector and hybrid retrieval on the public site and build a working Python example.",
         body, "software-engineering-201", main_class="lesson")

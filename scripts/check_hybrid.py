"""Run from the repository root with Python 3 and Node 22. No network calls."""
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
os.environ['CLARKHUANG_SITE'] = str(ROOT)
sys.path.insert(0, str(ROOT / "mcp"))
import clarkhuang_site_mcp as api

queries = {
    "T3 Code": "se301/03",
    "How can I answer calls without changing my phone number?": "se501/03",
    "What keeps working if my internet goes down?": "se501/09",
    "Can a visitor get in just for the weekend?": "se501/06",
    "hybrid search": "software-engineering-201/hybrid-search/index.md",
    "Tailscale": "software-engineering-501/clients.md",
    "zxqwerty999": None, "passport": None, "": None,
}
data, model = api.search_files()
assert model and all(e['embedding'] == api.document_vector(e,model) for e in data['entries'])
cases = [[q, mode] for q in queries for mode in ('keyword','vector','hybrid')]
script = """
import {readFileSync} from 'node:fs';
import {createEngine} from './assets/hybrid.js';
import assert from 'node:assert/strict';
const load = path => JSON.parse(readFileSync(path,'utf8'));
const engine = createEngine(load('search-index.json'));
assert.equal(engine.search('T3 Code')[0].entry.id,'se301/03');
assert.throws(() => engine.install({id:'wrong'}));
engine.install(load('assets/search-model.json'));

console.log(JSON.stringify(load(0).map(([q,mode])=>engine.search(q,mode).slice(0,8).map(x=>x.entry.id))));
"""
js = json.loads(subprocess.check_output(['node','--input-type=module','-e',script],
                                        cwd=ROOT, input=json.dumps(cases), text=True))
for (query,mode), ids in zip(cases,js):
    hits = json.loads(api.t_search({"query":query, "mode":mode}))["results"]
    assert ids == [x["id"] for x in hits], (query,mode,ids,hits)
    assert len(set(x['url'].split('#')[0] for x in hits)) == len(hits)
    if mode == 'hybrid':
        assert (ids[0] if ids else None) == queries[query], (query,ids)
assert api.rank(data,None,'T3 Code')[0]['entry']['id'] == 'se301/03'
print(f"{len(cases)} browser/MCP comparisons passed, {len(data['entries'])} vectors verified.")

# Every shared public template has two global search controls and an indexed page.
from urllib.parse import urlsplit
addresses = {urlsplit(e['url']).path for e in data['entries']}
for path in ROOT.rglob("*.html"):
    if set(path.relative_to(ROOT).parts) & {'integrations', 'node_modules', '.git'}:
        continue
    html = path.read_text()
    if '<header class="site-header">' not in html:
        continue
    assert html.count('class="global-search"') == 2, path
    assert html.count('src="/assets/global-search.js"') == 1, path
    assert 'course-filter' not in html, path
    route = '/' + path.relative_to(ROOT).as_posix().removesuffix('index.html')
    if route not in ('/404.html','/admin/'):
        assert route in addresses, route

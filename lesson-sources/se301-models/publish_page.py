"""Publish the SE 301 local model chart from models.json.

Run from the repository root:  python3 lesson-sources/se301-models/publish_page.py
Writes software-engineering-301/models/{index.html,index.md,AGENTS.md,models.json}.
"""
from pathlib import Path
import html
import json
import os
import shutil
import sys

here = Path(__file__).resolve().parent
root = here.parents[1]
os.environ["SITE"] = str(root)
sys.path.insert(0, str(root / "sitegen"))
import gen  # noqa: E402
import ai_friendly as af  # noqa: E402

E = html.escape
BASE = "https://clarkhuang.github.io"
SLUG = "software-engineering-301/models"
PAGE = SLUG + "/index.html"
data = json.loads((here / "models.json").read_text())
idx = data["index"]
SNAP = data["snapshot"]

INTRO = [
    f"Snapshot taken {SNAP}. Paid models are ahead. On one independent index the best open model, Kimi K3.1 Pro, scores 43 against 62 for Claude Fable 5.2, and it is too large for a Mac. The best open models that fit a 512 GB Mac Studio score 37 to 38. That beats Claude Haiku 5.5 and Grok 4.7 and trails Claude Sonnet 5.5 by about 14 points.",
    "So use local models where they already match, keep a paid model for the hardest steps, and measure both on your own tasks. Every score below is either independent or labelled as the vendor's own.",
]
SKYDIVE_TEXT = [
    "OpenAI says Skydive streams live video of the whole desktop to GPT-6.1 Terra, with your voice sent as audio. It never stops to take a screenshot. Older agents loop: screenshot, wait for the model, act, screenshot again.",
    "A local version does not need 30 frames per second. Apple's screen capture only delivers a frame when something changes, so capture is cheap. The model only needs 1 to 4 frames a second, sent when the screen changes, unless it has to follow a playing video or a drag.",
]
LOCAL_DESIGN = [
    ("Capture on change", "Use Apple's screen capture. Send a frame, scaled to about 900 px tall, only when the screen changes, at most 1–4 a second."),
    ("Keep the model listening", "Add each frame to what the model has already read instead of resending the history. This needs a video-capable model and a server with prefix caching. Keep a rolling window of recent frames."),
    ("Answer simple actions locally", "Run clear commands such as “click Save” straight from the app's accessibility labels. Send intent and anything ambiguous to the model."),
    ("Talk both ways", "Stream speech-to-text with Parakeet or Qwen3-ASR and speak with Kokoro, all on the Mac."),
    ("Check by watching", "After each action, confirm the result in the next frames. Pause before sending messages or deleting files."),
]
CAVEATS = [
    "Scores are a snapshot. Models and leaderboards change weekly.",
    "Vendor numbers come from the vendor's own harness. Benchmark versions differ (Terminal-Bench 2.1, 4.0 and 4.1; OSWorld 2.0, 2.1 and Verified). Compare only like with like.",
    "Weight sizes marked computed are parameters × 0.5 bytes at 4-bit. Real files are larger, and you need room for context.",
    "Quantizing to 3 or 4 bits loses some quality. Nobody has published how much for these models on a Mac.",
    "“Fits” means the weights fit in memory. Speed on Apple Silicon is mostly unmeasured. The Studio rows are plans until the machine arrives in February 2027.",
    "Read each license before hosting a model for other people. Several newer open-weight licenses restrict that.",
]


def chart_svg():
    rows = idx["rows"]
    pct = lambda v: f"{v / 70 * 100:.2f}%"
    out = ['<figure class="mc-chart" aria-labelledby="mc-cap">',
           '<figcaption id="mc-cap" class="sr-only">Artificial Analysis Intelligence Index, 0 to 70. Paid models score 34 to 62. Open-weight models score 24 to 43. Full values are in the table below.</figcaption>',
           '<ol class="mc-rows">']
    for r in rows:
        kind = "Open weights" if r["kind"] == "open" else "Paid"
        extra = f' · fits {r["fits"]}' if r.get("fits") else (f' · {r["note"]}' if r.get("note") else "")
        tip = f'{r["model"]} ({r["vendor"]}) · {kind} · {r["score"]}{extra}'
        mark = ' <span aria-hidden="true">◆</span>' if r["kind"] == "open" else ""
        out.append(f'<li class="mc-row mc-{r["kind"]}" title="{E(tip)}" tabindex="0">'
                   f'<span class="mc-label">{E(r["model"])}{mark}<span class="sr-only">, {kind}</span></span>'
                   f'<span class="mc-track"><span class="mc-bar" style="width:{pct(r["score"])}"></span>'
                   f'<span class="mc-val">{r["score"]}</span></span></li>')
    ticks = "".join(f'<span style="left:{pct(t)}">{t}</span>' for t in (0, 20, 40, 60))
    out.append(f'</ol><div class="mc-axis" aria-hidden="true"><span></span><span class="mc-ticks">{ticks}</span></div></figure>')
    return "".join(out)


STYLE = """<style>
.mc{--mc-open:#338ced;--mc-paid:#e76624}
@media (prefers-color-scheme:light){.mc{--mc-open:#257de0;--mc-paid:#f47230}}
.mc-chart{margin:8px 0 10px;max-width:780px}
.mc-rows{list-style:none;margin:0;padding:0}
.mc-row,.mc-axis{display:grid;grid-template-columns:minmax(120px,220px) 1fr;gap:10px;align-items:center}
.mc-row{padding:3px 4px;border-radius:6px;font-size:14px;line-height:1.3}
.mc-row:hover,.mc-row:focus-visible{background:var(--panel-hi);outline:none}
.mc-label{text-align:right}
.mc-track{position:relative;height:18px;display:flex;align-items:center;margin-right:34px;background:linear-gradient(90deg,var(--line) 1px,transparent 1px) 0 0/28.57% 100%}
.mc-bar{display:block;height:14px;border-radius:0 4px 4px 0}
.mc-open .mc-bar{background:var(--mc-open)}
.mc-paid .mc-bar{background:var(--mc-paid)}
.mc-val{margin-left:6px;font-variant-numeric:tabular-nums}
.mc-axis{font-size:11px;color:var(--dimmer);padding:2px 4px 0}
.mc-ticks{position:relative;height:16px;margin-right:34px}
.mc-ticks span{position:absolute;transform:translateX(-50%)}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.mc-legend{display:flex;gap:18px;flex-wrap:wrap;font-size:14px;margin:4px 0}
.mc-legend span::before{content:"";display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px;background:var(--sw)}
.mc table{border-collapse:collapse;width:100%;font-size:15px}
.mc th,.mc td{text-align:left;vertical-align:top;padding:9px 12px 9px 0;border-bottom:1px solid var(--line)}
.mc .verdict{font-weight:600;white-space:nowrap}
.mc details{margin:0 0 28px}
@media (max-width:640px){
.mc-row,.mc-axis{grid-template-columns:118px 1fr;font-size:13px}
.mc thead{display:none}
.mc table,.mc tbody,.mc tr,.mc td{display:block;width:100%}
.mc tr{border-bottom:1px solid var(--line-hi);padding:10px 0}
.mc td{border:0;padding:3px 0}
.mc td[data-label]::before{content:attr(data-label);display:block;font-size:12px;font-weight:600;color:var(--dimmer);text-transform:uppercase;letter-spacing:.04em}
.mc .verdict{white-space:normal}
}
</style>"""


def table(headers, rows):
    head = "".join(f"<th scope=\"col\">{E(h)}</th>" for h in headers)
    body = "".join("<tr>" + "".join(f'<td data-label="{E(h)}">{c}</td>' for h, c in zip(headers, row)) + "</tr>" for row in rows)
    return f'<div class="table-wrap"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def link(text, url):
    return f'<a href="{E(url)}">{E(text)}</a>' if url else E(text)


def md_table(headers, rows):
    esc = lambda s: str(s).replace("|", "\\|").replace("\n", " ")
    lines = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    lines += ["| " + " | ".join(esc(c) for c in row) + " |" for row in rows]
    return "\n".join(lines)


def build_html():
    p = lambda t: f"<p>{E(t)}</p>"
    score_rows = [[E(r["model"]), E(r["vendor"]), "Open weights" if r["kind"] == "open" else "Paid",
                   str(r["score"]), E(r.get("fits", r.get("note", "")))] for r in idx["rows"]]
    drop = [[E(d["paid"]), E(d["score"]), E(d["studio"]), E(d["laptop"]),
             f'<span class="verdict">{E(d["verdict"])}</span>', E(d["why"])] for d in data["dropin"]]
    jobs = [[E(j["job"]), f'<strong>{E(j["pick"])}</strong>', E(j["fits"]), E(j["license"]),
             E(j["evidence"]), E(j["watch"])] for j in data["jobs"]]
    fams = [[f'<strong>{E(f["name"])}</strong>', E(f["models"]), E(f["excels"]), E(f["weak"]), E(f["fits"])]
            for f in data["families"]]
    tools = [[link(t["name"], t["url"]), E(t["controls"]), E(t["local"]), E(t["status"])] for t in data["tools"]]
    sky = [[E(s["claim"]), E(s["figure"]), link(s["source"], s["url"])] for s in data["skydive"]]
    steps = "".join(f"<li><strong>{E(a)}.</strong> {E(b)}</li>" for a, b in LOCAL_DESIGN)
    srcs = "".join(f"<li>{link(t, u)}</li>" for t, u in data["sources"])
    return f"""{STYLE}
<div class="mc">
<p class="crumbs"><a href="/">Home</a> / <a href="/software-engineering-301/">Software Engineering 301</a> / Local model chart</p>
<h1>{E(data["title"])}</h1>
{"".join(p(t) for t in INTRO)}
<p><a href="#drop-in">Drop-in map</a> · <a href="#jobs">Best local pick by job</a> · <a href="#skydive">Matching Skydive</a> · <a href="#families">Model families</a> · <a href="#caveats">How to read this</a> · <a href="models.json">Data (JSON)</a></p>
<h2 id="scores">One index, paid and open</h2>
<p>{link(idx["name"], idx["url"])}. {E(idx["note"])}</p>
<div class="mc-legend"><span style="--sw:var(--mc-paid)">Paid</span><span style="--sw:var(--mc-open)">Open weights ◆</span></div>
{chart_svg()}
<details><summary>Show the numbers as a table</summary>{table(["Model", "Vendor", "Type", "Index", "Fits / note"], score_rows)}</details>
<h2 id="drop-in">Drop-in map: which local model stands in for which paid one</h2>
<p>Studio means a 512 GB Mac Studio. Laptop means a 48 GB M4 Pro MacBook Pro. Index scores are in brackets.</p>
{table(["Paid model", "Index", "Studio stand-in", "Laptop stand-in", "Verdict", "Why"], drop)}
<h2 id="jobs">Best local pick by job</h2>
{table(["Job", "Pick", "Fits", "License", "Evidence", "Watch for"], jobs)}
<h2 id="skydive">Matching Skydive locally</h2>
{"".join(p(t) for t in SKYDIVE_TEXT)}
{table(["Claim", "Figure", "Source"], sky)}
<h3>A local design to test</h3>
<ol>{steps}</ol>
<p>The open question is whether a local vision model can read a few frames a second fast enough to keep up. Nobody has measured that on Apple Silicon. Score it with the <a href="/software-engineering-301/computer-use/">SE 301 computer-use lab</a>: what the agent noticed, whether it succeeded, and time per task.</p>
<h3>Open tools to try</h3>
<p>Run these in a separate macOS account with no saved passwords. Point both the model and speech-to-text at local models.</p>
{table(["Tool", "Controls", "Local models", "Status"], tools)}
<h2 id="families">Model families: what each is good at</h2>
{table(["Family", "Current models", "Good at", "Weak at", "Fits"], fams)}
<h2 id="caveats">How to read this</h2>
<ul>{"".join(f"<li>{E(c)}</li>" for c in CAVEATS)}</ul>
<p>Spotted a newer score or an error? <a href="https://github.com/clarkhuang/clarkhuang.github.io/issues/new?template=site-bug.yml">Open an issue</a> with the source.</p>
<h2 id="sources">Sources</h2>
<ul>{srcs}</ul>
<nav class="pager"><a class="prev" href="/software-engineering-301/computer-use/">Previous · Computer-use lab</a><a class="next" href="/software-engineering-301/">Back to SE 301</a></nav>
</div>"""


def build_md():
    rows = idx["rows"]
    parts = ["\n\n".join(INTRO), "",
             f"Software Engineering 301 · Reference · Data: {BASE}/{SLUG}/models.json", "",
             "## One index, paid and open", "",
             f"[{idx['name']}]({idx['url']}). {idx['note']}", "",
             md_table(["Model", "Vendor", "Type", "Index", "Fits / note"],
                      [[r["model"], r["vendor"], "Open weights" if r["kind"] == "open" else "Paid", r["score"],
                        r.get("fits", r.get("note", ""))] for r in rows]), "",
             "## Drop-in map", "",
             "Studio means a 512 GB Mac Studio. Laptop means a 48 GB M4 Pro MacBook Pro.", "",
             md_table(["Paid model", "Index", "Studio stand-in", "Laptop stand-in", "Verdict", "Why"],
                      [[d["paid"], d["score"], d["studio"], d["laptop"], d["verdict"], d["why"]] for d in data["dropin"]]), "",
             "## Best local pick by job", "",
             md_table(["Job", "Pick", "Fits", "License", "Evidence", "Watch for"],
                      [[j["job"], j["pick"], j["fits"], j["license"], j["evidence"], j["watch"]] for j in data["jobs"]]), "",
             "## Matching Skydive locally", "", *[t + "\n" for t in SKYDIVE_TEXT],
             md_table(["Claim", "Figure", "Source"],
                      [[s["claim"], s["figure"], f"[{s['source']}]({s['url']})" if s["url"] else ""] for s in data["skydive"]]), "",
             "### A local design to test", "",
             *[f"{i}. **{a}.** {b}" for i, (a, b) in enumerate(LOCAL_DESIGN, 1)], "",
             f"Nobody has measured a live local loop on Apple Silicon. Score it with the [SE 301 computer-use lab]({BASE}/software-engineering-301/computer-use/index.md).", "",
             "### Open tools to try", "",
             "Run these in a separate macOS account with no saved passwords.", "",
             md_table(["Tool", "Controls", "Local models", "Status"],
                      [[f"[{t['name']}]({t['url']})", t["controls"], t["local"], t["status"]] for t in data["tools"]]), "",
             "## Model families", "",
             md_table(["Family", "Current models", "Good at", "Weak at", "Fits"],
                      [[f["name"], f["models"], f["excels"], f["weak"], f["fits"]] for f in data["families"]]), "",
             "## How to read this", "", *[f"- {c}" for c in CAVEATS], "",
             "## Sources", "", *[f"- [{t}]({u})" for t, u in data["sources"]]]
    return "\n".join(str(x) for x in parts)


def main():
    dest = root / SLUG
    dest.mkdir(parents=True, exist_ok=True)
    gen.page(PAGE, data["title"] + " — Software Engineering 301 — Clark Huang", data["summary"],
             build_html(), "software-engineering-301")
    af.write_prose_twins(str(root), PAGE, data["title"], build_md(), data["summary"])
    shutil.copyfile(here / "models.json", dest / "models.json")
    print("wrote", dest)


if __name__ == "__main__":
    main()

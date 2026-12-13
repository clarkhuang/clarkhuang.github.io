// Browser counterpart of rank() in the standalone Python MCP server.
const stop = new Set(`a an and are as at be by can could do does for from get give has have how i
if in into is it its me my of on or our should show that the their this to us want what when
where which who why will with would you your keeps keep about please use using just goes out down`.split(/\s+/));

export function terms(text) {
  return (text.toLowerCase().replace(/\b(?:software engineering|se)\s*(\d{3})\b/g,'se$1')
    .replace(/\bwi[ -]fi\b/g,'wifi')
    .replace(/\b(?:goes? (?:down|out)|cuts? out|blackout)\b/g,'outage')
    .replace(/\bwifi\b/g,'wifi wireless network')
    .match(/[a-z0-9]{2,}/g) || []).filter(word => !stop.has(word));
}

function unpack(value) {
  const bytes = atob(value);
  if (bytes.length !== 128) throw Error('Incorrect vector width');
  const row = Float64Array.from(bytes, c => (c.charCodeAt(0) << 24) >> 24);
  const length = Math.hypot(...row) || 1;
  return row.map(x => x / length);
}

function embed(words, model) {
  const total = new Float64Array(128);
  for (const word of words) {
    if (!Object.prototype.hasOwnProperty.call(model.words, word)) continue;
    unpack(model.words[word]).forEach((x,i) => total[i] += x);
  }
  const length = Math.hypot(...total);
  return length ? total.map(x => x / length) : null;
}

function prepare(entry) {
  const title = new Set(terms(entry.title));
  const body = new Map();
  for (const word of terms([entry.rule,entry.summary,entry.text].join(' '))) {
    body.set(word, (body.get(word) || 0) + 1);
  }
  const tags = new Set(terms([entry.series, entry.id.split('/')[0]].join(' ')));
  return {entry, title, body, tags, key:entry.url.split('#')[0]};
}

function lexical(doc, query, words) {
  let score = 0, hits = 0;
  for (const w of words) {
    const part = 7*doc.title.has(w) + 3*doc.tags.has(w) + Math.min(doc.body.get(w) || 0, 3);
    if (part) hits++;
    score += part;
  }
  return hits ? score*hits/words.length + 15*doc.entry.title.toLowerCase().includes(query) : 0;
}

export function createEngine(data) {
  const docs = data.entries.map(prepare);
  let model = null;
  function install(table) {
    if (data.model !== 'potion-8m-en-128-v1' || table.id !== data.model || !table.words) throw Error('Model mismatch');
    for (const doc of docs) if (doc.entry.embedding) doc.embedding = unpack(doc.entry.embedding);
    model = table;
  }
  function search(input, mode='hybrid', skipId=null) {
    const query = input.trim().toLowerCase().slice(0,300);
    const words = [...new Set(terms(query))].slice(0,32);
    if (!words.length) return [];
    const vector = model && mode !== 'keyword' && embed(words, model);
    const rows = new Map();
    for (const doc of docs) {
      if (doc.entry.id === skipId) continue;
      if (!rows.has(doc.key)) rows.set(doc.key,{entry:doc.entry, keyword:0, vector:0, score:0});
      const row = rows.get(doc.key);
      row.keyword = Math.max(row.keyword, lexical(doc,query,words));
      if (vector && doc.embedding) {
        let cosine = 0;
        for (let j=0; j<vector.length; j++) cosine += vector[j]*doc.embedding[j];
        if (cosine >= (words.length === 1 ? .45 : .38)) row.vector = Math.max(row.vector, cosine);
      }
    }
    const list = [...rows.values()];
    for (const channel of ['keyword','vector']) {
      if (mode !== channel && mode !== 'hybrid') continue;
      list.filter(r => r[channel]).sort((a,b) => b[channel]-a[channel]).slice(0,40)
        .forEach((r,i) => r.score += 1/(11+i));
    }
    return list.filter(r => r.score).sort((a,b) => b.score-a.score);
  }
  return {install, search};
}

async function read(path) {
  const response = await fetch(new URL(path,import.meta.url), {credentials:'same-origin'});
  if (!response.ok) throw Error('HTTP '+response.status);
  return response.json();
}
let ready, loading;
export function load() {
  return ready ||= read('../search-index.json').then(createEngine);
}
// A single deferred download shared by all search boxes. No query in any request.
export function enableVectors() {
  return loading ||= Promise.all([load(),read('search-model.json')])
    .then(([engine,model]) => engine.install(model));
}

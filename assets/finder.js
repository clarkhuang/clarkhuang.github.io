// The course selector works without downloading any vectors.
(() => {
  const box = document.querySelector('.finder');
  if (!box) return;
  const input = box.querySelector('input');
  const course = box.querySelector('select');
  const clear = box.querySelector('button');
  const status = box.querySelector('[role=status]');
  const results = box.querySelector('ol');
  const engineURL = new URL('hybrid.js',document.currentScript.src);
  const catalog = new URL(box.dataset.catalog,location.href);
  const lessons = new Map();
  let engine, loading, vectors = 'loading';
  function start() {
    if (loading) return;
    loading = import(engineURL).then(async api => {
      engine = await api.load();
      show();
      await api.enableVectors();
      vectors = 'ready';
    }).catch(() => { vectors = 'offline'; }).finally(show);
  }
  function show() {
    const query = input.value.trim();
    results.replaceChildren();
    clear.disabled = !input.value && !course.value;
    status.textContent = '';
    if (!query && !course.value) return;
    let matches;
    if (query) {
      if (!engine && !loading) start();
      if (!engine && vectors !== 'offline') {
        status.textContent = 'Searching the public catalog…';
        return;
      }
      const allowed = e => !course.value || e.id.startsWith(course.value + '/');
      matches = engine ? engine.search(query,'hybrid',allowed).slice(0,12).map(hit=>hit.entry)
        : [...lessons.values()].filter(e => allowed(e) && e.title.toLowerCase().includes(query.toLowerCase()));
    } else {
      matches = [...lessons.values()].filter(e => e.course === course.value);
    }
    const mode = !query ? '' : !engine ? 'Titles only' : vectors === 'ready' ? 'Hybrid' :
      vectors === 'offline' ? 'Keyword · vectors unavailable' : 'Keyword · loading vectors';
    status.textContent = [mode, matches.length ? matches.length + (matches.length === 1 ? ' result' : ' results')
      : 'No matches. Try fewer words or choose Entire site.'].filter(Boolean).join(' · ');
    for (const item of matches) {
      const lesson = lessons.get(item.id);
      const link = document.createElement('a');
      const url = new URL(item.url || item.page_url,location.href);
      if (url.origin !== location.origin && url.origin !== 'https://clarkhuang.github.io') continue;
      link.href = new URL(url.pathname.replace(/^\/(?:staging\/)?/, '') + url.hash,catalog).href;
      const prefix = document.createElement('span');
      const detail = document.createElement('small');
      prefix.textContent = lesson ? lesson.label + ' · ' + lesson.number : item.series;
      if (lesson) {
        const seconds = Math.round(lesson.duration_seconds);
        detail.textContent = Math.floor(seconds/60) + ':' + String(seconds%60).padStart(2,'0');
      } else detail.textContent = item.type;
      link.append(prefix,item.title,detail);
      const li = document.createElement('li');
      li.append(link);
      results.append(li);
    }
  }
  box.hidden = false;
  status.textContent = 'Loading lessons…';
  fetch(catalog).then(response => {
    if (!response.ok) throw Error();
    return response.json();
  }).then(data => {
    for (const series of data.series) {
      const label = series.id === 'ai-tips' ? 'AI Tips' : series.id.replace('se','SE ');
      course.add(new Option(label,series.id));
      for (const item of series.lessons) {
        if (item.page_url && item.status === 'available') lessons.set(item.id,{...item,course:series.id,label});
      }
    }
  }).catch(() => { course.disabled = true; }).finally(() => {
    input.addEventListener('input',show);
    course.addEventListener('change',show);
    clear.addEventListener('click',() => {
      input.value = course.value = '';
      show();
      input.focus();
    });
    show();
  });
})();

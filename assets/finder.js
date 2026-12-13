// Read the same public catalog as the agent tools. Never transmit search terms.
(() => {
  const box = document.querySelector('.finder');
  if (!box) return;
  const input = box.querySelector('input');
  const course = box.querySelector('select');
  const clear = box.querySelector('button');
  const status = box.querySelector('[role=status]');
  const results = box.querySelector('ol');
  const normalize = value => value.toLowerCase().replace(/se\s+(\d{3})/g,'se$1').trim();
  function show(lessons) {
    const terms = normalize(input.value).split(/\s+/).map(word =>
      word.length > 4 && /[^s]s$/.test(word) ? word.slice(0,-1) : word);
    results.replaceChildren();
    clear.disabled = !input.value && !course.value;
    status.textContent = '';
    if (!terms[0] && !course.value) return;
    const matches = lessons.filter(item => (!course.value || item.course === course.value)
      && terms.every(word => item.text.includes(word)));
    status.textContent = matches.length ? matches.length + (matches.length === 1 ? ' lesson' : ' lessons')
      : 'No matches. Try fewer words or choose All courses.';
    for (const item of matches) {
      const li = document.createElement('li');
      const link = document.createElement('a');
      const prefix = document.createElement('span');
      const duration = document.createElement('time');
      link.href = item.href;
      prefix.textContent = item.label + ' · ' + item.number;
      const seconds = Math.round(item.duration_seconds);
      duration.textContent = Math.floor(seconds/60) + ':' + String(seconds%60).padStart(2,'0');
      link.append(prefix, item.title, duration);
      li.append(link);
      results.append(li);
    }
  }
  fetch(box.dataset.catalog).then(response => {
    if (!response.ok) throw Error();
    return response.json();
  }).then(data => {
    const lessons = [];
    for (const series of data.series) {
      const label = series.id === 'ai-tips' ? 'AI Tips' : series.id.replace('se','SE ');
      course.add(new Option(label, series.id));
      for (const item of series.lessons) {
        if (!item.page_url || item.status !== 'available') continue;
        const url = new URL(item.page_url, location.href);
        if (url.origin !== location.origin && url.origin !== 'https://clarkhuang.github.io') continue;
        const path = url.pathname.replace(/^\/staging\//,'/');
        const href = new URL(path.slice(1), new URL(box.dataset.catalog, location.href)).href;
        const text = normalize([label, item.title, item.summary, item.rule].join(' '));
        lessons.push({...item, course:series.id, label, text, href});
      }
    }
    if (!lessons.length) throw Error();
    input.addEventListener('input', () => show(lessons));
    course.addEventListener('change', () => show(lessons));
    clear.addEventListener('click', () => {
      input.value = course.value = '';
      show(lessons);
      input.focus();
    });
    box.querySelector('.find-row').hidden = false;
    show(lessons);
  }).catch(() => {
    box.querySelector('.find-row').hidden = true;
    status.textContent = 'Search is unavailable. Browse the courses below or reload to try again.';
  });
  box.querySelector('.find-row').hidden = true;
  box.hidden = false;
  status.textContent = 'Loading lessons…';
})();

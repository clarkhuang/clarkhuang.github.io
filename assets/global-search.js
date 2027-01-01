// Sitewide public search. Keep the query out of server logs and referrers.
(() => {
  const root = new URL('../',document.currentScript.src);
  const fields = document.querySelectorAll('.global-search');
  let engine, request, vectorState = 'loading';
  const refresh = [];
  function load() {
    if (request) return;
    request = import(new URL('assets/hybrid.js',root).href).then(async api => {
      engine = await api.load();
      refresh.forEach(update=>update());
      await api.enableVectors();
      vectorState = 'ready';
    }).catch(()=>{ vectorState = 'offline'; }).finally(()=>refresh.forEach(update=>update()));
  }
  function focusField(input) {
    input.focus();
    input.select();
  }
  for (const form of fields) {
    const input = form.querySelector('input');
    const panel = form.querySelector('.global-results');
    const status = panel.querySelector('p');
    const list = panel.querySelector('ol');
    const more = panel.querySelector('a');
    let timer;
    function destination() {
      const url = new URL('ask/',root);
      url.hash = new URLSearchParams({q:input.value.trim()}).toString();
      return url;
    }
    function close() {
      clearTimeout(timer);
      panel.hidden = true;
    }
    function draw() {
      const q = input.value.trim();
      if (!q) return close();
      if (!form.contains(document.activeElement)) return;
      load();
      panel.hidden = false;
      more.href = destination().href;
      if (!engine) {
        status.textContent = vectorState === 'offline' ? 'Search unavailable. Reload to try again.' : 'Searching…';
        list.replaceChildren();
        return;
      }
      // One page can live at two addresses (the Change Log opens on its daily view). List it once.
      const listed = new Set();
      const hits = engine.search(q).filter(({entry})=>{
        const same = entry.title + '\n' + (entry.summary || entry.rule || entry.text || '');
        return !listed.has(same) && listed.add(same);
      }).slice(0,5);
      const state = vectorState === 'loading' ? 'Loading vectors · keyword results' :
        vectorState === 'offline' ? 'Keyword search · vectors unavailable' : 'Hybrid search';
      status.textContent = hits.length ? state : vectorState === 'loading' ? 'Searching…' : 'No matches. Try a lesson name, a topic or a shorter phrase.';
      // With nothing to list there is no fuller list to open.
      more.hidden = !hits.length && vectorState !== 'loading';
      const focused = list.contains(document.activeElement) ? document.activeElement.href : null;
      const items = hits.map(({entry})=>{
        const link = document.createElement('a');
        const path = new URL(entry.url,root);
        const url = new URL(root);
        url.pathname += path.pathname.replace(/^\/(?:staging\/)?/,'');
        url.hash = path.hash;
        link.href = url.href;
        const series = document.createElement('span');
        series.textContent = entry.series.replace('Software Engineering ', 'SE ');
        link.append(series,entry.title);
        const row = document.createElement('li');
        row.append(link);
        return row;
      });
      list.replaceChildren(...items);
      if (focused) (Array.from(list.querySelectorAll('a')).find(a=>a.href === focused) || input).focus();
    }
    refresh.push(()=>{ if (!panel.hidden) draw(); });
    input.addEventListener('input',()=>{
      clearTimeout(timer);
      if (!input.value.trim()) return close();
      timer = setTimeout(draw,75);
    });
    input.addEventListener('focus',()=>{ if (input.value.trim()) draw(); });
    more.addEventListener('click',event=>{
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey ||
          location.pathname !== destination().pathname) return;
      event.preventDefault();
      form.requestSubmit();
    });
    form.addEventListener('submit',event=>{
      event.preventDefault();
      if (!input.value.trim()) return input.focus();
      const target = destination();
      if (location.pathname === target.pathname) {
        const field = document.querySelector('[data-ask-q]');
        if (field) {
          close();
          history.replaceState(history.state, "", target.href);
          field.value = input.value.trim();
          field.dispatchEvent(new Event('input'));
          field.focus();
          field.scrollIntoView({block:'center'});
          return;
        }
      }
      location.assign(target.href);
    });
    form.addEventListener('keydown',event=>{
      if (event.key === 'Escape') {
        event.preventDefault();
        input.focus();
        close();
      }
      if (panel.hidden || !['ArrowDown','ArrowUp'].includes(event.key)) return;
      const links = [input,...panel.querySelectorAll('a')];
      const index = links.indexOf(document.activeElement);
      if (index < 0) return;
      event.preventDefault();
      links[(index + (event.key==='ArrowDown'?1:-1) + links.length) % links.length].focus();
    });
    form.addEventListener('focusout',()=>setTimeout(()=>{
      if (!form.contains(document.activeElement)) close();
    },0));
  }
  document.addEventListener('keydown',event=>{
    if (event.key !== '/' || event.altKey || event.ctrlKey || event.metaKey ||
        event.target.isContentEditable || event.target.closest('input,textarea,select,[role=textbox]')) return;
    if (!fields.length) return;
    event.preventDefault();
    focusField(fields[0].querySelector('input'));
  });
})();

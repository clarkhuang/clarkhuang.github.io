'use strict';

function newHome() {
  return {factory:true, inference:true, calls:new Set(), scans:new Set(),
    alarm:false, temperature:'18 °C', jobs:0};
}

function applyEvent(home, action) {
  const [kind, id] = action.split(' ');
  if (kind === 'Call' || kind === 'Scan') {
    const events = kind === 'Call' ? home.calls : home.scans;
    if (events.has(id)) return 'Duplicate delivery ignored';
    events.add(id);
    return kind === 'Call' ? 'Draft saved for Thursday at two' :
      events.size === 2 ? 'Receipt reconciled' : 'One carton still expected';
  }
  switch (action) {
    case 'Stop factory':
      home.factory = false;
      return 'Build queue stopped';
    case 'Stop inference':
      home.inference = false;
      return 'Vision and speech paused';
    case 'Spill':
      return 'Blocked. Human review required';
    case 'Dry crumbs':
      if (!home.inference) return 'Blocked. Vision offline';
      home.jobs++;
      return 'Fresh empty zone. Simulated cleaning completed';
    case 'Leak':
      home.alarm = true;
      return 'Local leak alarm raised';
    case 'Expire reading':
      home.temperature = 'unknown';
      return 'Stale reading discarded';
    default:
      throw new Error('Unsupported event');
  }
}

if (typeof module !== 'undefined') module.exports = {newHome, applyEvent};
if (typeof document !== 'undefined') {
  const lab = document.getElementById('home-lab');
  const log = document.getElementById('lab-log');
  let home = newHome();
  function show(message) {
    document.getElementById('lab-state').textContent = [
      message, 'Factory ' + (home.factory ? 'on' : 'off'), 'Inference ' + (home.inference ? 'on' : 'off'),
      'Drafts ' + home.calls.size, home.scans.size + ' of 2 cartons', 'Cleaning jobs ' + home.jobs,
      'Leak alarm ' + (home.alarm ? 'on' : 'off'), 'Temperature ' + home.temperature
    ].join(' · ');
  }
  for (const group of [['Stop factory','Call 42','Call 43'],['Scan A','Scan B'],
                       ['Spill','Dry crumbs'],['Stop inference','Leak','Expire reading'],['Reset']]) {
    const row = document.createElement('p');
    for (const action of group) {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'btn';
      button.textContent = action;
      button.addEventListener('click', () => {
        if (action === 'Reset') {
          home = newHome();
          log.replaceChildren();
          show('Reset complete');
          return;
        }
        const result = applyEvent(home, action);
        const item = document.createElement('li');
        item.textContent = action + ' — ' + result;
        log.prepend(item);
        if (log.children.length > 8) log.lastChild.remove();
        show(result);
      });
      row.append(button, ' ');
    }
    document.getElementById('lab-actions').append(row);
  }
  show('Ready');
  lab.hidden = false;
}

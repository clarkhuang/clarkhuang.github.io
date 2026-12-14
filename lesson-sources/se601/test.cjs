const assert = require('node:assert/strict');
const {newHome, applyEvent} = require('../../software-engineering-601/replay.js');
const home = newHome();
for (const event of ['Stop factory','Call 42','Call 42','Call 43','Scan A','Scan A','Scan B','Spill']) {
  applyEvent(home, event);
}
assert.equal(home.factory, false);
assert.equal(home.calls.size, 2);
assert.equal(home.scans.size, 2);
assert.equal(home.jobs, 0);
applyEvent(home, 'Dry crumbs');
assert.equal(home.jobs, 1);
for (const event of ['Stop inference','Dry crumbs','Leak','Expire reading']) applyEvent(home, event);
assert.equal(home.jobs, 1);
assert.equal(home.alarm, true);
assert.equal(home.temperature, 'unknown');
assert.equal(newHome().scans.size, 0);
assert.throws(() => applyEvent(home,'Unlock'));

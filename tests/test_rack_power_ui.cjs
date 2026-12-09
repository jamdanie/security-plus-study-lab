'use strict';
// Minimal DOM harness for event/render logic. This is not a browser layout test.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const nodes = new Map();
class Element {
  constructor() { this.children = []; this.events = {}; this.textContent = ''; this.value = ''; }
  set id(value) { nodes.set(value, this); }
  append(...children) { this.children.push(...children); }
  replaceChildren() { this.children = []; }
  addEventListener(name, callback) { this.events[name] = callback; }
}
const html = fs.readFileSync(path.join(__dirname, '../tools/rack-power/index.html'), 'utf8');
for (const id of ['assignments', 'results', 'summary', 'reset', 'capacity']) {
  assert.ok(html.includes('id="' + id + '"'), 'HTML is missing ' + id);
  const node = new Element(); node.id = id;
}
nodes.get('capacity').value = '1000';
const document = { createElement: () => new Element(), getElementById: id => nodes.get(id) };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../tools/rack-power/app.js'), 'utf8'), { document });
const resultText = () => nodes.get('results').children.map(row => row.children.map(cell => cell.textContent).join(' ')).join('\n');
const passes = () => (resultText().match(/PASS:/g) || []).length;
assert.equal(nodes.get('assignments').children.length, 5);
for (const [id, feed] of Object.entries({ sw1: 'A', web1: 'A', sw2: 'B', web2: 'B', db: 'AB' })) nodes.get(id).value = feed;
nodes.get('assignments').events.change();
assert.equal(passes(), 3);
nodes.get('capacity').value = '750'; nodes.get('capacity').events.change();
assert.equal(passes(), 1);
assert.match(resultText(), /by 50 W/);
assert.match(nodes.get('summary').textContent, /750 W/);
nodes.get('capacity').value = '800'; nodes.get('capacity').events.change();
assert.equal(passes(), 3);
nodes.get('db').value = 'off'; nodes.get('assignments').events.change();
assert.equal(passes(), 0);
assert.match(resultText(), /database has no live feed/);
nodes.get('reset').events.click();
assert.equal(nodes.get('capacity').value, '1000');
for (const id of ['sw1', 'web1', 'sw2', 'web2', 'db']) assert.equal(nodes.get(id).value, 'A');
assert.match(resultText(), /exceeding 1000 W by 200 W/);
console.log('DOM harness checks passed: controls, change events, feedback, capacity boundaries, database loss, and reset.');

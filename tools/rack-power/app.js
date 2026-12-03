(function (root) {
  'use strict';
  const devices = [
    { id: 'sw1', name: 'Switch 1', watts: 100 },
    { id: 'web1', name: 'Web 1', watts: 300 },
    { id: 'sw2', name: 'Switch 2', watts: 100 },
    { id: 'web2', name: 'Web 2', watts: 300 },
    { id: 'db', name: 'Database', watts: 400 }
  ];
  const initial = { sw1: 'A', web1: 'A', sw2: 'A', web2: 'A', db: 'A' };
  function evaluate(assignments, failed = 'none', capacity = 1000) {
    if (!['none', 'A', 'B'].includes(failed)) throw new Error('Unknown failure');
    if (!Number.isFinite(capacity) || capacity <= 0) throw new Error('Invalid capacity');
    const load = { A: 0, B: 0 };
    const powered = {};
    for (const device of devices) {
      const feed = assignments[device.id];
      if (!['A', 'B', 'AB', 'off'].includes(feed)) throw new Error('Invalid assignment: ' + device.id);
      const active = ['A', 'B'].filter(f => feed.includes(f) && f !== failed);
      powered[device.id] = active.length > 0;
      for (const f of active) load[f] += device.watts / active.length;
    }
    const withinCapacity = load.A <= capacity && load.B <= capacity;
    const path1 = powered.sw1 && powered.web1;
    const path2 = powered.sw2 && powered.web2;
    const service = withinCapacity && powered.db && (path1 || path2);
    return { load, powered, withinCapacity, path1, path2, service };
  }
  const api = { devices, initial, evaluate };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.RackPower = api;
  if (typeof document === 'undefined') return;
  const controls = document.getElementById('assignments');
  for (const device of devices) {
    const label = document.createElement('label');
    label.textContent = device.name + ' (' + device.watts + ' W) ';
    const select = document.createElement('select');
    select.id = device.id;
    for (const [value, text] of [['A', 'Feed A'], ['B', 'Feed B'], ['AB', 'Both feeds'], ['off', 'Disconnected']]) {
      const option = document.createElement('option');
      option.value = value; option.textContent = text; select.append(option);
    }
    select.value = initial[device.id];
    label.append(select); controls.append(label);
  }
  function render() {
    const assignments = Object.fromEntries(devices.map(d => [d.id, document.getElementById(d.id).value]));
    const results = document.getElementById('results');
    results.replaceChildren();
    let allPass = true;
    for (const failure of ['none', 'A', 'B']) {
      const result = evaluate(assignments, failure);
      allPass = allPass && result.service;
      const tr = document.createElement('tr');
      const values = [failure === 'none' ? 'Normal' : 'Feed ' + failure + ' fails',
        result.load.A + ' W', result.load.B + ' W',
        devices.filter(d => result.powered[d.id]).map(d => d.name).join(', ') || 'None',
        result.service ? 'PASS: service available' : !result.withinCapacity ? 'FAIL: capacity exceeded' : 'FAIL: dependency missing'];
      for (const value of values) { const td = document.createElement('td'); td.textContent = value; tr.append(td); }
      results.append(tr);
    }
    document.getElementById('summary').textContent = allPass
      ? 'Challenge passed in this model. Explain why each failure leaves a complete path and database.'
      : 'Keep going. Each row needs a complete web path, the database, and loads within 1,000 W per feed.';
  }
  controls.addEventListener('change', render);
  document.getElementById('reset').addEventListener('click', () => {
    for (const d of devices) document.getElementById(d.id).value = initial[d.id];
    render();
  });
  render();
})(typeof globalThis === 'undefined' ? this : globalThis);

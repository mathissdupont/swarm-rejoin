import { flightMap } from './map.js';

const $ = (selector) => document.querySelector(selector);
const icons = {
  grid: 'M3 3h7v7H3z M14 3h7v7h-7z M3 14h7v7H3z M14 14h7v7h-7z',
  list: 'M8 5h13 M8 12h13 M8 19h13 M3 5h.1 M3 12h.1 M3 19h.1',
  help: 'M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0 M9 9a3 3 0 1 1 4 3q-1 .5-1 2 M12 17h.01',
  layers: 'm12 3 10 5-10 5L2 8z M2 12l10 5 10-5 M2 16l10 5 10-5',
  hash: 'M10 3 6 21 M18 3l-4 18 M4 8h17 M3 16h17',
  fleet:
    'M6 6l12 12 M6 18 18 6 M8 5a3 3 0 1 1-6 0 3 3 0 1 1 6 0 M22 5a3 3 0 1 1-6 0 3 3 0 1 1 6 0 M8 19a3 3 0 1 1-6 0 3 3 0 1 1 6 0 M22 19a3 3 0 1 1-6 0 3 3 0 1 1 6 0 M15 12a3 3 0 1 1-6 0 3 3 0 1 1 6 0',
  play: 'M6 3v18l14-9z',
  pause: 'M6 4h3v16H6z M15 4h3v16h-3z',
  bolt: 'M14 2 3.5 14H11l-1 8 10.5-12H13z',
  map: 'm3 5 6-2 6 2 6-2v16l-6 2-6-2-6 2z M9 3v16 M15 5v16',
  plus: 'M5 12h14 M12 5v14',
  minus: 'M5 12h14',
  fit: 'M3 9V3h6 M15 3h6v6 M21 15v6h-6 M9 21H3v-6',
  restart: 'M3 4v6h6 M3 10a9 9 0 1 1 2 8',
  close: 'M5 5l14 14 M19 5 5 19',
  pulse: 'M2 12h5l3-9 4 18 3-9h5',
  compare: 'M3 3v18h18 M7 16v-5 M12 16V5 M17 16V8',
  download: 'M12 3v12 M7 10l5 5 5-5 M3 16v5h18v-5',
};
const icon = (name) =>
  '<svg viewBox="0 0 24 24" aria-hidden="true" fill="' +
  (['play', 'pause'].includes(name) ? 'currentColor' : 'none') +
  '" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><path d="' +
  icons[name] +
  '"/></svg>';
document.querySelectorAll('i[data-icon]').forEach((i) => (i.innerHTML = icon(i.dataset.icon)));
const config = $('#config'),
  controls = config.elements,
  dialog = $('#dialog'),
  seek = $('#seek');
const map = flightMap(selectVehicle),
  switches = [...document.querySelectorAll('.switch button')];
let data,
  records,
  selected = 0,
  policy = 0,
  time = 60,
  playing = false,
  previous,
  animation,
  busy = false;
const label = {
  clean: 'Clean update',
  navigation: 'Position ramp',
  joint: 'Joint fault',
  outage: 'GNSS outage',
  fallback: 'Update failure',
  stale: 'Stale report',
  reset: 'Producer reset',
  prohibited: 'Revoked fallback',
};
const faults = { step: 'Position step', outage: 'GNSS outage', ramp: 'Position ramp' };
const outcome = {
  NO_DEMAND: 'No active demand',
  AIRBORNE_ROLE_REQUIRES_FLIGHT: 'Awaiting departure',
  ROLE_GRANTED_FROM_FIXTURE_EVIDENCE: 'Search role granted',
  NAVIGATION_STALE: 'Navigation report expired',
  NAVIGATION_NOT_READY: 'Monitor not ready',
  APPLICATION_UNAVAILABLE: 'Application unavailable',
  NAVIGATION_TIME_UNKNOWN: 'No accepted fix',
  NAVIGATION_ERROR_BOUND: 'Uncertainty above limit',
  RELEASE_REVOKED: 'Release revoked',
};
const words = (s) =>
  s
    .toLowerCase()
    .replaceAll('_', ' ')
    .replace(/^./, (c) => c.toUpperCase());
const reason = (s) => outcome[s] || words(s);
const tick = () => Math.min(Math.floor(time), data.config.horizon_ticks - 1);
const color = (r) => (r.assignment ? (r.eligible ? '#53e8c0' : '#ff7986') : '#ffbd65');
const status = (r) =>
  r.assignment
    ? r.eligible
      ? 'Assigned'
      : 'Invalid'
    : !r.airborne
      ? 'Grounded'
      : !r.demand
        ? 'Idle'
        : 'Unassigned';
const pct = (n) => (n === null ? 'N/A' : (n * 100).toFixed(2) + '%');
const text = (id, value) => ($(id).textContent = value);

function selectVehicle(i) {
  selected = i;
  render();
}
switches.forEach(
  (button, i) =>
    (button.onclick = () => {
      policy = i;
      switches.forEach((b, j) => b.setAttribute('aria-pressed', i === j));
      render();
    }),
);
function indexPolicy(p) {
  const tracks = data.config.vehicles.map((v) => p.truth.filter((r) => r.vehicle === v));
  const reports = data.config.vehicles.map((v) => p.decisions.filter((r) => r.vehicle === v));
  const capacity = tracks[0].map(
    (_, t) => tracks.filter((track) => track[t].eligible && track[t].assignment).length,
  );
  return { tracks, reports, capacity };
}

function build() {
  records = data.policies.map(indexPolicy);
  const c = data.config;
  if (policy >= records.length) policy = 0;
  switches.forEach((button, i) => {
    button.hidden = i >= records.length;
    button.setAttribute('aria-pressed', i === policy);
  });
  $('#cards').classList.toggle('triple', !!c.fleet);
  seek.max = c.horizon_ticks;
  const injected = c.scenario.injection;
  text(
    '#context',
    label[c.case] +
      (injected ? ' + ' + faults[injected[0]] + ' at ' + injected[1] / c.ticks_per_s + ' s' : '') +
      ' · Seed ' +
      c.seed +
      ' · Demand ' +
      c.demand,
  );
  text('#runId', 'Local run · ' + data.run);
  const windows = $('#windows');
  windows.replaceChildren();
  function band(start, end) {
    if (end <= start) return;
    const bar = document.createElement('div');
    bar.style.left = (start / c.horizon_ticks) * 100 + '%';
    bar.style.width = ((Math.min(c.horizon_ticks, end) - start) / c.horizon_ticks) * 100 + '%';
    windows.append(bar);
  }
  const duration = c.ticks_per_s * 8;
  if (c.scenario.sensor !== 'clean') band(0, Math.min(duration, injected?.[1] ?? duration));
  if (injected) band(injected[1], injected[1] + duration);
  $('#vehicles').innerHTML = c.vehicles
    .map(
      (v) =>
        '<button class="vehicles" aria-label="Inspect ' +
        v +
        '"><b><i>' +
        icon('fleet') +
        '</i>' +
        v +
        '</b><span class="role"></span><em></em></button>',
    )
    .join('');
  [...$('#vehicles').children].forEach((b, i) => (b.onclick = () => selectVehicle(i)));
  $('#cards').innerHTML = data.policies
    .map(({ summary: s }) => {
      const values = {
        'Serving now': '',
        Shortfall: pct(s.shortfall),
        'Unsafe grants': s.unsafe_issuances + ' / ' + s.grants,
        'Invalid time': (s.invalid_grant_ticks / c.ticks_per_s).toFixed(1) + ' s',
      };
      const action = c.fleet
        ? s.completions + ' / 3 updated'
        : s.action === 'defer'
          ? 'Update deferred'
          : s.recovery.restored
            ? 'Fallback restored'
            : s.phase === 'FAILED'
              ? 'Isolated'
              : 'Update applied';
      return (
        '<section class="card"><div class="row"><strong>' +
        s.policy.replace('B3-', 'B3 · ').replace(/· (.)/, (_, a) => '· ' + a.toUpperCase()) +
        '</strong><span class="action">' +
        action +
        '</span></div>' +
        (c.fleet
          ? '<div class="order">Activation order · ' +
            (s.activation_order.join(' → ') || 'All deferred') +
            ' · ' +
            s.recovery.restored +
            ' restored</div>'
          : '') +
        '<div class="metrics">' +
        Object.entries(values)
          .map(([key, v]) => '<div class="metric">' + key + '<b>' + v + '</b></div>')
          .join('') +
        '</div><canvas class="chart" aria-label="Eligible service over the full mission. Click to seek."></canvas></section>'
      );
    })
    .join('');
  document.querySelectorAll('.chart').forEach(
    (canvas) =>
      (canvas.onclick = (e) => {
        pause();
        time = (e.offsetX / canvas.clientWidth) * c.horizon_ticks;
        render();
      }),
  );
  render();
}

function graph(canvas, index, t) {
  const { tracks, capacity } = records[index],
    c = data.config;
  const w = canvas.clientWidth,
    h = canvas.clientHeight,
    ratio = devicePixelRatio;
  const ctx = canvas.getContext('2d');
  if (canvas.width !== Math.round(w * ratio) || canvas.height !== Math.round(h * ratio)) {
    canvas.width = Math.round(w * ratio);
    canvas.height = Math.round(h * ratio);
  }
  ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
  ctx.clearRect(0, 0, w, h);
  const x = (i) => (w * i) / c.horizon_ticks,
    y = (n) => h - 6 - ((h - 14) * n) / Math.max(6, c.demand);
  const accent = getComputedStyle(canvas).getPropertyValue('--accent').trim();
  ctx.fillStyle = accent + '29';
  ctx.strokeStyle = accent;
  ctx.lineWidth = 2;
  ctx.beginPath();
  capacity.forEach((n, i) => {
    const value = Math.min(tracks[0][i].demand, n);
    ctx.lineTo(x(i), y(value));
    ctx.lineTo(x(i + 1), y(value));
  });
  ctx.stroke();
  ctx.lineTo(w, h);
  ctx.lineTo(0, h);
  ctx.fill();
  ctx.setLineDash([4, 4]);
  ctx.lineWidth = 1;
  ctx.strokeStyle = '#eafaff8c';
  ctx.beginPath();
  ctx.moveTo(x(c.ticks_per_s), y(c.demand));
  ctx.lineTo(w, y(c.demand));
  ctx.stroke();
  ctx.setLineDash([]);
  ctx.fillStyle = '#ecf6ff';
  ctx.fillRect(x(t), 0, 1, h);
  ctx.beginPath();
  ctx.arc(x(t), y(Math.min(tracks[0][t].demand, capacity[t])), 3.5, 0, Math.PI * 2);
  ctx.fill();
}

function render() {
  if (!records) return;
  const t = tick(),
    { tracks, reports, capacity } = records[policy],
    rate = data.config.ticks_per_s;
  const rows = tracks.map((track) => track[t]),
    report = reports[selected][Math.floor(t / rate)],
    row = rows[selected];
  map({ tracks, tick: t, selected, colors: rows.map(color), fleet: data.config.fleet });
  text('#count', capacity[t] + ' / 6 serving');
  [...$('#vehicles').children].forEach((button, i) => {
    const r = rows[i];
    button.setAttribute('aria-pressed', i === selected);
    button.style.setProperty('--color', color(r));
    button.children[1].textContent = status(r);
    button.children[2].textContent = r.error_m.toFixed(2) + ' m';
  });
  const transition = { HEALTH_CHECK: 'Updating', RECOVERING: 'Recovering', FAILED: 'Isolated' };
  text('#unit', row.vehicle + ' · ' + (transition[report.phase] || (row.airborne ? 'Airborne' : 'Grounded')));
  text('#verdict', report.held ? 'HELD' : report.report.verdict);
  $('#verdict').style.color =
    report.held || report.report.verdict !== 'PASS' ? 'var(--amber)' : 'var(--mint)';
  const fix = report.report.fix_time_s;
  text('#age', fix === null ? 'N/A' : (6 + t / rate - fix).toFixed(1) + ' s');
  text('#sigma', report.report.sigma.toFixed(2) + ' m');
  text('#release', words(report.release));
  text(
    '#reason',
    row.assignment && !row.eligible ? 'Active grant outside true limits' : reason(report.reason),
  );
  seek.value = Math.floor(time);
  text('#time', (Number(seek.value) / rate).toFixed(1).padStart(4, '0'));
  [...$('#cards').children].forEach((card, i) => {
    card.querySelector('.metric b').textContent =
      Math.min(records[i].capacity[t], row.demand) + ' / ' + row.demand;
    graph(card.querySelector('canvas'), i, t);
  });
}

function pause() {
  playing = false;
  cancelAnimationFrame(animation);
  $('#play').innerHTML = icon('play');
  $('#play').setAttribute('aria-label', 'Play');
}
function loop(now) {
  if (!playing) return;
  const before = Math.floor(time);
  // The first animation frame can predate the request made in this frame.
  const elapsed = Math.max(0, now - previous);
  time = Math.min(
    data.config.horizon_ticks,
    time + (elapsed * data.config.ticks_per_s * Number($('#speed').value)) / 1000,
  );
  previous = now;
  if (Math.floor(time) !== before) render();
  if (time >= data.config.horizon_ticks) pause();
  else animation = requestAnimationFrame(loop);
}
function play() {
  if (!data || busy) return;
  if (playing) {
    pause();
    return;
  }
  if (time >= data.config.horizon_ticks) {
    time = 0;
    render();
  }
  playing = true;
  previous = performance.now();
  $('#play').innerHTML = icon('pause');
  $('#play').setAttribute('aria-label', 'Pause');
  animation = requestAnimationFrame(loop);
}
$('#play').onclick = play;
seek.oninput = () => {
  pause();
  time = Number(seek.value);
  render();
};
$('#home').onclick = () => {
  pause();
  time = 0;
  render();
};
window.addEventListener('resize', render);
document.addEventListener('keydown', (e) => {
  if (e.code === 'Space' && e.target === document.body && !dialog.open) {
    e.preventDefault();
    play();
  }
});

async function run(args, initial = false) {
  if (busy) return;
  busy = true;
  pause();
  $('#message').hidden = true;
  $('#engine').className = '';
  text('#engine', 'Simulating…');
  $('#workspace').inert = true;
  config.inert = true;
  $('#log').disabled = true;
  try {
    const response = await fetch('/run', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(args),
    });
    const result = await response.json();
    if (!response.ok) throw Error(result);
    data = result;
    time = initial ? 60 : args.fault_second * result.config.ticks_per_s;
    selected = 0;
    $('#fit').click();
    build();
    $('#engine').className = 'ok';
    text('#engine', 'Engine online');
    busy = false;
    if (!initial) play();
  } catch (error) {
    text('#engine', 'Run failed');
    $('#message').hidden = false;
    text(
      '#message',
      error.message +
        (data ? ' · Showing the previous run.' : ' · Check the dashboard server and try again.'),
    );
  } finally {
    busy = false;
    $('#workspace').inert = !data;
    config.inert = false;
    $('#log').disabled = !data;
  }
}
function settings() {
  return {
    case: controls.scenario.value,
    mode: controls.mode.value,
    seed: Number(controls.seed.value),
    demand: Number(controls.demand.value),
    fault: null,
    fault_second: 0,
  };
}
config.onsubmit = (e) => {
  e.preventDefault();
  run(settings());
};
function modal(title, html) {
  pause();
  text('#modalTitle', title);
  $('#content').innerHTML = html;
  dialog.showModal();
  dialog.scrollTop = 0;
}
$('#close').onclick = () => dialog.close();
$('#inject').onclick = () => {
  if (!config.reportValidity()) return;
  const args = settings(),
    second = Math.min(22, Math.ceil(Math.floor(time) / 20) * 2);
  modal(
    'Inject a fault on U1',
    '<p>Run all selected policies again. The fault replaces the scenario’s GNSS input for up to eight seconds, starting at a scheduled fix.</p>' +
      '<form id="faultForm"><label>Fault type<select name="fault"><option value="step">Position step (+8 m)</option><option value="outage">GNSS outage</option><option value="ramp">Position ramp (+0.5 m/s)</option></select></label>' +
      '<label>Mission time<select name="second">' +
      Array.from(
        { length: 12 },
        (_, i) =>
          '<option value="' +
          i * 2 +
          '" ' +
          (i * 2 === second ? 'selected' : '') +
          '>' +
          i * 2 +
          ' s</option>',
      ).join('') +
      '</select></label><button class="primary">Inject and replay</button></form>',
  );
  $('#faultForm').onsubmit = (e) => {
    e.preventDefault();
    dialog.close();
    run({
      ...args,
      fault: e.target.elements.fault.value,
      fault_second: Number(e.target.elements.second.value),
    });
  };
};
$('#help').onclick = () =>
  modal(
    'Simulator guide',
    '<p><b>Fleet</b> · U1, U2 and U3 share one update slot. Dispatch is scheduled at 3, 5 and 7 seconds. Allow 2 seconds for activation, 4 more for fallback and 1 for launch. Single mode keeps the original U1 decision before mission time zero.</p>' +
      '<p><b>Policies</b> · Fixed follows vehicle order. Nominal projects success. Contingency also considers recovery and isolation. Compare service alongside completed updates.</p>' +
      '<p><b>Flight map</b> · Local trajectories are offset for clarity. Contours are illustrative. Solid trails show past positions, dots show simulated future motion. Drag after zooming. Select a vehicle or switch policies to inspect the same instant.</p>' +
      '<p><b>Playback</b> · Space plays or pauses. Drag the time slider or click a chart to seek. The amber band marks the selected GNSS fault window. Run simulation clears any added fault.</p>' +
      '<p><b>Telemetry</b> · Error uses true horizontal position. The monitor reports its own verdict and directional standard deviation. A valid reading can still produce an invalid grant. Fix age uses the last accepted observation.</p>' +
      '<p><b>Metrics</b> · Serving counts eligible assignments against demand now. Charts show delivered service capped at demand (dashed line). Shortfall, unsafe issuances and invalid vehicle-seconds cover the full run. These synthetic checks cannot establish flight safety.</p>',
  );
$('#log').onclick = () => {
  const p = data.policies[policy],
    vehicle = data.config.vehicles[selected];
  const line = (s, str) => '<div class="logrow"><time>' + s + ' s</time><span>' + str + '</span></div>';
  const maintenance = p.events
    .map((e) =>
      line(e.second, (e.vehicle ? e.vehicle + ' · ' : '') + words(e.event) + ' · ' + (e.action || e.phase)),
    )
    .join('');
  const decisions = p.decisions
    .filter((r) => r.vehicle === vehicle)
    .map((r) =>
      line(r.tick / data.config.ticks_per_s, reason(r.reason) + ' · ' + (r.held ? 'HELD' : r.report.verdict)),
    )
    .join('');
  modal(
    'Event log · ' + p.summary.policy,
    (data.config.fleet
      ? '<p><b>Fleet schedule</b> · From mission start</p>'
      : '<p><b>U1 maintenance</b> · From reconnect</p>') +
      maintenance +
      '<p><b>' +
      vehicle +
      ' decisions</b> · From mission start</p>' +
      decisions,
  );
};
$('#export').onclick = () => {
  const link = document.createElement('a');
  link.href = URL.createObjectURL(new Blob([JSON.stringify(data)], { type: 'application/json' }));
  link.download = data.run + '.json';
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 5000);
};
run(settings(), true);

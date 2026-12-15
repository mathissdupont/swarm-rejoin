// Plot local displacements on separated display origins. These coordinates never enter mission logic.
const origins = [
  [-6, -4],
  [-43, 14],
  [-18, 20],
  [7, 14],
  [-38, -6],
  [0, -6],
];
const fleetOrigins = [
  [9, 0],
  [-18, 12],
  [2, 13],
  [9, 12],
  [-40, -7],
  [0, -7],
];
const TAU = 2 * Math.PI;
const clamp = (x, a, b) => Math.min(b, Math.max(a, x));

function prepare(canvas) {
  const dpr = Math.min(devicePixelRatio, 2);
  canvas.width = canvas.clientWidth * dpr;
  canvas.height = canvas.clientHeight * dpr;
  const ctx = canvas.getContext('2d');
  ctx.scale(dpr, dpr);
  return ctx;
}

// Procedural contour engraving. The background carries no altitude or geographic measurements.
function terrain(canvas) {
  const ctx = prepare(canvas),
    w = canvas.clientWidth,
    h = canvas.clientHeight;
  const field = (x, y) => {
    const u = x + 0.22 * Math.sin(y * 1.8) + 0.06 * Math.cos(y * 4 + x * 2);
    const v = y + 0.15 * Math.cos(x * 2.3 + y) + 0.04 * Math.sin(x * 4 - y);
    return (
      Math.sin(u * 2 + v * 0.7) +
      0.7 * Math.cos(v * 2 - u * 0.3) +
      0.4 * Math.sin(v * 3.4 + u * 3.5) +
      0.18 * Math.cos(v * 5 - u * 4) +
      0.07 * Math.sin(11 * u + 3 * v) * Math.sin(v * 9) +
      0.022 * Math.cos(19 * u + v * 17)
    );
  };
  const columns = Math.ceil(w / 3) + 1,
    rows = Math.ceil(h / 3) + 1;
  const z = Array.from({ length: rows }, (_, j) =>
    Array.from({ length: columns }, (_, i) => field(i / 60 + 1.7, j / 60)),
  );
  const paths = new Map();
  for (let j = 0; j < rows - 1; j++)
    for (let i = 0; i < columns - 1; i++) {
      const a = z[j][i],
        b = z[j][i + 1],
        c = z[j + 1][i + 1],
        d = z[j + 1][i];
      const shade = clamp((a + 2.5) / 5 + (a - c) * 1.7, 0, 1);
      ctx.fillStyle = 'rgb(' + (10 + shade * 10) + ',' + (24 + shade * 30) + ',' + (37 + shade * 30) + ')';
      ctx.fillRect(i * 3, j * 3, 3.5, 3.5);
      const low = Math.min(a, b, c, d),
        high = Math.max(a, b, c, d);
      for (let l = Math.ceil(low * 9); l <= high * 9; l++) {
        const k = l / 9,
          pts = [];
        if (a < k != b < k) pts.push([(k - a) / (b - a), 0]);
        if (b < k != c < k) pts.push([1, (k - b) / (c - b)]);
        if (d < k != c < k) pts.push([(k - d) / (c - d), 1]);
        if (a < k != d < k) pts.push([0, (k - a) / (d - a)]);
        if (!paths.has(l)) paths.set(l, new Path2D());
        const path = paths.get(l);
        for (let p = 0; p < pts.length; p += 2) {
          path.moveTo(3 * (i + pts[p][0]), 3 * (j + pts[p][1]));
          path.lineTo(3 * (i + pts[p + 1][0]), 3 * (j + pts[p + 1][1]));
        }
      }
    }
  for (const [level, path] of paths) {
    ctx.strokeStyle = level % 5 ? '#60abb435' : '#72b7bf59';
    ctx.lineWidth = level % 5 ? 0.7 : 1;
    ctx.stroke(path);
  }
  const fade = ctx.createLinearGradient(0, 0, 0, h);
  fade.addColorStop(0, '#071422df');
  fade.addColorStop(0.22, '#07142225');
  fade.addColorStop(0.72, '#07142225');
  fade.addColorStop(1, '#071422ed');
  ctx.fillStyle = fade;
  ctx.fillRect(0, 0, w, h);
}

export function flightMap(select) {
  const canvas = document.querySelector('#tracks');
  let ctx,
    zoom = 1,
    dx = 0,
    dy = 0,
    drag = null,
    points = [],
    state;
  const plus = document.querySelector('#plus'),
    minus = document.querySelector('#minus');
  const resize = () => {
    terrain(document.querySelector('#terrain'));
    ctx = prepare(canvas);
    draw();
  };
  new ResizeObserver(resize).observe(canvas);
  function setZoom(value) {
    zoom = clamp(value, 1, 3);
    if (zoom === 1) dx = dy = 0;
    plus.disabled = zoom >= 3;
    minus.disabled = zoom <= 1;
    draw();
  }
  plus.onclick = () => setZoom(zoom + 0.5);
  minus.onclick = () => setZoom(zoom - 0.5);
  document.querySelector('#fit').onclick = () => setZoom(1);
  canvas.onpointerdown = (e) => {
    canvas.setPointerCapture(e.pointerId);
    drag = { x: e.offsetX, y: e.offsetY, dx, dy };
  };
  canvas.onpointermove = (e) => {
    if (!drag || zoom === 1) return;
    dx = clamp(
      drag.dx + e.offsetX - drag.x,
      (-canvas.clientWidth * (zoom - 1)) / 2,
      (canvas.clientWidth * (zoom - 1)) / 2,
    );
    dy = clamp(
      drag.dy + e.offsetY - drag.y,
      (-canvas.clientHeight * (zoom - 1)) / 2,
      (canvas.clientHeight * (zoom - 1)) / 2,
    );
    draw();
  };
  canvas.onpointerup = (e) => {
    if (drag && Math.hypot(e.offsetX - drag.x, e.offsetY - drag.y) < 6) {
      const index = points.findIndex(([x, y]) => Math.hypot(e.offsetX - x, e.offsetY - y) < 24);
      if (index >= 0) select(index);
    }
    drag = null;
  };
  canvas.onpointercancel = () => (drag = null);
  function draw() {
    if (!ctx || !state) return;
    const { tracks, tick, selected, colors } = state,
      w = canvas.clientWidth,
      h = canvas.clientHeight;
    if (w <= 95 || h <= 128) return;
    const unit = Math.min((w - 95) / 85, (h - 128) / 40) * zoom;
    const cx = w / 2 + dx,
      cy = h / 2 + 12 + dy;
    const sx = Math.max(1, (((w - 110) / 85) * zoom) / unit),
      sy = Math.max(1, (((h - 140) / 40) * zoom) / unit);
    const project = (i, t) => {
      const [x, y] = tracks[i][t].position,
        [ox, oy] = (state.fleet ? fleetOrigins : origins)[i];
      return [cx + (ox * sx + x - 9 * (sx - 1)) * unit, cy - (oy * sy + y + 1) * unit];
    };
    ctx.clearRect(0, 0, w, h);
    ctx.lineWidth = 1;
    ctx.strokeStyle = '#91b9d41f';
    const space = unit * (unit < 5 ? 20 : 10);
    for (let x = cx % space; x < w; x += space) {
      ctx.beginPath();
      ctx.moveTo(x, 0);
      ctx.lineTo(x, h);
      ctx.stroke();
      for (let y = cy % space; y < h; y += space) {
        ctx.fillStyle = '#a5cfe34a';
        ctx.fillRect(x - 3, y, 7, 1);
        ctx.fillRect(x, y - 3, 1, 7);
      }
    }
    for (let y = cy % space; y < h; y += space) {
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(w, y);
      ctx.stroke();
    }
    points = tracks.map((_, i) => project(i, tick));
    for (const i of [...tracks.keys()].sort((a, b) => Number(a === selected) - Number(b === selected))) {
      const [x, y] = points[i],
        color = colors[i],
        active = i === selected;
      ctx.save();
      ctx.beginPath();
      ctx.moveTo(x, y);
      for (let t = tick; t < tracks[i].length; t++) ctx.lineTo(...project(i, t));
      ctx.setLineDash([3, 5]);
      ctx.lineWidth = 1.5;
      ctx.strokeStyle = color + '80';
      ctx.stroke();
      ctx.setLineDash([]);
      ctx.beginPath();
      ctx.moveTo(...project(i, 0));
      for (let t = 1; t <= tick; t++) ctx.lineTo(...project(i, t));
      ctx.strokeStyle = color + 'bf';
      ctx.lineWidth = 2;
      ctx.stroke();
      const [px, py] = project(i, Math.max(0, tick - 4)),
        [qx, qy] = project(i, Math.min(tick + 4, tracks[i].length - 1));
      ctx.translate(x, y);
      if (active) {
        ctx.beginPath();
        ctx.arc(0, 0, 31, 0, TAU);
        ctx.fillStyle = color + '17';
        ctx.fill();
        ctx.lineWidth = 1;
        ctx.strokeStyle = color + '70';
        ctx.stroke();
        ctx.beginPath();
        ctx.arc(0, 0, 22, 0, TAU);
        ctx.strokeStyle = color;
        ctx.stroke();
      }
      ctx.save();
      ctx.rotate(qx === px && qy === py ? -0.9 : Math.atan2(qy - py, qx - px));
      ctx.shadowColor = color;
      ctx.shadowBlur = 13;
      ctx.beginPath();
      ctx.moveTo(15, 0);
      ctx.lineTo(-10, -10);
      ctx.lineTo(-6, 0);
      ctx.lineTo(-10, 10);
      ctx.closePath();
      ctx.fillStyle = color;
      ctx.strokeStyle = '#061d27';
      ctx.lineWidth = 2;
      ctx.fill();
      ctx.stroke();
      ctx.restore();
      const labelY = active ? -48 : -37;
      ctx.beginPath();
      ctx.roundRect(-16, labelY, 32, 19, 5);
      ctx.fillStyle = active ? color : '#091a26';
      ctx.fill();
      ctx.lineWidth = 1;
      ctx.strokeStyle = color + '99';
      ctx.stroke();
      ctx.font = 'bold 12px Consolas,monospace';
      ctx.textAlign = 'center';
      ctx.fillStyle = active ? '#0b1920' : '#ecf8fd';
      ctx.fillText(tracks[i][tick].vehicle, 0, labelY + 13);
      ctx.restore();
    }
  }
  setZoom(1);
  return (data) => {
    state = data;
    draw();
  };
}

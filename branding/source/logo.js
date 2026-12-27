const C = { ink: '#1a0d08', yellow: '#ffc400', orange: '#ff6a13', red: '#e0142a', paper: '#fff6dc' };
const f = (n) => n.toFixed(1),
  cl = (v) => Math.max(0, Math.min(1, v)),
  ss = (u) => {
    u = cl(u);
    return u * u * (3 - 2 * u);
  };
// shared centreline (quadratic bezier), butt lower-left -> tip upper-right; the kilij is its mirror
const P0 = [262, 868],
  P1 = [420, 500],
  P2 = [762, 196];
const at = (t) => [0, 1].map((i) => (1 - t) ** 2 * P0[i] + 2 * t * (1 - t) * P1[i] + t * t * P2[i]);
const nrm = (t) => {
  const d = [0, 1].map((i) => 2 * (1 - t) * (P1[i] - P0[i]) + 2 * t * (P2[i] - P1[i])),
    l = Math.hypot(...d);
  return [d[1] / l, -d[0] / l];
}; // points up-left (outer/edge side)
const off = (t, o) => {
  const p = at(t),
    n = nrm(t);
  return [p[0] + n[0] * o, p[1] + n[1] * o];
};
const path = (pts) => 'M' + pts.map((p) => p.map(f).join(',')).join('L') + 'Z';
const strip = (t0, t1, up, dn) => {
  const a = [],
    b = [];
  for (let i = 0; i <= 80; i++) {
    const t = t0 + ((t1 - t0) * i) / 80;
    a.push(off(t, up(t)));
    b.unshift(off(t, -dn(t)));
  }
  return path([...a, ...b]);
};
const tY = (y) => {
  let a = 0,
    b = 1;
  for (let i = 0; i < 50; i++) {
    const m = (a + b) / 2;
    at(m)[1] > y ? (a = m) : (b = m);
  }
  return a;
};
const tX = (x) => {
  let a = 0,
    b = 1;
  for (let i = 0; i < 50; i++) {
    const m = (a + b) / 2;
    at(m)[0] < x ? (a = m) : (b = m);
  }
  return a;
};
const HW = 33,
  top = [134, 48],
  bot = [672, 48]; // blade half-width; caps [y,height]
function mark({ ink = C.ink, sand = C.red, glass = C.paper, id = 'm' } = {}) {
  const tc = tX(500),
    tb = tY(bot[0] + 20),
    tg = tY(bot[0] + bot[1] - 10);
  const kat = strip(
    tb,
    1,
    (t) => {
      const u = cl((t - 0.9) / 0.1);
      return HW * (1 - 2 * u * u);
    },
    () => HW,
  );
  const kil = strip(
    tb,
    1,
    (t) => (HW + 17 * ss((t - 0.52) / 0.3)) * (1 - cl((t - 0.8) / 0.2) ** 2.2),
    (t) => (HW + 9 * ss((t - 0.52) / 0.3)) * (1 - cl((t - 0.8) / 0.2) ** 2.2),
  );
  const wrap = [0.045, 0.095, 0.145]
    .filter((t) => t < tg - 0.02)
    .map((t) => path([off(t - 0.021, 0), off(t, 17), off(t + 0.021, 0), off(t, -17)]))
    .join('');
  const kgrip =
    strip(
      0,
      tg,
      () => HW + 3,
      () => HW + 3,
    ) + wrap;
  const a0 = at(tg + 0.03),
    a1 = at(0.075),
    n0 = nrm(0.02),
    a2 = [at(0.02)[0] + n0[0] * 34, at(0.02)[1] + n0[1] * 34],
    mir = 'translate(1000,0) scale(-1,1)';
  const bulb = (t0, t1) => {
    const a = [];
    for (let i = 0; i <= 60; i++) a.push(at(t0 + ((t1 - t0) * i) / 60));
    return path([...a, ...a.map((p) => [1000 - p[0], p[1]]).reverse()]);
  };
  const bar = ([y, h], x) => `<rect x="${x}" y="${y}" width="${1000 - 2 * x}" height="${h}" rx="${h / 2}"/>`;
  return (
    `<defs><mask id="${id}" maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="1000"><rect width="1000" height="1000" fill="#fff"/><path d="${kat}" stroke="#000" stroke-width="30"/></mask>` +
    `<clipPath id="${id}c"><rect x="0" y="${top[0] + top[1] + 16}" width="1000" height="${bot[0] - top[0] - top[1] - 32}"/></clipPath><clipPath id="${id}h"><rect x="0" y="${bot[0] + bot[1] + 16}" width="1000" height="300"/></clipPath></defs>` +
    `<g clip-path="url(#${id}c)"><path fill="${glass}" mask="url(#${id})" d="${bulb(tc, 0.95)}"/><path fill="${sand}" mask="url(#${id})" d="${bulb(tb, tc)}"/></g>` +
    `<g fill="${ink}"><g clip-path="url(#${id}c)"><g mask="url(#${id})"><path transform="${mir}" d="${kil}"/></g><path d="${kat}"/></g>` +
    bar(top, 206) +
    bar(bot, 206) +
    `<g clip-path="url(#${id}h)"><path fill-rule="evenodd" d="${kgrip}"/></g>` +
    `<g transform="${mir}"><g clip-path="url(#${id}h)"><path fill="none" stroke="${ink}" stroke-width="70" stroke-linecap="round" d="M${a0.map(f)}Q${a1.map(f)} ${a2.map(f)}"/></g></g></g>`
  );
}
module.exports = { mark, C };

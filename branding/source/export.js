const { renderAll } = require('./render'),
  path = require('path'),
  B = require('./banner'),
  { mark, C } = require('./logo'),
  fs = require('fs');
const O = path.resolve(process.argv[2] || path.join(__dirname, '..')) + path.sep;
fs.mkdirSync(O, { recursive: true });
const m = (s, bg, o) =>
  `<svg xmlns="http://www.w3.org/2000/svg" width="${s}" height="${s}" viewBox="0 0 1000 1000">${bg}${mark(o)}</svg>`;
const sq = `<rect width="1000" height="1000" fill="${C.yellow}"/>`,
  disc = `<circle cx="500" cy="500" r="500" fill="${C.yellow}"/>`;
fs.writeFileSync(O + 'bout-of-time-logo.svg', m(1000, sq));
const av = (s, i) =>
  `<svg width="${s}" height="${s}" viewBox="0 0 1000 1000" style="border-radius:50%;flex:none">${sq}${mark({ id: i })}</svg>`;
(async () => {
  await renderAll([
    { html: m(800, sq), width: 800, height: 800, scale: 2, out: O + 'profile-picture.png' },
    { html: m(300, disc), width: 300, height: 300, out: O + 'video-watermark.png', transparent: true },
    { html: B.svg(), width: B.W, height: B.H, out: O + 'banner.png' },
  ]);
  const img = 'data:image/png;base64,' + fs.readFileSync(O + 'banner.png').toString('base64');
  // true-size crops: desktop 1284 wide strip, phone 390 wide showing only the safe area
  const crop = (w, vis) => {
    const k = w / vis,
      h = 422 * k;
    return `<div style="width:${w}px;height:${h}px;border-radius:12px;overflow:hidden;position:relative"><img src="${img}" style="position:absolute;width:${2560 * k}px;left:${(-(2560 - vis) / 2) * k}px;top:${-509 * k}px"></div>`;
  };
  const head = (s, i, t) =>
    `<div style="display:flex;gap:16px;align-items:center;margin-top:16px">${av(s, i)}<div><b style="font-size:${t}px">Bout of Time</b><div style="opacity:.65;font-size:14px;margin-top:4px">@boutoftime</div></div></div>`;
  const col = (bg, fg, i) =>
    `<div style="background:${bg};color:${fg};padding:24px;font-family:Arial;display:flex;gap:40px"><div>${crop(1070, 2560)}${head(160, i + 'a', 36)}</div><div>${crop(390, 1546)}${head(72, i + 'b', 22)}<div style="display:flex;gap:14px;margin-top:20px;align-items:center">${av(48, i + 'c')}${av(32, i + 'd')}${av(24, i + 'e')}</div></div></div>`;
  await renderAll([
    {
      html: col('#0f0f0f', '#fff', 'x') + col('#fff', '#111', 'y'),
      width: 1548,
      height: 830,
      out: O + 'channel-preview.png',
    },
  ]);
})().catch((e) => {
  console.error(e);
  process.exitCode = 1;
});

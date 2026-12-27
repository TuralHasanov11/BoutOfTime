const A = require('./weapons'),
  { mark, C } = require('./logo');
const W = 2560,
  H = 1440,
  cx = 1280,
  cy = 720;
// [weapon, tip x, tip y, heading deg (direction it points), scale]
const right = [
  ['katana', 2085, 612, 176, 0.98],
  ['glove', 2085, 724, 180, 0.62],
  ['rapier', 2085, 836, 183, 0.98],
];
const left = [
  ['kilij', 475, 612, 4, 0.98],
  ['gladius', 475, 738, 0, 0.93],
  ['spear', 475, 836, -4, 0.98],
];
const tb = [
  ['axe', 700, 468, 62, 1.27],
  ['trident', 1280, 470, 90, 1.05],
  ['halberd', 1860, 468, 118, 1.27],
  ['mace', 700, 972, -62, 1.27],
  ['arrow', 1280, 970, -90, 1.05],
  ['macua', 1860, 972, -118, 1.27],
];
const w = ([k, x, y, d, s]) =>
  `<g transform="translate(${x},${y}) rotate(${d}) scale(${s},${Math.abs(d) > 90 ? -s : s}) translate(-460,0)">${A[k]()}</g>`;
const svg = (
  guides = '',
) => `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
<defs><linearGradient id="g"><stop offset="0" stop-color="${C.yellow}"/><stop offset=".2" stop-color="${C.yellow}"/><stop offset=".55" stop-color="${C.orange}"/><stop offset=".85" stop-color="${C.red}"/><stop offset="1" stop-color="${C.red}"/></linearGradient></defs>
<rect width="${W}" height="${H}" fill="url(#g)"/>
<g fill="${C.ink}" color="${C.ink}">${[...right, ...left, ...tb].map(w).join('')}</g>
<text x="${cx}" y="786" text-anchor="middle" font-family="LG" font-size="325" letter-spacing="9" fill="${C.ink}">BOUT OF TIME</text>
<text x="${cx}" y="888" text-anchor="middle" font-family="LG" font-size="84" letter-spacing="3" fill="${C.ink}">The fights history never let happen</text>${guides}</svg>`;
module.exports = { svg, W, H };

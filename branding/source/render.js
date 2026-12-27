// Renders HTML/SVG markup to PNG with headless Chromium.
const { chromium } = require('playwright');
const fs = require('fs');

const FONT_FILE = require.resolve('@fontsource/league-gothic/files/league-gothic-latin-400-normal.woff2');

const fontFace = () =>
  `@font-face{font-family:LG;src:url(data:font/woff2;base64,${fs.readFileSync(FONT_FILE).toString('base64')})}`;

async function renderAll(jobs) {
  const browser = await chromium.launch();
  try {
    for (const { html, width, height, out, scale = 1, transparent = false } of jobs) {
      const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: scale });
      await page.setContent(`<style>${fontFace()}*{margin:0}svg{display:block}</style>${html}`);
      await page.evaluate(() => document.fonts.ready);
      await page.screenshot({ path: out, omitBackground: transparent });
      await page.close();
    }
  } finally {
    await browser.close();
  }
}

module.exports = { renderAll };

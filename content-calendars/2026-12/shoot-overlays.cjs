// node shoot-overlays.cjs <workspace> <overlay dir> id...  -> <overlay dir>/<id>.png (transparent 1080x1920)
const { chromium } = require(process.argv[2] + '/node_modules/playwright');
(async () => {
  const dir = process.argv[3];
  let b;
  try { b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' }); } catch (e) { b = await chromium.launch(); }
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const id of process.argv.slice(4)) {
    await p.goto('file://' + dir + '/' + id + '.html');
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(150);
    await p.screenshot({ path: `${dir}/${id}.png`, omitBackground: true });
  }
  await b.close();
})();

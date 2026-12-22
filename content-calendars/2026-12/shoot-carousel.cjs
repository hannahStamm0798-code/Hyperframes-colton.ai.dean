// node shoot-carousel.cjs <workspace> <carousel dir>  -> out/slide-N.png at 2x (2160x2700) for crisp text
let chromium; try { ({ chromium } = require(process.argv[2] + '/node_modules/playwright')); } catch (e) { ({ chromium } = require('playwright')); }
(async () => {
  const dir = process.argv[3];
  let b;
  try { b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' }); } catch (e) { b = await chromium.launch(); }
  const p = await b.newPage({ viewport: { width: 1080, height: 1400 }, deviceScaleFactor: 2 });
  await p.goto('file://' + dir + '/carousel.html');
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(300);
  const ss = await p.$$('section.slide');
  for (let i = 0; i < ss.length; i++) await ss[i].screenshot({ path: `${dir}/out/slide-${i + 1}.png` });
  await b.close();
  console.log('shot', ss.length);
})();

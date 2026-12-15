// Grey Area face page with a fake matron sending one rotere frame; per shot and theme, saves the device
// alone (transparent around it) and the screen canvas's own 128x64 RGBA
import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
import fs from 'fs'; import path from 'path';
const [,, outDir, ...shots] = process.argv;
const themes = (process.env.THEMES||'black,paper').split(',');
function frameOf(raw) {
  const f = Buffer.alloc(22 + 8192);
  f[0] = 0x46; f[1] = 1; f[2] = 1; f[3] = 2; f[4] = 127; f[5] = 31; f[6] = 0;
  for (let i = 0; i < 15; i++) f[7 + i] = i * 8;
  fs.readFileSync(raw).copy(f, 22); return f;
}
const browser = await chromium.launch();
for (const theme of themes) for (const shot of shots) {
  const name = path.basename(shot, '.png');
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: +(process.env.DSF||3) });
  const frame = frameOf(shot + '.raw');
  await page.routeWebSocket(/5558/, ws => { setTimeout(() => ws.send(frame), 200); ws.onMessage(() => {}); });
  await page.goto(`http://127.0.0.1:5557/?theme=${theme}`);
  await page.waitForFunction(() => window.gaFace && window.gaFace.frames() > 0, null, { timeout: 15000 });
  await page.addStyleTag({ content: `header,#controls-help,#controls-help-below,#control-bar,#device-handles,#drop-notice,#device .layer.lights{display:none!important} html,body,main{background:transparent!important}` });
  await page.waitForTimeout(600);
  await page.locator('#device').screenshot({ path: `${outDir}/${name}-${theme}-device.png`, omitBackground: true, animations: 'disabled' });
  const rgba = await page.evaluate(() => Array.from(document.querySelector('#device canvas.screen').getContext('2d').getImageData(0, 0, 128, 64).data));
  fs.writeFileSync(`${outDir}/${name}-${theme}-screen.rgba`, Buffer.from(rgba));
  await page.close();
}
await browser.close();

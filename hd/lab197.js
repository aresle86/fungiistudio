// Chụp hình món đợt C: node lab197.js <thư mục ra> (cần máy chủ lp/ ở cổng 8777)
const pw = require('playwright'), fs = require('fs'), S = process.argv[2];
(async () => { const b = await pw.chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: 390, height: 844 } }); p.on('pageerror', e => console.log('LOI', e.message.slice(0, 300)));
  await p.route(u => !u.href.startsWith('http://127.0.0.1'), r => r.abort()); await p.addInitScript(() => { localStorage.setItem('mv3d-q', '1'); localStorage.setItem('mv2-lang', 'vi'); });
  await p.goto('http://127.0.0.1:8777/mv2_lab197.html', { waitUntil: 'domcontentloaded' }); await p.waitForFunction(() => window.__ready && window.__ev, null, { timeout: 60000 });
  const o = JSON.parse(await p.evaluate(() => window.__ev("JSON.stringify({L:window.__LAB||{},E:window.__LABE||[],I:Object.fromEntries(['luonum','catrekho','langnuong','khocadua','bonghap','cakho','laumam','khocaloc','khocasac','canhchuaca','goixoai'].map(k=>[k,ICON[k]]))})")));
  console.log('loi', o.E); const ghi = (n, u) => u && fs.writeFileSync(`${S}/${n}.png`, Buffer.from(u.split(',')[1], 'base64')); for (const k in o.L) ghi('L_' + k, o.L[k]); for (const k in o.I) ghi('I_' + k, o.I[k]); await b.close(); })();

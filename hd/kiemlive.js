// Mở game thật trên mạng bằng WebKit cỡ điện thoại, chặn máy chủ vườn để không tạo vườn bot. node kiemlive.js <hình.png>
const { webkit } = require('playwright');
(async () => { const b = await webkit.launch(), c = await b.newContext({ viewport: { width: 393, height: 660 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }), p = await c.newPage(), loi = [], hu = [];
  await p.route(u => u.hostname.includes('supabase'), r => r.abort());   // không tạo vườn bot trên máy chủ thật
  p.on('pageerror', e => loi.push(e.message)); p.on('response', r => { if (r.status() >= 400) hu.push(r.status() + ' ' + r.url()); });
  await p.addInitScript(() => { try { localStorage.setItem('mv2-lang', 'vi'); } catch (e) {} });
  await p.goto('https://fungiistudio.com/mietvuon2/?t=' + Date.now(), { waitUntil: 'domcontentloaded' });
  const ok = await p.waitForFunction(() => window.__ready, null, { timeout: 50000 }).then(() => true, () => false); await p.waitForTimeout(4000);
  await p.screenshot({ path: process.argv[2] || '/tmp/mietvuon-live.png' }); console.log('san sang', ok, '| loi trang', loi.length, loi.join(' | '), '| tai hong', hu.length, hu.join(' ')); await b.close(); })();

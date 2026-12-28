/* node mau-tet2/chup.js <trang trong lp/> <thư mục hình> [tên,tên]  (máy chủ lp ở 8777) */
const pw = require('playwright'), fs = require('fs'); const [page, O, only] = process.argv.slice(2);
/* tên: [rộng, cao, giờ, tâm x,y,z, zoom, phần hiện, pháo hoa] */
const H = { noi_dem: [1280, 800, 20.6, 5.4, .35, 1.2, 5.2, 'noi', 0], noi_ngay: [1280, 800, 9, 5.4, .35, 1.2, 5.2, 'noi', 0], banh: [1280, 800, 8, 5.45, .35, 1.25, 5.6, 'banh', 0], mam: [1280, 800, 9, 4.3, .35, 1.38, 8.5, 'mam', 0], dua: [1280, 800, 9, 4.3, .35, 1.38, 8.5, 'mam,dua', 0],
  san_ngay: [1440, 900, 9, 3.1, .45, 1.9, 3.4, 'mam,dua,cuc,tac', 0], long_dem: [1280, 800, 20.6, 2.6, .3, 8.0, 3.4, 'long', 0], long_ngay: [1280, 800, 9, 2.6, .3, 8.0, 3.4, 'long', 0], toan_dem: [1440, 900, 20.6, 3.4, .6, 4.4, 1.5, 'mam,dua,cuc,tac,long,noi', 1], toan_ngay: [1440, 900, 9, 3.4, .6, 4.4, 1.5, 'mam,dua,cuc,tac,long,banh', 0], dt_dem: [390, 844, 20.6, 3.9, .6, 2.6, 2.1, 'mam,dua,cuc,tac,long,noi', 1] };
(async () => { const b = await pw.chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] }); const ten = only ? only.split(',') : Object.keys(H);
  const G = { v: 1, eco: 2, split: 1, qv2: 1, seen: { hello: 1, dress1: 1, don1: 1 }, player: { av: 1, name: 'Bot', garden: 'Bot' }, lv: 12, xp: 20000, xu: 5000, exp: 1, qd: { 3: 1, 4: 1, 5: 1 }, fg: { cai: 1, hanh: 1 }, inv: {}, seeds: {}, plots: {}, realTime: true, spd: 1 };
  const c = await b.newContext({ viewport: { width: 1280, height: 800 }, deviceScaleFactor: 1.5 }), p = await c.newPage(); p.on('pageerror', e => console.log('LOI TRANG', e.message.slice(0, 200)));
  await p.route(u => !u.href.startsWith('http://127.0.0.1'), r => r.abort());
  await p.addInitScript(s => { localStorage.setItem('mv3d-q', '1'); localStorage.setItem('mv2-lang', 'vi'); localStorage.setItem('mv2-state', JSON.stringify({ ...s, real: Date.now() })); }, G);
  await p.goto('http://127.0.0.1:8777/' + page, { waitUntil: 'domcontentloaded' }); await p.waitForFunction(() => window.__ready && window.__ev, null, { timeout: 90000 }); await p.waitForTimeout(1500);
  const ev = s => p.evaluate(s => window.__ev(s), s);
  await ev("ST.muaTest='tet';ST.tetDayTest=-1;(()=>{const L=['cai','hanh','ot','cuc','duahau','cai'];let i=0;for(const P of PLOTS){const q=ST.plots[P.id];if(!q||P.tree)continue;const k=L[i++%L.length];Object.assign(q,{crop:k,g:CROPS[k].grow*.8,moist:1,soil:1,dead:0})}for(const Q of PLOTS)refreshPlot(Q.id)})()");
  console.log(await ev(fs.readFileSync(__dirname + '/mau.js', 'utf8')));
  await p.addStyleTag({ content: 'body *:not(#fwC):not(.chinh){visibility:hidden!important} .chinh{visibility:visible!important}' });
  await ev("canvas.classList.add('chinh');window.__anBub=()=>S.traverse(o=>{if(o.userData&&o.userData.bub&&o.parent)o.parent.traverse(x=>x.layers.set(5))})");
  ten.unshift(ten[0]);   /* tấm đầu chụp hai lần: lần đầu đồng hồ chưa ăn */
  for (const n of ten){ const [w, h, gio, x, y, z, zoom, ks, fw] = H[n]; await p.setViewportSize({ width: w, height: h });
    await ev(`(()=>{const D0=window.__D0||(window.__D0=Date.now.bind(Date));let best=0,bd=99;for(let i=0;i<2400;i+=5){const d=Math.abs(hourAt(D0()+i*1000)-${gio});if(d<bd){bd=d;best=i}}Date.now=()=>D0()+best*1000})()`);
    await ev(`ctl.maxZoom=20;ctl.enableDamping=false;const d_=cam.position.clone().sub(ctl.target);ctl.target.set(${x},${y},${z});cam.position.copy(ctl.target).add(d_);cam.zoom=${zoom};cam.updateProjectionMatrix();ctl.update();__TET2.show(${JSON.stringify(ks.split(','))})`.replace('const d_', 'var d_'));
    await p.waitForTimeout(900); await ev('__anBub();__TET2.night(U.uNight.value)'); await p.waitForTimeout(500); if (fw){ await ev('__TET2.phao()'); await p.waitForTimeout(2000); }
    await p.screenshot({ path: `${O}/${n}.png` }); console.log(n, await ev('[HOUR.toFixed(1),U.uNight.value.toFixed(2),cam.zoom].join()')); if (fw) await p.waitForTimeout(3500); }
  await b.close(); })().catch(e => { console.log('LOI', e.message.slice(0, 600)); process.exit(2); });

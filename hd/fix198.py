# -*- coding: utf-8 -*-
# v198: chỗ tiêu xu đợt 1. Áo dài, khăn đóng, mấn, tiệm chụp hình (anh Ares duyệt hình 29/12/2026: "Duyệt hết").
import io, sys, hinh198
src, dst = sys.argv[1], sys.argv[2]
s = hinh198.va(io.open(src, encoding='utf-8').read())
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:110])
    s = s.replace(a, b)
rep("const BUILD = 'v197'", "const BUILD = 'v198'")
# --- tiệm may: món mới, món nào chưa tới cấp thì khỏi hiện
rep("TMC.xita = TMC.bong;", "TMC.xita = TMC.bong; const ADV = { gia: 15000, h: 14 }, ADP = { adnu: ['mai', 'gam', 'tron'], adnam: ['gam', 'tron'], ad: ['gam', 'mai', 'tron'] };\nTMC.ad = [['#B8322E', 'đỏ'], ['#E79AAE', 'hồng'], ['#3E9C8F', 'xanh ngọc'], ['#2F5C94', 'xanh dương'], ['#D49A32', 'vàng'], ['#6E3A5E', 'tím'], ['#8A3A2C', 'đỏ nâu'], ['#EFE6D2', 'ngà']];")
rep("const TMK = { me: [['om', 'Bà ba ôm eo'],", "const TMK = { me: [['adnu', 'Áo dài nữ', 23], ['adnam', 'Áo dài nam', 23], ['om', 'Bà ba ôm eo'],")
rep("ng: [['ao', 'Bà ba'], ['khan', 'Khăn rằn']] };", "ng: [['ad', 'Áo dài', 23], ['ao', 'Bà ba'], ['khan', 'Khăn rằn'], ['non', 'Khăn đóng', 23]] };")
rep("['phot', 'Mũ phớt', 800, '#5A4030']];", "['phot', 'Mũ phớt', 800, '#5A4030'], ['khandong', 'Khăn đóng', 3000, 'khandong', 23], ['man', 'Mấn', 3000, 'man', 23]], TMNG = [['khandong', 'Khăn đóng', 3000, 'khandong', 23]];")
rep("const TMP = { tron: 'trơn', bongnhi: 'bông nhí', soc: 'sọc' };", "const TMP = { tron: 'trơn', bongnhi: 'bông nhí', soc: 'sọc' }, ADPN = { mai: 'Thêu mai', gam: 'Gấm bông tròn', tron: 'Lụa trơn' };")
rep("function ngOF(){ const N = ngS(), of = {}; for (const id of Object.values(N.w)) if (N.it[id]) Object.assign(of, N.it[id].o); return of; }",
    "function ngOF(bo){ const N = ngS(), of = {}; for (const [k, id] of Object.entries(N.w)) if (k !== bo && N.it[id]) Object.assign(of, N.it[id].o); if (bo !== 'non'){ if (N.w.non === 'bui' || N.w.non === 'la') of.hat = N.w.non === 'bui' ? 'bui' : 'non'; else if (!N.w.non && of.cut === 'aodai') of.hat = 'bui'; } return of; }")
rep("const lv = ST.lv || 1; if (!TMK[c.who].some(x => x[0] === c.k)) c.k = TMK[c.who][0][0];", "const lv = ST.lv || 1; if (!tmDo(c.who).some(x => x[0] === c.k)) c.k = tmDo(c.who)[0][0]; if (adK(c.k)){ if (!ADP[c.k].includes(c.pat)) c.pat = ADP[c.k][0]; if (c.col >= TMC.ad.length) c.col = 0; return c; } if (!TMP[c.pat]) c.pat = 'tron';")
rep("function tmItem(c){ const pal", "function tmItem(c){ if (adK(c.k)) return adItem(c); const pal")
rep("""  if (c.who === 'ng'){ const of = { ...ngOF(), one: 1 }; if (it.k === 'ao'){ delete of.ao; delete of.fab; delete of.pat; } Object.assign(of, it.o); TMPV.url = NGOAIB(of).ex_vui; }
  else { const a = avOf(ST.player.av); if (it.k === 'ao'){ delete a.prop; } Object.assign(a, it.o); if (a.hat && a.prop === 'non') a.prop = null; TMPV.url = avShot(a, 'full'); } return TMPV.url; }""", "  return TMPV.url = tmThu(c.who, it); }")
rep("const im = q.who === 'ng' ? NGOAIB({ ...ngOF(), one: 1, ...it.o }).ex_vui : (() => { const a = avOf(ST.player.av); if (it.k === 'ao') delete a.prop; Object.assign(a, it.o); if (a.hat && a.prop === 'non') a.prop = null; return avShot(a, 'full'); })();", "const im = tmPrev({ who: q.who }, it);")
rep("${TMK[c.who].map(([k, n]) => tmChip('k', k, n, c.k === k)).join('')}", "${tmDo(c.who).map(([k, n]) => tmChip('k', k, n, c.k === k)).join('')}")
rep("${TMN.map(([k, n, p, col]) => { const has = ST.tu && ST.tu.it && ST.tu.it['non_' + k]; return", "${tmNon(c.who).map(([k, n, p, col]) => { const has = tmCoNon(c.who, k); return")
rep('<span class="sw" style="background:${col}"></span><b>${n}</b><span>${has ?', '<span class="sw" style="${col[0] === \'#\' ? \'background:\' + col : nonNen(col)}"></span><b>${n}</b><span>${has ?')
rep("  if (c.k !== 'khan') h += `<div class=\"sub\">Vải</div><div class=\"tmrow\">${Object.entries(TMV).map(([k, v]) => tmChip('fab', k, v[3] > lv ? `${v[0]} · cấp ${v[3]}` : v[0], c.fab === k, v[3] > lv)).join('')}</div>`;",
    "  if (adK(c.k)) h += `<div class=\"sub\">Hoa văn</div><div class=\"tmrow\">${ADP[c.k].map(p => tmChip('pat', p, ADPN[p], c.pat === p)).join('')}</div>`; else if (c.k !== 'khan') h += `<div class=\"sub\">Vải</div><div class=\"tmrow\">${Object.entries(TMV).filter(([, v]) => v[3] <= lv).map(([k, v]) => tmChip('fab', k, v[0], c.fab === k)).join('')}</div>`;")
rep("  const pal = c.k === 'quan' ? TMC.quan : c.k === 'khan' ? TMC.khan : TMC[c.fab];\n  h +=", "  const pal = adK(c.k) ? TMC.ad : c.k === 'quan' ? TMC.quan : c.k === 'khan' ? TMC.khan : TMC[c.fab];\n  h +=")
rep("if (c.k !== 'khan' && c.k !== 'quan' && (c.fab === 'bong'", "if (!adK(c.k) && c.k !== 'khan' && c.k !== 'quan' && (c.fab === 'bong'")
rep("may chừng ${it.h} tiếng</span><button", "may chừng ${it.h} tiếng</span>${adK(c.k) ? `<span>${L135('May kèm quần trắng', 'Comes with white trousers')}</span>` : ''}<button")
rep("function tmBuy(k){ const n = TMN.find(x => x[0] === k); if (!n) return;", "function tmBuy(k){ if (SHEET && SHEET.tm && SHEET.tm.who === 'ng'){ const g = tmNon('ng').find(x => x[0] === k), N = ngS(); if (!g || N.it['non_' + k]) return; if (ST.xu < g[2]){ toast(L135('Chưa đủ xu mua khăn.', 'Not enough coins for the turban.'), 'dan'); return; } ST.xu -= g[2]; N.it['non_' + k] = { k: 'non', name: g[1], o: { hat: 'vandong' } }; N.w.non = 'non_' + k; N.gift = 1; ngApply(); save(); hud(); sfx('coin'); tmSay(L135('Khăn này đội với áo dài là hết sảy. Đem về cho Ngoại đội thử nghe.', 'This turban is perfect with an áo dài. Take it home for Grandma to try.')); return; }\n  const n = tmNon('me').find(x => x[0] === k); if (!n) return;")
rep("const b = (k, id, name, sw) => `<button class=\"tui${cur(k) === id ? ' on' : ''}\"", "const b = (k, id, name, sw, c2) => `<button class=\"tui${(c2 || cur(k)) === id ? ' on' : ''}\"")
rep("h += b('ao', id, N.it[id].name, o.fab === 'lanh' ?", "h += b('ao', id, N.it[id].name, o.cut === 'aodai' ? adNen(o.ao, o.pat) : o.fab === 'lanh' ?")
rep("  return h + '</div>'; }\nfunction ngWear(k, id){ const N = ngS(); if (id === 'base') delete N.w[k]; else if (N.it[id]) N.w[k] = id;", "  return h + ngNonHTML(b) + '</div>'; }\nfunction ngWear(k, id){ const N = ngS(); if (id === 'base') delete N.w[k]; else if (N.it[id] || (k === 'non' && (id === 'la' || id === 'bui'))) N.w[k] = id;")
rep("SHEET.tm || { who: 'me', k: 'om',", "SHEET.tm || { who: 'me', k: (ST.lv || 1) < 23 ? 'om' : AVS[ST.player.av].girl ? 'adnu' : 'adnam',")
rep("<span>${it.price.toLocaleString('vi-VN')} xu · may chừng ${it.h} tiếng</span>", "<span>${L135(`${it.price.toLocaleString('vi-VN')} xu · may chừng ${it.h} tiếng`, `${it.price.toLocaleString('vi-VN')} coins · about ${it.h} hours`)}</span>")
rep("Đặt may · cọc ${coc.toLocaleString('vi-VN')} xu</button>", "${L135(`Đặt may · cọc ${coc.toLocaleString('vi-VN')} xu`, `Order · ${coc.toLocaleString('vi-VN')} coins deposit`)}</button>")
rep("Lấy đồ · trả nốt ${rest.toLocaleString('vi-VN')} xu</button>", "${L135(`Lấy đồ · trả nốt ${rest.toLocaleString('vi-VN')} xu`, `Pick up · pay ${rest.toLocaleString('vi-VN')} coins`)}</button>")
rep("<span>Còn ${fmtT(left / 1000)}. Đồ may xong cô giữ hoài, rảnh thì lên lấy.</span>", "<span>${L135(`Còn ${fmtT(left / 1000)}. Đồ may xong cô giữ hoài, rảnh thì lên lấy.`, `${fmtT(left / 1000)} left. It will be kept for you as long as you like.`)}</span>")
rep("'Có rồi' : p.toLocaleString('vi-VN') + ' xu · mua liền'}", "'Có rồi' : p.toLocaleString('vi-VN') + L135(' xu · mua liền', ' coins · buy now')}")
# --- tủ đồ của con
rep("function avOf(av){ const a = { ...AVS[av] }; for (const k of ['ao', 'quan', 'khan', 'non']){ const it", "function avOf(av, bo){ const a = { ...AVS[av] }; for (const k of ['ao', 'quan', 'khan', 'non']){ if (bo && bo.includes(k)) continue; const it")
rep("if (a.khan && a.prop === 'khan') a.prop = null; return a; }", "if (a.khan && a.prop === 'khan') a.prop = null; if (a.cut === 'aodai') a.prop = null; return a; }")
rep("[k]: id }; save(); try { placeAvatar();", "[k]: id }; { const o = tuIt(k, id).o; if (k === 'ao' && o && o.cut === 'aodai'){ ST.tu.w.quan = 'base'; ST.tu.w.khan = 'none'; } } save(); try { placeAvatar();")
rep("if (k === 'non') return 'background:radial-gradient(circle,#C9952A 0 2px,#EAD9B2 3px 7px,#C9952A 8px 9px,#EAD9B2 10px)';", "if (k === 'non') return nonNen(o.hat); if (k === 'ao' && o.cut === 'aodai') return adNen(o.shirt, o.pat);")
rep("data-a=\"avatar\">Đổi dáng, tên vườn</button></div>`;", "data-a=\"avatar\">Đổi dáng, tên vườn</button>${ST.hinh && ST.hinh.ds.length ? `<button class=\"btn\" data-a=\"hkalb\">${L135('Album hình', 'Photo album')}</button>` : ''}</div>`;")
# --- tiệm chụp hình, khung treo
LUAT = io.open('mon198-luat.js', encoding='utf-8').read()
rep("window.__YR = { yrShow, yrStats, yrFrame, YR };\n", "window.__YR = { yrShow, yrStats, yrFrame, YR };\n" + LUAT)
rep("if (kind === 'tiemmay'){", "if (kind === 'chuphinh' || kind === 'album'){ shT.textContent = kind === 'album' ? L135('Album hình', 'Photo album') : L135('Tiệm chụp hình', 'Photo studio'); shB.innerHTML = kind === 'album' ? hkNhaHTML() : hkTiemHTML(); return; }\n  if (kind === 'tiemmay'){")
rep("if (a === 'tmset'){", "if (a && a.startsWith('hk')){ hkAct(a, b.dataset.k); return; } if (a === 'tmset'){")
rep("sfx('pick'); chSay((ST.lv || 1) >= 25 ? 'Tiệm chụp hình sắp mở cửa rồi. Bữa nào rủ Ngoại lên chụp chung một tấm nghe.' : 'Tiệm", "sfx('pick'); if ((ST.lv || 1) >= HK.lv) hkShop(); else chSay('Tiệm")
rep("  if (VISIT){ const vid = g.id || plotHit(", "  if (!VISIT && !g.bub && hkHit(e.clientX, e.clientY)){ sfx('pick'); openSheet('album'); return; }\n  if (VISIT){ const vid = g.id || plotHit(")
# --- lên cấp, lời Ngoại
rep("try { (LVFEAT[21] = LVFEAT[21] || []).push(['ghe', 'Đò lên chợ huyện']); } catch (e) {}", "try { (LVFEAT[21] = LVFEAT[21] || []).push(['ghe', 'Đò lên chợ huyện']); (LVFEAT[23] = LVFEAT[23] || []).unshift(['aodai', 'Áo dài, khăn đóng'], ['vailua', 'Lụa, lãnh Mỹ A']); (LVFEAT[25] = LVFEAT[25] || []).unshift(['chuphinh', 'Tiệm chụp hình']); } catch (e) {}")
rep("'Đò lên chợ huyện': () => openSheet('ben'),", "'Đò lên chợ huyện': () => openSheet('ben'), 'Áo dài, khăn đóng': () => openSheet('ben'), 'Lụa, lãnh Mỹ A': () => openSheet('ben'), 'Tiệm chụp hình': () => openSheet('ben'),")
rep("tới bến hỏi tiệm may cô Ba là ai cũng biết.', 'vui'); return", "tới bến hỏi tiệm may cô Ba là ai cũng biết.', 'vui'); if (lv >= 25){ if (!ST.seen.ch25) ST.seen.ch23 = 1; sayOnce('ch25', L135('Tiệm chụp hình trên chợ huyện mở cửa rồi đó con. Bữa nào bận đồ đẹp, hai bà cháu mình lên chụp chung một tấm treo trong nhà nghe.', 'The photo studio in the district market is open, dear. Let us dress up one day and take a photo together to hang at home.'), 'vui'); } else if (lv >= 23) sayOnce('ch23', L135('Cô Ba nhắn có vải may áo dài rồi đó con, có luôn khăn đóng với mấn. Lên may một bộ để dành bận Tết nghe.', 'Ms Ba says she can sew áo dài now, with turbans to match. Go have one made for Tết, dear.'), 'vui'); return")
rep("<span>Tiệm may cô Ba, nhà lồng chợ, bến đò</span>", "<span>${lv >= 25 ? L135('Tiệm may cô Ba, tiệm chụp hình', \"Ms Ba's tailor shop, photo studio\") : 'Tiệm may cô Ba, nhà lồng chợ, bến đò'}</span>")
# --- kiểu dáng
rep(".tmn b{font-size:14px}", ".hkk{position:relative;width:min(100%,250px);margin:0 auto}.hkk.to{width:min(100%,340px)}.hkk img{display:block;width:100%}.hkk .hka{position:absolute;left:21.1%;top:32.8%;width:57.8%;height:49.3%}.hkk.hkn .hka{animation:hkhien 1.1s ease-out both}@keyframes hkhien{from{filter:brightness(2.4) saturate(0);opacity:.2}to{filter:none;opacity:1}}.hkp img{display:block;width:100%;border-radius:16px}.hkkg{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:4px}.hkc,.hkt{appearance:none;border:0;background:#FBF7EE;border-radius:16px;padding:8px;font:inherit;color:var(--ink);box-shadow:0 3px 0 #E3D3BC;display:flex;flex-direction:column;align-items:center;gap:4px;cursor:pointer;min-width:0}.hkc img,.hkt img{display:block;width:100%;border-radius:6px}.hkc b,.hkt b{font-size:14px;line-height:1.2;text-align:center}.hkc span{font-size:13px;color:#6B4529;text-align:center}.hkc.on,.hkt.on{box-shadow:0 0 0 3px #86B06A}.hkab{display:grid;grid-template-columns:repeat(auto-fill,minmax(96px,1fr));gap:8px;margin-top:4px}.hkt b{font-size:12px}.hkm{text-align:center}.hkf{position:fixed;inset:0;background:#fff;z-index:99;pointer-events:none;animation:hkloe .5s ease-out both}@keyframes hkloe{from{opacity:.95}to{opacity:0}}@media (prefers-reduced-motion:reduce){.hkf{display:none}.hkk.hkn .hka{animation:none}} .tmn b{font-size:14px}")
rep("box-shadow:0 2px 0 #E3D3BC;min-height:36px} .tmc.on", "box-shadow:0 2px 0 #E3D3BC;min-height:44px} .tmc.on")
rep(".tmsw{appearance:none;border:0;width:34px;height:34px;", ".tmsw{appearance:none;border:0;width:44px;height:44px;")
rep("'adnu' : 'adnam', fab: 'bong', col: 0, pat: 'tron' };", "'adnu' : 'adnam', fab: 'bong', col: 0, pat: (ST.lv || 1) < 23 ? 'tron' : AVS[ST.player.av].girl ? 'mai' : 'gam' };")
rep('<div class="tmrow tmnon">', '<div class="tmrow tmnon" style="margin-top:12px">')
# --- tiếng Anh cho tên món (ghi trong sổ bằng tiếng Việt)
EN = {'vải bông': 'Cotton', 'xi-ta': 'Xi-ta cotton', 'lụa': 'Silk', 'lãnh Mỹ A': 'Mỹ A satin', 'Áo dài nữ': "Women's áo dài", 'Áo dài nam': "Men's áo dài", 'Áo dài': 'Áo dài', 'Khăn đóng': 'Turban', 'Mấn': 'Halo headdress', 'Thêu mai': 'Apricot blossoms', 'Gấm bông tròn': 'Brocade', 'Lụa trơn': 'Plain silk', 'Áo dài, khăn đóng': 'Áo dài and turbans', 'Lụa, lãnh Mỹ A': 'Silk and Mỹ A satin', 'Tiệm chụp hình': 'Photo studio', 'Búi tóc cài trâm': 'Hair bun with pin', 'Chú thợ hình': 'The photographer', 'Khăn đóng hợp với con ghê': 'The turban suits you'}
import json
rep("try { Object.assign(UIEN, { 'Cầu qua rạch': 'Creek bridge',", "try { Object.assign(UIEN, " + json.dumps(EN, ensure_ascii=False) + "); Object.assign(UIEN, { 'Cầu qua rạch': 'Creek bridge',")
io.open(dst, 'w', encoding='utf-8').write(s)

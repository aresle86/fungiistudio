# -*- coding: utf-8 -*-
# v206: Dọn kho tách kho lu với gác bếp, bán bao nhiêu tuỳ ý; chợ và kho chia hai chỗ; kệ gác bếp +20, mua thêm hoài như lu.
import io, sys
src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:110])
    s = s.replace(a, b)
def doan(a, z, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    i = s.index(a); j = s.index(z, i); s = s[:i] + b + s[j:]
rep("const BUILD = 'v205'", "const BUILD = 'v206'")
# --- sức chứa gác bếp ---
rep("gbCapN = n => 20 + 10 * Math.min(5, n || 0) + 15 * Math.max(0, (n || 0) - 5), GBX_MAX = 10", "gbCapN = n => 20 + 20 * (n || 0), GBX_MAX = 999")
rep("/* gác bếp 20 chỗ, mua thêm tối đa 3 kệ (+10 mỗi kệ);", "/* gác bếp 20 chỗ, mỗi kệ +20, mua thêm hoài như lu;")
rep("Mỗi kệ tre chứa thêm 10 tới 15 món khô, món nấu.", "Mỗi kệ tre chứa thêm 20 món khô, món nấu.", 3)
rep("Each bamboo shelf holds 10 to 15 more dried goods", "Each bamboo shelf holds 20 more dried goods", 2)
rep("L135('Gác để đồ khô, đồ muối, món nấu', 'The loft holds dried goods, pickles and dishes')", "L135('Gác để đồ khô, đồ muối, món nấu. Mỗi kệ thêm 20 chỗ', 'The loft holds dried goods, pickles and dishes. Each shelf adds 20 spots')")
# --- css ---
rep(".k2z{height:260px}", ".k2z{height:260px}.k2h{display:flex;align-items:center;gap:8px;margin:16px 0 8px;font:400 17px/1.2 var(--f-game);color:#4A2F1E}.k2c+.k2h{margin-top:8px}.k2h img{width:24px;height:24px;object-fit:contain;flex:none}.k2h u{margin-left:auto;text-decoration:none;font:400 15px/1.2 var(--f-game);color:#8A5D3B}.k2h u.day{color:#B23F24}.k2t.tab .k2m{grid-template-columns:32px minmax(0,1fr)}.k2t.tab .k2m img{width:32px;height:32px;object-fit:contain}.k2t.tab .k2m.on{background:#fff;box-shadow:inset 0 0 0 3px #5E8E48}.k2nh{margin:16px 0 8px;padding:12px;border-radius:16px;background:#F6EBD3;box-shadow:inset 0 0 0 2px #E3C9A6}.k2nh b{display:block;font:400 16px/1.2 var(--f-game);color:#4A2F1E}.k2nh span{display:block;margin-top:4px;font:600 14px/1.3 var(--f-body);color:#6B4529}.k2nh .btn{width:100%;margin-top:8px;min-height:48px;font-size:16px;padding:4px 8px}.k2d .hai{display:grid;grid-template-columns:1fr 1fr;gap:8px}")
# --- hai chỗ chứa ---
rep("const k2Gia = (k, q) =>", """/* v206: món nào nằm ở đâu, chỗ nào đang chật */
const k2O1 = k => (DISH[k] || PHOI[k] || MUOI[k] || SAY[k] || HIEN[k]) ? 'gac' : 'lu', K2C = { lu: ['Kho lu', 'Jars'], gac: ['Gác bếp', 'Loft'] };
const k2Suc = c => c === 'gac' ? [gbUsed(), GB_CAP] : [kUsed(), kCap()], k2Hinh = c => c === 'gac' ? ICON.khocasac || ICON.kho : UIC.lu || ICON.kho, k2Chat = () => ['lu', 'gac'].filter(c => { const [u, p] = k2Suc(c); return u >= p * .9; });
/* danh sách có cả hai chỗ thì chia hai khúc, có tiêu đề riêng */
function k2Chia(L, ve){ const P = ['lu', 'gac'].map(c => [c, L.filter(([k]) => k2O1(k) === c)]).filter(x => x[1].length); if (P.length < 2) return ve(L);
  return P.map(([c, M]) => { const [u, p] = k2Suc(c); return `<div class="k2h"><img src="${k2Hinh(c)}" alt=""><span>${L135(...K2C[c])}</span><u class="${u >= p * .9 ? 'day' : ''}">${u}/${p}</u></div>` + ve(M); }).join(''); }
/* bán bớt giùm: mỗi món chỉ bán phần dư, dừng trước khi giá hạ */
const k2Nhanh = D => D.map(x => ({ k: x.k, q: Math.min(x.d, MK.n - (mkDay().s[x.k] || 0) % MK.n) }));
const k2Gia = (k, q) =>""")
rep("function k2Du(){ return k2All(1).filter(([k]) => !k2Quy(k))", "function k2Du(c){ return k2All(1).filter(([k]) => !k2Quy(k) && (!c || k2O1(k) === c))")
rep("const k2O = (at, act, gia, on) => ([k, n]) => {", "const k2O = (at, act, gia, on, du) => ([k, n]) => {")
rep("${gia ? `<small>${priceNow(k)} xu</small>` : ''}</button>`; };", "${du && du[k] ? `<small>${L135(`dư ${du[k]}`, `${du[k]} spare`)}</small>` : gia ? `<small>${priceNow(k)} xu</small>` : ''}</button>`; };")
doan("function k2Goi(){", "function k2Kho(){", """function k2Goi(){ const C = k2Chat(); if (!C.length) return ''; const hai = C.length > 1, D = C.flatMap(c => k2Du(c)), ten = C[0] === 'gac';
  return `<div class="k2d"><div class="t"><div><b>${hai ? L135('Kho lu với gác bếp gần đầy rồi con', 'Jars and loft are both nearly full, dear') : ten ? L135('Gác bếp gần đầy rồi con', 'The loft is nearly full, dear') : L135('Kho lu gần đầy rồi con', 'The jars are nearly full, dear')}</b><span>${D.length ? L135(`Có ${D.length} món đang dư`, `${D.length} kinds to spare`) : L135('Mình nới thêm chỗ cho rộng nghe con', 'Let us add more room, dear')}</span></div><div class="im">${D.slice(0, 3).map(x => `<img src="${ICON[x.k]}" alt="">`).join('')}</div></div><div class="${hai ? 'hai' : ''}">${C.map(c => `<button class="btn g" data-b="k2don" data-k="${c}">${c === 'gac' ? L135('Dọn gác bếp', 'Clear the loft') : L135('Dọn kho lu', 'Clear the jars')}</button>`).join('')}</div></div>`; }
""")
# --- trang Kho trong sổ: chia hai khúc ---
rep("on = BOOK.loc || 'all', L = k2Xep(on === 'all' ? A : A.filter(([k]) => k2Nhom(k) === on)), i = L.findIndex(([k]) => k === BOOK.o);", "on = BOOK.loc || 'all', L0 = k2Xep(on === 'all' ? A : A.filter(([k]) => k2Nhom(k) === on));")
rep("  const o = L.map(k2O('b', 'k2o', 0, BOOK.o)); if (i >= 0){", "  return h + k2Chia(L0, L => { const o = L.map(k2O('b', 'k2o', 0, BOOK.o)), i = L.findIndex(([k]) => k === BOOK.o); if (i >= 0){")
rep("""'Good for selling or gifting')}</span>`}</div>`); }
  return h + `<div class="k2g">${o.join('')}</div>`; }""", """'Good for selling or gifting')}</span>`}</div>`); }
  return `<div class="k2g">${o.join('')}</div>`; }); }""")
# --- tờ Dọn kho ---
doan("function k2Chon(D){", "/* --- chợ, chỗ bán --- */", """let K2S = '';   /* mở tờ Dọn kho đúng chỗ đang chật */
function k2DonHTML(){ if (!SHEET.s){ const t = c => { const [u, p] = k2Suc(c); return u / p; }; SHEET.s = K2S || (t('gac') > t('lu') ? 'gac' : 'lu'); K2S = ''; } const s = SHEET.s, D = k2Du(s), A = k2Xep(k2All(1).filter(([k]) => !HIEN[k] && k2O1(k) === s)), dg = s === 'gac', gia = dg ? gbxCost() : luCost(), sel = SHEET.ban && SHEET.ban.k;
  let h = `<div class="k2t tab">${['lu', 'gac'].map(c => { const [u, p] = k2Suc(c); return `<button class="k2m${u >= p * .9 ? ' day' : ''}${c === s ? ' on' : ''}" data-a="k2cho" data-k="${c}" aria-pressed="${c === s}"><img src="${k2Hinh(c)}" alt=""><span><b>${L135(...K2C[c])}</b><u>${u}/${p}</u></span><i><s style="width:${Math.round(c01(u / p) * 100)}%"></s></i></button>`; }).join('')}</div>`;
  h += `<div class="k2x"><img src="${k2Hinh(s)}" alt=""><span>${dg ? L135('Thêm một kệ là rộng thêm 20 chỗ', 'One more shelf adds 20 spots') : L135(`Thêm một lu là rộng thêm ${LU_CAP} chỗ`, `One more jar adds ${LU_CAP} spots`)}</span><button class="btn g" data-a="${dg ? 'gbx' : 'buylu'}" ${ST.xu < gia ? 'disabled' : ''}>${dg ? L135('Thêm kệ', 'Add shelf') : L135('Thêm lu', 'Add jar')}<small>${gia.toLocaleString(L135('vi-VN', 'en-US'))} xu</small></button></div>`;
  if (!A.length) return h + `<div class="k2l">${dg ? L135('Gác bếp trống trơn, con phơi khô với nấu nướng thoải mái.', 'The loft is empty. Dry and cook all you like, dear.') : L135('Kho lu trống trơn, con hái thoải mái.', 'The jars are empty. Pick all you like, dear.')}</div>`;
  if (!SHEET.loc || (SHEET.loc === 'du' && !D.length && !sel)) SHEET.loc = D.length ? 'du' : 'all'; const du = SHEET.loc === 'du', L = du ? D.map(x => [x.k, x.n]) : A;
  h += k2Chips('a', 'k2loc', [D.length || du ? ['du', L135(`Đồ dư · ${D.length}`, `Extras · ${D.length}`)] : null, ['all', L135(`Tất cả · ${A.length}`, `All · ${A.length}`)]].filter(Boolean), SHEET.loc);
  h += `<div class="k2l">${du ? L135('Đồ giao đơn với nấu ăn, Ngoại chừa ra rồi.', 'Set aside: what orders and cooking need.') : D.length ? L135('Chạm món nào, bán mấy cái tuỳ con.', 'Tap one and sell as many as you like.') : L135('Mấy món này để giao đơn với nấu ăn. Con vẫn bán bớt được, hay nới thêm chỗ cũng tiện.', 'These are for orders and cooking. You can still sell some, or add more room.')}</div>`;
  return h + `<div class="k2g">${L.map(k2O('a', 'k2o', 1, sel, du ? Object.fromEntries(D.map(x => [x.k, x.d])) : null)).join('')}</div>${du && D.length > 1 ? k2NhanhHTML(D) : ''}${sel ? '<div class="k2z"></div>' : ''}`; }
function k2NhanhHTML(D){ const T = k2Nhanh(D), n = T.reduce((a, x) => a + x.q, 0), v = T.reduce((a, x) => a + k2Gia(x.k, x.q), 0); return `<div class="k2nh"><b>${L135('Con bận tay thì để Ngoại bán bớt cho', 'Busy? I can sell some for you')}</b><span>${L135(`${T.length} món, mỗi món nhiều nhất ${MK.n}, giá không hạ. Trống thêm ${n} chỗ.`, `${T.length} kinds, up to ${MK.n} each, prices hold. Frees ${n} spots.`)}</span><button class="btn" data-a="k2nhanh">${L135(`Nhờ Ngoại · +${v.toLocaleString('vi-VN')} xu`, `Ask Grandma · +${v.toLocaleString('en-US')} coins`)}</button></div>`; }
""")
# --- chợ: chia hai khúc ---
rep("""h += `<div class="k2g">${L.map(k2O('a', 'k2o', 1, sel)).join('')}</div>`; if (on === 'du' && D.length > 1) h += `<div class="acts"><button class="btn" data-a="k2don">${L135('Bán nhiều món một lượt', 'Sell several at once')}</button></div>`;""", """h += k2Chia(L, M => `<div class="k2g">${M.map(k2O('a', 'k2o', 1, sel)).join('')}</div>`); if (on === 'du' && D.length > 1) h += `<div class="acts"><button class="btn" data-a="k2don">${L135('Dọn kho', 'Clear space')}</button></div>`;""")
# --- thanh đáy ---
doan("  if (SHEET.kind === 'kho'){ const D = k2Du(); if (!D.length) return '';", "  else if (SHEET.kind === 'cho' && SHEET.tab === 'ban' && SHEET.ban){", """  if (SHEET.kind === 'kho' && !SHEET.ban) return '';
""")
rep("  else if (SHEET.kind === 'cho' && SHEET.tab === 'ban' && SHEET.ban){", "  else if ((SHEET.kind === 'kho' || (SHEET.kind === 'cho' && SHEET.tab === 'ban')) && SHEET.ban){")
rep("if (!n || (ST.lv || 1) <= 2){ SHEET.ban = null; return ''; }", "if (!n || (SHEET.kind === 'cho' && (ST.lv || 1) <= 2)){ SHEET.ban = null; return ''; }")
doan("  else if (a === 'k2tick'){", "  else if (a === 'lamgi'){", """  else if (a === 'k2cho'){ if (SHEET.s !== k){ SHEET.s = k; SHEET.loc = ''; SHEET.ban = null; LAMK = null; sfx('pop'); renderSheet(); shB.scrollTop = 0; } }
  else if (a === 'k2nhanh'){ const T = k2Nhanh(k2Du(SHEET.s)), n = T.reduce((s, x) => s + x.q, 0); if (!n) return true; coinFly(b, 6); for (const x of T) act.sell(x.k, x.q); sfx('coin'); if (SHEET){ K2NGU = performance.now() + 500; k2Ve(); } toast(L135(`Trống thêm ${n} chỗ rồi nghe con`, `${n} spots are free now, dear`), 'vui'); }
""")
rep("else if (a === 'k2don'){ closeBook(); openSheet('kho'); return; }", "else if (a === 'k2don'){ closeBook(); K2S = b.dataset.k || ''; openSheet('kho'); return; }")
# --- câu báo đầy: mở đúng chỗ ---
rep("try { closeBook(); } catch (e) {} openSheet('kho'); };", "try { closeBook(); } catch (e) {} K2S = /^Kho/.test(t) ? 'lu' : 'gac'; openSheet('kho'); };")
rep("""<button class="btn g">${L135('Dọn kho', 'Clear space')}</button>`; d.querySelector""", """<button class="btn g">${/^Kho/.test(t) ? L135('Dọn kho lu', 'Clear jars') : L135('Dọn gác bếp', 'Clear loft')}</button>`; d.querySelector""")
rep("L135('Kho đầy rồi', 'Storage is full')", "L135('Kho lu đầy rồi', 'The jars are full')")
io.open(dst, 'w', encoding='utf-8').write(s); print('ok', len(s))

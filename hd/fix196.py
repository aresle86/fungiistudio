# -*- coding: utf-8 -*-
# v196: chế biến đợt B, bốn món vòng hai (anh Ares duyệt hình 29/12/2026, mắm cá đồng lấy hũ sành).
import io, sys
src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:110])
    s = s.replace(a, b)
H = io.open('mon196-hinh.js', encoding='utf-8').read(); LUAT = io.open('mon196-luat.js', encoding='utf-8').read()
rep("const BUILD = 'v195'", "const BUILD = 'v196'")
# --- hình: bỏ bản hũ thủy tinh, bản hũ sành thành mamca
a = H.index("  // ---- MẮM CÁ ĐỒNG: hũ thủy tinh"); b = H.index("  // bản B: hũ sành"); H = H[:a] + H[b:]
assert H.count('O.mamcaB = ') == 1; H = H.replace('  // bản B: hũ sành da lươn', '  // ---- MẮM CÁ ĐỒNG: hũ sành da lươn').replace('O.mamcaB = ', 'O.mamca = ')
rep("null, [1, 1.3, .35]); };\n  return O;\n};", "null, [1, 1.3, .35]); };\n" + H + "  return O;\n};")
rep("['teptuoi', 'tep']]) Object.defineProperty(ICON", "['teptuoi', 'tep'], ['hummam', 'mamca'], ['khoca', 'khocadong'], ['mutsay', 'mutkhe']]) Object.defineProperty(ICON")
# --- món, giá, cấp
rep("await LDY(0);\nconst DUONG_PRICE = 5;", LUAT + "await LDY(0);\nconst DUONG_PRICE = 5;")
# --- chọn đồ: ghim được nhiều ô, giỏ quà lấy ba món khác nhau
rep("const nhomN = g => { const N = NHOM[g]; return", "const nhomN = g => { const N = NHOM[g]; if (N.khac) return N.l.filter(k => coK(k) > 0).length; return")
rep("if (uu && (N.l.includes(uu) || N.q.includes(uu)) && coK(uu) > 0){ const i = L.indexOf(uu); if (i >= 0) L.splice(i, 1); L.unshift(uu); }", "for (const u of [].concat(uu || []).reverse()) if ((N.l.includes(u) || N.q.includes(u)) && coK(u) > 0){ const i = L.indexOf(u); if (i >= 0) L.splice(i, 1); L.unshift(u); }")
rep("const q = Math.min(coK(k), r); o[k] = q; r -= q;", "const q = Math.min(N.khac ? 1 : coK(k), r); o[k] = q; r -= q;")
rep("SHEET.nl = SHEET.nl || {}; if (SHEET.nl[m] === x) delete SHEET.nl[m]; else SHEET.nl[m] = x; sfx('pop');", "nlChon(m, x); sfx('pop');")
rep("const nlTra = (k, n) =>", """/* chạm một con, một hũ: ghim vô món; mỗi ô ghim một thứ, giỏ quà ghim được ba */
function nlChon(m, x){ const A = SHEET.nl = SHEET.nl || {}, P = [].concat(A[m] || []), i = P.indexOf(x), inp = GD(m).in; if (i >= 0) P.splice(i, 1); else { const g = Object.keys(inp).find(j => NHOM[j] && (NHOM[j].l.includes(x) || NHOM[j].q.includes(x))), N = NHOM[g], C = N ? P.filter(y => N.l.includes(y) || N.q.includes(y)) : []; if (C.length >= (N && N.khac ? inp[g] : 1)) P.splice(P.indexOf(C[0]), 1); P.push(x); } if (P.length) A[m] = P; else delete A[m]; }
/* lấy đồ ra nấu: khô, mắm làm bằng cá quý thì tiền cộng thêm theo qua món mới, chưa trả liền */
function gbqLay(j, q){ const L = (ST.gbq || {})[j]; if (!L) return null; const c = coK(j), n = Math.min(q, Math.max(0, L.n - c)); let v = 0; if (n > 0){ v = n >= L.n ? L.s : Math.round(L.s / L.n * n); L.n -= n; L.s -= v; } L.c = c; if (L.n <= 0) delete ST.gbq[j]; return n > 0 ? [n, v] : null; }
function dungNL(M){ let v = 0; for (const [j, q] of Object.entries(M.in)){ STORE(j)[j] -= q; const r = gbqLay(j, q); if (r){ (M.c = M.c || {})[j] = r; v += r[1]; } } return v; }
const nlTra = (k, n) =>""")
rep("sell: d.sell + M.b, tn: M.tn,", "sell: d.sell + Math.round(M.b / (d.out || 1)), tn: M.tn,")
rep("nlXong(k); for (const [j, q] of Object.entries(M.in)) STORE(j)[j] -= q; B.q.push(k);", "nlXong(k); M.b += dungNL(M); B.q.push(k);")
rep("B.qi.push(M.co ? { in: M.in, b: M.b } : 0);", "B.qi.push(M.co || M.c ? { in: M.in, b: M.b, c: M.c } : 0);")
rep("const tra = nlTra(k, (B.qi || []).splice(i, 1)[0]); {", "const n0 = (B.qi || []).splice(i, 1)[0], tra = nlTra(k, n0); for (const [j, r] of Object.entries((n0 && n0.c) || {})) gbqCong(j, r[0], r[1]); {")
rep("nlXong(k); for (const [j, q] of Object.entries(M.in)) STORE(j)[j] -= q;\n", "nlXong(k); M.b += dungNL(M);\n", 2)
# --- khạp nhận cá theo loại
rep("const K = ST.khap, d = MUOI[k]; if (!d || K.jars[i] || (ST.lv || 1) < d.lv || !canIn(d.in)) return; setTimeout(() => bump('khap'), 0); for (const [ik, n] of Object.entries(d.in)) STORE(ik)[ik] -= n; const fast", "const K = ST.khap, d = MUOI[k]; if (!d || K.jars[i] || (ST.lv || 1) < d.lv) return; const M = monNL(k, null, nlUu(k)); if (!canIn(M.in)) return; nlXong(k); setTimeout(() => bump('khap'), 0); M.b += dungNL(M); const fast")
rep("K.jars[i] = { k, t: fast ? 30 : ttTime(k, d.t), T: fast ? 30 : ttTime(k, d.t), fast };", "K.jars[i] = { k, t: fast ? 30 : ttTime(k, d.t), T: fast ? 30 : ttTime(k, d.t), fast }; if (M.b) K.jars[i].q = M.b;")
rep("STORE(j.k)[j.k] = (STORE(j.k)[j.k] || 0) + d.out; K.jars[i] = null;", "STORE(j.k)[j.k] = (STORE(j.k)[j.k] || 0) + d.out; gbqCong(j.k, d.out, j.q); K.jars[i] = null;")
rep("UX.pick('kput', SHEET.pick, MUOI, 'Khạp')", "UX.pick('kput', SHEET.pick, nlRows(MUOI), 'Khạp')")
# --- giỏ quà gói ở hiên nhà
rep("floatAt(x, .7, z, '+1 giỏ lục bình'); sfx('pop'); gainXP(3); save(); hud(); } };", """floatAt(x, .7, z, '+1 giỏ lục bình'); sfx('pop'); gainXP(3); save(); hud(); },
  goi(){ const k = 'gioqua', d = SAY[k]; if (!gioOn() || (ST.lv || 1) < d.lv) return; const M = monNL(k, null, nlUu(k)); if (!canIn(M.in)) return; nlXong(k); M.b += dungNL(M); ST.gb[k] = (ST.gb[k] || 0) + 1; gbqCong(k, 1, M.b); const g = ST.gio, dau = !g.goi; g.goi = (g.goi || 0) + 1; const [x, z] = GIO.at;
    try { flyTo(ICON[k], x, .4, z); floatAt(x, .7, z, L135('+1 giỏ quà miệt vườn', '+1 garden gift basket'), '#F5D27A'); for (let n = 0; n < 8; n++) puff('spark', x, .5, z, 1, pick(['#F5D27A', '#E23A2E']), .5); } catch (e) {} sfx('up'); buzz(12); gainXP(ttXP(k, d.sell / 12)); save(); hud(); if (dau) setTimeout(() => say(d.story, 'vui', { idle: true }), 300); } };""")
rep("  return h + UX.more('Cách đan giỏ',", """  if ((ST.lv || 1) >= SAY.gioqua.lv){ const d = SAY.gioqua, M = monNL('gioqua', null, nlUu('gioqua')), can = canIn(M.in);
    h += UX.title(L135('Gói giỏ quà', 'Pack a gift basket'), L135('một giỏ, ba món mứt, sấy khác nhau', 'one basket, three different dried treats')) + `<button class="rpk" data-a="goiqua" data-k="gioqua" ${can ? '' : 'disabled'}><img src="${ICON.gioqua}" alt=""><div class="rt"><b>${d.name}</b><div class="ins">${UX.chips(M.in, M.tn)}</div></div><div class="rm">${L135('Gói liền', 'Pack now')}<em><img src="${UIC.coin}" alt="">${d.sell + M.b}</em></div></button>${nlDai('gioqua', M)}`; }
  return h + UX.more('Cách đan giỏ',""")
rep("else if (a === 'gioput'){ gio.put(); }", "else if (a === 'gioput'){ gio.put(); } else if (a === 'goiqua'){ gio.goi(); }")
# --- "Làm được mấy món"
rep("if (k === 'lucbinhkho' && gioOn()) o.push({ r: 'gio', st: 'gio' }); return o; }", "if (k === 'lucbinhkho' && gioOn()) o.push({ r: 'gio', st: 'gio' }); if (gioOn() && lv >= SAY.gioqua.lv && co(SAY.gioqua.in)) o.push({ r: 'gioqua', st: 'gio' }); return o; }")
# --- đơn hàng
rep("if (d > 3) return false;\n", "if (d > 3) return false; if (k === 'gio' && d > 0) return gioOn();\n")
rep(": N.l.some(x => ordCanMake(x, d + 1)); }", ": N.l.filter(x => ordCanMake(x, d + 1)).length >= (N.khac ? 3 : 1); }")
rep("mamcalinh: 'kho với thịt', chuoiphoi", "mamcalinh: 'kho với thịt', mamca: 'chưng thịt ba rọi', goixoai: 'đãi khách', laumam: 'đãi khách', gioqua: 'đem biếu', chuoiphoi")
# --- lên cấp, tiếng Anh
rep("(LVFEAT[24] = LVFEAT[24] || []).push(['duasapdam', 'Dừa sáp dầm']);", "(LVFEAT[24] = LVFEAT[24] || []).push(['duasapdam', 'Dừa sáp dầm']); for (const [l, k] of [[11, 'mamca'], [12, 'goixoai'], [16, 'gioqua'], [18, 'laumam']]) (LVFEAT[l] = LVFEAT[l] || []).push([k, GD(k).name]);")
rep("'Dừa sáp dầm': 'Mashed wax coconut' }); }", """'Dừa sáp dầm': 'Mashed wax coconut', 'Mắm cá đồng': 'Fermented river fish (mắm)', 'Gỏi xoài khô cá': 'Green mango and dried fish salad', 'Lẩu mắm': 'Mắm hotpot', 'Giỏ quà miệt vườn': 'Garden gift basket',
  'Cá sặc, cá rô, cá chốt ủ muối với thính, để càng lâu càng thơm. Nhà miệt vườn nào cũng có một hũ dưới chái bếp.': 'Small river fish salted with roasted rice powder. The longer it sits, the better it smells. Every garden house keeps a jar by the kitchen.',
  'Xoài sống bào sợi, khô nướng xé nhỏ, trộn nước mắm đường với ớt. Chua, cay, mặn, ngọt đủ hết trong một dĩa.': 'Shredded green mango with grilled dried fish, fish sauce, sugar and chili. Sour, spicy, salty and sweet, all on one plate.',
  'Mắm nấu rã lấy nước, thả cá vô, rau trong vườn có gì nhúng nấy. Cả nhà ngồi quanh một nồi, ăn tới tối còn chưa muốn đứng dậy.': 'Simmer the mắm into a broth, drop in the fish, and dip whatever greens the garden has. The whole family sits around one pot and nobody wants to get up.',
  'Giỏ Ngoại đan, mứt với đồ sấy nhà mình làm, cột cái nơ đỏ. Ai đi xa về thăm cũng muốn xách một giỏ.': 'A basket Grandma wove, filled with our own candied and dried fruit, tied with a red bow. Every visitor wants to carry one home.' }); }""")
rep('"gio": "Hyacinth basket"}, UEN = {', '"gio": "Hyacinth basket", "mamca": "Fermented river fish (mắm)", "goixoai": "Green mango and dried fish salad", "laumam": "Mắm hotpot", "gioqua": "Garden gift basket"}, UEN = {"giỏ": "basket", ')
# --- món có mấy ô đổi đồ thì gom chung một khung
rep("h += `<div class=\"nls\"><span>${L135(...N.d)}", "h += `<span>${L135(...N.d)}"); rep("<i>${coK(x)}</i></button>`).join('')}</div>`; } return h; }", "<i>${coK(x)}</i></button>`).join('')}`; } return h ? `<div class=\"nls\">${h}</div>` : ''; }")
io.open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))

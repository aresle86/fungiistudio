# -*- coding: utf-8 -*-
# v195: chế biến "ba cửa", đợt A (anh Ares: "Làm đợt A", 29/12/2026; spec: ke-hoach-che-bien.md mục 4).
# Món nhận theo loại, giá theo đồ nấu, tép bám lục bình, "Làm được mấy món", Chợ với Kho gom theo loại.
import io, sys
src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:110])
    s = s.replace(a, b)
MON = io.open('loai195-mon.js', encoding='utf-8').read(); LUAT = io.open('loai195-luat.js', encoding='utf-8').read()
rep("const BUILD = 'v194'", "const BUILD = 'v195'")
# --- công thức
rep("await LDY(0);\nconst DUONG_PRICE = 5;", "await LDY(0);\n" + MON + "await LDY(0);\nconst DUONG_PRICE = 5;")
rep('"canhchuaca": "Sour soup with snakehead"', '"canhchuaca": "Sour fish soup"'); rep('"chathatlat": "Featherback fish cakes"', '"chathatlat": "Fish cakes"')
rep('"sinhtomangcau": "Soursop smoothie"', '"sinhtomangcau": "Fruit smoothie"'); rep('"rmluoc": "Boiled water spinach"', '"rmluoc": "Boiled greens"')
rep('"Rau muống luộc chấm nước mắm ớt. Nước luộc', '"Rau vườn luộc chấm nước mắm ớt. Nước luộc'); rep('"Boiled water spinach dipped in chili', '"Garden greens, boiled and dipped in chili')
rep('"Cá lóc đồng con câu ở bến, nấu canh chua', '"Cá con câu ở bến, nấu canh chua'); rep('"Snakehead you catch at the pier, cooked sour', '"Fish you catch at the pier, cooked sour')
rep('"Cá rô kho tộ với nước màu', '"Cá đồng kho tộ với nước màu'); rep('"Climbing perch braised in a clay pot', '"Small river fish braised in a clay pot')
# --- luật chọn đồ, thay phần cá nhỏ cũ
a = s.index("const CANHO = () => Object.keys(FISHK)"); b = s.index("/* mua gì cũng thấy: món bay từ nút", a); assert 0 < b - a < 1400; s = s[:a] + LUAT + s[b:]
rep("['canho', 'caro']]) Object.defineProperty(ICON", "['canho', 'caro'], ['cathit', 'rophi'], ['raunau', 'raumuong'], ['traingot', 'mangcau'], ['teptuoi', 'tep']]) Object.defineProperty(ICON")
rep("const phoiName = k => k === 'canho' ? 'cá nhỏ' : ", "const phoiName = k => NHOM[k] ? L135(...NHOM[k].n) : ")
rep("'gatrong', 'canho'].includes(k)", "'gatrong'].includes(k) && !NHOM[k]")
rep("Object.keys(DISH[k].in || {}).some(i => FISHK[i])", "Object.keys(DISH[k].in || {}).some(i => FISHK[i] || (NHOM[i] && NHOM[i].ca))")
rep("if (k === 'canho') return cauOn() && CANHO().some(x => ST.fishLog[x] && ST.fishLog[x].n);", "if (NHOM[k]){ const N = NHOM[k]; return N.ca ? cauOn() && N.l.some(x => ST.fishLog[x] && ST.fishLog[x].n) : N.l.some(x => ordCanMake(x, d + 1)); }")
# --- nong
rep("|| !phoiCan(k)) return; setTimeout(() => bump('nong'), 0); for (const [ik, n] of Object.entries(d.in)) if (ik === 'canho') canhoTake(n); else STORE(ik)[ik] -= n;", ") return; const M = monNL(k, null, nlUu(k)); if (!canIn(M.in)) return; nlXong(k); setTimeout(() => bump('nong'), 0); for (const [ik, n] of Object.entries(M.in)) STORE(ik)[ik] -= n;")
rep("T: fast ? NONG.first : ttTime(k, d.t), fast }; sfx('pick'); buzz(10); gainXP(1); save(); hud();\n    if (!fast && !sunAt", "T: fast ? NONG.first : ttTime(k, d.t), fast }; if (M.b) N.trays[i].q = M.b; sfx('pick'); buzz(10); gainXP(1); save(); hud();\n    if (!fast && !sunAt")
rep("STORE(t.k)[t.k] = (STORE(t.k)[t.k] || 0) + on; N.trays[i] = null; N.done", "STORE(t.k)[t.k] = (STORE(t.k)[t.k] || 0) + on; gbqCong(t.k, on, t.q); N.trays[i] = null; N.done")
rep("UX.pick('nput', SHEET.pick, PHOI, 'Nong')", "UX.pick('nput', SHEET.pick, nlRows(PHOI), 'Nong')")
# --- bếp, hàng chờ, quầy nước
rep("|| B.q.length >= bepQCap() || !bepCan(k)) return; for (const [j, q] of Object.entries(d.in)) STORE(j)[j] -= q; B.q.push(k);", "|| B.q.length >= bepQCap()) return; const M = monNL(k, null, nlUu(k)); if (!canIn(M.in)) return; nlXong(k); for (const [j, q] of Object.entries(M.in)) STORE(j)[j] -= q; B.q.push(k); B.qi = B.qi || []; while (B.qi.length < B.q.length - 1) B.qi.push(0); B.qi.push(M.co ? { in: M.in, b: M.b } : 0);")
rep("m = (B.qm || []).shift(), T2 = ttTime(k, DISH[k].t); B.pots[i] = { k, t: T2, T: T2 }; if (m) B.pots[i].x2 = 1;", "m = (B.qm || []).shift(), n = (B.qi || []).shift(), T2 = ttTime(k, DISH[k].t); B.pots[i] = { k, t: T2, T: T2 }; if (m) B.pots[i].x2 = 1; if (n && n.b) B.pots[i].q = n.b;")
rep("if (!k) return; B.q.splice(i, 1); {", "if (!k) return; B.q.splice(i, 1); const tra = nlTra(k, (B.qi || []).splice(i, 1)[0]); {")
rep("for (const [j, q] of Object.entries(DISH[k].in)) STORE(j)[j] = (STORE(j)[j] || 0) + q; sfx('pick'); toast(L135(`Lấy ", "for (const [j, q] of Object.entries(tra)) STORE(j)[j] = (STORE(j)[j] || 0) + q; sfx('pick'); toast(L135(`Lấy ")
rep("|| i < 0 || !bepCan(k)) return; for (const [j, q] of Object.entries(d.in)) STORE(j)[j] -= q;\n  Q.pots[i] = { k, t: ttTime(k, d.t), T: ttTime(k, d.t) };", "|| i < 0) return; const M = monNL(k, null, nlUu(k)); if (!canIn(M.in)) return; nlXong(k); for (const [j, q] of Object.entries(M.in)) STORE(j)[j] -= q;\n  Q.pots[i] = { k, t: ttTime(k, d.t), T: ttTime(k, d.t) }; if (M.b) Q.pots[i].q = M.b;")
rep("Q.pots[i] = null; bepBank(p.k);", "Q.pots[i] = null; bepBank(p.k, 0, p.q);")
rep("gq = gqSub(k); if (!gq || !canIn(gq.in)) return; } const d = DISH[k]", "gq = gqSub(k); if (!gq) return; } const M = monNL(k, gq && gq.in, nlUu(k)); if (!canIn(M.in)) return; const d = DISH[k]")
rep("|| i < 0 || !(gq || bepCan(k))) return; for (const [j, q] of Object.entries(gq ? gq.in : d.in)) STORE(j)[j] -= q;", "|| i < 0) return; nlXong(k); for (const [j, q] of Object.entries(M.in)) STORE(j)[j] -= q;")
rep("if (gq) B.pots[i].q = gq.b;", "{ const bq = (gq ? gq.b : 0) + M.b; if (bq) B.pots[i].q = bq; }")
rep("if (j === 'khocadong' && !(STORE(j)[j] > 0)) return 0; STORE(j)[j] -= 1; return 1; };", "STORE(j)[j] -= 1; const L = (ST.gbq || {})[j]; if (L){ const c = STORE(j)[j]; if (L.n > c){ L.s -= Math.round(L.s / L.n); L.n--; } L.c = c; if (L.n <= 0) delete ST.gbq[j]; } return 1; };")
rep("UX.pick('bqadd', -1, R,", "UX.pick('bqadd', -1, nlRows(R),"); rep("UX.pick('bpcook', SHEET.pick, R, 'Nồi')", "UX.pick('bpcook', SHEET.pick, nlRows(R), 'Nồi')")
rep("return UX.pick('qncook', SHEET.pick, Object.fromEntries(", "return UX.pick('qncook', SHEET.pick, nlRows(Object.fromEntries("); rep("lv: dLv(k), t: d.t / ST.spd }])), 'Ly'); }", "lv: dLv(k), t: d.t / ST.spd }]))), 'Ly'); }")
rep("coinPop(L135(`+${pay} xu · món giống quý`, `+${pay} coins · rare-crop dish`)", "coinPop(L135(`+${pay} xu · làm bằng đồ ngon`, `+${pay} coins · finer ingredients`)")
rep("L135('Món nấu bằng giống quý', 'Rare-crop dishes')", "L135('Món làm bằng đồ ngon', 'Made with finer ingredients')")
# --- bảng chọn món
rep("chips: inp => Object.entries(inp).map(([k, n]) => { const hv = has(k); return `<span class=\"chip${hv < n ? ' no' : ''}\"><img src=\"${ICON[k]}\" alt=\"\">${Math.min(hv, n)}/${n}</span>`; }).join(''),", "chips: (inp, tn) => Object.entries(inp).map(([k, n]) => { const hv = has(k); return `<span class=\"chip${hv < n ? ' no' : ''}\"><img src=\"${ICON[k]}\" alt=\"\">${NHOM[k] ? phoiName(k) + ' ' : tn && tn[k] ? GD(k).name.toLowerCase() + ' ' : ''}${Math.min(hv, n)}/${n}</span>`; }).join(''),")
rep(": UX.chips(d.in)}</div></div><div class=\"rm\">", ": UX.chips(d.in, d.tn)}</div></div><div class=\"rm\">")
rep("${d.sell}${d.out > 1 ? ' ×' + d.out : ''}</em></div></button>`; }).join('') };", "${d.sell}${d.out > 1 ? ' ×' + d.out : ''}</em></div></button>${d.nl || ''}`; }).join('') };")
rep("else if (a === 'bpcook'){ bepCook(b.dataset.k);", "else if (a === 'nlchon'){ const [m, x] = b.dataset.k.split(':'); SHEET.nl = SHEET.nl || {}; if (SHEET.nl[m] === x) delete SHEET.nl[m]; else SHEET.nl[m] = x; sfx('pop'); renderSheet(); return; }\n  else if (a === 'lamgi'){ LAMK = LAMK === b.dataset.k ? null : b.dataset.k; renderSheet(); return; } else if (a === 'lamdi'){ LAMK = null; lamDi(b.dataset.k); return; }\n  else if (a === 'chonhom'){ ST.khoMo = ST.khoMo || {}; ST.khoMo[b.dataset.k] = b.dataset.o === '1' ? 0 : 1; save(); renderSheet(); return; }\n  else if (a === 'bpcook'){ bepCook(b.dataset.k);")
# --- tép bám lục bình
rep("lucbinh: { lv: lbG ? 2 : 999,", "lucbinh: { lv: lbG || cauOn() ? 2 : 999,")
rep("k === 'lucbinh' && has('lucbinh') >= 10){ ST.odd.acc[k] = 0; continue; }", "k === 'lucbinh' && has('lucbinh') >= 10 && !cauOn()){ ST.odd.acc[k] = 0; continue; }")
rep("(ST.lv || 1) >= oddDefs().lucbinh.lv", "gioOn()", 2)
rep("  floatAt(o.x, .5, o.z, txt, '#F5D27A'); sfx('pop'); buzz(12); gainXP(o.k === 'la'", "  if (o.k === 'lucbinh'){ const n = tepDinh(); if (n){ txt = /^\\+/.test(txt) ? `${txt} · +${n} tép` : `+${n} tép bám rễ lục bình`; try { flyTo(ICON.tep, o.x, .2, o.z); } catch (e) {} sayOnce('tepLB', L135('Rễ lục bình có tép bám nè con. Vớt lục bình giờ nào cũng có tép, khỏi đợi buổi sáng.', 'Shrimp cling to the hyacinth roots, dear. Pull some up any time of day, no need to wait for morning.'), 'vui'); } }\n  floatAt(o.x, .5, o.z, txt, '#F5D27A'); sfx('pop'); buzz(12); gainXP(o.k === 'la'")
# --- gom theo loại
rep("const kNhom = k => FISHK[k] ? 'ca' : ", "const kNhom = k => FISHK[k] ? (k === 'tep' || k === 'tomcang' || k === 'luon' ? 'tomtep' : FISHK[k].tier >= 2 || k === 'lang' ? 'caquy' : FISHK[k].sz === 's' ? 'canho' : 'cathit') : ")
rep("const KLU = [['rau', 'Rau'], ['trai', 'Trái'], ['ca', 'Cá'], ['khac', 'Trứng và thứ khác']]", "const KLU = [['rau', 'Rau'], ['trai', 'Trái'], ['canho', 'Cá nhỏ'], ['cathit', 'Cá thịt'], ['caquy', 'Cá quý'], ['tomtep', 'Tôm, tép, lươn'], ['khac', 'Trứng và thứ khác']]")
rep("if (!cup){ h += de(", "if (cup === 2){ const mk = 'c_' + g, M = ST.khoMo || {}, on = mk in M ? !!M[mk] : L.length <= 8; h += `<button class=\"khnh cho${on ? '' : ' cup'}\" data-a=\"chonhom\" data-k=\"${mk}\" data-o=\"${on ? 1 : 0}\" aria-expanded=\"${on}\"><span>${ten} · ${P.reduce((a, [, n]) => a + n, 0)}</span><i>${on ? '' : P.slice(0, 4).map(([k]) => `<img src=\"${ICON[k]}\" alt=\"\">`).join('')}</i></button>` + (on ? P.map(row).join('') : ''); continue; }   /* Chợ: kho nhiều món thì gom theo loại, chạm mới bung */\n    if (!cup){ h += de(")
rep("h += kNhomHTML(con, kNhom, KLU, srow, 0, kSub); }", "h += kNhomHTML(con, kNhom, KLU, srow, 2); }")
rep("h += '<div class=\"sub\">Gác bếp</div>' + kNhomHTML(gbi, gNhom, KGB, ([k, n]) => {", "h += '<div class=\"sub\">Gác bếp</div>' + kNhomHTML(gbi, gNhom, KGB, ([k, n]) => { const them = gbqGia(k, n);")
rep("+ pr + ' xu/' + c.unit)}</div><button class=\"btn s1\"", "+ pr + ' xu/' + c.unit)}${them ? `<span class=\"mkh\"><em class=\"mkt\">${L135(`Làm bằng đồ ngon · cộng ${them} xu`, `Finer ingredients · ${them} extra coins`)}</em></span>` : ''}${lamNut(k, 'a')}</div><button class=\"btn s1\"")
rep("Bán hết<small>+${sellValue(k, n)} xu</small></button></div>`; }, 0, kSub);", "Bán hết<small>+${sellValue(k, n) + them} xu</small></button></div>` + lamBang(k, 'a'); }, 2);")
rep("${pr > c.sell * MK.floor ? `còn ${left} ${c.unit} nữa thì hạ giá` : 'giá thấp nhất hôm nay'}</span></div>", "${pr > c.sell * MK.floor ? (left <= 5 ? `còn ${left} ${c.unit} nữa thì hạ giá` : '') : 'giá thấp nhất hôm nay'}</span>${lamNut(k, 'a')}</div>")
rep("Bán hết<small>+${sellValue(k, n)} xu</small></button></div>`; };\n      const gap", "Bán hết<small>+${sellValue(k, n)} xu</small></button></div>` + lamBang(k, 'a'); };\n      const gap")
# --- tên nhóm bản tiếng Anh
rep("if (cup === 2){ const mk = 'c_' + g,", "const tn = EN && KEN[g] || ten; if (cup === 2){ const mk = 'c_' + g,"); rep("<span>${ten} · ${P.reduce", "<span>${tn} · ${P.reduce"); rep("h += de(`${ten} · ${P.length}`)", "h += de(`${tn} · ${P.length}`)"); rep("aria-expanded=\"${on}\"><span>${ten}</span><i>${P.length}</i>", "aria-expanded=\"${on}\"><span>${tn}</span><i>${P.length}</i>")
rep("function kNhomHTML(L, nhom,", "const KEN = { rau: 'Vegetables', trai: 'Fruit', canho: 'Small fish', cathit: 'Big fish', caquy: 'Prized fish', tomtep: 'Prawns, shrimp and eel', khac: 'Eggs and more', gkho: 'Dried and pickled', gmon: 'Cooked dishes', gkhac: 'Other things' };\nfunction kNhomHTML(L, nhom,")
rep('<div class="sub">Cần gấp · ${gap.length}</div>', "<div class=\"sub\">${L135('Cần gấp', 'Wanted now')} · ${gap.length}</div>")
rep("h += '<div class=\"sub\">Gác bếp</div>' + kNhomHTML(gbi", "h += `<div class=\"sub\">${L135('Gác bếp', 'Kitchen loft')}</div>` + kNhomHTML(gbi")
rep("if (FEN[k]) FISHK[k].name = FEN[k]; }", "if (FEN[k]){ FISHK[k].name = FEN[k]; if (EXTRA[k]) EXTRA[k].name = FEN[k]; } }")
# --- Sổ, trang Kho
rep("<span class=\"n\">${kTen(k)}</span><span class=\"q\">${n}</span></div>`, 1) : '<div class=\"bkhn\">Kho trống", "<span class=\"n\">${kTen(k)}${lamNut(k, 'b')}</span><span class=\"q\">${n}</span></div>` + lamBang(k, 'b'), 1) : '<div class=\"bkhn\">Kho trống")
rep("<span class=\"n\">${kTen(k)}</span><span class=\"q\" style=\"color:#9A6E12\">${n}</span></div>`, 1);", "<span class=\"n\">${kTen(k)}${lamNut(k, 'b')}</span><span class=\"q\" style=\"color:#9A6E12\">${n}</span></div>` + lamBang(k, 'b'), 1);")
rep("else if (a === 'khonhom'){", "else if (a === 'lamgi'){ LAMK = LAMK === k ? null : k; BOOK.keep = true; } else if (a === 'lamdi'){ LAMK = null; closeBook(); lamDi(k); return; }\n  else if (a === 'khonhom'){")
# --- kiểu dáng
rep(".krow img{width:52px;height:52px}", """.khnh.cho{margin-top:12px;min-height:52px}.khnh.cho>i img{width:30px;height:30px;margin-left:-4px}
.lam{appearance:none;border:0;background:none;display:flex;align-items:center;gap:4px;min-height:44px;margin:-8px 0 -8px;padding:0;font:700 14px var(--f-body);color:#4F7D44;text-align:left;cursor:pointer}.lam::after{content:"\\25B8"}.lam.on::after{content:"\\25BE"}
.lamb{display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:12px 8px;margin:-2px 0 4px;background:#F1E6D2;border-radius:0 0 16px 16px}
.lamc{appearance:none;border:0;display:flex;align-items:center;gap:8px;min-height:52px;padding:4px 8px;border-radius:10px;background:#FFFBF2;box-shadow:0 2px 0 #E3D2AE;text-align:left;cursor:pointer;color:#4A2F1E;min-width:0}.lamc img{width:36px;height:36px;flex:none}.lamc span{min-width:0}.lamc b{display:block;font:400 14px var(--f-game);line-height:1.2}.lamc small{display:block;font:600 12px var(--f-body);color:#8A5D3B;line-height:1.25}.lamc.du{box-shadow:inset 0 0 0 2px #86B06A,0 2px 0 #E3D2AE}.lamc.du small{color:#4F7D44}
.nls{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:-16px 8px 12px;padding:16px 8px 8px;background:#F1E6D2;border-radius:0 0 16px 16px}.rpk:has(+.nls){position:relative;z-index:1}.nls>span{font:700 13px var(--f-body);color:#6B4529;flex:0 0 100%}
.nlc{appearance:none;border:0;position:relative;width:48px;height:48px;padding:4px;border-radius:10px;background:#FFFBF2;box-shadow:0 2px 0 #E3D2AE;cursor:pointer}.nlc img{width:40px;height:40px;display:block}.nlc i{position:absolute;right:-4px;bottom:-4px;min-width:18px;padding:0 4px;box-sizing:border-box;border-radius:10px;background:#6B4529;color:#FFFBF2;font:700 12px/18px var(--f-body);text-align:center}.nlc.q{background:#FBE7B2}.nlc.on{box-shadow:inset 0 0 0 3px #7CB04A}
.rpk.nhay{animation:rpkn 1.2s ease 2}@keyframes rpkn{50%{box-shadow:inset 0 0 0 3px #7CB04A,0 3px 0 #E3D2AE}}@media (prefers-reduced-motion:reduce){.rpk.nhay{animation:none;box-shadow:inset 0 0 0 3px #7CB04A}}
.krow img{width:52px;height:52px}""")
io.open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))

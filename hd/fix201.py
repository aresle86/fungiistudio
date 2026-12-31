# -*- coding: utf-8 -*-
# v201: chợ, kho, bếp gọn lại (anh Ares duyệt 31/12/2026: "Duyệt hết", hình hinh201/3-cho-kho-bep.png). Không đổi giá, không đổi sức chứa.
import io, sys, json, os
src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()
doc = lambda f: io.open(f, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:110])
    s = s.replace(a, b)
rep("const BUILD = 'v200'", "const BUILD = 'v201'")
# --- tờ: thanh đáy vẽ sau mỗi lần dựng tờ
rep("function renderSheet(){ if (!SHEET) return; const { kind, arg } = SHEET; let h = '';", "function renderSheet(){ renderSheet0(); k2Bar(); }\nfunction renderSheet0(){ if (!SHEET) return; const { kind, arg } = SHEET; let h = '';")
# --- tờ Kho cũ (không còn đường mở) thành tờ Dọn kho
a = s.index("  if (kind === 'kho'){ shT.textContent = 'Kho';"); b = s.index("  if (kind === 'cho'){ shT.textContent = 'Chợ';")
s = s[:a] + "  if (kind === 'kho'){ shT.textContent = L135('Dọn kho', 'Clear space'); h += k2DonHTML(); }\n" + s[b:]
# --- chợ
rep("['ban', 'Bán', items.length], ['mua', 'Mua', 0]", "['ban', 'Bán', (ST.lv || 1) <= 2 ? items.length : 0], ['mua', 'Mua', 0]")
rep("    if (SHEET.tab === 'ban'){ h += '<div class=\"sub\" style=\"display:none\">Bán</div>';", "    if (SHEET.tab === 'ban' && (ST.lv || 1) > 2) h += k2Cho();\n    else if (SHEET.tab === 'ban'){ h += '<div class=\"sub\" style=\"display:none\">Bán</div>';   /* cấp 1, 2: danh sách bán cũ, ít món nên để thẳng nút */")
rep("h += tetShopHTML(); h += LUROW;", "h += tetShopHTML() + khoHTML('a');")
a = s.index("    const LUROW = `"); b = s.index("\n", a); s = s[:a] + s[b + 1:]
rep("shB.addEventListener('click', e => { const b = e.target.closest('[data-a]'); if (!b || b.disabled) return; const a = b.dataset.a, id = SHEET && SHEET.arg;", "shB.addEventListener('click', e => { const b = e.target.closest('[data-a]'); if (!b || b.disabled) return; const a = b.dataset.a, id = SHEET && SHEET.arg; if (a === 'k2lm'){ SHEET.locm = b.dataset.k; renderSheet(); return; } if (/^k2/.test(a) && k2Tap(a, b)) return;")
rep("else if (a === 'ctab'){ SHEET.tab = b.dataset.k;", "else if (a === 'ctab'){ SHEET.tab = b.dataset.k; SHEET.ban = null;")
# --- trang Kho trong sổ
rep("let h = hdr('kho') + '<div style=\"margin-top:12px\">' + khoHTML('b');", "let h = hdr('kho') + '<div style=\"margin-top:12px\">' + k2Kho();")
a = s.index("  h += items.length ? kNhomHTML(items, kNhom, KLU, ([k, n]) => `<div class=\"krow\">"); b = s.index("  const seeds = Object.entries(ST.seeds)", a); s = s[:a] + s[b:]
a = s.index("  const gbi = Object.entries(ST.gb || {}).filter(([k, n]) => n > 0 && !HIEN[k]); if (gbi.length) h += kDe("); b = s.index("  const hie = Object.entries", a); s = s[:a] + s[b:]
rep("function pgKho(full = true){ const items = Object.entries(ST.inv).filter(([k, n]) => n > 0); let h", "function pgKho(full = true){ let h")
rep("Đem ra chợ</button></div><div class=\"bkhn\" style=\"font-size:17px;color:#8A5D3B\">Mỗi lu chứa thêm ${LU_CAP} món tươi. Mỗi kệ tre chứa thêm 10 tới 15 món khô, món nấu. Kho nào đầy thì món đó không cất được nữa.</div>` + (head ?", "Đem ra chợ</button></div>` + (!head ? '' : `<div class=\"bkhn\" style=\"font-size:17px;color:#8A5D3B\">Mỗi lu chứa thêm ${LU_CAP} món tươi. Mỗi kệ tre chứa thêm 10 tới 15 món khô, món nấu. Kho nào đầy thì món đó không cất được nữa.</div>`) + (head ?")
rep("  else if (a === 'quest'){ doQuest(+k); }", "  else if (a === 'k2noi'){ BOOK.noi = BOOK.noi === k ? null : k; BOOK.keep = true; } else if (a === 'k2loc'){ BOOK.loc = k; BOOK.o = null; BOOK.keep = true; } else if (a === 'k2o'){ BOOK.o = BOOK.o === k ? null : k; BOOK.keep = true; }\n  else if (a === 'k2don'){ closeBook(); openSheet('kho'); return; } else if (a === 'k2ban'){ closeBook(); openSheet('cho'); SHEET.tab = 'ban'; SHEET.loc = 'all'; SHEET.ban = { k }; LAMK = null; renderSheet(); return; }\n  else if (a === 'quest'){ doQuest(+k); }")
rep('data-b="cho">Đem ra chợ</button></div>`', 'data-b="cho">Đem ra chợ</button>${!k2Goi() && k2Du().length ? `<button class="btn" data-b="k2don">${L135(\'Dọn kho\', \'Clear space\')}</button>` : \'\'}</div>`')
# --- báo kho đầy có nút
rep("function toast(txt, kind){ if (EN &&", "function toast(txt, kind){ try { if (K2DAY.test(txt)){ K2T = 0; return k2Bao(txt); } } catch (e) {} if (EN &&")
rep("function say(txt, mood = 'vui', o = {}){ if (EN &&", "function say(txt, mood = 'vui', o = {}){ try { if (K2DAY.test(txt)) k2Bao(txt); } catch (e) {} if (EN &&")
rep("KFASK = true; floatAt(PV[id].cx, CROPS[p.crop].h * .6 + .3, PV[id].cz, 'Kho đầy!', '#F08A6E');", "KFASK = true; k2Bao('Kho đầy rồi'); floatAt(PV[id].cx, CROPS[p.crop].h * .6 + .3, PV[id].cz, 'Kho đầy!', '#F08A6E');")
# --- danh sách món để chọn
rep("  pick: (aPut, i, R, label) => `<button class=\"back\" data-a=\"pickback\">‹ Quay lại</button>` + UX.title(i < 0 ? label : `Chọn món cho ${label.toLowerCase()} ${i + 1}`) + Object.keys(R)", "  pick: (aPut, i, R, label) => { const V = k2Pick(R, Object.keys(R)")
rep("(canIn(R[b].in) ? 1 : 0) - (canIn(R[a].in) ? 1 : 0)).map(k => { const d = R[k], lk =", "(canIn(R[b].in) ? 1 : 0) - (canIn(R[a].in) ? 1 : 0))); return `<button class=\"back\" data-a=\"pickback\">‹ Quay lại</button>` + UX.title(i < 0 ? label : `Chọn món cho ${label.toLowerCase()} ${i + 1}`) + V.h + V.L.map(k => { const d = R[k], lk =")
rep("` : UX.chips(d.in, d.tn)}</div></div><div class=\"rm\">${fmtT(ttTime(d.k0 || k, d.t))}", "` : k2NL(d.in, d.tn)}</div></div><div class=\"rm\">${fmtT(ttTime(d.k0 || k, d.t))}")
rep("</em></div></button>${d.nl || ''}`; }).join('') };", "</em></div></button>${d.nl || ''}`; }).join(''); } };")
rep("  SHEET.pick = i; renderSheet(); requestAnimationFrame(() => { const e = shB.querySelector(`.rpk[data-k=\"${r}\"]`);", "  SHEET.pick = i; SHEET.locm = 'all'; renderSheet(); requestAnimationFrame(() => { const e = shB.querySelector(`.rpk[data-k=\"${r}\"]`);")
rep("goibuoi: { name: 'Gỏi bưởi tôm'", "goibuoi: { name: 'Gỏi bưởi tép'")   # nguyên liệu là tép, gọi đúng tên
# --- hình thức, luật
rep(".hkab{", doc('mon201-kho.css') + ".hkab{")
m = "\nawait LDY(91);\n/* ---------- loop ---------- */"
rep(m, "\n" + doc('mon201-kho.js') + m[1:])
io.open(dst, 'w', encoding='utf-8').write(s)

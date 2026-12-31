# -*- coding: utf-8 -*-
# v200: nhà ba gian, tiêu xu đợt 3 (anh Ares duyệt hình 31/12/2026: "Duyệt, gắn vô game"). Giá ba chặng và số tiếng còn chờ anh chốt.
import io, sys, json, os
src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()
doc = lambda f: io.open(f, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:110])
    s = s.replace(a, b)
rep("const BUILD = 'v199'", "const BUILD = 'v200'")
# --- nhà cũ, bếp cũ, đống củi tách khỏi phần gộp cố định
rep("house(); const BEPW = bepHut(5.15, .05)", "const NHA0 = DYN(house()), BEPW = bepHut(5.15, .05)")
rep("function bepHut(x, z){ const g = G(x, 0, z, 0);", "function bepHut(x, z){ const g = DYN(G(x, 0, z, 0));")
rep("return { x, z, smoke, hit }; }", "return { x, z, smoke, hit, g }; }")
rep("firewood(4.05, -.35, Math.PI / 2);", "{ const pr = ROOT; ROOT = NHA0; firewood(1.65, -.7, Math.PI / 2); ROOT = pr; }")
# --- khung hình vách hông, bong bóng nồi theo nhà mới
rep("YR.frame.position.set(YR.at[0], p ? .84 : YR.at[1], p ? -.3 : YR.at[2]);", "const m3 = NBGV && NBGV.st > 1; YR.frame.position.set(YR.at[0], p ? (m3 ? .87 : .84) : YR.at[1], p ? (m3 ? .85 : -.3) : YR.at[2]);")
rep("const g = DYN(G(HKA[0], HKA[1], HKA[2], Math.PI / 2));", "const g = DYN(G(HKA[0], NBGV && NBGV.st > 1 && YR.frame && YR.frame.visible ? .53 : HKA[1], HKA[2], Math.PI / 2));")
rep("BEPV.b.position.set(BEPW.x - .12, 1.45 +", "BEPV.b.position.set(BEPW.x - .12, (NBGV && NBGV.st > 2 ? 2.05 : 1.45) +")
# --- bảng, chạm, vòng vẽ, bạn ghé phụ
rep("if (kind === 'con'){ shT", "if (kind === 'nbg'){ shT.textContent = L135('Nhà mình', 'Our house'); h += nbgHTML(); }\n  if (kind === 'con'){ shT")
rep("else if (a === 'conmua'){ conMua(conTiep()); return; }", "else if (a === 'conmua'){ conMua(conTiep()); return; } else if (a === 'nbgxay'){ nbgXay(); return; }")
rep("  if (!SUA && conHit(OX, OY)){ conMo(); return; }", "  if (!SUA && nbgBub(OX, OY)){ nbgMo(); return; }\n  if (!SUA && conHit(OX, OY)){ conMo(); return; }")
rep("bepTakeAll(); openSheet('bep'); return; } }", "bepTakeAll(); openSheet('bep'); return; }\n  if (!SUA && !g.id && !g.gk && nbgHit(OX, OY)){ nbgMo(); return; } }")
rep("tk('con', () => conTick(t));", "tk('con', () => conTick(t)); tk('nbg', () => nbgTick(t));")
rep("if (ST.kia && ST.kia.b && KIA.st[ST.kia.n])", "if (ST.nbg && ST.nbg.b) ST.nbg.b.help = (ST.nbg.b.help || 0) + Object.keys(by).length; if (ST.kia && ST.kia.b && KIA.st[ST.kia.n])")
# --- lên cấp
rep("(LVFEAT[26] = LVFEAT[26] || []).unshift(['con', 'Cồn nổi']);", "(LVFEAT[26] = LVFEAT[26] || []).unshift(['con', 'Cồn nổi']); (LVFEAT[27] = LVFEAT[27] || []).unshift(['nbg', 'Nhà ba gian']);")
rep("'Cồn nổi': () => conGo(),", "'Cồn nổi': () => conGo(), 'Nhà ba gian': () => { nbgGo(); setTimeout(nbgMo, 900); },")
rep("const SMHE = { ", "const SMHE = { 'Nhà ba gian': ['Bác thợ mộc trong xóm cứ hỏi chừng nào nhà mình cất lại.', 'The village carpenter keeps asking when we will rebuild the house.'],\n  ")
# --- hình
rep(".hkab{", ".nbgi{border-radius:16px;overflow:hidden;background:linear-gradient(#DCEBC4,#A9C77E);margin-bottom:12px}.nbgi img{display:block;width:100%;height:auto;aspect-ratio:16/10;object-fit:contain}\n.hkab{")
A = json.load(open('anh200.json')) if os.path.exists('anh200.json') else {'a': ['', '', ''], 'i': ''}
m = "\nawait LDY(91);\n/* ---------- loop ---------- */"
rep(m, "\n" + doc('mon200-hinh.js').replace("CHỜ anh Ares duyệt hình.", "Anh Ares duyệt hình 31/12/2026.") + "const NBGA = " + json.dumps(A['a']) + "; UIC.nbg = " + json.dumps(A['i']) + ";\n" + doc('mon200-luat.js') + m[1:])
EN = {'Nhà ba gian': 'Three-bay house', 'Nhà mình': 'Our house'}
rep("try { Object.assign(UIEN, {\"Ra cồn\"", "try { Object.assign(UIEN, " + json.dumps(EN, ensure_ascii=False) + "); Object.assign(UIEN, {\"Ra cồn\"")
io.open(dst, 'w', encoding='utf-8').write(s)

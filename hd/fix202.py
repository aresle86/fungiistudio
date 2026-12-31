# -*- coding: utf-8 -*-
# v202: năm gia vị đúng tên món, luống gia vị sau hè (anh Ares duyệt hình và số 31/12/2026: "Duyệt gia vị").
import io, sys, json
src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()
doc = lambda f: io.open(f, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:110])
    s = s.replace(a, b)
rep("const BUILD = 'v201'", "const BUILD = 'v202'")
# --- năm thứ, món dùng nó
rep("lucbinh: { name: 'Lục bình', sell: 1, unit: 'bó', nosell: true } };", "lucbinh: { name: 'Lục bình', sell: 1, unit: 'bó', nosell: true },\n  gung: { name: 'Gừng', sell: 2, unit: 'củ', nosell: true }, nghe: { name: 'Nghệ', sell: 2, unit: 'củ', nosell: true }, lanhau: { name: 'Lá nhàu', sell: 2, unit: 'nắm', nosell: true }, toi: { name: 'Tỏi', sell: 2, unit: 'củ', nosell: true }, xidau: { name: 'Xì dầu', sell: 4, unit: 'chai', nosell: true } };\nconst GVK = { gung: 'catrekho', nghe: 'langnuong', lanhau: 'luonum', toi: 'daurongxao', xidau: 'bonghap' };   /* gia vị -> món dùng nó, món mở cấp nào thì gia vị có từ cấp đó */")
rep("Gừng, nghệ, lá nhàu, xì dầu Ngoại có sẵn trong bếp, không thành món đồ trong kho", "v202: gừng, nghệ, lá nhàu hái sau hè, xì dầu mua ở chợ")
rep("in: { catre: 1, hanh: 2, ot: 1, duong: 1, cui: 1 }", "in: { catre: 1, gung: 1, hanh: 2, ot: 1, duong: 1, cui: 1 }")
rep("in: { luon: 1, dua: 1, ot: 1, cui: 1 }", "in: { luon: 1, lanhau: 1, dua: 1, ot: 1, cui: 1 }")
rep("in: { lang: 1, khe: 2, ot: 1, cui: 1 }", "in: { lang: 1, nghe: 1, khe: 2, ot: 1, cui: 1 }")
rep("sell: 320, unit: 'dĩa', lv: 17, in: { bongtuong: 1, hanh: 3, ot: 1, cui: 1 }", "sell: 330, unit: 'dĩa', lv: 17, in: { bongtuong: 1, xidau: 1, hanh: 3, ot: 1, cui: 1 }")
rep("daurongxao: [18, 110, { daurong: 4, cui: 1 }]", "daurongxao: [18, 115, { daurong: 4, toi: 1, cui: 1 }]")
rep("lót lá nhàu hái ngoài mé rạch", "lót lá nhàu hái sau hè", 2)
rep("over noni leaves picked by the creek", "over noni leaves picked behind the house")
rep("rưới xì dầu, rải hành gừng lên lưng", "rưới xì dầu, rải hành lên lưng", 2)
rep("and scatter ginger and scallions on top", "and scatter scallions on top")
# --- cất trên gác bếp, không tốn chỗ
rep("HIEN = { lucbinh: 1, lucbinhkho: 1, gio: 1, cui: 1, muoi: 1, duong: 1 }", "HIEN = { lucbinh: 1, lucbinhkho: 1, gio: 1, cui: 1, muoi: 1, duong: 1, gung: 1, nghe: 1, lanhau: 1, toi: 1, xidau: 1 }")
rep("k === 'duong' || k === 'lucbinh') ? (ST.gb", "k === 'duong' || k === 'lucbinh' || GVK[k]) ? (ST.gb")
rep("i === 'duong' || i === 'rom' || ordCanMake(i, d + 1)", "i === 'duong' || i === 'rom' || GVK[i] || ordCanMake(i, d + 1)")
# --- hình nhỏ: chụp cùng lò với hình món
rep("  const O = IC119(T, add); for (const k in O){", "  const O = { ...IC119(T, add), ...GVIC(T, add) }; for (const k in O){")
H = doc('mon202-hinh.js').replace("CHỜ anh Ares duyệt hình.", "Anh Ares duyệt 31/12/2026.")
rep("{ const ri = ICR(); ri.setPixelRatio(1); ri.setSize(160, 160); ri.setClearColor(0, 0); const MC = {},", H + "{ const ri = ICR(); ri.setPixelRatio(1); ri.setSize(160, 160); ri.setClearColor(0, 0); const MC = {},")
# --- chợ, bếp, chạm luống
rep("    h += `<div class=\"srow\"><div class=\"sic\"><img src=\"${ICON.rom}\"", "    h += gvCho(); h += `<div class=\"srow\"><div class=\"sic\"><img src=\"${ICON.rom}\"")
rep("else if (a === 'conmua'){", "else if (a === 'gvhai'){ gvHai(); renderSheet(); return; } else if (a === 'gvmua'){ gvMua(b.dataset.k, +b.dataset.n, b); renderSheet(); return; } else if (a === 'conmua'){")
rep("  { const G = Object.entries(ST.gbq || {}).filter(([, L]) => L.n > 0), n =", "  if (gvChin()) h += gvTheHai();\n  { const G = Object.entries(ST.gbq || {}).filter(([, L]) => L.n > 0), n =")
rep("  if (!SUA && conHit(OX, OY)){ conMo(); return; }", "  if (!SUA && gvBub(OX, OY)){ gvTap(); return; }\n  if (!SUA && conHit(OX, OY)){ conMo(); return; }")
rep("  if (!SUA && !g.id && !g.gk && nbgHit(OX, OY)){ nbgMo(); return; } }", "  if (!SUA && !g.id && !g.gk && gvHit(OX, OY)){ gvTap(); return; }\n  if (!SUA && !g.id && !g.gk && nbgHit(OX, OY)){ nbgMo(); return; } }")
rep("tk('nbg', () => nbgTick(t));", "tk('nbg', () => nbgTick(t)); tk('gv', () => gvTick(t));")
rep("function k2Pick(R, L){ if (L.length < 7)", "function k2Pick0(R, L){ if (L.length < 7)")
rep("function plotHit(cx, cy){ const r0 = plotHit0(cx, cy); return r0", "function plotHit(cx, cy){ const r0 = plotHit0(cx, cy); if (r0 && !PBH && gvHit(cx, cy)) return null; return r0")   # luống nằm trong vùng chạm rộng của gốc ổi
rep(".hkab{", ".vcard.gvt{grid-template-columns:48px minmax(0,1fr) auto}.vcard.gvt img{width:48px;height:48px}.vcard.gvt .btn{grid-column:auto}\n.hkab{")
# --- lên cấp
rep("(LVFEAT[27] = LVFEAT[27] || []).unshift(['nbg', 'Nhà ba gian']);", "(LVFEAT[27] = LVFEAT[27] || []).unshift(['nbg', 'Nhà ba gian']); (LVFEAT[11] = LVFEAT[11] || []).push(['gung', 'Luống gia vị sau hè']);")
rep("'Nhà ba gian': () => { nbgGo();", "'Luống gia vị sau hè': at(GV.at[0], GV.at[1]), 'Nhà ba gian': () => { nbgGo();")
# --- tiếng Anh
EN = {'Gừng': 'Ginger', 'Nghệ': 'Turmeric', 'Lá nhàu': 'Noni leaves', 'Tỏi': 'Garlic', 'Xì dầu': 'Soy sauce', 'Luống gia vị sau hè': 'Backyard spice bed', 'gừng': 'ginger', 'nghệ': 'turmeric', 'lá nhàu': 'noni leaves', 'tỏi': 'garlic', 'xì dầu': 'soy sauce'}
rep("try { Object.assign(UIEN, {\"Nhà ba gian\"", "try { Object.assign(UIEN, " + json.dumps(EN, ensure_ascii=False) + "); Object.assign(UIEN, {\"Nhà ba gian\"")
rep('"khocadua": "Dried yellowtail catfish"}', '"khocadua": "Dried yellowtail catfish", "gung": "Ginger", "nghe": "Turmeric", "lanhau": "Noni leaves", "toi": "Garlic", "xidau": "Soy sauce"}')
m = "\nawait LDY(91);\n/* ---------- loop ---------- */"
rep(m, "\n" + doc('mon202-luat.js') + m[1:])
io.open(dst, 'w', encoding='utf-8').write(s)

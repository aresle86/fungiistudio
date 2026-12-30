# -*- coding: utf-8 -*-
# v199: cồn nổi trước nhà, tiêu xu đợt 2 (anh Ares duyệt hình 30/12/2026: "Duyệt, gắn vô game"). Giá sáu khoảnh còn chờ anh chốt.
import io, sys, json
src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()
doc = lambda f: io.open(f, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:110])
    s = s.replace(a, b)
rep("const BUILD = 'v198'", "const BUILD = 'v199'")
# --- ô đất của cồn
rep("const PL = Object.fromEntries(PLOTS.map(p => [p.id, p]));\n", "const PL = Object.fromEntries(PLOTS.map(p => [p.id, p]));\n" + doc('mon199-dat.js'))
rep("function landSt(id){ const P = PL[id]; if (P && P.co)", "function landSt(id){ const P = PL[id]; if (P && P.con) return (ST.con || []).includes(P.kh) ? 'own' : 'co'; if (P && P.co)")
rep("kia: [BKR, 'R', 12], ...Object", "kia: [BKR, 'R', 12], con: [CONG, 'E', 24], ...Object")
rep("return ids.every(q => PL[q]) ? ids : null; }\nfunction block4", "return ids.every(q => PL[q] && PL[q].kh === P.kh) ? ids : null; }\nfunction block4")
rep("function refreshPlot(id){ const s0", "function refreshPlot(id){ if (PL[id] && PL[id].con) return; const s0")
rep("await LDY(0);\nconst TEXC = {};", "for (const P of CONP) PV[P.id] = { root: new T.Group(), crop: new T.Group(), key: null, want: null, bub: {}, bubY: .3, cx: (P.b[0] + P.b[2]) / 2, cz: (P.b[1] + P.b[3]) / 2 };\nawait LDY(0);\nconst TEXC = {};")
# --- sắp vườn
rep("function sapWhy(id, it){ const P = PL[id]; if (!P || !P.bai) return '';", "function sapWhy(id, it){ const P = PL[id]; if (!P || !P.bai) return ''; if (P.con && !landOwn(id)) return L135('Khoảnh này chưa bồi đất', 'This plot has no land yet'); if (P.con && it && it.t !== 'dc') return L135('Đất cồn chỉ để bày đồ kiểng', 'The islet is for decorations only');")
rep("bd = .2; for (const P of PLOTS){ if (!P.bai || hidP(P)) continue; const [u0, v0, u1, v1] = P.b, d", "bd = .2; for (const P of conPL()){ if (!P.bai || hidP(P)) continue; const [u0, v0, u1, v1] = P.b, d")
rep("const any = PLOTS.some(P => P.bai", "const any = conPL().some(P => P.bai")
rep("const cells = PLOTS.filter(P => P.bai && !hidP(P) && (landOwn(P.id) || P.co)), coBuyCells = DRAG || DROP ? [] : cells.filter(P => P.co && !landOwn(P.id));", "const cells = conPL().filter(P => P.bai && !hidP(P) && (landOwn(P.id) || P.co)), coBuyCells = DRAG || DROP ? [] : cells.filter(P => P.co && !landOwn(P.id) && (!P.con || P.dau));")
rep("if (DRAG.fit && DRAG.fit.includes(P.id)) continue; const ok", "if (DRAG.fit && DRAG.fit.includes(P.id) || P.con && !landOwn(P.id)) continue; const ok")
rep("""'cobuy'}" points="${sapPoly(P.b)}"/>`;""", """'cobuy'}" points="${sapPoly(conB(P))}"/>`;""")
rep("if (!fr && !sn && !cb) continue; let b", "if (!fr && !sn && !cb || cb && P.con && !P.dau) continue; let b")
rep("const sapMid = P => sapPj((P.b[0] + P.b[2]) / 2, (P.b[1] + P.b[3]) / 2);", "const sapMid = P => { const b = conB(P); return sapPj((b[0] + b[2]) / 2, (b[1] + b[3]) / 2); };")
rep("if (id && PL[id].co && !landOwn(id)) return sapPick(id);", "if (id && PL[id].co && !landOwn(id)) return sapPick(PL[id].con ? CONP.find(P => P.dau && P.kh === PL[id].kh).id : id);")
rep("""alt="">Mua đất · ${coCost()} xu</button>`""", """alt="">${PL[SAPSEL].con ? L135(`Bồi khoảnh này · ${hkXu(conGia())} xu`, `Add this plot · ${hkXu(conGia())} coins`) : `Mua đất · ${coCost()} xu`}</button>`""")
rep("function coBuy(id){ const P = PL[id]; if (!P", "function coBuy(id){ const P = PL[id]; if (P && P.con) return conMua(P.kh); if (!P")
rep("sapTrayDraw(); try { camTo(new T.Vector3(BAIC.x + .4, .3, BAIC.z + .6)", "sapTrayDraw(); try { if (!conAt()) camTo(new T.Vector3(BAIC.x + .4, .3, BAIC.z + .6)")
rep('<b>Đang sắp vườn</b>', '<b>Đang sắp vườn</b><button class="btn" id="sapCon" hidden>Ra cồn</button>')
rep("#sapBar .btn{min-height:40px;margin:0;padding:4px 16px}", "#sapBar .btn{min-height:40px;margin:0;padding:4px 16px}@media (max-width:420px){#sapBar{gap:8px}#sapBar .ic{display:none}#sapBar .btn{padding:4px 12px}}@media (max-width:340px){#sapBar b{font-size:14px}#sapBar .btn{padding:4px 8px}}")
rep("function sapBag(){ const L = [], B = []; for (const k of OBJK){", "function sapBag(){ const L = [], B = []; if (conAt()){ for (const k in (ST.dc.bag || {})) if (ST.dc.bag[k] > 0 && DCK[k]) L.push({ t: 'dc', k, n: ST.dc.bag[k] }); return L; } for (const k of OBJK){")
# --- nút Ra cồn
rep('<span class="tg">Sắp vườn</span></button><div class="card vbar', '<span class="tg">Sắp vườn</span></button><button class="bt ctr" id="bCon" aria-label="Ra cồn" hidden><img id="icCon" alt=""><span class="tg">Ra cồn</span></button><div class="card vbar')
rep("#bSua{right:max(16px,env(safe-area-inset-right,0px));width:72px;bottom:auto!important}", "#bSua,#bCon{right:max(16px,env(safe-area-inset-right,0px));width:72px;bottom:auto!important}")
rep("body.sap #bCtr,body.sap #bSua,", "body.sap #bCtr,body.sap #bSua,body.sap #bCon,")
rep("body.ringov #bCtr,body.ringov #bSua{", "body.ringov #bCtr,body.ringov #bSua,body.ringov #bCon{")
rep("body.sheeton #bCtr,body.sheeton #bSua{", "body.sheeton #bCtr,body.sheeton #bSua,body.sheeton #bCon{")
rep("for (const q of ['#bCtr', '#bSua'])", "for (const q of ['#bCtr', '#bSua', '#bCon'])")
# --- bảng, chạm
rep("if (kind === 'kia'){ shT", "if (kind === 'con'){ shT.textContent = L135('Cồn nổi', 'River islet'); h += conHTML(); }\n  if (kind === 'kia'){ shT")
rep("else if (a === 'kiabuild'){ kiaBuild(); return; }", "else if (a === 'kiabuild'){ kiaBuild(); return; } else if (a === 'conmua'){ conMua(conTiep()); return; } else if (a === 'conbay'){ conBay(); return; }")
rep("  { const hid = g.id || plotHit(e.clientX, e.clientY), HP = hid && PL[hid];", "  { const hid = g.id || plotHit(e.clientX, e.clientY) || conDo(OX, OY), HP = hid && PL[hid];")
rep("  if (aoHit(OX, OY) && !(SUA && SUA.move)){", "  if (!SUA && conHit(OX, OY)){ conMo(); return; }\n  if (aoHit(OX, OY) && !(SUA && SUA.move)){")
# --- máy quay, vòng vẽ
rep("tg.z = Math.max(-2.8, Math.min(10, tg.z));", "tg.z = Math.max(-2.8, Math.min(conOn() ? 26 : 10, tg.z)); conBong();")
rep("tk('kia', () => kiaTick(t));", "tk('kia', () => kiaTick(t)); tk('con', () => conTick(t));")
# --- lên cấp
rep("(LVFEAT[25] = LVFEAT[25] || []).unshift(['chuphinh', 'Tiệm chụp hình']);", "(LVFEAT[25] = LVFEAT[25] || []).unshift(['chuphinh', 'Tiệm chụp hình']); (LVFEAT[26] = LVFEAT[26] || []).unshift(['con', 'Cồn nổi']);")
rep("'Tiệm chụp hình': () => openSheet('ben'),", "'Tiệm chụp hình': () => openSheet('ben'), 'Cồn nổi': () => conGo(),")
rep("const SMHE = { ", "const SMHE = { 'Cồn nổi': ['Ngoài sông cái phù sa đang bồi, coi bộ sắp nổi cồn.', 'Silt is building up on the big river. An islet may rise soon.'],\n  ")
m = "\nawait LDY(91);\n/* ---------- loop ---------- */"
rep(m, "\n" + doc('mon199-hinh.js') + doc('mon199-luat.js') + m[1:])
EN = {'Ra cồn': 'Islet', 'Cồn nổi': 'River islet', 'Cồn mới nổi': 'New islet'}
rep("try { Object.assign(UIEN, {\"vải bông\"", "try { Object.assign(UIEN, " + json.dumps(EN, ensure_ascii=False) + "); Object.assign(UIEN, {\"vải bông\"")
io.open(dst, 'w', encoding='utf-8').write(s)

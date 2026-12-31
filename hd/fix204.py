# -*- coding: utf-8 -*-
# v204: đình làng, cả xóm góp chung.
import io, sys
src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()
doc = lambda f: io.open(f, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:110])
    s = s.replace(a, b)
rep("const BUILD = 'v203'", "const BUILD = 'v204'")
# --- mô hình + cảnh + cách chơi
m = doc('mon201-hinh.js').split('function dinhBuild(')[0]
def mr(a, b):
    global m
    assert m.count(a) == 1, (m.count(a), a); m = m.replace(a, b)
mr('const c = ftCompact(m, k);', 'const c = m; c.position.set(0, 0, 0);')
mr("d4Chu('Còn trống'", "d4Chu(L135('Còn trống', 'Open')")
mr("c.fillText(ten, W / 2, H * .44, W * .92)", "c.fillText(d4Ten(k), W / 2, H * .44, W * .92)")
moc = "/* bóng nắng đi theo khi ngó ra sông cái */"
rep(moc, m + doc('mon204-canh.js') + 'await LDY(0);\n' + doc('mon204-goc.js') + 'await LDY(0);\n' + moc)
rep("tk('gv', () => gvTick(t));", "tk('gv', () => gvTick(t)); tk('dinh', () => dnTick());")
# --- nối vô cảnh chung với chợ huyện
rep("if (CHM.kind === 'cn') return cnoLeave();", "if (CHM.kind === 'cn') return cnoLeave(); if (CHM.kind === 'dinh') return dnLeave();")
rep("function chCamSync(){ ", "function chCamSync(){ if (CHM.kind === 'dinh') return dnCam3(); ")
rep("if (CHM.kind === 'cn') cnoFrame();", "if (CHM.kind === 'cn') cnoFrame(); else if (CHM.kind === 'dinh') dnFrame();")
rep("  if (CHM.kind === 'cn'){ cnoTap(cnoPick(cx, cy, best)); }", "  if (CHM.kind === 'dinh') dnTap(best); else if (CHM.kind === 'cn'){ cnoTap(cnoPick(cx, cy, best)); }")
rep("CHM.tz = Math.max(-2.2, Math.min(1.6, d.tz - (e.clientY - d.y) * kz * 1.9)); }", "CHM.tz = CHM.kind === 'dinh' ? Math.max(-5.5, Math.min(4.5, d.tz - (e.clientY - d.y) * kz * 1.9)) : Math.max(-2.2, Math.min(1.6, d.tz - (e.clientY - d.y) * kz * 1.9)); }")
rep(": Math.max(-6.4, Math.min(7.2, d.tx - dx * k * 1.15));", ": Math.max(-6.4, Math.min(CHM.kind === 'dinh' ? 6.4 : 7.2, d.tx - dx * k * 1.15));")
rep("Math.max(.8, Math.min(1.45, z))", "Math.max(.8, Math.min(CHM.kind === 'dinh' ? 2.6 : 1.45, z))")
rep('<button class="btn g" id="chBack">', '<button id="dnThe" hidden></button><button class="btn g" id="dnGop" hidden></button><button class="btn g" id="chBack">')
# --- bảng
rep("  if (kind === 'con'){ shT.textContent = L135('Cồn nổi', 'River islet'); h += conHTML(); }", "  if (kind === 'con'){ shT.textContent = L135('Cồn nổi', 'River islet'); h += conHTML(); }\n  if (kind === 'dinh'){ shT.textContent = L135('Đình làng', 'Village hall'); h += dnHTML(); }")
rep("if (/^k2/.test(a) && k2Tap(a, b)) return;", "if (/^dn[a-z]/.test(a)){ dnAct(a, b); return; } if (/^k2/.test(a) && k2Tap(a, b)) return;")
rep("function k2BarH(){ let h = '';", "function k2BarH(){ let h = ''; if (SHEET.kind === 'dinh') return dnBar();")
rep("function k2Tap(a, b){ const k = b.dataset.k;", "function k2Tap(a, b){ const k = b.dataset.k; if (/^dn/.test(a)){ dnAct(a, b); return true; }")
# --- bản đồ
rep("benbc: lv >= CNX.lv, huyen: lv >= CHM.lv };", "benbc: lv >= CNX.lv, huyen: lv >= CHM.lv, dinh: lv >= DN.lv }, dH = ok.dinh ? 1 : 0;   /* v204: hàng đình ở trên cùng, tới cấp mới có */")
rep("left > 0 ? L(`còn hái ${left} món`, `${left} picks left`) : L('hôm nay hái đủ rồi', 'done for today')] };", "left > 0 ? L(`còn hái ${left} món`, `${left} picks left`) : L('hôm nay hái đủ rồi', 'done for today')] }; if (dH) P.dinh = [0, -1, 170, -65, L('Đình Miệt Vườn', 'Village hall'), DN.v ? dnTheo(DN.v).toLowerCase() : L('cả xóm góp chung', 'built by everyone')];")
rep("const RV = 'M172 310C170 283 176 259 168 235C158 199 96 180 96 134C96 94 160 86 172 55C178 36 186 14 184 -10'", "const RV = 'M172 310C170 283 176 259 168 235C158 199 96 180 96 134C96 94 160 86 172 55C178 36 186 14 184 -10' + (dH ? 'C182 -34 210 -46 250 -44C290 -42 320 -52 350 -60' : '')")
rep("  for (const k of ['huyen', 'benbc', 'chono', 'bacon', 'nha', 'ngoai']){", "  for (const k of [...(dH ? ['dinh'] : []), 'huyen', 'benbc', 'chono', 'bacon', 'nha', 'ngoai']){ if (k === 'dinh') D.dinh = dnBanD(ink);")
rep('width="156" height="88" rx="14"', 'width="${k === \'dinh\' ? 326 : 156}" height="88" rx="14"')
rep('style="left:${cx * 50}%;top:${cy * 33.34}%"', 'style="left:${cx * 50}%;top:${(cy + dH) * (dH ? 25 : 33.34)}%"')
rep("<button class=\"mp${k === sel ? ' on' : ''}", "<button class=\"mp${k === 'dinh' ? ' dai' : ''}${k === sel ? ' on' : ''}")
rep('<svg viewBox="0 0 340 300" aria-hidden="true"><defs><filter id="mpw" x="-5%" y="-5%" width="110%" height="110%">', '<svg viewBox="0 ${dH ? -100 : 0} 340 ${dH ? 400 : 300}" aria-hidden="true"><defs><filter id="mpw" x="-5%" y="-5%" width="110%" height="110%">')
rep('<div class="rmap">${svg}${bt}</div>', '<div class="rmap${dH ? \' rmd\' : \'\'}">${svg}${bt}</div>')
rep("  else if (sel === 'huyen') d = rowCh;\n", "  else if (sel === 'huyen') d = rowCh;\n  else if (sel === 'dinh') d = dnBan();\n")
# --- áo
rep("/* v203 thẻ đi thăm */", """/* v204 đình làng */
.rmap.rmd .mp{height:calc(25% - 8px)!important}.rmap.rmd .mp.dai{width:calc(100% - 8px)!important}
#dnThe[hidden],#dnGop[hidden]{display:none}#dnThe{appearance:none;border:0;font:inherit;text-align:left;cursor:pointer;width:min(400px,calc(100vw - 32px));box-sizing:border-box;background:#FFF8EA;border-radius:16px;padding:12px 16px;box-shadow:0 4px 0 #E3D3BC,0 10px 24px rgba(43,52,70,.25);color:#4A2F1E}#dnThe>b{display:block;font:400 17px/1.25 var(--f-game)}#dnThe>span{display:block;font:600 14px/1.3 var(--f-body);color:#8A5D3B}
#chUi.dn{display:grid;grid-template-columns:auto auto;justify-content:center;gap:12px;padding:0 16px;box-sizing:border-box}#chUi.dn>#chSay{box-sizing:border-box;width:min(400px,calc(100vw - 32px))}#chUi.dn>#chSay,#chUi.dn>#dnThe{grid-column:1/-1;justify-self:center}#chUi.dn>.btn{min-width:0;height:52px;font-size:17px;padding:0 16px}#chUi.dn #chBack{order:9}#chUi.dn:has(#chSay:not([hidden]))>#dnThe{display:none}
.dnb{margin-top:8px}.dnb span{display:flex!important;justify-content:space-between;gap:8px;font:600 14px/1.3 var(--f-body);color:#6B4529}.dnb span b{font-weight:700}.dnb u{text-decoration:none;font-weight:700;color:#4A2F1E}.dnb i{display:block;height:12px;margin-top:4px;border-radius:999px;background:#EADBB8;overflow:hidden}.dnb s{display:block;height:100%;border-radius:999px}
.dnh{background:#FBF7EE;border-radius:16px;padding:4px 16px 16px;box-shadow:0 3px 0 #E3D3BC;margin:0 0 12px}.dnn{display:flex!important;flex-wrap:wrap;gap:4px 8px}.dnn em{font-style:normal;background:#F1DFB0;border-radius:999px;padding:0 8px;color:#4A2F1E;font:700 14px/1.6 var(--f-body);max-width:100%;overflow-wrap:anywhere;box-sizing:border-box}.dnc{margin:0 0 12px}.dnc>b{display:block;font:700 14px/1.4 var(--f-body);color:#6B4529;margin-bottom:4px}
.vcard.dnv img{object-fit:contain}.vcard.dnv img.mo{opacity:.45}.cta.dnx{display:grid;grid-template-columns:1fr 1fr;gap:8px}.cta.dnx .btn{min-width:0;width:100%;white-space:nowrap}
@media (max-width:560px){#shB .vcard.dnv{grid-template-columns:48px minmax(0,1fr) auto}#shB .vcard.dnv>.btn{grid-column:auto;align-self:center}}
@media (min-width:900px),(orientation:landscape){#chUi.dn>#dnThe{position:fixed;left:calc(16px + env(safe-area-inset-left,0px));bottom:calc(16px + env(safe-area-inset-bottom,0px));width:320px}}
@media (orientation:landscape) and (max-height:540px){#chUi.dn{justify-content:end;bottom:calc(16px + env(safe-area-inset-bottom,0px))}#chUi.dn>#chSay{justify-self:end}#chUi.dn>#dnThe{width:264px;padding:8px 12px}.k2b:has([data-a=dnlua]){padding:8px 16px}.k2b:has([data-a=dnlua]) p{display:none}}
@media (max-width:360px){#chUi.dn>.btn{font-size:15px;padding:0 8px}}
/* v203 thẻ đi thăm */""")
io.open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))

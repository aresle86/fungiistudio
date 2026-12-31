# -*- coding: utf-8 -*-
# v203: đi thăm vườn gọn lại, bỏ mũi tên và bóng chỉ không chạm được, vườn mẫu của Ngoại lên đời.
import io, sys, re
src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()
doc = lambda f: io.open(f, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:110])
    s = s.replace(a, b)
def cat(a, z, b):   # thay cả đoạn từ a tới ngay trước z
    global s
    assert s.count(a) == 1, a
    i = s.index(a); j = s.index(z, i); s = s[:i] + b + s[j:]
rep("const BUILD = 'v202'", "const BUILD = 'v203'")
# --- củi, lục bình, mũi tên: đi thăm thì không vẽ
rep("function oddTick(t){ if (!ST.odd) return;", "function oddTick(t){ if (!ST.odd || VISIT) return;")
rep("function bubOrder(){ BUBO.length = 0;", "function bubOrder(){ BUBO.length = 0; vBubClean();")
rep("  if (VISIT && v.want && v.want !== 'h' && v.want !== 'w') v.want = null;\n", "  if (VISIT && v.want !== undefined) v.want = P.bai && (locked(P) || pairHost(id)) ? null : vWant(id, p, P);\n")
# --- giao diện đi thăm
cat("const visWaterIds = ", "const dryIds", "")
cat("function visitStart(){", "function visitMode(){", doc('mon203-tham.js'))
i = s.index("function visitMode(){", s.index("function mauVuon(m)")); j = s.index("await LDY(0);", i); s = s[:i] + s[j:]
rep("TRAY.water.hidden = false; TRAY.water.classList.toggle('zero', !nw);", "TRAY.water.hidden = !!VISIT && !nw; TRAY.water.classList.toggle('zero', !nw);")
rep("document.querySelector('.vbar:not(#suaBar)')", "document.getElementById('vBar')")
rep("body.visit .ui.bot .row,", "body.visit .ui.bot .row:not(#vDock),")
rep("(p.moist <= .05 || (fr && p.moist < .9))", "p.moist <= vKhoMax()")
rep("m.nong = { own: 1, at: 'H3',", "mauVuon(m); m.nong = { own: 1, at: 'H3',")
rep("const v = { kind: 'ban', code, owner: r.name || 'bạn',", "const v = { kind: 'ban', code, av: ((NB2.list || []).find(x => x.code === code) || {}).av | 0, owner: r.name || 'bạn',")
rep("const L = NB2.list.filter(n => n.code !== VISIT.code);", "const L = NB2.list.filter(n => n.code !== VISIT.code).sort((a, b) => (vdOf(a.code, o).s >= DOICONG) - (vdOf(b.code, o).s >= DOICONG));")
rep('<div class="vcard"><img src="${ICON.xoai || ICON.cai}" alt=""><div><b>Vườn mẫu của Ngoại</b><span>${left ? `Hôm nay còn hái ${left} món`', '<div class="vcard vq"><i class="vmat vng" style="background-image:url(${NGOAI.ex_vui})"></i><div><b>Vườn mẫu của Ngoại</b><span>${left ? `Hôm nay còn hái ${left} món`')
rep('return h + L.map(n => `<div class="vcard nb"><img', 'return h + L.map(n => `<div class="vcard nb vq"><img')
# --- hai hình nút: xuồng, gói quà lá chuối
rep("  shot('sickle', () => {", """  shot('xuong', () => { const g = G(0, 0, 0), W = '#B9793F', D = '#7A4A28'; g.rotation.y = -.5; M(new T.BoxGeometry(.9, .3, .56), W, 0, .16, 0, { p: g }); M(new T.BoxGeometry(.98, .06, .64), D, 0, .33, 0, { p: g }); M(new T.BoxGeometry(.84, .05, .46), '#5A351C', 0, .36, 0, { p: g }); for (const sx of [-1, 1]){ const c = new T.ConeGeometry(.33, .55, 4); c.rotateY(Math.PI / 4); M(c, W, sx * .68, .25, 0, { p: g, r: [0, 0, -sx * 1.25], s: [.7, 1, 1.15] }); } for (const x of [-.24, .24]) M(new T.BoxGeometry(.14, .06, .6), '#E8C48A', x, .4, 0, { p: g }); M(cyl(.035, .035, .8, 5), '#F0D3A0', .1, .72, .1, { p: g, r: [0, 0, .7] }); M(new T.BoxGeometry(.18, .34, .06), '#F0D3A0', -.24, 1.08, .1, { p: g, r: [0, 0, .7] }); }, new T.Vector3(.25, .6, 1));
  shot('qua', () => { M(new T.BoxGeometry(.72, .5, .6), '#5F9A45', 0, .25, 0); M(new T.BoxGeometry(.78, .14, .66), '#7DB84A', 0, .54, 0); M(new T.BoxGeometry(.13, .63, .68), '#D8483A', 0, .31, 0); M(new T.BoxGeometry(.8, .63, .13), '#D8483A', 0, .31, 0); for (const sx of [-1, 1]) M(new T.TorusGeometry(.13, .045, 5, 10), '#D8483A', sx * .13, .7, 0, { r: [0, .3, sx * .7], s: [1.2, .8, 1] }); M(new T.SphereGeometry(.065, 6, 5), '#B5372B', 0, .66, 0); }, new T.Vector3(.55, .7, 1));
  shot('sickle', () => {""")
# --- áo
rep("/* --- ghé vườn --- */", """/* v203 thẻ đi thăm */
body.visit .vb3{display:grid!important;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:8px 12px;padding:8px 12px 8px 8px;min-width:360px}
body.visit .vb3>div{flex:none}.vb3 .vmat{width:52px;height:52px;border-radius:50%;background:#F3EADB center/cover no-repeat;box-shadow:0 0 0 2px #E3C9A6}
body.visit .vb3 .vng{background-size:175%;background-position:50% 8%}.vb3 small{display:block;font:600 13px/1.25 var(--f-body);color:#8A5D3B;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.vbar.vb3 b{font-size:16px;line-height:1.2;white-space:normal}.vbar.vb3 span{font-size:13px;line-height:1.3}
.vpip{display:flex;align-items:center;gap:4px}.vp{position:relative;width:32px;height:32px;border-radius:50%;background:#F3EADB;box-shadow:inset 0 0 0 2px #E3C9A6;display:grid;place-items:center}.vp img{width:24px;height:24px}.vp.on{background:#FFF1C4;box-shadow:inset 0 0 0 2px #E9B23A}.vp.off img{opacity:.35;filter:grayscale(1)}.vp.ok img{opacity:.5}.vp.ok{background:#E3EFD2;box-shadow:inset 0 0 0 2px #7DB84A}.vp.ok::after{content:"✓";position:absolute;right:-4px;bottom:-4px;width:16px;height:16px;border-radius:50%;background:#5F9A45;color:#fff;font:700 12px/16px var(--f-body);text-align:center}.vsp{width:4px}
body.visit #vDock .bt.moi .tg{background:linear-gradient(#FFE27A,#E9B23A)!important;color:#4A2F1E!important;text-shadow:none}
@media (max-width:560px){ body.visit .vb3{min-width:0;padding:8px} .vb3 .vmat{width:44px;height:44px} .vpip{flex-wrap:wrap;max-width:104px;justify-content:flex-end} .vp{width:28px;height:28px} .vp img{width:20px;height:20px} .vsp{flex:1 0 100%;width:auto;height:0} }
#shB .vcard.vq{grid-template-columns:48px minmax(0,1fr) auto}#shB .vcard.vq>.btn,#shB .vcard.vq>.nbb{grid-column:auto;align-self:center}.vcard.vq .vmat{width:48px;height:48px;border-radius:50%;background:#F3EADB center/cover no-repeat;box-shadow:0 0 0 2px #E3C9A6}.vcard.vq .vng{background-size:175%;background-position:50% 8%}
#shB .vcard.vq .pips{gap:0}#shB .vcard.vq .pips img{width:24px;height:24px}#shB .vcard.vq .nbk{display:flex;flex-direction:row;align-items:center;gap:4px;flex-wrap:wrap}
/* --- ghé vườn --- */""")
io.open(dst, 'w', encoding='utf-8').write(s)

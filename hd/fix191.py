# -*- coding: utf-8 -*-
# v191: đợt sửa nhỏ sau lần rà cả game 28/12/2026. Anh Ares: "Làm đợt nhỏ trước".
# 1. Bỏ đồ vô lò sấy / khạp / nong mà vừa đủ lên cấp: thẻ lên cấp đóng bảng (SHEET = null),
#    câu lệnh sau đó vẫn đụng SHEET.pick nên văng lỗi, bảng lỗi hiện dưới thẻ mừng.
# 2. Tiếng trên iPhone: máy đặt trạng thái 'interrupted' (gọi điện, đổi app) chứ không phải
#    'suspended', game chỉ đánh thức khi 'suspended' nên câm luôn. Gom về một chỗ, và mọi lần
#    đánh thức hỏng đều có người đỡ (trước đây văng thành báo lỗi, 210 lần).
# 3. Cấp 1-2: chợ bày món cần bán lên trước, hai ô nâng kho xuống dưới.
# 4. Buồng thay đồ trên điện thoại: nút "Về vườn" luôn nằm trong màn.
# 5. Người mới đứng yên 6 giây thì vòng sáng có sẵn nhấp nháy đúng liếp cần chạm.
# 6. Mấy khối dính nhau ở ao cá, bắc cầu.
import io, sys
src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:90])
    s = s.replace(a, b)

rep("const BUILD = 'v190'", "const BUILD = 'v191'")

# 1
rep("SHEET.pick = null;", "if (SHEET) SHEET.pick = null;", 7)

# 2
rep("if (AC.state === 'suspended') AC.resume();", "acWake();", 3)
rep("let AC = null, sfxT = 0,", "function acWake(){ try { if (!AC || AC.state === 'running' || AC.state === 'closed') return; const p = AC.resume(); if (p && p.catch) p.catch(() => {}); } catch (e) {} }\nfor (const ev of ['pointerup', 'touchend']) addEventListener(ev, () => { try { if (AC && ST.snd !== false) acWake(); } catch (e) {} }, { capture: true, passive: true });   /* v191: iPhone chỉ cho mở loa lại lúc nhấc tay */\nlet AC = null, sfxT = 0,")
rep("if (document.hidden) AC.suspend(); else if (ST.snd !== false) AC.resume(); } catch (e) {} });",
    "if (document.hidden){ const p = AC.suspend(); if (p && p.catch) p.catch(() => {}); } else if (ST.snd !== false) acWake(); } catch (e) {} });")
rep("(); AC.resume(); bus();", "(); acWake(); bus();")

# 3
rep("h += mkcHTML() + khoHTML('a');", "const khoSau = (ST.lv || 1) <= 2 && kUsed() < kCap() && gbUsed() < GB_CAP; h += mkcHTML() + (khoSau ? '' : khoHTML('a'));   /* v191: người mới thấy món cần bán trước */")
rep("""</button></div>`; }, 0, kSub);
    }
    if (SHEET.tab === 'mua'){""", """</button></div>`; }, 0, kSub);
    if (khoSau) h += `<div class="sub">${L135('Chỗ chứa', 'Storage')}</div>` + khoHTML('a');
    }
    if (SHEET.tab === 'mua'){""")

rep("""'<div class="note">Kho chưa có gì để bán. Hái rau trái rồi ra đây nghe con.</div>'""", """`<div class="note">${L135('Kho chưa có gì để bán. Hái rau trái rồi ra đây nghe con.', 'Nothing to sell yet. Pick some veggies or fruit, then come back here, dear.')}</div>`""")

# 4
rep(".drs #inGo.dim{filter:grayscale(.6);opacity:.75}", ".drs #inGo.dim{filter:grayscale(.6);opacity:.75}@media (max-width:700px){ .ingo{position:sticky;bottom:-16px;z-index:3;margin:-12px -12px -16px;padding:12px 12px 16px;background:linear-gradient(transparent,#F6EAD3 12px);border-radius:0 0 24px 24px} }")
rep('<button class="btn g" id="inGo">Về vườn</button>', '<div class="ingo"><button class="btn g" id="inGo">Về vườn</button></div>')

# 5
rep("function tutW(){ try {", """let TUTP = performance.now(); addEventListener('pointerdown', () => { TUTP = performance.now(); }, { capture: true, passive: true });
setInterval(() => { try { if (document.hidden || VISIT || GREET || !intro.hidden || busy() || performance.now() - TUTP < 6000) return; const tu = tutStep(); if (!tu || !['seed', 'water', 'cut'].includes(tu.k)) return;
  const L = PLOTS.filter(P => { if (P.tree || P.trellis || P.bai || locked(P) || (P.exp && !EXP)) return false; const p = ST.plots[P.id]; if (tu.k === 'seed') return !(p && p.crop) && !!seedFor(P); if (!p || !p.crop || p.dead) return false; return tu.k === 'cut' ? ripe(p) : (p.nw || p.moist <= 0); });
  let best = null, bd = 1e9; for (const P of L){ const v = PV[P.id]; pv.set(v.cx, .3, v.cz).project(cam); const d = Math.hypot(pv.x, pv.y); if (d < bd && Math.abs(pv.x) < .9 && Math.abs(pv.y) < .7){ bd = d; best = v; } }
  if (best){ TUTP = performance.now(); pingAt(best.cx, best.cz); } } catch (e) {} }, 1000);   /* v191: người mới đứng yên thì chỉ đúng liếp cần chạm */
function tutW(){ try {""")

# 6
rep(".aof{display:flex;flex-wrap:wrap;gap:8px}", ".aof{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px}#shB .note+.upg{margin-top:12px}#shB .oi+.cta{margin-top:12px}")

io.open(dst, 'w', encoding='utf-8').write(s)
print('xong', dst, len(s), 'ky tu')

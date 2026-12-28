# -*- coding: utf-8 -*-
# v194: Tết đợt 2 (hình anh Ares duyệt 28/12/2026: "Okie làm xong phần này"; spec: ke-hoach-tet-2027.md mục 4).
# Nồi bánh tét, mâm ngũ quả nhà mình, bốn món đồ Tết trong Tiệm Tết, pháo hoa giao thừa, chữ câu đối vừa khung.
import io, sys
src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:90])
    s = s.replace(a, b)
H = io.open('tet194-hinh.js', encoding='utf-8').read(); L = io.open('tet194-luat.js', encoding='utf-8').read()
rep("const BUILD = 'v193'", "const BUILD = 'v194'")
rep("trau: { name: 'Miếng trầu', sell: 20, unit: 'miếng', giu: true },", "trau: { name: 'Miếng trầu', sell: 20, unit: 'miếng', giu: true }, banhtet: { name: 'Bánh tét', sell: 60, unit: 'đòn', giu: true },")
rep('"hotvitlon": "Balut (hột vịt lộn)",', '"hotvitlon": "Balut (hột vịt lộn)", "banhtet": "Bánh tét",')
# câu đối: chữ dài thì thu nhỏ cho lọt khung
rep("""c2.font = '30px "Paytone One", sans-serif'; words.forEach(""", """c2.font = '30px "Paytone One", sans-serif'; { const w = Math.max(...words.map(x => c2.measureText(x).width)); if (w > 74) c2.font = Math.floor(30 * 74 / w) + 'px "Paytone One", sans-serif'; } words.forEach(""")
# Tiệm Tết
rep("maichau: { price: 300, once: 1 } };", "maichau: { price: 300, once: 1 }, tdua: { price: 250, once: 1 }, tcuc: { price: 350, once: 1 }, ttac: { price: 400, once: 1 }, tlong: { price: 500, once: 1 } };")
rep("${ST.maichau ? 'Đã có' : 'Mua'}</button></div>`; return h; }", """${ST.maichau ? 'Đã có' : 'Mua'}</button></div>`; t2Hinh(); h += UX.title(L135('Đồ Tết · mua một lần, Tết nào cũng bày', 'Tet decorations · buy once, back every Tet'));
  for (const k in T2DO){ const [n, en, d, den] = T2DO[k], it = TETSHOP[k]; h += `<div class="srow"><div class="sic"><img src="${ICON[k]}" alt=""></div><div class="sn"><b>${L135(n, en)}</b>${stI('coin', it.price + ' xu')}<span class="mkh">${L135(d, den)}</span></div><span></span><button class="btn sall" data-a="tetbuy" data-k="${k}" ${ST[k] || ST.xu < it.price ? 'disabled' : ''}>${ST[k] ? 'Đã có' : 'Mua'}</button></div>`; } return h; }""")
rep("if (ST[k]) return; ST[k] = 1; ST.xu -= it.price; coinPop(", "if (ST[k]) return; ST[k] = 1; ST.xu -= it.price; if (T2DO[k]){ coinPop(L135(`-${it.price} xu · ${T2DO[k][0].toLowerCase()}`, `-${it.price} coins · ${T2DO[k][1].toLowerCase()}`), '#F08A6E'); say(L135('Bày lên rồi đó con, về vườn coi nhà mình có Tết chưa.', 'It is all set up. Go home and see how festive the garden looks.'), 'vui', { now: true }); } else coinPop(")
rep("say('Chậu mai nở vàng đầu hiên,", "if (k === 'maichau') say('Chậu mai nở vàng đầu hiên,")
# Tiệm Tết: ba dòng cũ còn sót tiếng Việt ở bản tiếng Anh
rep("<span class=\"mkh\">Giống quý, lấp lánh khi chín · còn ${left} bao hôm nay</span>", "<span class=\"mkh\">${L135(`Giống quý, lấp lánh khi chín · còn ${left} bao hôm nay`, `A rare seed that sparkles when ripe · ${left} left today`)}</span>")
rep("<b>Mai vàng chậu</b>", "<b>${L135('Mai vàng chậu', 'Potted apricot blossom')}</b>")
rep("<span class=\"mkh\">Đặt đầu hiên, chưng quanh năm</span>", "<span class=\"mkh\">${L135('Đặt đầu hiên, chưng quanh năm', 'Stands by the porch all year')}</span>")
# bảng Mùa Tết
rep("  h += row(ICON.duahau, L135('Ghe hoa quả Tết', 'Tet fruit boat'), L135(`Đậu ở bến nhà.", "  t2Hinh(); h += t2HTML() + UX.title(L135('Ngoài bến với ngoài Chợ', 'At the pier and the market'));\n  h += row(ICON.duahau, L135('Ghe hoa quả Tết', 'Tet fruit boat'), L135(`Đậu ở bến nhà.")
rep("L135('Bán hạt dưa hấu, hạt cúc với mai vàng chậu', 'Sells watermelon seeds, mum seeds and a potted apricot blossom')", "L135('Bán hạt dưa hấu, hạt cúc, mai vàng chậu với đồ bày Tết', 'Sells watermelon seeds, mum seeds, potted apricot blossom and Tet decorations')")
rep("else if (a === 'tggive'){ tgGive(b.dataset.k, b); }", "else if (a === 'tggive'){ tgGive(b.dataset.k, b); } else if (a === 't2noi'){ noiNhom(); return; } else if (a === 't2vot'){ closeSheet(); noiVot(); return; } else if (a === 't2an'){ banhAn(); return; } else if (a === 't2mam'){ mamBay(); return; } else if (a === 't2phao'){ closeSheet(); phaoGo(); return; }")
# chạm ngoài sân
rep("{ if (tgHitAt(OX, OY)){ openSheet('tetghe'); return; }", "{ const k2 = t2HitAt(OX, OY); if (k2){ t2Tap(k2); return; } if (tgHitAt(OX, OY)){ openSheet('tetghe'); return; }")
# nhịp mùa
rep("try { tgTick(t, on); } catch (e) {} TETV.root.visible = on;", "try { tgTick(t, on); } catch (e) {} try { t2Tick(t, on); } catch (e) { if (!window.__t2e){ window.__t2e = 1; console.warn('tet2', e); } } TETV.root.visible = on;")
rep("else if (line && !ST.seen[key] && okSay){ ST.seen[key] = 1; save(); say(line, 'vui', { idle: true }); }", "else if (line && !ST.seen[key] && okSay){ ST.seen[key] = 1; save(); say(line, 'vui', { idle: true }); }\n  else if (okSay) t2Loi(ty);")
rep("\n  lixiShow(); }", "\n  if (phaoCho()){ if (phaoDue()) phaoGo(); return; } lixiShow(); }")
rep("function lixiShow(){ if (LIXI || VISIT", "function lixiShow(){ if (LIXI || PHAO || VISIT")
rep("await LDY(0);\nlet SEAST = 0;", H + L + "await LDY(0);\nlet SEAST = 0;")
io.open(dst, 'w', encoding='utf-8').write(s)

# -*- coding: utf-8 -*-
# v205: ở chợ, bấm Bán 1 · 5 · 10 · Hết là bán liền, thanh nằm yên để bấm tiếp.
import io, sys
src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:110])
    s = s.replace(a, b)
def doan(a, z, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    i = s.index(a); j = s.index(z, i); s = s[:i] + b + s[j:]
rep("const BUILD = 'v204'", "const BUILD = 'v205'")
rep(".k2b>.btn{width:100%", ".k2b .q5{display:grid;gap:8px;margin:16px 0 4px}.k2b .q5 .btn{min-width:0;min-height:60px;padding:8px 0;font-size:17px;line-height:1.15;white-space:nowrap;display:block}.k2b .q5 small{display:block;font:700 13px/1.2 var(--f-body);padding-top:4px}.k2b .q5 img{width:16px;height:16px;vertical-align:-3px;margin-right:4px}@media(max-width:359px){.k2b .q5 .btn{font-size:14px}.k2b .q5 img{display:none}}.k2b .q5 .btn:disabled{opacity:.4}.k2b .q5 .ha small{color:#A8480F}.k2b .q5 .g.ha small{color:#FFE7A8}.k2b>.btn{width:100%")
# số ô chốt lúc mở món, bán vơi thì ô mờ đi chứ không dời chỗ: bấm liên tay không trúng nhầm Hết
doan("const c = GD(k), pr = priceNow(k), sold = mkDay().s[k] || 0, left = MK.n - sold % MK.n, du = k2Q(k, 'du')", "const gi = [", "const c = GD(k), pr = priceNow(k), sold = mkDay().s[k] || 0, left = MK.n - sold % MK.n, don = k2Don(k), them = gbqGia(k, n), day = pr <= priceAt(k, 1e6);\n    const O = SHEET.ban.o || (SHEET.ban.o = [1, n > 5 ? 5 : 0, n > 10 ? 10 : 0, n > 1 && !k2Quy(k) ? 'het' : 0].filter(Boolean));   /* số ô chốt lúc mở món: bán vơi thì ô mờ đi chứ không dời chỗ, bấm liên tay khỏi trúng nhầm Hết */\n    ")
rep("pr > c.sell * MK.floor && q > left ? L135(`qua ${left} ${c.unit} thì giá hạ`, `price dips after ${left}`) : pr < c.sell ? L135('bán nhiều nên giá đang hạ', 'price is down today') : ''].filter(Boolean).join(' · ');", "day ? L135('giá thấp nhất bữa nay', 'lowest price today') : n > left || sold % MK.n ? L135(`còn ${left} ${c.unit} giữ giá này`, `${left} more at this price`) : ''].filter(Boolean).join(' · ');")
doan('${O.length > 1 ? `<div class="q" style="grid-template-columns:repeat(${O.length},1fr)">${O.map(([x, t, v])', "`; }\n  return h; }", '<div class="q5" style="grid-template-columns:repeat(${O.length},1fr)">${O.map(x => { const q = x === \'het\' ? n : x; return `<button class="btn${x === \'het\' ? \'\' : \' g\'}${q > left && !day && q <= n ? \' ha\' : \'\'}" data-a="k2ban" data-k="${k}" data-o="${x}" data-n="${q}" ${q > n ? \'disabled\' : \'\'}>${x === \'het\' ? L135(`Hết ${n}`, `All ${n}`) : L135(`Bán ${q}`, `Sell ${q}`)}<small>${q > n ? \'&nbsp;\' : `<img src="${UIC.coin}" alt="">+${k2Gia(k, q).toLocaleString(L135(\'vi-VN\', \'en-US\'))}`}</small></button>`; }).join(\'\')}</div>')
rep("else if (a === 'k2sl'){ SHEET.ban.m = k; k2Ve(); } else if (a === 'k2dong')", "else if (a === 'k2dong')")
rep("act.sell(k, n); sfx('coin'); if (SHEET){ SHEET.ban = null; LAMK = null; k2Ve(); } }", "act.sell(k, n); sfx('coin'); if (SHEET){ if (!has(k)){ SHEET.ban = null; LAMK = null; K2NGU = performance.now() + 500; } k2Ve(); const e = document.querySelector(`.k2b [data-o=\"${b.dataset.o}\"]`); if (e && !FXRM()) e.animate([{ transform: 'scale(.94)' }, { transform: 'scale(1.04)' }, { transform: 'scale(1)' }], { duration: 180 }); } }")
rep("  if (a === 'k2o'){ if (SHEET.ban", "  if (a === 'k2o' && performance.now() < K2NGU){ K2NGU = performance.now() + 500; return true; }   /* vừa bán hết: còn bấm liên tay thì chưa mở món nằm dưới, khỏi bán nhầm */\n  if (a === 'k2o'){ if (SHEET.ban")
rep("function k2Tap(a, b){", "let K2NGU = 0;\nfunction k2Tap(a, b){")
io.open(dst, 'w', encoding='utf-8').write(s); print('ok', len(s))

# -*- coding: utf-8 -*-
# v192: nhịp từ cấp 5. Anh Ares duyệt 28/12/2026: "Làm cả hai" (số đo: mục v191 trong HANDOFF, tNhip.js).
# 1. Rau lá ngắn: cải 5 phút, rau muống 10 (mọc lại 8), hành 15 (mọc lại 10). Cây khác giữ nguyên giờ.
# 2. Ổ gà ĐẦU TIÊN: tới cấp 5 (chuồng đã sửa) thì ổ có sẵn đủ 2 trứng, một lần duy nhất; ổ đó nở sau 20 phút.
#    Các ổ sau vẫn 10 tiếng. "Bán cả kho" chừa lại trứng cho ổ đầu, kẻo bán lộn là chờ 5 tiếng.
import io, sys
src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:90])
    s = s.replace(a, b)

rep("const BUILD = 'v191'", "const BUILD = 'v192'")

# 1
rep("cai:    { name: 'Cải xanh', kind: 'patch', grow: 30 * 60,", "cai:    { name: 'Cải xanh', kind: 'patch', grow: 5 * 60,")
rep("hanh:   { name: 'Hành lá', kind: 'patch', grow: 45 * 60, seed: 12, sell: 7, yield: 3.5, cuts: 2, re: 30 * 60,", "hanh:   { name: 'Hành lá', kind: 'patch', grow: 15 * 60, seed: 12, sell: 7, yield: 3.5, cuts: 2, re: 10 * 60,")
rep("raumuong: { name: 'Rau muống', kind: 'patch', grow: 40 * 60, seed: 12, sell: 6, yield: 3, cuts: 3, re: 30 * 60,", "raumuong: { name: 'Rau muống', kind: 'patch', grow: 10 * 60, seed: 12, sell: 6, yield: 3, cuts: 3, re: 8 * 60,")

# 2
rep("brood: 10 * 3600, grow: 12 * 3600,", "brood: 10 * 3600, brood1: 20 * 60, grow: 12 * 3600,")
rep("function gaSim(dt){ const g = ST.ga; g.acc += dt;", """const gaBr = () => ST.ga.hatched ? GA.brood : GA.brood1;   /* v192: ổ đầu tiên nở mau */
function gaSim(dt){ const g = ST.ga; if (!g.qt && gaHatchWant() && g.hens >= 2 && g.rooster > 0){ g.qt = 1; g.eggs += Math.max(0, 2 - gaBroodN()); }   /* v192: lần đầu có sẵn đủ 2 trứng, một lần thôi */
  g.acc += dt;""")
rep("b.stage === 'egg' && b.t >= GA.brood)", "b.stage === 'egg' && b.t >= gaBr())")
rep("(b.stage === 'egg' ? GA.brood : GA.grow)", "(b.stage === 'egg' ? gaBr() : GA.grow)", 2)
rep("nở sau ${fmtT(GA.brood / ST.spd)}", "nở sau ${fmtT(gaBr() / ST.spd)}", 3)
rep("{ g: 1, img: ICON.trungga, sub: g.eggs >= nB ? '' : `lấy ${nB - g.eggs} trứng trong kho` }", "{ g: 1, img: ICON.trungga, sub: `${g.eggs >= nB ? '' : `lấy ${nB - g.eggs} trứng trong kho · `}nở sau ${fmtT(gaBr() / ST.spd)}` }")
rep("say(`Con mái vàng đòi ấp rồi. Ngoại để lại ${n} trứng cho nó nằm, chừng ${Math.round(GA.brood / 3600)} tiếng là nở. Gà nằm ấp với lúc dẫn con thì không đẻ nghe.`, 'vui');",
    "say(g.hatched ? `Con mái vàng đòi ấp rồi. Ngoại để lại ${n} trứng cho nó nằm, chừng ${Math.round(GA.brood / 3600)} tiếng là nở. Gà nằm ấp với lúc dẫn con thì không đẻ nghe.` : L135(`Con mái vàng ấp ${n} trứng này mấy bữa nay rồi, chừng 20 phút nữa là nở đó con. Mấy ổ sau thì lâu hơn nghe.`, `The yellow hen has been warming these ${n} eggs for days, so they hatch in about 20 minutes. Later clutches take longer, dear.`), 'vui');")
rep("if (n === GA.buyLv) lvSay(ST.ga.fixed ? 'Con mua", "if (n === GA.buyLv) lvSay(ST.ga.fixed && gaHatchWant() ? L135('Gà mái đẻ sẵn hai trứng trong ổ rồi đó. Chạm vô chuồng gà, để trứng cho nó ấp là lát nữa có gà con.', 'The hen already left two eggs in the nest. Tap the coop and let her sit on them, and there will be chicks soon.') : ST.ga.fixed ? 'Con mua")
rep("&& !GD(k).giu && ST.inv[k] > 0) act.sell(k, ST.inv[k]);", "&& !GD(k).giu && ST.inv[k] > gaChua(k)) act.sell(k, ST.inv[k] - gaChua(k));")
rep("const gaOn = () =>", "const gaChua = k => k === 'trungga' && gaHatchWant() ? Math.min(ST.inv.trungga || 0, Math.max(0, 2 - ST.ga.eggs)) : 0;   /* v192: bán cả kho thì chừa trứng cho ổ đầu */\nconst gaOn = () =>")
rep("tot = items.filter(([k]) => !GD(k).giu).reduce((s, [k, n]) => s + sellValue(k, n), 0);", "tot = items.filter(([k]) => !GD(k).giu).reduce((s, [k, n]) => s + sellValue(k, n - gaChua(k)), 0);")

io.open(dst, 'w', encoding='utf-8').write(s)
print('xong', dst, len(s), 'ky tu')

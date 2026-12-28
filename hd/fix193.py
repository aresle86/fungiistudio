# -*- coding: utf-8 -*-
# v193: Tết đợt 1 + hàng xóm mua dưa hấu, cúc quanh năm. Anh Ares duyệt 28/12/2026: "Duyệt luôn" (ke-hoach-tet-2027.md).
# 1. Tiệm Tết bán 3 bao hạt dưa một ngày (trước 2), đủ cho ghe gom 10 trái.
# 2. Ngoài mùa Tết: kho có dưa hay cúc thì lâu lâu hàng xóm đặt, ×1,3. Hết hàng thì đơn tự rút, không kẹt.
# 3. Trong mùa Tết: mỗi ngày một nhà đặt 2 dưa + 3 cúc (210 xu).
# 4. Mâm ngũ quả đúng miền Nam, không rau, không chuối. Đơn Tết cũ chưa giao thì đơn mới thay, không chất đống.
# 5. Lời Ngoại 23 tháng Chạp: cò bay ngựa chạy, thèo lèo.
import io, sys
src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:90])
    s = s.replace(a, b)

rep("const BUILD = 'v192'", "const BUILD = 'v193'")
rep("const TETSHOP = { duahau: { price: 90, day: 2 }", "const TETSHOP = { duahau: { price: 90, day: 3 }")

# 2
rep("dua: 'làm nước dừa', rom: 'ủ gốc cây' };", "dua: 'làm nước dừa', rom: 'ủ gốc cây', duahau: 'ăn cho mát', cuc: 'chưng bàn thờ' };")
rep("const ORDCOMBO = [", "const ORDCOMBO = [[['duahau', 'cuc'], 'cúng rằm'], ")
rep("o.quy || o.hen ? o.why : ordWhy(o.items, o.id)", "o.quy || o.hen || o.tet ? o.why : ordWhy(o.items, o.id)")
rep("function ordMake(kind){ if (kind === 'ghe') return ordMakeOld(kind);", """/* v193: dưa hấu với cúc mâm xôi. Ngoài mùa Tết, trong kho có sẵn thì hàng xóm hỏi mua, không có thì không ai đòi */
const DCUC = ['duahau', 'cuc'], ordXu = (items, mul) => Math.round(items.reduce((a, [k, q]) => a + q * GD(k).sell, 0) * mul / 5) * 5;
function ordDuaCuc(who){ const items = []; for (const k of DCUC){ const have = ST.inv[k] || 0, n = k === 'duahau' ? 1 + Math.floor(Math.random() * 3) : 2 + Math.floor(Math.random() * 4); if (have > 0) items.push([k, Math.min(have, n)]); } if (!items.length) return null;
  const xu = ordXu(items, ORD.mul); return { id: Date.now() + '' + Math.floor(Math.random() * 1e4), who, why: ordWhy(items), items, xu, xp: Math.max(3, Math.round(xu / 10)), dc: 1 }; }
/* ngoài mùa mà hết dưa, hết cúc, hết hạt thì đơn đó tự rút, khỏi chiếm chỗ */
function ordDon(){ if (mua() === 'tet') return; const L = ST.ord.list; for (let i = L.length - 1; i >= 0; i--) if (!L[i].quy && L[i].items.some(([k, q]) => DCUC.includes(k) && (ST.inv[k] || 0) < q && !unlocked(k))) L.splice(i, 1); }
const ordN = () => ST.ord.list.filter(o => !o.tet).length;   /* đơn Tết không chiếm chỗ đơn thường */
function ordMake(kind){ if (kind === 'ghe') return ordMakeOld(kind);""")
rep("fav = NBFAV[who] || [];\n", "fav = NBFAV[who] || [];\n  if (mua() !== 'tet' && !L0.some(o => o.dc) && Math.random() < .3){ const o = ordDuaCuc(who); if (o) return o; }\n")
rep("if (ST.ord.list.length < ordMax()){ const o = leadMake", "if (ordN() < ordMax()){ const o = leadMake")
rep("ST.ord.acc = ORD.every; } if (ST.ord.list.length >= ordMax())", "ST.ord.acc = ORD.every; } ordDon(); if (ordN() >= ordMax())")

# 3 + 4
a = s.index("function tetOrd(){"); b = s.index("await LDY(0);", a)
s = s[:a] + """const NGUQUA = ['mangcau', 'sung', 'dua', 'dudu', 'xoai'];   /* cầu sung vừa đủ xài */
function tetMam(){ const co = k => unlocked(k) && (!CROPS[k].tree || PLOTS.some(P => ST.plots[P.id] && ST.plots[P.id].crop === k)), ks = NGUQUA.filter(co), du = ks.length === 5;
  if (!du){ for (const k of ['khom', 'vusualr', 'buoi', 'saurieng', 'khe', 'oi']) if (ks.length < 5 && co(k)) ks.push(k); if (ks.length && ks.length < 3) ks.push('duahau'); }   /* không bày chuối: đọc gần giống "chúi" */
  return ks.length >= 2 ? { ks, du } : null; }
function tetOrd(){ const m = tetMam(); if (!m) return null; const items = m.ks.map(k => [k, k === 'duahau' ? 1 : 2]);
  return { id: 'tet' + Date.now(), who: 'Ghe chợ hoa Tết', why: m.du ? 'bày mâm ngũ quả' : 'bày mâm trái cây Tết', items, xu: ordXu(items, 1.6), xp: 3 + items.length * 2, tet: 1 }; }
function tetNbOrd(){ const used = new Set(ST.ord.list.map(o => o.who)), fr = NB.filter(n => !used.has(n)), who = fr.length ? pick(fr) : pick(NB), items = [['duahau', 2], ['cuc', 3]], xu = ordXu(items, ORD.mul);
  return { id: 'tnb' + Date.now(), who, why: 'chưng bàn thờ ngày Tết', items, xu, xp: Math.round(xu / 10), tet: 2 }; }
function tetOrdAdd(o){ ST.ord.list = ST.ord.list.filter(x => x.tet !== o.tet); ST.ord.list.unshift(o); save(); hud(); }   /* đơn Tết bữa trước chưa giao thì đơn mới thay */
""" + s[b:]
rep("const o = tetOrd(); if (o){ ST.ord.tet = dayKey(); ST.ord.list.unshift(o); save(); hud(); } }", "const o = tetOrd(); if (o){ ST.ord.tet = dayKey(); tetOrdAdd(o); } }\n  if (ST.ord && (ST.lv || 1) >= ORD.lv && ST.ord.tetNb !== dayKey()){ ST.ord.tetNb = dayKey(); tetOrdAdd(tetNbOrd()); }")
rep("  if ((ST.lv || 1) >= ORD.lv) h += row(ICON.gio, L135('Đơn bày mâm ngũ quả', 'Five-fruit tray order'), L135('Mỗi ngày ghe chợ hoa đặt một đơn, trả cao', 'One well-paid order from the flower boat each day'));",
    "  if ((ST.lv || 1) >= ORD.lv) h += row(ICON.cuc, L135('Hàng xóm chưng Tết', 'Neighbors decorating for Tet'), L135('Mỗi ngày một nhà đặt cặp dưa hấu với ba chậu cúc, trả cao hơn Chợ', 'Each day one home orders two watermelons and three mum pots, above market price'));\n"
    "  { const m = (ST.lv || 1) >= ORD.lv && tetMam(); if (m) h += row(ICON.gio, m.du ? L135('Đơn bày mâm ngũ quả', 'Five-fruit tray order') : L135('Đơn bày mâm trái cây Tết', 'Tet fruit tray order'), L135('Mỗi ngày ghe chợ hoa đặt một đơn, trả cao', 'One well-paid order from the flower boat each day')); }")
rep("Dưa hấu với cúc còn trong kho vẫn bán ở Chợ như thường.', 'After the 10th the boat leaves. Watermelon and mums left in storage still sell at the market.'", "Dưa hấu với cúc còn trong kho thì bán ở Chợ, lâu lâu hàng xóm cũng hỏi mua.', 'After the 10th the boat leaves. Watermelon and mums left in storage still sell at the market, and neighbors ask for them now and then.'")

# 5
rep("Hai mươi ba tháng Chạp, đưa ông Táo về trời. Ngoại thả ba con cá chép xuống sông cho ông cưỡi lên trời.", "Hai mươi ba tháng Chạp, nhà mình đưa ông Táo về trời. Ngoại cúng dĩa kẹo thèo lèo với bộ cò bay ngựa chạy cho ông đi đường.")

rep("await LDY(0);\nlet LIXI = null;", """await LDY(0);
try { Object.assign(UIEN, { 'Hai mươi ba tháng Chạp, nhà mình đưa ông Táo về trời. Ngoại cúng dĩa kẹo thèo lèo với bộ cò bay ngựa chạy cho ông đi đường.': 'The 23rd of the last lunar month: we send the Kitchen God up to heaven. Grandma offers peanut candy and a paper stork and horse for his trip.',
  'Ghe chợ hoa ghé bến kìa. Mua chậu cúc chậu mai về chưng cho nhà có Tết.': 'The flower boat is at the pier. Bring home a pot of mums or apricot blossom, so the house feels like Tet.', 'Giao thừa rồi. Năm cũ qua, năm mới tới, chúc cả nhà mạnh khỏe, vườn tốt tươi.': "It's New Year's Eve. The old year goes, the new one comes. Good health to all, and a thriving garden.",
  'Mùng Một Tết! Ngoại lì xì lấy hên đầu năm nè.': 'First day of Tet! Here is some lucky money from Grandma to start the year.', 'Ra Giêng rồi, mình làm vườn lại thôi. Năm nay vườn chắc còn tốt hơn năm rồi.': 'The first month is here, back to the garden. It should do even better than last year.', 'Ghe chợ hoa Tết': 'Tet flower boat',
  'mua về bày mâm ngũ quả': 'for a five-fruit tray', 'mua về bày mâm trái cây Tết': 'for a Tet fruit tray', 'mua về chưng bàn thờ ngày Tết': 'for the family altar at Tet', 'mua về ăn cho mát': 'for a cool snack', 'mua về chưng bàn thờ': 'for the family altar' }); } catch (e) {}
let LIXI = null;""")
# hai câu trên bảng Đơn hàng còn tiếng Việt ở bản tiếng Anh; dòng Tiệm Tết dùng hình chậu mai cho khỏi trùng hình
rep('["^(\\\\d+) đơn giao được rồi$", "$1 order(s) ready"]', '["^(\\\\d+) đơn giao được rồi$", "$1 order(s) ready"], ["^(\\\\d+) đơn đang chờ$", "$1 order(s) waiting"]')
rep("'mua về ăn cho mát': 'for a cool snack',", "'mua về ăn cho mát': 'for a cool snack', 'Thiếu món nào thì trồng, nấu thêm món đó': 'Grow or cook whatever is missing',")
rep("h += row(ICON.cuc, L135('Tiệm Tết ngoài Chợ'", "h += row(ICON.maichau, L135('Tiệm Tết ngoài Chợ'")
io.open(dst, 'w', encoding='utf-8').write(s)

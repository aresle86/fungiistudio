# -*- coding: utf-8 -*-
# v197: chế biến đợt C, năm món riêng của cá quý, khách quý đặt (anh Ares duyệt hình 29/12/2026: "Duyệt cả năm").
import io, sys
src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:110])
    s = s.replace(a, b)
H = io.open('mon197-hinh.js', encoding='utf-8').read(); LUAT = io.open('mon197-luat.js', encoding='utf-8').read()
rep("const BUILD = 'v196'", "const BUILD = 'v197'")
rep("  return O;\n};", H + "  return O;\n};")
rep("await LDY(0);\nconst DUONG_PRICE = 5;", LUAT + "await LDY(0);\nconst DUONG_PRICE = 5;")
# --- khô cá dứa nằm trên nong
rep("else if (t.k === 'khocaloc') for (let k = 0; k < 2; k++){", "else if (t.k === 'khocadua') for (let k = 0; k < 2; k++){ M(sph(.06, 7, 5), mix('#C98A6A', '#E08A4A'), (k - .5) * .12, .01, 0, { s: [2.4, .2, .9], r: [0, .3, 0], cast: false }); }\n  else if (t.k === 'khocaloc') for (let k = 0; k < 2; k++){")
# --- đơn khách quý: một lúc một đơn, trả gấp rưỡi; đơn thường không đòi mấy món này
rep("/* ngoài mùa mà hết dưa, hết cúc", """/* v197: khách quý hỏi đúng món của con cá con đang có */
function ordKhach(who){ const open = new Set((ST.ord.list || []).flatMap(o => o.items.map(([k]) => k))), ks = Object.keys(KQM).filter(k => !open.has(k) && (has(k) > 0 || (has(KQM[k]) > 0 && ordCanMake(k)))); if (!ks.length) return null;
  const k = pick(ks), v = ttSell(k); return { id: Date.now() + '' + Math.floor(Math.random() * 1e4), who, why: 'nhà có khách quý', items: [[k, 1]], xu: Math.round(v * 1.5 / 5) * 5, xp: Math.max(3, Math.round(v * 1.5 / 10)), kq: k }; }
/* ngoài mùa mà hết dưa, hết cúc""")
rep("  if (mua() !== 'tet' && !L0.some(o => o.dc) && Math.random() < .3){", "  if (!L0.some(o => o.kq) && Math.random() < .35){ const o = ordKhach(who); if (o) return o; }\n  if (mua() !== 'tet' && !L0.some(o => o.dc) && Math.random() < .3){")
rep("const ok = k => !open.has(k) && ordCanMake(k), pickW", "const ok = k => !open.has(k) && !KQM[k] && ordCanMake(k), pickW")
rep("for (const k of Object.keys(ST.nong.made || {})) if (PHOI[k]) pool.push(k);", "for (const k of Object.keys(ST.nong.made || {})) if (PHOI[k] && !KQM[k]) pool.push(k);")
rep("const dk = Object.keys(DISH).filter(k => lv >= dLv(k) && ST.bep", "const dk = Object.keys(DISH).filter(k => lv >= dLv(k) && !KQM[k] && ST.bep")
rep("const ordWhyOf = o => o.ghe", "const ordWhyOf = o => o.kq && KQM[o.kq] ? L135(`nhà có khách quý, nghe nói con câu được ${GD(KQM[o.kq]).name.toLowerCase()}`, `special guests are coming, and word is you caught a ${(UIEN[GD(KQM[o.kq]).name] || GD(KQM[o.kq]).name).toLowerCase()}`) : o.ghe")
rep("${L135('Mâm cơm', 'Feast')}</em>` : ''}</b><span>${o.mam || o.hen ? '' : 'mua về '}", "${L135('Mâm cơm', 'Feast')}</em>` : ''}${o.kq ? `<em class=\"leadt gq\">${L135('Khách quý', 'Special guest')}</em>` : ''}</b><span>${o.mam || o.hen || o.kq ? '' : 'mua về '}")
rep("goixoai: 'đãi khách', laumam: 'đãi khách', gioqua: 'đem biếu',", "goixoai: 'đãi khách', laumam: 'đãi khách', gioqua: 'đem biếu', khocadua: 'đem biếu',")
# --- lên cấp, tiếng Anh
rep("[[11, 'mamca'], [12, 'goixoai'], [16, 'gioqua'], [18, 'laumam']]", "[[11, 'mamca'], [12, 'goixoai'], [16, 'gioqua'], [18, 'laumam'], [11, 'catrekho'], [13, 'luonum'], [15, 'langnuong'], [17, 'bonghap'], [19, 'khocadua']]")
rep("'Lẩu mắm': 'Mắm hotpot', 'Giỏ quà miệt vườn': 'Garden gift basket',\n", """'Lẩu mắm': 'Mắm hotpot', 'Giỏ quà miệt vườn': 'Garden gift basket',
  'Cá trê kho gừng': 'Ginger-braised catfish', 'Lươn um lá nhàu': 'Eel stewed with noni leaves', 'Cá lăng nướng nghệ': 'Turmeric-grilled catfish', 'Bống tượng hấp xì dầu': 'Steamed goby with soy sauce', 'Khô cá dứa': 'Dried yellowtail catfish',
  'Trê vàng kho với gừng Ngoại trồng sau hè. Lửa riu riu cho nước sắc lại, thơm qua tới nhà bên.': 'Yellow catfish braised with ginger from behind the house. Keep the fire low until the sauce thickens, and the neighbors will smell it.',
  'Lươn um nước cốt dừa, lót lá nhàu hái ngoài mé rạch. Món này hồi xưa Ngoại nấu cho ông ngoại đó con.': 'Eel in coconut milk over noni leaves picked by the creek. Grandma used to cook this for Grandpa, dear.',
  'Cá lăng ướp nghệ nướng than, da vàng ươm, thịt chắc ngọt. Gói lá, kẹp miếng khế chua là hết sảy.': 'Catfish rubbed with turmeric and grilled over charcoal until golden. Wrap it in leaves with a slice of sour starfruit. Nothing beats it.',
  'Bống tượng để nguyên con mà hấp, rưới xì dầu, rải hành gừng lên lưng. Nhà có khách sang mới dọn món này.': 'Steam the goby whole, pour on soy sauce, and scatter ginger and scallions on top. This one comes out only for honored guests.',
  'Cá dứa xẻ ra ướp muối, phơi một nắng, thịt hồng trong như mật. Hồi xưa đây là quà biếu quý nhất xóm.': 'Split, salted and dried in a single day of sun, the flesh turns pink and clear as honey. Long ago it was the finest gift in the village.',
""")
rep('"gioqua": "Garden gift basket"}, UEN = {', '"gioqua": "Garden gift basket", "catrekho": "Ginger-braised catfish", "luonum": "Eel stewed with noni leaves", "langnuong": "Turmeric-grilled catfish", "bonghap": "Steamed goby with soy sauce", "khocadua": "Dried yellowtail catfish"}, UEN = {"ơ": "pot", "thố": "bowl", "cặp": "pair", ')
io.open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))

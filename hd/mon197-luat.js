/* ===== v197: năm món riêng của cá quý. Gừng, nghệ, lá nhàu, xì dầu Ngoại có sẵn trong bếp, không thành món đồ trong kho ===== */
Object.assign(DISH, {
  catrekho: { name: 'Cá trê kho gừng', sell: 155, unit: 'ơ', lv: 11, in: { catre: 1, hanh: 2, ot: 1, duong: 1, cui: 1 }, t: 40 * 60, story: 'Trê vàng kho với gừng Ngoại trồng sau hè. Lửa riu riu cho nước sắc lại, thơm qua tới nhà bên.' },
  luonum: { name: 'Lươn um lá nhàu', sell: 190, unit: 'thố', lv: 13, in: { luon: 1, dua: 1, ot: 1, cui: 1 }, t: 45 * 60, story: 'Lươn um nước cốt dừa, lót lá nhàu hái ngoài mé rạch. Món này hồi xưa Ngoại nấu cho ông ngoại đó con.' },
  langnuong: { name: 'Cá lăng nướng nghệ', sell: 270, unit: 'con', lv: 15, in: { lang: 1, khe: 2, ot: 1, cui: 1 }, t: 30 * 60, story: 'Cá lăng ướp nghệ nướng than, da vàng ươm, thịt chắc ngọt. Gói lá, kẹp miếng khế chua là hết sảy.' },
  bonghap: { name: 'Bống tượng hấp xì dầu', sell: 320, unit: 'dĩa', lv: 17, in: { bongtuong: 1, hanh: 3, ot: 1, cui: 1 }, t: 35 * 60, story: 'Bống tượng để nguyên con mà hấp, rưới xì dầu, rải hành gừng lên lưng. Nhà có khách sang mới dọn món này.' } });
PHOI.khocadua = { name: 'Khô cá dứa', unit: 'cặp', lv: 19, in: { cadua: 1, muoi: 1 }, t: 10 * 3600, sell: 520, story: 'Cá dứa xẻ ra ướp muối, phơi một nắng, thịt hồng trong như mật. Hồi xưa đây là quà biếu quý nhất xóm.' };
NHOM.khoca.q.push('khocadua');
/* món -> con cá của món đó: khách quý chỉ hỏi khi con đang có cá, hay có món nấu sẵn */
const KQM = { catrekho: 'catre', luonum: 'luon', langnuong: 'lang', bonghap: 'bongtuong', khocadua: 'cadua' };

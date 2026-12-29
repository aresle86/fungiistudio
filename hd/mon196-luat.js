/* ===== v196: bốn món vòng hai ===== */
Object.assign(NHOM, {
  hummam: { n: ['hũ mắm', 'jar of mắm'], d: ['Đổi mắm', 'Swap mắm'], l: ['mamca', 'mamtep', 'mamcalinh'], q: [] },
  khoca: { n: ['khô cá', 'dried fish'], d: ['Đổi khô', 'Swap dried fish'], l: ['khocadong', 'khocasac', 'khocaloc'], q: [] },
  mutsay: { n: ['món mứt, sấy', 'dried treats'], d: ['Chọn ba món bỏ giỏ', 'Pick three for the basket'], khac: 1, l: ['mutsung', 'comdua', 'mutdua', 'khesay', 'oisay', 'mutkhe', 'chuoisay', 'xoaisay'], q: [] } });
MUOI.mamca = { name: 'Mắm cá đồng', unit: 'hũ', lv: 11, in: { canho: 4, muoi: 2 }, goc: { canho: 'caro' }, t: 20 * 3600, sell: 75, out: 2, story: 'Cá sặc, cá rô, cá chốt ủ muối với thính, để càng lâu càng thơm. Nhà miệt vườn nào cũng có một hũ dưới chái bếp.' };
Object.assign(DISH, {
  goixoai: { name: 'Gỏi xoài khô cá', sell: 185, unit: 'dĩa', lv: 12, in: { khoca: 1, xoai: 1, ot: 1 }, goc: { khoca: 'khocadong' }, t: 12 * 60, story: 'Xoài sống bào sợi, khô nướng xé nhỏ, trộn nước mắm đường với ớt. Chua, cay, mặn, ngọt đủ hết trong một dĩa.' },
  laumam: { name: 'Lẩu mắm', sell: 235, unit: 'nồi', lv: 18, in: { hummam: 1, cathit: 1, raunau: 3, cui: 1 }, goc: { hummam: 'mamca', cathit: 'caloc', raunau: 'raumuong' }, t: 50 * 60, story: 'Mắm nấu rã lấy nước, thả cá vô, rau trong vườn có gì nhúng nấy. Cả nhà ngồi quanh một nồi, ăn tới tối còn chưa muốn đứng dậy.' } });
SAY.gioqua = { name: 'Giỏ quà miệt vườn', unit: 'giỏ', lv: 16, in: { gio: 1, mutsay: 3 }, goc: { mutsay: 'comdua' }, t: 0, sell: 360, story: 'Giỏ Ngoại đan, mứt với đồ sấy nhà mình làm, cột cái nơ đỏ. Ai đi xa về thăm cũng muốn xách một giỏ.' };

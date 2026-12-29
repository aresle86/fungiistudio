/* v195: ô nguyên liệu nhận theo loại. l = game tự lấy (rẻ lấy trước), q = đồ quý, phải tự tay chọn, w = một phần tính bằng mấy con */
const NHOM = {
  canho: { n: ['cá nhỏ', 'small fish'], d: ['Đổi cá', 'Swap fish'], ca: 1, l: ['caro', 'sacran', 'sacbuom', 'diec', 'chot', 'bongcat', 'keo', 'chach', 'chanhduc'], q: ['rodauvang'] },
  cathit: { n: ['cá thịt', 'big fish'], d: ['Đổi cá', 'Swap fish'], ca: 1, l: ['rophi', 'mevinh', 'he', 'caloc', 'catre', 'thatlat', 'ngat', 'chep'], q: ['lang', 'bongtuong', 'bonglau', 'tra', 'cadua', 'hu', 'locbong'] },
  raunau: { n: ['rau', 'greens'], d: ['Đổi rau', 'Swap greens'], l: ['cai', 'raumuong', 'mongtoi', 'daubap', 'khoqua', 'bau', 'muop', 'daurong'], q: ['raumuongtia', 'mongtoitia', 'khoquarung', 'bauholo', 'muophuong'] },
  traingot: { n: ['trái ngọt', 'sweet fruit'], d: ['Đổi trái', 'Swap fruit'], l: ['mangcau', 'xoai', 'chuoi', 'khom', 'vusualr'], q: ['khommat'] },
  teptuoi: { n: ['tép', 'river shrimp'], d: ['Đổi tép', 'Swap shrimp'], ca: 1, l: ['tep', 'tepphoi'], q: [], w: { tepphoi: 4 } } };
/* goc = nguyên liệu gốc của món, để tính tiền cộng thêm khi nấu bằng đồ ngon hơn */
{ const D195 = { rmluoc: { name: 'Rau luộc', in: { raunau: 4, cui: 1 }, goc: { raunau: 'raumuong' }, story: 'Rau vườn luộc chấm nước mắm ớt. Nước luộc để nguội chan cơm cũng ngọt. Một bó rau mà được hai món đó con.' },
    cakho: { in: { canho: 2, duong: 1, ot: 1, cui: 1 }, goc: { canho: 'caro' }, story: 'Cá đồng kho tộ với nước màu thắng đường, thêm trái ớt cho cay. Kho riu riu tới khi nước kẹo lại, ăn với cơm nóng.' },
    canhchuaca: { name: 'Canh chua cá', in: { cathit: 1, cachua: 2, ot: 1, cui: 1 }, goc: { cathit: 'caloc' }, story: 'Cá con câu ở bến, nấu canh chua với cà, ớt. Má Ngoại nói ai ăn canh này một lần là nhớ miệt vườn hoài.' },
    chathatlat: { name: 'Chả cá', in: { cathit: 1, hanh: 2, cui: 1 }, goc: { cathit: 'thatlat' }, story: 'Cá nạo lấy thịt, quết với hành cho dai rồi chiên vàng. Hồi đó đám tiệc nào cũng có.' },
    sinhtomangcau: { name: 'Sinh tố', in: { traingot: 2, duong: 1 }, goc: { traingot: 'mangcau' }, story: 'Trái chín dầm với đường, bỏ đá bào. Chua chua ngọt ngọt, ai uống cũng khen.' },
    canhbau: { in: { bau: 2, teptuoi: 2, hanh: 1, cui: 1 }, goc: { teptuoi: 'tep' } }, goibuoi: { in: { buoi: 1, teptuoi: 2, ot: 1 }, goc: { teptuoi: 'tep' } } };
  for (const k in D195) Object.assign(DISH[k], D195[k]); PHOI.khocadong.goc = { canho: 'caro' }; }

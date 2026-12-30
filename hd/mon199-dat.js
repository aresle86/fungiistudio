/* v199 cồn nổi: 6 khoảnh, mỗi khoảnh 2×2 ô, chỉ để bày đồ kiểng. Ô của cồn không nằm trong PLOTS nên vườn chưa có cồn không tốn gì thêm */
const CONZ = 14.1, CON = { lv: 26, x: 3.4, z: 21.0, w: 2.55, l: 1.9, gx: .34, gz: .36, gia: [30000, 40000, 55000, 70000, 90000, 115000], thu: [0, 1, 2, 4, 3, 5] };   /* sông cái bắt đầu ở CONZ; tâm cồn; giá theo số khoảnh đã có */
const conO = i => [((i % 3) - 1) * (CON.w + CON.gx), (i < 3 ? -1 : 1) * (CON.l + CON.gz) / 2];   /* tâm khoảnh i (0..5) so với tâm cồn */
const CONG = { pre: 'E', cw: 1.225, cl: .8, gap: .1, rg: .3, cols: 6, n: 24 }, CONP = [];
for (let i = 0; i < 24; i++){ const c = i % 6, r = Math.floor(i / 6), kh = (r >> 1) * 3 + (c >> 1), [ox, oz] = conO(kh), u = CON.x + ox - CON.w / 2, v = CON.z + oz - CON.l / 2, u0 = u + (c & 1) * 1.325, v0 = v + (r & 1) * 1.1; CONP.push({ id: 'E' + (i + 1), b: [u0, v0, u0 + 1.225, v0 + .8], kb: [u, v, u + CON.w, v + CON.l], dau: !(c & 1) && !(r & 1), kh, name: `Cồn nổi · khoảnh ${kh + 1}`, bai: true, co: 1, con: 1, zone: 'con', lv: CON.lv }); }
for (const P of CONP) PL[P.id] = P;

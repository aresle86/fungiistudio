/* ===== v194 · Tết đợt 2: nồi bánh tét, mâm ngũ quả, bốn món đồ Tết, pháo hoa giao thừa (anh Ares duyệt hình 28/12/2026) ===== */
await LDY(0);
const T2 = { cui: 6, lv: 4, don: 4, trai: 5, ban: [4.3, 1.38], noi: [5.5, 1.2] };
const T2DO = { tcuc: ['Hàng cúc trước sân', 'A row of mums', 'Sáu chậu vàng cam hai bên hiên, Tết nào cũng tự bày ra', 'Six yellow and orange pots by the porch, back every Tet'], tdua: ['Cặp dưa hấu dán liễn', 'Watermelon pair', 'Chưng trên bàn cạnh hiên, Tết nào cũng tự bày ra', 'On the table by the porch, back every Tet'], tlong: ['Dây đèn lồng ra bến', 'Lantern strings', 'Tối tới là sáng dọc cầu bến, Tết nào cũng tự treo lên', 'They light the pier at night, back every Tet'], ttac: ['Cặp chậu tắc', 'Kumquat pair', 'Trĩu trái hai bên thềm, Tết nào cũng tự bày ra', 'Full of fruit by the steps, back every Tet'] };
const T2V = { root: null };
/* dựng khi cần tới (vô mùa Tết, hay còn nồi bánh chưa vớt), ngoài mùa không tốn gì */
const T2B = (() => {
  const hz = Math.PI / 2, out = { khoi: [], lua: null };
  const lat = (pts, n = 12) => new T.LatheGeometry(pts.map(([a, b]) => new T.Vector2(a, b)), n);
  const seg = (a, b, r0, r1, c, p, o = {}) => { const A = new T.Vector3(...a), B = new T.Vector3(...b), m = M(cyl(r1, r0, A.distanceTo(B), 6), c, 0, 0, 0, { p, ...o }); m.position.copy(A).lerp(B, .5); m.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), B.sub(A).normalize()); return m; };
  const lien = (chu, w = 128) => { const cv = document.createElement('canvas'); cv.width = cv.height = w; const c = cv.getContext('2d'); c.translate(w / 2, w / 2); c.save(); c.rotate(Math.PI / 4); const a = w * .66; c.fillStyle = '#D3202C'; c.fillRect(-a / 2, -a / 2, a, a); c.strokeStyle = '#F6D04D'; c.lineWidth = w * .03; c.strokeRect(-a / 2 + w * .045, -a / 2 + w * .045, a - w * .09, a - w * .09); c.restore(); c.fillStyle = '#FFDF5A'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = Math.round(w * (chu.length > 4 ? .185 : .27)) + 'px "Paytone One", sans-serif'; c.fillText(chu, 0, w * .01); const t = new T.CanvasTexture(cv); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 4; return new T.MeshStandardMaterial({ map: t, transparent: true, roughness: .8 }); };

  /* ---- trái dưa hấu nằm, vỏ hai sắc xanh, dán liễn ---- */
  const duaH = (x, y, z, s, chu, p, ry = Math.PI / 4) => { const g = G(x, y, z, ry, p); const n = 14, r = .1 * s, geo = new T.SphereGeometry(r, n, 10).toNonIndexed(), co = []; const A = new T.Color('#2F6B2E'), B = new T.Color('#6FA548'), ps2 = geo.attributes.position;
    for (let i = 0; i < ps2.count; i += 3){ const cx = (ps2.getX(i) + ps2.getX(i + 1) + ps2.getX(i + 2)) / 3, cz = (ps2.getZ(i) + ps2.getZ(i + 1) + ps2.getZ(i + 2)) / 3, k = Math.floor((Math.atan2(cz, cx) + 9.4248) / (6.2832 / n) + .001) % 2 ? A : B; for (let j = 0; j < 3; j++) co.push(k.r, k.g, k.b); }
    geo.setAttribute('color', new T.Float32BufferAttribute(co, 3)); const m = new T.Mesh(geo, new T.MeshStandardMaterial({ vertexColors: true, flatShading: true, roughness: .75 })); m.rotation.z = hz; m.scale.set(1, 1.32, 1); m.position.y = r; m.castShadow = m.receiveShadow = true; g.add(m);
    M(cyl(.006 * s, .009 * s, .05 * s, 5), '#7C8F3A', -.145 * s, r + .012 * s, 0, { p: g, r: [0, 0, .9], cast: false });
    const l = new T.Mesh(new T.PlaneGeometry(.19 * s, .19 * s), lien(chu)); l.position.set(0, r + .02 * s, r * 1.03); l.rotation.x = -.16; l.userData.keep = true; m.userData.keep = true; g.add(l); return g; };

  const banTho = q => {
    M(box(.98, .035, .36), '#7A3F22', 0, .27, 0, { p: q }); M(box(.9, .06, .3), '#5E2E18', 0, .225, 0, { p: q }); for (const sx of [-.42, .42]) for (const sz of [-.13, .13]) M(box(.045, .25, .045), '#5E2E18', sx, .11, sz, { p: q });
    M(box(.34, .008, .38), '#C8202A', 0, .291, 0, { p: q, cast: false }); M(box(.34, .13, .008), '#C8202A', 0, .225, .184, { p: q, cast: false }); M(box(.34, .014, .01), '#F2C230', 0, .168, .186, { p: q, cast: false });
  };
  const mam = q => {
    const d = G(0, .295, 0, 0, q); M(lat([[0, 0], [.085, 0], [.075, .02], [.035, .04], [.035, .07], [.12, .09], [.185, .125], [.175, .13], [0, .1]], 16), '#F3EEDF', 0, 0, 0, { p: d }); M(new T.TorusGeometry(.182, .007, 4, 20), '#3E6FA8', 0, .127, 0, { p: d, r: [hz, 0, 0], cast: false });
    const F = G(0, .125, 0, Math.PI / 4, d);
    /* dừa xanh, đu đủ, xoài, mãng cầu, chùm sung */
    M(ico(.085, 1), '#5E9A3E', -.075, .07, -.035, { p: F, s: [1, 1.08, 1] }); M(cone(.03, .03, 5), '#8A6A3A', -.075, .165, -.035, { p: F, cast: false });
    M(lat([[0, 0], [.035, .015], [.066, .07], [.06, .13], [.032, .185], [.01, .21], [0, .212]], 9), '#F0A02E', .07, .02, -.05, { p: F, r: [-.12, 0, -.2] }); M(cyl(.006, .009, .03, 5), '#6B8A3A', .115, .235, -.077, { p: F, cast: false });
    for (const [x, y, z, rz] of [[.105, .035, .055, -.5], [.04, .03, .115, .35]]) M(ico(.052, 1), '#F6C632', x, y, z, { p: F, s: [1.3, .92, .9], r: [0, .5, rz] });
    { const mc = G(-.065, .045, .085, 0, F); M(ico(.066, 1), '#7FB04E', 0, 0, 0, { p: mc }); for (let i = 0; i < 26; i++){ const v = Math.acos(1 - 2 * (i + .5) / 26), u = i * 2.4; M(ico(.017, 0), i % 3 ? '#93C160' : '#6B9C42', Math.sin(v) * Math.cos(u) * .062, Math.cos(v) * .062, Math.sin(v) * Math.sin(u) * .062, { p: mc, cast: false }); } }
    { const sg = G(0, .165, .02, 0, F); seg([0, .05, 0], [0, -.05, .02], .007, .006, '#7A5A3A', sg, { cast: false }); for (let i = 0; i < 15; i++){ const u = i * 2.4, k = i / 15; M(ico(.021, 0), i % 4 ? '#B9573A' : '#8FA848', Math.cos(u) * (.018 + k * .036), .04 - k * .095, Math.sin(u) * (.018 + k * .036) + .012, { p: sg, cast: false }); } for (let i = 0; i < 3; i++) leaf(sg, .085, .045, '#4E8E3A', i * 2.1 + .5, .6, { y: .045, cast: false }); }
    M(lat([[0, 0], [.022, 0], [.03, .03], [.026, .05], [0, .045]], 8), '#C99A3A', 0, .295, .145, { p: q }); for (const k of [-.008, 0, .008]) M(cyl(.0025, .0025, .075, 3), '#C8402A', k, .37, .145, { p: q, cast: false, r: [0, 0, -k * 12] });
  };
  const dua = (q, kc = .345) => { for (const [x, c] of [[-kc, 'Phước'], [kc, 'Lộc']]){ M(cyl(.075, .09, .03, 10), '#C99A3A', x, .3, 0, { p: q }); duaH(x, .31, 0, 1.15, c, q, .1); } };
  const pot = (x, z, s, c, g) => { const b = G(x, 0, z, R(0, 6), g); b.scale.setScalar(s); M(lat([[0, 0], [.07, 0], [.095, .11], [.108, .115], [.108, .135], [.088, .135], [0, .125]], 10), '#B5553A', 0, 0, 0, { p: b }); for (let i = 0; i < 10; i++) leaf(b, .1, .05, pick(['#4F8A3A', '#3F7A32']), i * .63, R(.1, .5), { y: .14, cast: false }); M(ico(.12, 1), '#4F8A3A', 0, .2, 0, { p: b, s: [1, .8, 1] });
      for (let i = 0; i < 78; i++){ const v = Math.acos(1 - 1.12 * (i + .5) / 78), u = i * 2.39996, r = .136 + R(-.004, .006); M(ico(R(.019, .024), 0), pick(c), Math.sin(v) * Math.cos(u) * r, .2 + Math.cos(v) * r * .84, Math.sin(v) * Math.sin(u) * r, { p: b, cast: i % 6 === 0, r: [R(0, 3), R(0, 3), 0] }); } };
    const V = ['#F8CB2E', '#F2B01E', '#FFD94F', '#F8CB2E'], C2 = ['#F0892A', '#E8741E', '#F6A03A'];
  const tac = (x, z, g, s = .8) => { const b = G(x, 0, z, R(0, 6), g); b.scale.setScalar(s); M(lat([[0, 0], [.1, 0], [.14, .15], [.158, .155], [.158, .185], [.13, .185], [0, .17]], 12), '#2E6F68', 0, 0, 0, { p: b }); M(new T.TorusGeometry(.146, .006, 3, 14), '#E9DDBB', 0, .13, 0, { p: b, r: [hz, 0, 0], cast: false }); seg([0, .16, 0], [.01, .34, 0], .02, .016, '#6B4A2E', b);
      const H = .56, y0 = .27, rad = t => .185 * Math.pow(1 - t, .75) + .025; for (let i = 0; i < 5; i++){ const t = i / 5; M(ico(rad(t) * .93, 1), i % 2 ? '#3C7D35' : '#357030', 0, y0 + .06 + t * H, 0, { p: b, s: [1, .8, 1] }); }
      for (let i = 0; i < 70; i++){ const t = (i + .5) / 70, u = i * 2.4, r = rad(t) * .95; leaf(b, .062, .034, pick(['#3C7D35', '#4E9140', '#2F6B2E']), -u, R(-.1, .7), { x: r, y: y0 + .02 + t * H, cast: false }); }
      for (let i = 0; i < 44; i++){ const t = (i + .3) / 46, u = i * 2.4 + 1, r = rad(t) + .012; M(ico(.0235, 1), i % 5 ? '#F58A1F' : '#F9B13A', Math.cos(u) * r, y0 + .015 + t * H, Math.sin(u) * r, { p: b, cast: false }); }
      const no = G(0, .2, 0, 0, b); M(new T.TorusGeometry(.024, .008, 4, 10), '#D3202C', 0, .03, .026, { p: no, cast: false }); };
  const LM = [['#D8262E', '#F02A10'], ['#F2B01E', '#F08A10']].map(([c, e]) => new T.MeshStandardMaterial({ color: c, emissive: e, emissiveIntensity: .2, roughness: .6, flatShading: true }));
    const den = (x, y, z, k, g, s = 1) => { const b = G(x, y, z, 0, g); M(cyl(.003, .003, .05, 3), '#3A2617', 0, .025, 0, { p: b, cast: false }); const m = new T.Mesh(new T.SphereGeometry(.062 * s, 10, 7), LM[k]); m.scale.y = 1.12; m.position.y = -.065 * s; m.castShadow = true; b.add(m); for (const yy of [.004, -.134]) M(cyl(.03 * s, .03 * s, .018, 8), '#F2C230', 0, yy * s, 0, { p: b, cast: false }); M(cyl(.007, .002, .06 * s, 4), '#F2C230', 0, -.17 * s, 0, { p: b, cast: false }); };
  const day = g => {
    const zs = [R0 - 1.25, R0 - .1, R0 + 1.3], H = .98; for (const sx of [-.36, .36]){ const x = 2.6 + sx; for (const z of zs){ seg([x, z < R0 - 1 ? 0 : -.05, z], [x, H + .05, z], .02, .016, C.bamboo, g); M(ico(.024, 0), '#C9952A', x, H + .06, z, { p: g, cast: false }); }
      for (let i = 0; i < 2; i++){ const a = zs[i], b = zs[i + 1], y = t => H - Math.sin(t * Math.PI) * .13; for (let k = 0; k < 8; k++) seg([x, y(k / 8), a + (b - a) * k / 8], [x, y((k + 1) / 8), a + (b - a) * (k + 1) / 8], .005, .005, '#4A2F1E', g, { cast: false }); for (let k = 1; k <= 3; k++){ const t = k / 4; den(x, y(t) - .045, a + (b - a) * t, (k + (sx > 0 ? 1 : 0) + i) % 2, g); } } }
  };
  const noi = q => {
    M(cyl(.44, .47, .012, 14), '#7A6248', 0, .006, 0, { p: q, cast: false }); M(cyl(.3, .32, .012, 12), '#4A3A2E', 0, .014, 0, { p: q, cast: false });
    for (let i = 0; i < 3; i++){ const a = i * 2.094 + .5; M(box(.12, .17, .15), ['#A67458', '#94654C', '#B08064'][i], Math.cos(a) * .22, .09, Math.sin(a) * .22, { p: q, r: [0, -a, 0] }); }
    const NOI = new T.MeshStandardMaterial({ color: '#A9AEB2', roughness: .5, metalness: .25, flatShading: true }), MUOI = new T.MeshStandardMaterial({ color: '#4B4643', roughness: .9, flatShading: true });
    M(lat([[0, 0], [.2, 0], [.235, .035], [.24, .15]], 16), MUOI, 0, .175, 0, { p: q }); M(lat([[.24, .15], [.242, .36], [.262, .37], [.262, .385], [.232, .385]], 16), NOI, 0, .175, 0, { p: q });
    for (const s of [-1, 1]) M(new T.TorusGeometry(.045, .011, 4, 8, Math.PI), '#8A8F93', s * .245, .465, 0, { p: q, r: [0, 0, -s * hz] });
    const nap = G(.0, .56, 0, 0, q); M(lat([[.25, 0], [.245, .018], [.14, .055], [.03, .07], [0, .07]], 16), NOI, 0, 0, 0, { p: nap }); M(cyl(.022, .016, .035, 7), '#5E4128', 0, .085, 0, { p: nap });
    /* củi chụm, than hồng, lửa */
    for (const [a, l, c] of [[.95, .5, '#7A4E2E'], [.6, .46, '#8A5D3B'], [2.75, .42, '#7A4E2E'], [4.75, .44, '#6B4529'], [1.35, .4, '#94683F']]){ seg([Math.cos(a) * .09, .06, Math.sin(a) * .09], [Math.cos(a) * l, .035, Math.sin(a) * l], .026, .03, c, q); }
    const LUA = [['#FF7A1E', '#FF5A10'], ['#FFC23A', '#FFA51E']].map(([c, e]) => new T.MeshStandardMaterial({ color: c, emissive: e, emissiveIntensity: 1.1, roughness: 1, flatShading: true })); for (let i = 0; i < 11; i++){ const a = i * 2.4, r = .06 + (i % 4) * .045; const m = M(cone(.035 + (i % 3) * .008, .13 + (i % 4) * .025, 5), LUA[i % 2], Math.cos(a) * r, .09 + (i % 3) * .01, Math.sin(a) * r, { p: q, cast: false, r: [0, a, .1] }); m.receiveShadow = false; }
    out.lua = LUA;
    const KH = new T.MeshStandardMaterial({ color: '#FFFFFF', emissive: '#FFFFFF', emissiveIntensity: .25, transparent: true, opacity: .3, flatShading: true, depthWrite: false }); for (const [x, y, z, s] of [[.05, .72, 0, .06], [-.02, .84, .03, .08], [.06, .99, .02, .095], [0, 1.16, .05, .075]]) { const k = M(ico(s, 1), KH, x, y, z, { p: q, cast: false }); k.userData.keep = true; out.khoi.push(k); }
    { const w = G(.62, 0, -.18, .35, q); [[-.075, .035], [0, .035], [.075, .035], [-.038, .098], [.038, .098], [0, .16]].forEach(([x, y], i) => { M(cyl(.034, .034, .36, 7), ['#8A5D3B', '#7A4E2E', '#94683F'][i % 3], x, y, 0, { p: w, r: [hz, 0, 0] }); M(cyl(.027, .027, .364, 7), '#D9B480', x, y, 0, { p: w, r: [hz, 0, 0], cast: false }); }); }
    { const s = G(-.42, 0, .46, .5, q); M(box(.24, .03, .17), '#B48560', 0, .15, 0, { p: s }); for (const a of [-.09, .09]) for (const b of [-.055, .055]) M(box(.025, .14, .025), '#8A5D3B', a, .07, b, { p: s }); }  };
  const don = (x, y, z, p, r) => { const b = G(x, y, z, 0, p); if (r) b.rotation.set(...r); M(cyl(.05, .05, .25, 9), '#3F7434', 0, 0, 0, { p: b }); for (const s of [-1, 1]) M(sph(.049, 9, 5), '#386A2F', 0, s * .122, 0, { p: b, s: [1, .55, 1], cast: false }); for (let i = -3; i <= 3; i++) M(new T.TorusGeometry(.0515, .0048, 3, 10), '#E3D29A', 0, i * .034, 0, { p: b, r: [hz, 0, 0], cast: false }); for (const a of [0, hz]) M(box(.008, .255, .106), '#E3D29A', 0, 0, 0, { p: b, r: [0, a, 0], cast: false }); return b; };
  const banh = q => {
    for (const x of [-.42, .42]){ seg([x - .07, 0, 0], [x + .03, .84, 0], .018, .015, C.bamboo, q); seg([x + .07, 0, 0], [x - .03, .84, 0], .018, .015, C.bamboo, q); } seg([-.56, .775, 0], [.56, .775, 0], .018, .016, C.bamboo, q);
    [-.27, -.09, .09, .27].forEach((x, i) => { seg([x, .78, 0], [x, .62, 0], .005, .005, '#E3D29A', q, { cast: false }); don(x, .49, 0, q, [0, i * .7, 0]); });
    const t = G(0, 0, .42, .2, q); M(box(.52, .03, .32), '#B48560', 0, .17, 0, { p: t }); for (const a of [-.22, .22]) for (const b of [-.12, .12]) M(box(.03, .16, .03), '#8A5D3B', a, .08, b, { p: t });
    /* dĩa bánh cắt khoanh: nếp quanh nhân chuối */
    M(lat([[0, 0], [.07, 0], [.13, .022], [.125, .028], [0, .012]], 14), '#F3EEDF', 0, .185, 0, { p: t }); for (let i = 0; i < 5; i++){ const a = i * 1.257, x = Math.cos(a) * .06, z = Math.sin(a) * .06, k = G(x, .212, z, -a, t); k.rotation.z = -.35; M(cyl(.047, .047, .02, 10), '#F1EBCB', 0, 0, 0, { p: k, cast: false }); M(cyl(.0475, .0475, .006, 10), '#7FA052', 0, -.008, 0, { p: k, cast: false }); M(cyl(.02, .02, .022, 7), '#C25A4A', 0, .001, 0, { p: k, cast: false }); }  };
  return { out, banTho, mam, dua, pot, V, C2, tac, LM, den, day, noi, don, banh }; })();

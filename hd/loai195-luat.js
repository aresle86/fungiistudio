/* ===== v195: chọn đồ nấu theo loại ===== */
const coK = k => STORE(k)[k] || 0;
/* món đang có người đặt thì để lại sau cùng, kẻo nấu mất hàng của đơn */
function donDoi(k){ try { const L = ((ST.ord && ST.ord.list) || []).slice(); if (gheOn() && ST.ghe.o) L.push(ST.ghe.o); return L.some(o => (o.items || []).some(([x]) => x === k)) ? 1 : 0; } catch (e) { return 0; } }
const nhomXep = g => NHOM[g].l.filter(k => coK(k) > 0).map(k => [k, donDoi(k), GD(k).sell, coK(k)]).sort((a, b) => a[1] - b[1] || a[2] - b[2] || b[3] - a[3]).map(x => x[0]);
const nhomN = g => { const N = NHOM[g]; return N.l.reduce((a, k) => a + coK(k) * ((N.w && N.w[k]) || 1), 0); };
const has = k => NHOM[k] ? nhomN(k) : coK(k);
function nhomLay(g, n, uu){ const N = NHOM[g], W = k => (N.w && N.w[k]) || 1, L = nhomXep(g), o = {}; let r = n;
  if (uu && (N.l.includes(uu) || N.q.includes(uu)) && coK(uu) > 0){ const i = L.indexOf(uu); if (i >= 0) L.splice(i, 1); L.unshift(uu); }
  if (N.w){ const k = L.find(x => coK(x) * W(x) >= n); return k ? { [k]: Math.ceil(n / W(k)) } : null; }
  for (const k of L){ if (r <= 0) break; const q = Math.min(coK(k), r); o[k] = q; r -= q; } return r <= 0 ? o : null; }
const NLX = 1, nlGia = k => QUY[k] ? CROPS[QUY[k].base].sell * (1 + 2.6 / NLX) : GD(k).sell;
/* đồ nấu thật của món k: { in, b: tiền cộng thêm, co: món có ô theo loại, tn: loài lấy từ ô đó } */
function monNL(k, inp, uu){ const d = GD(k), o = {}, tn = {}; let b = 0, co = 0;
  for (const [j, q] of Object.entries(inp || d.in)){ if (!NHOM[j]){ o[j] = (o[j] || 0) + q; continue; } co = 1; const r = nhomLay(j, q, uu); if (!r){ o[j] = q; continue; }
    let v = 0; for (const x in r){ o[x] = (o[x] || 0) + r[x]; tn[x] = 1; v += nlGia(x) * r[x]; } b += Math.max(0, Math.round((v - GD(d.goc[j]).sell * q) * NLX)); }
  return { in: o, b, co, tn }; }
const nlUu = k => (SHEET && SHEET.nl && SHEET.nl[k]) || null, nlXong = k => { if (SHEET && SHEET.nl) delete SHEET.nl[k]; };
const nlTra = (k, n) => n && n.in ? n.in : Object.fromEntries(Object.entries(DISH[k].in).map(([j, q]) => [NHOM[j] ? DISH[k].goc[j] : j, q]));   /* hàng chờ cũ chưa ghi loài thì trả đồ gốc */
/* dải đổi cá, đổi rau dưới món: chỉ hiện khi có từ hai loài hay có đồ quý */
function nlDai(k, M){ let h = ''; for (const j in GD(k).in){ const N = NHOM[j]; if (!N) continue; const Q = N.q.filter(x => coK(x) > 0), L = nhomXep(j).concat(Q); if (!Q.length && (L.length < 2 || !nhomLay(j, GD(k).in[j]))) continue;
    h += `<div class="nls"><span>${L135(...N.d)}${Q.length ? L135(' · ô vàng là đồ quý, bán cao hơn', ' · gold ones are prized and sell higher') : ''}</span>${L.map(x => `<button class="nlc${M.tn[x] ? ' on' : ''}${Q.includes(x) ? ' q' : ''}" data-a="nlchon" data-k="${k}:${x}" aria-pressed="${!!M.tn[x]}" aria-label="${GD(x).name}"><img src="${ICON[x]}" alt=""><i>${coK(x)}</i></button>`).join('')}</div>`; } return h; }
function nlRows(R){ const o = {}; for (const k in R){ const d = R[k], k0 = d.k0 || k; if (!Object.keys(d.in || {}).some(j => NHOM[j])){ o[k] = d; continue; } const M = monNL(k0, d.in, nlUu(k0)); o[k] = { ...d, in: M.in, sell: d.sell + M.b, tn: M.tn, nl: k === k0 ? nlDai(k0, M) : '' }; } return o; }
/* món nấu bằng đồ ngon: ghi sổ tiền cộng thêm, bán ra mới trả */
function gbqCong(k, n, b){ if (!b) return; const G = ST.gbq = ST.gbq || {}, L = G[k] = G[k] || { n: 0, s: 0, c: 0 }; L.n += n; L.s += b; }
const gbqGia = (k, n) => { const L = (ST.gbq || {})[k]; return L && L.n > 0 ? (n >= L.n ? L.s : Math.round(L.s / L.n * n)) : 0; };
/* ===== v195: tép bám rễ lục bình ===== */
function tepDinh(){ if (!cauOn() || kCap() - kUsed() < 3) return 0; const n = 1, L = ST.fishLog.tep = ST.fishLog.tep || { n: 0, max: 0 }; ST.inv.tep = (ST.inv.tep || 0) + n; L.n += n; L.max = Math.max(L.max, Math.round((.01 + Math.random() * .02) * 100) / 100); return n; }
/* ===== v195: "Làm được gì" ===== */
let LAMK = null; const LAMST = { bep: ['Bếp', 'Kitchen'], quay: ['Quầy nước', 'Drink stall'], nong: ['Nong phơi', 'Drying tray'], khap: ['Khạp muối', 'Pickling jar'], say: ['Lò sấy', 'Drying oven'], gio: ['Hiên nhà', 'Porch'] };
function lamDuoc(k){ const lv = ST.lv || 1, q = QUY[k] ? QUY[k].base : null, o = [], co = (inp, bep) => Object.keys(inp || {}).some(j => j === k || (NHOM[j] ? NHOM[j].l.includes(k) || NHOM[j].q.includes(k) : !!q && bep && j === q));
  if (lv >= BEP.lv) for (const r in DISH){ const d = DISH[r]; if (lv < dLv(r) || (d.nuoc && lv < QN.lv)) continue; const kem = KEM[r] === k; if (kem || co(d.in, !d.nuoc)) o.push({ r, st: d.nuoc ? 'quay' : 'bep', kem }); }
  for (const [st, R] of [['nong', PHOI], ['khap', MUOI], ['say', sayR()]]) if (objOn(st)) for (const r in R) if (r !== 'gio' && lv >= (R[r].lv || 1) && co(R[r].in)) o.push({ r, st });
  if (k === 'lucbinhkho' && gioOn()) o.push({ r: 'gio', st: 'gio' }); return o; }
function lamDu(o, k){ if (o.r === 'gio') return has('lucbinhkho') >= GIO.need; const d = o.st === 'say' ? sayR()[o.r] : GD(o.r), g = QUY[k] && !Object.keys(d.in).some(j => NHOM[j] && NHOM[j].q.includes(k)) ? gqSub(o.r) : null; return canIn(monNL(o.r, g ? g.in : d.in, k).in); }
const lamNut = (k, at) => { const n = lamDuoc(k).length; return n ? `<button class="lam${LAMK === k ? ' on' : ''}" data-${at}="lamgi" data-k="${k}" aria-expanded="${LAMK === k}">${L135(`Làm được ${n} món`, `Makes ${n} thing${n > 1 ? 's' : ''}`)}</button>` : ''; };
function lamBang(k, at){ if (LAMK !== k) return ''; const L = lamDuoc(k).map(o => ({ ...o, du: lamDu(o, k) })).sort((a, b) => b.du - a.du);
  return `<div class="lamb">${L.map(o => `<button class="lamc${o.du ? ' du' : ''}" data-${at}="lamdi" data-k="${o.st}:${o.r}"><img src="${ICON[o.r]}" alt=""><span><b>${GD(o.r).name}</b><small>${L135(...LAMST[o.st])}${o.kem ? L135(' · nấu kèm', ' · as a side') : ''}${o.du ? L135(' · đủ đồ rồi', ' · ready to make') : ''}</small></span></button>`).join('')}</div>`; }
/* chạm món nào thì tới đúng chỗ làm, mở sẵn danh sách và kéo tới món đó */
function lamDi(v){ const [st, r] = v.split(':'); if (st === 'gio') return openSheet('gio'); const own = st === 'bep' ? ST.bep && ST.bep.lit : st === 'quay' ? qnOn() : ST[st] && ST[st].own;
  if (!own){ if (st === 'bep' || st === 'quay') openSheet('bep'); else { openSheet('cho'); SHEET.tab = 'mua'; renderSheet(); } return; }
  openSheet(st); const A = st === 'bep' ? ST.bep.pots : st === 'quay' ? ST.qn.pots : st === 'khap' ? ST.khap.jars : ST[st].trays; let i = A.findIndex(x => !x);
  if (i < 0){ if (st === 'bep' && (ST.bep.q || []).length < bepQCap()) i = -1; else return toast(L135('Chỗ này đang bận hết, lấy món xong ra rồi làm tiếp nghe con.', 'Everything here is busy. Take the finished ones out first, dear.'), 'dan'); }
  SHEET.pick = i; renderSheet(); requestAnimationFrame(() => { const e = shB.querySelector(`.rpk[data-k="${r}"]`); if (e){ e.scrollIntoView({ block: 'center' }); e.classList.add('nhay'); } }); }
function bepCan(k){ return canIn(monNL(k).in); }

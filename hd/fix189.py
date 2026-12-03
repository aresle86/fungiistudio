# -*- coding: utf-8 -*-
# v189: phần cá trong ao đổi từ câu viết một lèo sang hàng thẻ (anh Ares chọn cách A).
# v188 kể đúng tên loài nhưng nhét hết vô một câu: được cá gì, con nào chưa tới ngày,
# vớt thêm được gì — ba chuyện khác nhau trong một dòng, phải đọc hết mới lọc ra cái cần.
# v189 tách ra: mỗi loài một thẻ có hình cá. Thẻ xanh là lớn rồi, thẻ kem là còn nuôi và
# ghi luôn còn bao lâu. Câu chữ dưới nút chỉ còn giữ chuyện cá đẻ với mấy thứ vớt kèm.
# Mỗi loài nhiều nhất hai thẻ (một lớn rồi, một còn nuôi), nên hàng thẻ không bao giờ
# dài quá 12 thẻ dù ao lớn 15 con. Thẻ còn nuôi ghi giờ của con sớm nhất trong thẻ, và
# nói rõ đó là "con đầu" khi thẻ gom nhiều con — không nói dối về con còn lại.
# Màu thẻ lấy nguyên từ bảng màu có sẵn (#F3FBE9/#B9DB9A/#4F7D44 của .slot.done,
# #FFFBF2/#EFE3C8/#8A5D3B của .ulk), không đặt màu mới.
import io, sys
src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:90])
    s = s.replace(a, b)

rep("const BUILD = 'v188'", "const BUILD = 'v189'")

# 1. kiểu thẻ cá: y hệt dáng viên thuốc của .ulk, chỉ đổi màu cho hai trạng thái
rep(".ulk img{width:28px;height:28px}",
    ".ulk img{width:28px;height:28px}\n"
    ".aof{display:flex;flex-wrap:wrap;gap:8px}"
    ".aof span{display:inline-flex;align-items:center;gap:4px;padding:4px 12px 4px 4px;border-radius:999px;background:#F3FBE9;box-shadow:inset 0 0 0 1.5px #B9DB9A;font-size:13px;font-weight:800;color:#4F7D44}"
    ".aof img{width:28px;height:28px}"
    ".aof span.wait{background:#FFFBF2;box-shadow:inset 0 0 0 1.5px #EFE3C8;color:#8A5D3B}"
    ".aof span.wait img{opacity:.6}")

# 2. bỏ aoLoi (không ai gọi nữa), thay bằng aoHang dựng hàng thẻ
cu_aoloi = u"""const aoLoi = fs => { const ks = fs.map(f => f.k), de = aoDeK(ks); return de.length ? L135(`${aoKe(ks)}, cá đẻ thêm ${aoKe(de)}`, `${aoKe(ks)} — the fish also spawned ${aoKe(de)}`) : L135(`${aoKe(ks)} · cứ hai con nuôi lớn mới có thêm một con cá đẻ`, `${aoKe(ks)} · every two raised give one extra young`); };"""

moi_aohang = u"""const aoHang = nu => { if (!nu.length) return ''; const now = Date.now(), gr = AONUOI / (ST.spd || 1), m = {}, o = [];
  for (const f of nu){ const l = aoReady(f) ? 0 : Math.max(1, gr - (now - f.t)), id = f.k + (l ? '|cho' : ''); if (!m[id]){ m[id] = { k: f.k, l, n: 0 }; o.push(id); } const c = m[id]; c.n++; if (l && l < c.l) c.l = l; }
  o.sort((a, b) => (m[a].l || -1) - (m[b].l || -1));   /* lớn rồi đứng trước, rồi tới con sắp đủ ngày nhất */
  return '<div class="aof">' + o.map(id => { const c = m[id], t = c.l ? fmtT(Math.ceil(c.l / 1000)) : ''; return `<span class="${c.l ? 'wait' : ''}"><img src="${ICON[c.k]}" alt="">${c.n} ${aoTen(c.k)}${c.l ? (c.n > 1 ? L135(` · con đầu còn ${t}`, ` · first in ${t}`) : L135(` · còn ${t}`, ` · ${t} left`)) : ''}</span>`; }).join('') + '</div>'; };"""

rep(cu_aoloi, moi_aohang)

# 3. sổ ao: hàng thẻ nằm trên nút kéo lưới; câu chữ chỉ còn chuyện cá đẻ
rep(u"""  h += UX.title('Nuôi cá', `${nu.length}/${T0.cap} con`); if (rd){""",
    u"""  h += UX.title('Nuôi cá', `${nu.length}/${T0.cap} con`) + aoHang(nu); if (rd){""")

rep(u"""h += `<div class="note">${L135(`Cá lớn rồi, kéo lưới được ${aoLoi(rdy)}.`, `Fish are grown; the net brings ${aoLoi(rdy)}.`)}${non.length ? L135(` Trong ao còn ${aoKe(non.map(f => f.k))} nuôi chưa đủ ngày.`, ` Still growing: ${aoKe(non.map(f => f.k))}.`) : ''}${aoThem()}</div>`; }""",
    u"""const de = aoDeK(rdy.map(f => f.k)); h += `<div class="note">${de.length ? L135(`Cá đẻ thêm ${aoKe(de)} nữa.`, `The fish also spawned ${aoKe(de)}.`) : L135('Cứ hai con nuôi lớn mới có thêm một con cá đẻ.', 'Every two raised give one extra young.')}${aoThem()}</div>`; }""")

rep(u"""else if (nu.length){ const l = Math.max(0, Math.min(...nu.map(f => AONUOI / (ST.spd || 1) - (Date.now() - f.t)))); h += `<div class="note">${L135(`Mẻ đầu lớn sau ${fmtT(Math.ceil(l / 1000))}. Nuôi đủ một ngày thì kéo lưới được ${aoLoi(nu)}.`, `First batch grown in ${fmtT(Math.ceil(l / 1000))}. Raise them a full day and the net brings ${aoLoi(nu)}.`)}${aoThem()}</div>`; }""",
    u"""else if (nu.length){ h += `<div class="note">${L135('Nuôi đủ một ngày là kéo lưới được. Cứ hai con nuôi lớn thì cá đẻ thêm một con.', 'A full day of raising and the net is ready. Every two raised give one extra young.')}${aoThem()}</div>`; }""")

# non không còn ai dùng
rep("nu = aoNuoi(), rdy = nu.filter(aoReady), rd = rdy.length, non = nu.filter(f => !aoReady(f)), D = AOT[tier + 1];",
    "nu = aoNuoi(), rdy = nu.filter(aoReady), rd = rdy.length, D = AOT[tier + 1];")

io.open(dst, 'w', encoding='utf-8').write(s)
print('xong', dst, len(s), 'ky tu')

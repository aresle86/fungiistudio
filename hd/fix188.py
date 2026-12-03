# -*- coding: utf-8 -*-
# v188: kéo lưới phải nói rõ được cá gì.
# Người chơi báo: "kéo lưới lên ko biết đc cá gì cả". Đúng — ao nuôi tới 6 loài
# (cá rô đồng, cá sặc rằn, cá rô phi, cá lóc, cá trê vàng, cá tra lớn) nhưng từ
# lúc thả tới lúc kéo, game chỉ đếm số con: "Nuôi cá 5/6 con", "Kéo lưới · 5 con",
# "Kéo lưới được 5 con cá". Không chỗ nào kể tên loài. Cá vô kho im lặng.
# Sửa ba chỗ, đều là chữ, không đụng số:
#   1. Sổ ao lúc cá lớn: kể tên loài sắp kéo được, và kể luôn con nào chưa lớn.
#      (viết "nuôi chưa đủ ngày" chứ không "chưa lớn": có loài tên là "Cá tra lớn",
#      để cạnh nhau thành "1 cá tra lớn chưa lớn".)
#   2. Sổ ao lúc còn nuôi: kể tên loài đang nuôi.
#   3. Thông báo lúc kéo lưới: kể tên loài vừa kéo được.
import io, sys
src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:90])
    s = s.replace(a, b)

rep("const BUILD = 'v187'", "const BUILD = 'v188'")

# ---- 1. ba hàm phụ: tên loài viết thường, gộp đếm theo loài, suy ra loài cá đẻ ----
# aoDeK phải khớp đúng cách aoLuoi() chọn con cá đẻ: ok[0], ok[2], ok[4]...
rep(
  "const aoLoi = n => { const de = Math.floor(n / 2); return de ? L135(`${n + de} con — ${n} con nuôi với ${de} con cá đẻ`, `${n + de} fish — ${n} raised plus ${de} young`) : L135(`${n} con · cứ hai con nuôi lớn mới có thêm một con cá đẻ`, `${n} fish · every two raised give one extra young`); };",
  "const aoTen = k => { const t = nm135(AOF[k] || 'Cá'); return t.charAt(0).toLowerCase() + t.slice(1); };\n"
  "const aoKe = ks => { const m = {}, o = []; for (const k of ks){ if (!m[k]) o.push(k); m[k] = (m[k] || 0) + 1; } return o.map(k => `${m[k]} ${aoTen(k)}`).join(', '); };\n"
  "const aoDeK = ks => { const de = Math.floor(ks.length / 2), o = []; for (let i = 0; i < de; i++) o.push(ks[i * 2]); return o; };\n"
  "const aoLoi = fs => { const ks = fs.map(f => f.k), de = aoDeK(ks); return de.length ? L135(`${aoKe(ks)}, cá đẻ thêm ${aoKe(de)}`, `${aoKe(ks)} \u2014 the fish also spawned ${aoKe(de)}`) : L135(`${aoKe(ks)} · cứ hai con nuôi lớn mới có thêm một con cá đẻ`, `${aoKe(ks)} · every two raised give one extra young`); };")

# ---- 2. sổ ao: giữ luôn danh sách con đã lớn, không chỉ giữ số đếm ----
rep("const B = ST.big.ao, tier = aoTier(), T0 = AOT[tier], nu = aoNuoi(), rd = nu.filter(aoReady).length, D = AOT[tier + 1];",
    "const B = ST.big.ao, tier = aoTier(), T0 = AOT[tier], nu = aoNuoi(), rdy = nu.filter(aoReady), rd = rdy.length, non = nu.filter(f => !aoReady(f)), D = AOT[tier + 1];")

rep("h += `<div class=\"note\">${L135(`Cá lớn rồi, kéo lưới được ${aoLoi(rd)}.`, `Fish are grown; the net brings ${aoLoi(rd)}.`)}${aoThem()}</div>`;",
    "h += `<div class=\"note\">${L135(`Cá lớn rồi, kéo lưới được ${aoLoi(rdy)}.`, `Fish are grown; the net brings ${aoLoi(rdy)}.`)}${non.length ? L135(` Trong ao còn ${aoKe(non.map(f => f.k))} nuôi chưa đủ ngày.`, ` Still growing: ${aoKe(non.map(f => f.k))}.`) : ''}${aoThem()}</div>`;")

rep("${aoLoi(nu.length)}.`, `First batch grown in ${fmtT(Math.ceil(l / 1000))}. Raise them a full day and the net brings ${aoLoi(nu.length)}.`",
    "${aoLoi(nu)}.`, `First batch grown in ${fmtT(Math.ceil(l / 1000))}. Raise them a full day and the net brings ${aoLoi(nu)}.`")

# ---- 3. thông báo lúc kéo lưới: kể tên loài ----
# Số con cá đẻ vẫn để dạng đếm: kể tên cả hai lượt thì câu dài gấp đôi, mà cá đẻ
# luôn cùng loài với con đã nuôi — sổ ao ở trên đã kể tên rồi.
rep("toast(L135(`Kéo lưới được ${ok.length} con cá${de ? `, cá đẻ thêm ${de} con` : ''}",
    "toast(L135(`Kéo lưới được ${aoKe(ok.map(f => f.k))}${de ? `, cá đẻ thêm ${de} con` : ''}")
rep("`Netted ${ok.length} fish${de ? `, plus ${de} young ones` : ''}",
    "`Netted ${aoKe(ok.map(f => f.k))}${de ? `, plus ${de} young ones` : ''}")

io.open(dst, 'w', encoding='utf-8').write(s)
print('xong', dst, len(s))

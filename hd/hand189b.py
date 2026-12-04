# -*- coding: utf-8 -*-
import io
p = 'HANDOFF.md'
s = io.open(p, encoding='utf-8').read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:80])
    s = s.replace(a, b)

rep(u"| Bản live | **v186** (02/12/2026), https://fungiistudio.com/mietvuon2.",
    u"| Bản live | **v189** (04/12/2026), https://fungiistudio.com/mietvuon2.")

rep(u"`hd/live/vuon3d.html` trên nhánh **`mietvuon2-dev`** (= v186, khớp live). Bản mới nhất là **v189, đã dựng, CHƯA ĐẨY** (`live/vuon3d.html` → `fix187.py` → `live/v187.html` → `fix188.py` → `live/v188.html` → `fix189.py` → `live/v189.html`). v187 và v188 cũng chưa đẩy.",
    u"`hd/live/vuon3d.html` trên nhánh **`mietvuon2-dev`** (= v189, khớp live, giống v189.html từng byte). Chưa có bản nháp nào chờ đẩy.")

rep(u"| Việc kế tiếp | **Đẩy v187 + v188 + v189** khi anh Ares nhắn. Rồi **cuống trái dừa**",
    u"| Việc kế tiếp | **Cuống trái dừa**")

rep(u"(**v186**, bản 165). Đẩy `hd/live/vuon3d.html`",
    u"(**v189**, bản 166, version id `1796356954-4308`). Đẩy `hd/live/vuon3d.html`")

day = (u"\n**Đẩy xong (04/12), v187 + v188 + v189 đẩy chung một lần** — anh Ares nhắn \"Đẩy đi\". "
       u"`cp live/v189.html live/vuon3d.html` → commit `b9e67bc` trên `mietvuon2-dev` → `buildsite.py` → "
       u"kiểm ngược đúng công thức `head + nguồn (đổi tiêu đề) + \"\\n</body></html>\\n\"`, ra `True` → "
       u"commit `main` bằng plumbing trên nền `e20d625` (**không checkout**; `read-tree` giữ nguyên bốn file nhạc chỉ có trên `main`, đã kiểm còn đủ 4) → "
       u"`a87b4af` → push `mietvuon2-dev main main:mietvuon2-online`. So với bản live cũ chỉ đổi một file, 18 dòng thêm 12 dòng bớt. "
       u"Bản live thật: HTTP 200, 2.524.414 byte, `BUILD = 'v189'`, có đủ vết của cả ba bản (`vusualr`, `aoKe`, `aoHang`), **giống hệt từng byte** với bản mình dựng. "
       u"Shot Lab vẫn sống: `https://fungiistudio.com/shotlab/` ra HTTP 200, 204.980 byte đúng y trước khi đẩy. "
       u"Artifact game **bản 166** (version id `1796356954-4308`), changelog Doc thêm ba mục v187, v188, v189 (rev 188).\n"
       u"\n*Lưu ý lần này:* `git push` qua keychain báo `Invalid username or token`. Token trong `gh` vẫn tốt, nên đẩy bằng "
       u"`git -c credential.helper='!gh auth git-credential' push ...` — không đổi cấu hình máy. Lần sau nếu lại báo vậy thì dùng đúng cách đó.\n")

rep(u"\n## v189 (03/12/2026) — phần cá trong ao đổi thành hàng thẻ\n",
    u"\n## v189 (03/12/2026) — phần cá trong ao đổi thành hàng thẻ\n" + day)

# ba muc deu phai noi la da len live
rep(u"**BẢN NHÁP — đã dựng, CHƯA ĐẨY.** `fix189.py`", u"**ĐÃ LÊN LIVE 04/12.** `fix189.py`")
rep(u"**BẢN NHÁP — đã dựng, CHƯA ĐẨY.** `fix188.py`", u"**ĐÃ LÊN LIVE 04/12** (đẩy chung với v187 và v189, xem mục v189). `fix188.py`")
rep(u"**BẢN NHÁP — đã dựng, CHƯA ĐẨY.** `fix187.py`", u"**ĐÃ LÊN LIVE 04/12** (đẩy chung với v188 và v189, xem mục v189). `fix187.py`")

io.open(p, 'w', encoding='utf-8').write(s)
print('xong HANDOFF', len(s))

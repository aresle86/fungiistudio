# -*- coding: utf-8 -*-
import io
p = 'HANDOFF.md'
s = io.open(p, encoding='utf-8').read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:80])
    s = s.replace(a, b)

rep(u"| Bản live | **v189** (04/12/2026), https://fungiistudio.com/mietvuon2.",
    u"| Bản live | **v190** (04/12/2026), https://fungiistudio.com/mietvuon2.")

rep(u"`hd/live/vuon3d.html` trên nhánh **`mietvuon2-dev`** (= v189, khớp live). Bản mới nhất là **v190, đã dựng, CHƯA ĐẨY** (`live/v189.html` → `fix190.py` → `live/v190.html`).",
    u"`hd/live/vuon3d.html` trên nhánh **`mietvuon2-dev`** (= v190, khớp live, giống v190.html từng byte). Chưa có bản nháp nào chờ đẩy.")

rep(u"| Việc kế tiếp | **Đẩy v190** khi anh Ares nhắn. Rồi **cuống trái dừa treo cây bẹo**",
    u"| Việc kế tiếp | **Cuống trái dừa treo cây bẹo**")

rep(u"(**v189**, bản 166, version id `1796356954-4308`). Đẩy `hd/live/vuon3d.html`",
    u"(**v190**, bản 167, version id `1796374997-7a0c`). Đẩy `hd/live/vuon3d.html`")

day = (u"\n**Đẩy xong (04/12)** — anh Ares nhắn \"Đẩy đi\". "
       u"`cp live/v190.html live/vuon3d.html` → commit `3e862b1` trên `mietvuon2-dev` → `buildsite.py` → "
       u"kiểm ngược đúng công thức, ra `True` → commit `main` bằng plumbing trên nền `a87b4af` "
       u"(**không checkout**; `read-tree` giữ nguyên bốn file nhạc chỉ có trên `main`, đã kiểm còn đủ 4) → "
       u"`7d3cbf8` → push `mietvuon2-dev main main:mietvuon2-online` (lại phải đi đường "
       u"`git -c credential.helper='!gh auth git-credential' push`, keychain vẫn hỏng). "
       u"So với bản live cũ chỉ đổi một file, 2 dòng thêm 2 dòng bớt. "
       u"Bản live thật: HTTP 200, 2.524.424 byte, `BUILD = 'v190'`, có vết `.019 - t * .006`, **giống hệt từng byte** với bản mình dựng. "
       u"Shot Lab vẫn 200, 204.980 byte đúng y trước khi đẩy. "
       u"Artifact game **bản 167** (version id `1796374997-7a0c`), changelog Doc thêm mục v190 (rev 189).\n")

rep(u"## v190 (04/12/2026) — cuống trái dừa dày lên\n",
    u"## v190 (04/12/2026) — cuống trái dừa dày lên\n" + day)

rep(u"**BẢN NHÁP — đã dựng, CHƯA ĐẨY.** `fix190.py`", u"**ĐÃ LÊN LIVE 04/12.** `fix190.py`")

io.open(p, 'w', encoding='utf-8').write(s)
print('xong HANDOFF', len(s))

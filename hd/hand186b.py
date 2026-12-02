# -*- coding: utf-8 -*-
# Ghi việc đẩy v186 lên live vô HANDOFF.md
import io
p = '/Users/macintoshhd/Documents/fungiistudio/hd/HANDOFF.md'
s = io.open(p, encoding='utf-8').read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:90])
    s = s.replace(a, b)

rep("| Bản live | **v185** (25/11/2026),", "| Bản live | **v186** (02/12/2026),")

rep("| Nguồn game | `hd/live/vuon3d.html` trên nhánh **`mietvuon2-dev`** (= v185, khớp live). Bản mới nhất là **v186, đã dựng, CHƯA ĐẨY** (`live/vuon3d.html` → `fix186.py` → `live/v186.html`). Mỗi bản = một script vá:",
    "| Nguồn game | `hd/live/vuon3d.html` trên nhánh **`mietvuon2-dev`** (= v186, khớp live). Mỗi bản = một script vá:")

rep("| Việc kế tiếp | **Đẩy v186** khi anh Ares nhắn. Rồi **vẽ lại hình vú sữa Lò Rèn**",
    "| Việc kế tiếp | **Vẽ lại hình vú sữa Lò Rèn**")

rep("| Artifact game | https://claude.ai/artifact/DkesRLV6eCUtN56HxQnwiT (**v185**, bản 164).",
    "| Artifact game | https://claude.ai/artifact/DkesRLV6eCUtN56HxQnwiT (**v186**, bản 165).")

a = "\n## Hai điểm kinh tế chờ anh Ares chốt (02/12/2026)"
assert s.count(a) == 1
them = (u"\n**Đẩy xong (02/12)** — anh Ares nhắn \"Đẩy đi\". `cp live/v186.html live/vuon3d.html` → commit `5d61266` trên `mietvuon2-dev` → "
        u"`buildsite.py` → kiểm ngược đúng công thức, ra `True` → commit `main` bằng plumbing → `e20d625` → push `mietvuon2-dev main main:mietvuon2-online`. "
        u"So với nền chỉ đổi một file, 6 dòng thêm 5 dòng bớt. Bản live thật: HTTP 200, 2.523.649 byte, `BUILD = 'v186'`, có đủ ba vết "
        u"(`thích mồi`, `đủ hàng mới lãnh`, `opengian`), **giống hệt từng byte** với bản mình dựng. Artifact game **bản 165** (version id `1796200436-0c8e`), changelog Doc thêm mục v186 (rev 187).\n"
        u"\n**CHUYỆN QUAN TRỌNG HỌC ĐƯỢC LẦN NÀY — nhánh `main` giờ có người khác dùng chung.** Lúc fetch trước khi đẩy, `origin/main` đã đi trước `main` ở máy này **bảy commit** — toàn bộ là việc **Shot Lab** (`shotlab/index.html`, `supabase/functions/shotlab-count/`), không đụng `mietvuon2/`. "
        u"Nếu dựng commit trên nền `main` cũ ở máy thì **xoá sạch bảy commit đó**. Từ nay khi đẩy phải lấy nền bằng `BASE=$(git rev-parse origin/main)` rồi `read-tree $BASE` + `commit-tree -p $BASE`, **không dùng `main` ở máy**.\n"
        u"\n**Và đã kiểm thẳng cấu hình GitHub Pages** (`gh api repos/aresle86/fungiistudio/pages`): `source: {branch: main, path: /}`, `cname: fungiistudio.com`. "
        u"Tức **chỉ `main` mới là nhánh phục vụ trang web**; `mietvuon2-online` không phải nhánh Pages, chỉ là ref thứ hai mà quy trình xưa giờ vẫn đẩy kèm cho bằng `main`. "
        u"Lần này nó đang tụt lại ở `c08a86c` (vì phiên Shot Lab chỉ đẩy `main`), đẩy xong thì nó đi thẳng tới `e20d625`, mang theo luôn mấy commit Shot Lab — không sao, vì nó không phục vụ gì. "
        u"Sau khi đẩy đã kiểm `https://fungiistudio.com/shotlab/` ra **HTTP 200, 204.980 byte đúng y trước khi đẩy** (lần đo đầu ra 503 là lúc GitHub đang dựng lại, đo lại năm lần đều 200), và `git ls-tree main -- shotlab/` còn đủ 7 file.\n")
s = s.replace(a, them + a, 1)

io.open(p, 'w', encoding='utf-8').write(s)
print('xong ghi viec day v186')

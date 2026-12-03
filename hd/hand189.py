# -*- coding: utf-8 -*-
import io
p = '/Users/macintoshhd/Documents/fungiistudio/hd/HANDOFF.md'
s = io.open(p, encoding='utf-8').read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:80])
    s = s.replace(a, b)

moi = u"""## v189 (03/12/2026) — phần cá trong ao đổi thành hàng thẻ

**BẢN NHÁP — đã dựng, CHƯA ĐẨY.** `fix189.py`, v188 → v189. Anh Ares hỏi: *"Có cách nào trình bày phần cá tốt hơn viết 1 lèo ra ko"*. Em dựng thử ba cách (A hàng thẻ · B danh sách dọc · C gộp vô thẻ thả cá), hình trong `hd/duyet-luoi/`. **Anh chọn cách A.**

### Vấn đề

v188 đã kể đúng tên loài nhưng nhét ba chuyện khác nhau vô một câu: được cá gì, con nào chưa tới ngày, vớt thêm được gì. Phải đọc hết mới lọc ra cái mình cần.

### Đã sửa

| Chỗ | v188 | v189 |
|---|---|---|
| Trong sổ ao | một câu dài kể hết | **hàng thẻ**, mỗi loài một thẻ có hình cá |
| Thẻ xanh | — | `3 cá rô đồng` — lớn rồi, kéo lưới là được |
| Thẻ kem | — | `1 cá trê vàng · còn 6 giờ 43 phút` — hình cá mờ đi |
| Câu chữ dưới nút | kể lại hết | chỉ còn `Cá đẻ thêm 2 cá rô đồng nữa.` + mấy thứ vớt kèm |

**Vị trí:** hàng thẻ nằm **trên nút Kéo lưới** (bản thử để dưới; thứ tự đúng là thấy có gì rồi mới bấm).

**Chữ trong thẻ đổi so với bản thử:** bản thử viết `Cá rô đồng 3`, bản thật viết `3 cá rô đồng` — đúng y nguyên câu thông báo lúc kéo lưới, để hai chỗ khớp nhau. Dài bằng nhau, vẫn hai thẻ một hàng ở 390.

**Gộp thẻ không nói dối:** gộp theo loài **và** theo thời gian còn lại đã làm tròn. Hai con cùng loài mà khác giờ thì ra hai thẻ, cùng giờ thì một thẻ. Không bao giờ có chuyện một thẻ ghi giờ của con này rồi đếm luôn con kia.

**Màu:** lấy nguyên từ bảng màu có sẵn — thẻ xanh dùng `#F3FBE9 / #B9DB9A / #4F7D44` (của `.slot.done`), thẻ kem dùng `#FFFBF2 / #EFE3C8 / #8A5D3B` (của `.ulk`). Không đặt màu mới. Dáng viên thuốc (`border-radius:999px`, hình 28 điểm) cũng lấy từ `.ulk`.

**Code:** bỏ `aoLoi` (không ai gọi nữa), thêm `aoHang(nu)` dựng hàng thẻ, thêm khối CSS `.aof`. `aoTen` / `aoKe` / `aoDeK` của v188 giữ nguyên.

**Thông báo lúc kéo lưới giữ nguyên như v188** — `toast()` chỉ nhận chữ thuần (nó gán `textContent`), không gắn hình được.

**Số không đổi.** Không đụng tới `aoLuoi()`, không đổi giá, không đổi tỉ lệ cá đẻ.

"""

rep(u"## v188 (03/12/2026)", moi + u"## v188 (03/12/2026)")

rep(u"Bản mới nhất là **v188, đã dựng, CHƯA ĐẨY** (`live/vuon3d.html` → `fix187.py` → `live/v187.html` → `fix188.py` → `live/v188.html`). v187 cũng chưa đẩy.",
    u"Bản mới nhất là **v189, đã dựng, CHƯA ĐẨY** (`live/vuon3d.html` → `fix187.py` → `live/v187.html` → `fix188.py` → `live/v188.html` → `fix189.py` → `live/v189.html`). v187 và v188 cũng chưa đẩy.")

rep(u"| Việc kế tiếp | **Đẩy v187 + v188** khi anh Ares nhắn.",
    u"| Việc kế tiếp | **Đẩy v187 + v188 + v189** khi anh Ares nhắn.")

io.open(p, 'w', encoding='utf-8').write(s)
print('xong HANDOFF', len(s))

# -*- coding: utf-8 -*-
import io
p = 'HANDOFF.md'
s = io.open(p, encoding='utf-8').read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:90])
    s = s.replace(a, b)

rep("Bản mới nhất là **v187, đã dựng, CHƯA ĐẨY** (`live/vuon3d.html` → `fix187.py` → `live/v187.html`).",
    "Bản mới nhất là **v188, đã dựng, CHƯA ĐẨY** (`live/vuon3d.html` → `fix187.py` → `live/v187.html` → `fix188.py` → `live/v188.html`). v187 cũng chưa đẩy.")

rep("| Việc kế tiếp | **Đẩy v187** khi anh Ares nhắn.",
    "| Việc kế tiếp | **Đẩy v187 + v188** khi anh Ares nhắn.")

sec = """## v188 (03/12/2026) — kéo lưới phải nói rõ được cá gì

**BẢN NHÁP — đã dựng, CHƯA ĐẨY.** `fix188.py`, v187 → v188. Người chơi báo qua anh Ares: *"kéo lưới lên ko biết đc cá gì cả"*.

### Lỗi thiệt, và nó rộng hơn cái người chơi thấy

Ao nuôi được **sáu loài** — cá rô đồng, cá sặc rằn, cá rô phi, cá lóc, cá trê vàng, cá tra lớn — mà giá bán lệch nhau rất xa (cá sặc rằn 3 xu, cá tra lớn 125 xu). Vậy mà từ lúc thả tới lúc kéo, **không một chỗ nào trong game kể tên loài**:

| Chỗ | Chữ cũ |
|---|---|
| Tiêu đề sổ ao | `Nuôi cá · 5/6 con` |
| Nút | `Kéo lưới · 5 con` |
| Lời hứa trong sổ | `kéo lưới được 7 con — 5 con nuôi với 2 con cá đẻ` |
| Thông báo lúc kéo | `Kéo lưới được 5 con cá, cá đẻ thêm 2 con` |

Cá rớt vô kho im lặng, người chơi phải tự mở kho so số mới biết mình vừa được gì. Đây **đúng kiểu lỗi quen thuộc** của game này: máy chạy đúng, chỉ là không nói ra (ao v182, cây cổ tích v183, mồi câu v186).

### Sửa gì

Thêm ba hàm phụ cạnh `aoLoi`:

- `aoTen(k)` — tên loài viết thường (`nm135(AOF[k])` nên tiếng Anh cũng đúng).
- `aoKe(ks)` — gộp đếm theo loài, giữ thứ tự xuất hiện: `3 cá rô đồng, 2 cá lóc`.
- `aoDeK(ks)` — suy ra **loài** của mấy con cá đẻ. Phải khớp đúng cách `aoLuoi()` chọn: `ok[0], ok[2], ok[4]…`, không phải chọn bừa.

Rồi `aoLoi` nhận **danh sách cá** thay vì nhận số đếm, và `aoHTML` giữ luôn `rdy` (con đã lớn) với `non` (con chưa lớn) thay vì chỉ giữ số đếm `rd`.

Ba chỗ chữ đổi theo:

1. **Sổ ao lúc cá lớn** — `Cá lớn rồi, kéo lưới được 3 cá rô đồng, 1 cá lóc, cá đẻ thêm 2 cá rô đồng.` Và nếu trong ao còn con chưa tới ngày thì nói luôn: `Trong ao còn 1 cá trê vàng, 1 cá tra lớn nuôi chưa đủ ngày.` (Trước đây mấy con đó **tàng hình** — nhánh "cá lớn rồi" nuốt mất.)
2. **Sổ ao lúc còn nuôi** — `Nuôi đủ một ngày thì kéo lưới được 1 cá rô đồng, 2 cá sặc rằn, cá đẻ thêm 1 cá rô đồng.`
3. **Thông báo lúc kéo** — `Kéo lưới được 3 cá rô đồng, 1 cá lóc, cá đẻ thêm 2 con, vớt 2 bó lục bình.`

**Vì sao thông báo chỉ đếm cá đẻ chứ không kể tên:** kể tên cả hai lượt thì câu dài gần gấp đôi. Đo thiệt ở 390×844, ca xấu nhất (ao lớn 15 con đủ sáu loài) thông báo đã ăn **ba dòng**; kể tên thêm lượt cá đẻ nữa là bốn. Mà cá đẻ luôn cùng loài với con đã nuôi, và sổ ao ở trên đã kể tên rồi.

**Một chỗ chữ phải né:** câu đầu viết `"… chưa lớn"` thì gặp loài tên là **"Cá tra lớn"**, ra `"1 cá tra lớn chưa lớn"`. Đổi thành `"nuôi chưa đủ ngày"`.

### Không đụng số

Không đổi một con số nào: sản lượng, tỉ lệ cá đẻ, thời gian nuôi, giá — y nguyên. Đã đo lại kho sau khi kéo để chắc: ao 15 con sáu loài → kho `caro 5, sacran 4, rophi 5, caloc 3, catre 3, tra 2` = 22 = 15 nuôi + 7 đẻ, khớp đúng chữ in ra.

### Tiếng Anh

`L135` nên hai thứ tiếng viết riêng. Bản Anh: `Netted 3 climbing perch, 2 snakehead, plus 2 young ones`; trong sổ `3 climbing perch, 1 snakehead — the fish also spawned 2 climbing perch`.

**Thấy một lỗi tiếng Anh có sẵn, CHƯA sửa:** câu `First batch grown in 24 giờ` — `fmtT()` trả đơn vị tiếng Việt ("giờ", "phút") kể cả khi đang chạy bản Anh. Lỗi này có từ trước v188 và nằm ở nhiều chỗ khác, không phải việc của bản này.

### Cổng

`node --check` sạch · `LECH LUAT 0 {}` · `khac nhau 0 loi trang 0` ở 390×844, 360×740, 1280×800 · `tCay176.js` ĐẠT HẾT. Hình duyệt ở `hd/duyet-luoi/` (không commit). 15 dòng đổi so với v187.

"""

rep("## v187 (03/12/2026) — vẽ lại hình vú sữa Lò Rèn", sec + "## v187 (03/12/2026) — vẽ lại hình vú sữa Lò Rèn")

io.open(p, 'w', encoding='utf-8').write(s)
print('xong HANDOFF', len(s))

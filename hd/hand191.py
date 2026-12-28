# -*- coding: utf-8 -*-
import io
p = 'HANDOFF.md'
s = io.open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:80]); s = s.replace(a, b)
rep("Chưa có bản nháp nào chờ đẩy. Mỗi bản", "Bản mới nhất là **v191, đã dựng, CHƯA ĐẨY** (`live/v190.html` → `fix191.py` → `live/v191.html`). Mỗi bản")
rep("| Việc kế tiếp | **Cuống trái dừa treo cây bẹo**", "| Việc kế tiếp | **Đẩy v191** khi anh Ares nhắn. Rồi **nhịp rau cấp 5** (có hai bảng số chờ anh chọn, xem mục v191). Rồi **cuống trái dừa treo cây bẹo** (anh nói để sau)")
rep("## v190 (04/12/2026)", """## v191 (28/12/2026) — đợt sửa nhỏ sau lần rà cả game (CHƯA ĐẨY)

Anh Ares: "Làm đợt nhỏ trước". Script `fix191.py`, bài kiểm `t191.js` (`node t191.js <trang> <thư mục hình> [chromium|webkit]`).

- **Lỗi lúc lên cấp:** bỏ đồ vô lò sấy / khạp / nong mà vừa đủ lên cấp thì thẻ lên cấp đóng bảng (`SHEET = null`), câu sau đó vẫn đụng `SHEET.pick`. Đã chặn cả 7 chỗ. Bếp cùng kiểu, đã chặn nhưng `t191.js` chưa thử riêng bếp.
- **Tiếng iPhone:** `acWake()` là chỗ duy nhất đánh thức loa, nhận cả trạng thái `interrupted`, đỡ lỗi khi hỏng, thử lại mỗi lần nhấc tay. **Nguyên nhân là suy luận**, chỉ thử bằng loa giả; phải nghe trên iPhone thật mới chắc.
- **Người mới:** cấp 1–2 (kho chưa đầy) chợ bày món bán trước, ô nâng kho xuống dưới; nút Buồng thay đồ dính đáy màn ở bề ngang ≤ 700; đứng yên 6 giây ở bước gieo / tưới / hái thì `pingAt` chỉ đúng liếp.
- **Khối dính nhau:** hàng thẻ cá, ghi chú ao, nguyên liệu bắc cầu: cách 12.
- Câu chợ trống đã có tiếng Anh.
- Kiểm: `t191.js` 15/15 trên Chromium và WebKit (v190 sai 11 mục), uiluat 0, uicheck 3 cỡ 0, tCay176 đạt. Bản cuối chạy từng nhóm 2–4 bài: chạy 7 bài cùng lúc thì máy nghẽn, uicheck báo giả 7,6 ở `bktabs` và trang tải quá giờ.

**Nhịp rau từ cấp 5 — CHỈ LÀ ĐỀ XUẤT, chưa đụng số.** Giờ rau thường nhảy từ khoảng 2,5–3 phút (cấp 4) lên đủ giờ (cấp 5). Hệ số nhân vô `grow`/`re`: A = 0,35 / 0,6 / 0,8 / 1 cho cấp 5 / 6 / 7 / 8. B = 0,5 / 0,75 / 1 cho cấp 5 / 6 / 7. Chưa chạy bot coi xu và kinh nghiệm tăng bao nhiêu.

## v190 (04/12/2026)""")
io.open(p, 'w', encoding='utf-8').write(s)

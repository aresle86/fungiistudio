# -*- coding: utf-8 -*-
# Ghi v193 vào HANDOFF và kế hoạch Tết (chạy một lần, sau khi kiểm xong)
p='HANDOFF.md';h=open(p,encoding='utf-8').read()
def rep(a,b):
    global h
    assert h.count(a)==1,(h.count(a),a[:60]); h=h.replace(a,b)
rep("Chưa có bản nháp nào chờ đẩy (`live/v190.html`","**v193 đã dựng, CHƯA ĐẨY** (`live/v193.html`, `live/v190.html`")
rep("Rồi **Tết trước 30/1/2027** (kế hoạch: `ke-hoach-tet-2027.md`, chờ duyệt)","**Đẩy v193** (Tết đợt 1) khi anh Ares nhắn. Rồi **Tết đợt 2** (gửi hình trước; `ke-hoach-tet-2027.md` mục 4), xong trước 22/1/2027")
rep("## v192 (28/12/2026) — rau lá ngắn từ cấp 5","""## v193 (28/12/2026) — Tết đợt 1, hàng xóm mua dưa với cúc quanh năm (CHƯA ĐẨY)

Anh Ares hỏi "dưa và cúc có từ lâu rồi, chừng nào mới có ghe mua", rồi "Duyệt luôn". `fix193.py` (v192 → v193).

- **Ngoài mùa Tết:** kho có dưa hay cúc thì khoảng 30% đơn hàng xóm mới là mua hai món này (`ordDuaCuc`, cờ `dc`), một lúc một đơn, không đòi quá số đang có, ×1,3. Bán hết sạch rồi (không còn hạt, không đang trồng) thì đơn tự rút (`ordDon`).
- **Trong mùa Tết:** mỗi ngày một nhà đặt 2 dưa + 3 cúc, 210 xu (`tetNbOrd`, `tet: 2`). Tiệm Tết bán 3 bao hạt dưa một ngày (trước 2): 12 trái + 18 chậu, vừa đủ ghe gom (10 + 15) và đơn hàng xóm.
- **Mâm ngũ quả** (`tetMam`, `tetOrd`): mãng cầu, sung, dừa, đu đủ, xoài, 380 xu. Chưa đủ thì bù khóm, vú sữa, bưởi, sầu riêng, khế, ổi; dưới 3 loại thì thêm một trái dưa. Không rau, không chuối. Vườn không có trái nào thì không có đơn này.
- Đơn Tết không chiếm chỗ đơn thường (`ordN`). Đơn Tết bữa trước chưa giao thì đơn mới thay (trước đây chất đống mỗi ngày một đơn). `ordWhyOf` giữ đúng lời của đơn Tết (trước bị viết đè, "bày mâm ngũ quả" không bao giờ hiện).
- Ngoại đưa ông Táo bằng cò bay ngựa chạy, thèo lèo. Lời Ngoại mùa Tết có bản tiếng Anh.
- Kiểm: `t193.js` 25/25 (Chromium, WebKit), @@GATE@@. Chưa thử iPhone thật.
- Bẫy khi đo: máy Mac ngủ giữa chừng thì `uicheck.js` đứng theo, chạy kèm `caffeinate -i -w <pid>`.

## v192 (28/12/2026) — rau lá ngắn từ cấp 5""")
import sys; h=h.replace('@@GATE@@',sys.argv[1]); open(p,'w',encoding='utf-8').write(h)
p='ke-hoach-tet-2027.md';h=open(p,encoding='utf-8').read()
rep("soạn 28/12/2026, CHỜ ANH ARES DUYỆT","soạn 28/12/2026. Đợt 1 đã duyệt và làm ở v193, đợt 2 chờ hình")
rep("3. **Hàng xóm:** mỗi ngày","3. **Hàng xóm quanh năm** (anh Ares duyệt thêm 28/12): ngoài mùa Tết, kho có dưa hay cúc thì lâu lâu có nhà hỏi mua, gấp 1,3 giá Chợ. Trong mùa Tết: mỗi ngày")
open(p,'w',encoding='utf-8').write(h)

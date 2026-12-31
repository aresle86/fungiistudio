# Món thiếu nguyên liệu, chợ và kho rối (31/12/2026, anh Ares duyệt: "Duyệt hết")

Anh Ares: "một số không có nguyên liệu chính mà vẫn làm được, cá kho gừng ko có gừng, khô cá dứa ko có cá dứa... chợ rối quá, list dài, khi cần clear bớt kho không biết phải clear từ đâu".

## 1. Soát 67 món (41 bếp và quầy nước, 10 phơi, 6 muối, 10 sấy và giỏ)

Thử bằng máy: bỏ từng nguyên liệu ra (trừ củi, rơm, muối, đường), không món nào làm được khi thiếu thứ ghi trong công thức. Lỗi nằm ở công thức không ghi thứ có trong tên món:

| Món | Thiếu | Đề xuất |
|---|---|---|
| Cá trê kho gừng | gừng | thêm 1 gừng |
| Lươn um lá nhàu | lá nhàu | thêm 2 lá nhàu |
| Cá lăng nướng nghệ | nghệ | thêm 1 nghệ |
| Đậu rồng xào tỏi | tỏi | thêm 1 tỏi |
| Bống tượng hấp xì dầu | xì dầu | thêm 1 xì dầu |
| Gỏi bưởi tôm | công thức dùng tép | đổi tên: Gỏi bưởi tép |

Khô cá dứa: công thức CÓ 1 cá dứa, không có cá thì món mờ đi, bấm không được. Hình con cá nhỏ xíu, không tên, nên nhìn như thiếu. Sửa bằng giao diện mục 2.

Nguồn: **luống gia vị sau hè** (gừng, nghệ, lá nhàu), tự mọc, hái được mỗi ngày, không tốn ô đất. Tỏi và xì dầu mua ở chợ như muối, đường. Cả năm thứ để chái bếp, không tính chỗ kho. Giá bán năm món giữ nguyên, trừ hai món phải mua đồ thì cộng đúng tiền mua. Cách này thay ghi chú cũ trong HANDOFF ("Gừng, nghệ, lá nhàu, xì dầu: Ngoại có sẵn").

## 2. Chợ, kho, bếp

Đo trên vườn thử cấp 28 (39 loại trong lu, 18 loại trên gác), điện thoại 390 × 844:

- Chợ: bốn khối đứng trước món đầu tiên. "Bán cả kho" bán luôn đồ đang có đơn chờ.
- Kho: tờ dài 3.763 điểm, xếp theo chữ cái, chỉ coi. Khung mới 2.254 điểm dù gộp cả gác bếp.
- Vườn cấp 21 trở lên còn chơi (4 vườn, chỉ đọc số chung): kho lu đầy trung bình 95%, gác bếp 93%, khoảng 50 loại trong lu và 35 loại trên gác.

Đề xuất (hình `hinh201/3-cho-kho-bep.png`, tên món và số là vườn thử):

1. Chợ: nút bán liền món chợ cần; lọc theo loại; mặc định hiện đồ dư; chạm món rồi chọn 1, nửa, đồ dư, hết. Bỏ hai khối kho và nút "Bán cả kho".
2. Kho: gộp lu và gác; nhiều nhất nằm trên; từ 90% thì hiện nút "Dọn bớt đồ dư".
3. Đồ dư = số đang có trừ đơn đang chờ trừ đủ nấu hai mẻ của món tốn nhất. Cá quý và giống quý không bao giờ nằm trong gợi ý.
4. Kho đầy lúc hái hay lấy món: câu báo có nút mở thẳng "Dọn kho".
5. Bếp, nong, khạp, lò sấy: hình nguyên liệu lớn hơn, có tên; tách "Đủ đồ" và "Thiếu đồ".

Không đổi giá, không đổi sức chứa.


## Đã làm tới đâu (31/12/2026)

**Chợ, kho, bếp: LIVE ở v201 ngày 31/12** (`mon201-kho.js`, `mon201-kho.css`, `fix201.py`; hình thật `hinh201/4-ban-thu.png`; bài kiểm `t201.js`). Giá và sức chứa giữ nguyên.
- Đính chính: hình "Kho bây giờ" trong bảng `3-cho-kho-bep.png` chụp một tờ kho cũ không còn đường nào mở. Kho người chơi thấy là trang Kho trong Sổ (`pgKho`), nên bản mới gắn vào đó. Tờ cũ giờ thành tờ Dọn kho.
- Đồ dư (`k2Du`) = số đang có, trừ phần đơn hàng, ghe, đơn lớn của xóm còn chờ, trừ đủ nấu hai mẻ của món tốn nhất. Không gợi ý: giống quý, cá quý, đồ cúng, dưa và cúc Tết, đồ không chiếm chỗ.
- Bỏ nút "Bán cả kho" (nó bán luôn đồ đơn đang cần). Cấp 1, 2 giữ danh sách bán cũ.
- Câu báo kho đầy, gác đầy có nút "Dọn kho" (`k2Bao`, nhận theo chữ đầu câu trong `K2DAY`: đổi câu báo thì sửa luôn chỗ đó).
- Món chỉ còn cá quý tự chọn được vẫn nằm ở "Đủ đồ".
- Gỏi bưởi tôm đổi tên thành Gỏi bưởi tép.

**Gia vị (v202): anh Ares duyệt hình và số 31/12 ("Duyệt gia vị"), đã gắn vào bản thử v202, nằm trong v203, chờ lên live.** Khác bản đề xuất một chỗ: từng thứ chỉ hiện khi mở món cần nó (gừng 11, lá nhàu 13, nghệ 15, xì dầu 17, tỏi 18), theo luật chỉ hiện cái làm được ở cấp hiện tại. Lươn um dùng 1 lá nhàu. File: `mon202-luat.js`, `fix202.py`, `t202.js`. Số đã duyệt: luống hiện từ cấp 11 (cấp mở Cá trê kho gừng), mỗi ngày hái 2 gừng, 2 nghệ, 2 lá nhàu; tỏi 5 xu, xì dầu 10 xu; Đậu rồng xào tỏi 110 → 115, Bống tượng hấp xì dầu 320 → 330; ba món kia giữ giá. Chỗ đặt: x 7,95, z -0,65 (cạnh chái bếp, trước gốc xoài). Khi gắn phải gộp hình cho nhẹ (343 mảnh, 5.086 tam giác) và thử với cây cổ tích, đồ kiểng đặt gần đó.

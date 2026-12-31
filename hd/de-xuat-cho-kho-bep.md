# Món thiếu nguyên liệu, chợ và kho rối (31/12/2026, CHỜ anh Ares duyệt)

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

# Chỗ tiêu xu và cấp 21–30 (soạn 29/12/2026, anh Ares duyệt hướng 29/12; hình đợt 1 duyệt 29/12: "Duyệt hết"; đợt 1 LIVE ở v198 29/12, giá đợt 1 đã chốt; đợt 2 LIVE ở v199 30/12, giá đợt 2 đã chốt; giá đợt 3–4 chưa chốt)

Thay cho phần thứ tự làm và bảng cấp trong `ke-hoach-cap-21-30.md` (21/11). Bốn nguyên tắc và mục "không nên làm" của bản đó vẫn giữ.

## 1. Thực tế trên máy chủ (29/12/2026, chỉ đọc, không ghi tên hay mã vườn)

| Vườn | Cấp | Xu đang có | Phút chơi một tuần, lúc cao nhất → tuần 21/12 |
|---|---|---|---|
| A | 30 (từ 4/12) | 706.694 | 691 → 227 |
| B | 30 (từ 6/12) | 791.885 | 1.917 → 152 |
| C | 28 | 221.753 | 287 → 47 |
| D | 21 | 5.984 | 554 → 9 |

Còn một vườn cấp 30 nữa, nhìn như bản chép của A (cùng giờ sửa nhà, 0 phút chơi), nên không tính. Mẫu chỉ có bốn vườn, và có thể có vườn của người nhà.

- So bản chép 7/12 với A hôm nay: khoảng 21.600 xu và 3.760 điểm kinh nghiệm một ngày. Đây là ước tính.
- `mophong197.js` chỉ ra 68.000 xu trong 30 ngày ở cấp 19. Nó dùng để so bản cũ với bản mới, KHÔNG dùng để đoán túi tiền người chơi thật. Trước khi khoá giá phải tìm ra nguồn xu lớn nhất.
- Mua hết mọi thứ đang bán (đồ kiểng 128.750 · đồ ao 22.350 · ao 42.000 · sơn xuồng 13.700 · một lượt đồ may 35.300 · sân cỏ 5.200) là 247.300 xu.

## 2. Vì sao có tiền mà không mua

- Sân cỏ có 7 chỗ, không chỗ nào đặt được món 2×2 (đã thử `block4` trên v197). Chòi lá, miếu, giếng, xuồng bông phải lấy 4 trong 42 ô đất trồng. Ao lớn lấy 9 ô.
- A và B đã mua đủ 7 chỗ sân cỏ. Chưa ai có chòi lá, miếu, giếng hay ao lớn.
- Kết luận (suy luận, chưa hỏi người chơi): thiếu CHỖ BÀY, không phải thiếu món mắc.
- Thẻ lên cấp 23, 25, 26, 27, 28, 29, 30 chỉ có hạt giống. Cấp 23 thật ra có mở lụa, lãnh Mỹ A mà thẻ không báo.
- Tiệm chụp hình trên chợ huyện vẫn ghi "sắp mở cửa".

## 3. Bốn đợt

| Đợt | Cấp | Làm gì | Giá đề xuất (xu) | Tổng |
|---|---|---|---|---|
| 1. Áo dài, tiệm chụp hình (trước Tết, mùng 1 là 6/2/2027) | 23, 25 | Áo dài cho con và cho Ngoại, khăn đóng; chụp chung với Ngoại, treo hình trong nhà, thay hình lúc nào cũng được | áo dài 15.000 mỗi người · khăn đóng 3.000 · chụp 1.000 một tấm · khung gỗ 5.000 · khung cẩn xà cừ 20.000 | ~60.000 |
| 2. Cồn nổi trước nhà | 26 | Đất chỉ để bày, không trồng trọt; 6 khoảnh, khoảnh nào cũng đặt được món lớn | 30.000 · 40.000 · 55.000 · 70.000 · 90.000 · 115.000 | 400.000 |
| 3. Nhà ba gian | 27 | Ba chặng: mái ngói, ba gian, thêm hiên và chái bếp. Dựng trên nền nhà cũ | 60.000 · 120.000 · 180.000 | 360.000 |
| 4. Đình làng | 28, 29, 30 | Năm chặng, góp xu và nông sản; cấp 29 chiết nhánh cây cổ tích ra sân đình; đình xong thì có Lễ Kỳ Yên. Cấp 30: bảng tên vườn, hình cả vườn | đình 40.000 · 60.000 · 80.000 · 110.000 · 150.000 · bảng tên 3.000 / 10.000 / 30.000 | 483.000 |

Tổng khoảng 1,3 triệu xu. Vườn nhiều xu nhất (A, B) còn chừng một tháng để góp; vườn mới lên tới lâu hơn nhiều.

Không món nào sinh lời. Góp từng phần được, góp bao nhiêu cũng giữ đó, không hạn chót. Không thu phí giữ gìn, không giảm giá nông sản đang bán.

Sau cấp 30: cứ 10.000 điểm kinh nghiệm (chừng 3 ngày với người chơi chăm) Ngoại kể một chuyện và cho một món nhỏ để bày. Không thêm cấp 31.

### Đợt 2: hình cồn nổi (30/12/2026, anh Ares ĐÃ DUYỆT: "Duyệt, gắn vô game")

- Hình: `hinh199/1-con-noi.png`, `hinh199/2-chi-tiet.png`. Mô hình: `mon199-hinh.js`; chụp: `lab199.js` (trang thử `lp/mv2_lab199.html` = v198 + uihook, nới giới hạn kéo máy `Math.min(10, tg.z)` thành 26); ráp bảng: `bang199.js`.
- Chỗ đặt: sông cái mở từ z = 14,1 (sau 12 ô bên kia rạch), dùng ô trống cuối của `HOLES`; tâm cồn (3,4 · 21,0); 6 khoảnh, mỗi khoảnh 2×2 ô.
- LIVE ở v199 ngày 30/12 (xem HANDOFF): sông cái với cồn hiện từ cấp 26, nút Ra cồn dưới nút Sắp vườn. **Giá sáu khoảnh anh Ares chốt 30/12:** 30.000 · 40.000 · 55.000 · 70.000 · 90.000 · 115.000.

### Đợt 3: nhà ba gian (hình anh Ares duyệt 31/12/2026; LIVE ở v200 ngày 31/12)

- Hình: `hinh200/1-ba-chang.png`, `hinh200/2-chi-tiet.png`. Mô hình: `mon200-hinh.js` (`nha3(1|2|3)`, gốc toạ độ = gốc nhà cũ); trang thử: `lab200.py`; chụp: `lab200.js`; ráp bảng: `bang200.js`.
- Thân nhà rộng 3,9 (nhà cũ 2,8), tâm giữ x = 2,4; bậc thềm và mép hiên giữ đúng chỗ cũ (avatar ngồi, Ngoại đan giỏ); bếp lửa giữ đúng 5,15 · 0,05 (khói, bong bóng nồi, vùng chạm). Không lấn ô Q1 bên trái, hàng liếp A phía trước.
- Khi gắn phải làm: tách nhà cũ, bếp cũ, đống củi khỏi phần gộp cố định; dời khung hình treo vách hông (`HKA`, `YR.at`) theo vách mới x = 4,35; gộp lưới; đo máy (chặng 3 chừng 31.000 tam giác, chưa trừ phần nhà cũ); vườn chưa cất nhà thì không dựng gì thêm; cảnh đang xây dùng lại `scaffold`.
- LIVE ở v200 ngày 31/12 (xem HANDOFF). **Anh Ares chốt 31/12:** giá ba chặng 60.000 · 120.000 · 180.000, giờ thợ làm 6 · 10 · 8 tiếng.

### Đợt 4: đình làng, cả xóm góp chung (cách chơi anh Ares duyệt 31/12/2026; hình năm chặng ở `hinh201/` anh duyệt 31/12: "Duyệt hết"; làm sau v201 và gia vị)

**Số trên máy chủ 31/12 (chỉ đọc, không tên, không mã vườn).** 10 vườn có chơi trong 28 ngày, 4 vườn trong 7 ngày. 21 vườn nối bạn bè thành đúng một nhóm, gồm 9 trong 10 vườn còn chơi. Từ cấp 28 còn chơi: 3 vườn, giữ chừng 1.245.000 xu. Một ngày sau v199, một vườn cấp 30 đã bồi đủ sáu khoảnh cồn (400.000 xu), một vườn khác bồi một khoảnh.

**Cách chơi đề xuất**

1. **Cả game là một xóm, chung một cái đình.** Không chia theo danh sách bạn bè (bạn của người này không trùng bạn của người kia, chia ra thì chẳng biết ai thuộc đình nào). Máy chủ ghi sẵn số xóm, sau này đông người thì mở xóm thứ hai mà không phải làm lại.
2. **Hai thứ để góp.** Từ cấp 10 góp nông sản, món ăn để đãi thợ. Từ cấp 28 góp thêm xu. Người mới cũng có phần, không phải chờ tới cấp 28.
3. **Năm chặng:** nền và cổng tam quan · cột kèo chính điện · mái ngói lưỡng long · võ ca (sân hát bội) · sân đình, hồ sen, cây đa. Xu 40.000 · 60.000 · 80.000 · 110.000 · 150.000 (tổng 440.000, y như kế hoạch 29/12). Phần đãi thợ 60 · 80 · 100 · 120 · 140 món. Đủ cả hai thì thợ làm 1 · 1 · 2 · 2 · 3 ngày.
4. **Mỗi vườn góp tối đa 40% một chặng**, để một nhà nhiều xu không ôm hết phần của xóm.
5. **Xóm vắng vẫn xong:** mỗi ngày bà con trong truyện (ông Bảy, cô Ba…) tự góp 2% chặng đang làm. Không ai góp thì một chặng cũng đủ sau 50 ngày.
6. **Ghi công:** bảng gỗ trước đình ghi tên các vườn đã góp ở từng chặng, xếp theo ngày góp, không ghi số xu, không xếp hạng. Không hạn chót, không ai bị trừ gì.
7. **Cấp 28** góp xu. **Cấp 29** chiết nhánh cây cổ tích (cây đã lớn hẳn) ra sân đình, sáu chỗ, có bảng ghi vườn nào trồng (hướng 1 trong HANDOFF 24/11); cây ở vườn mình vẫn còn nguyên. **Cấp 30** bảng tên vườn, hình cả vườn.
8. **Đình xong thì có Lễ Kỳ Yên:** treo đèn, hát bội, góp mâm. Sân càng nhiều cây hội càng lớn. Không phát xu. Luật chi tiết soạn sau khi có hình.
   **Anh Ares thêm 31/12:** cây cổ tích ra sân đình LUÔN, không chờ cấp 29 hay chặng 5. Nhà nào đồng ý góp cây gì thì bảng "Góp cây cho đình" ghi công tên vườn và cây; nhà nào câu được cá quý (cá dứa, cá hu, rô đầu vàng, lóc bông khổng lồ, cá hô) thì bảng "Tay câu cá quý" đề tên. Phải hỏi và người chơi bấm đồng ý mới ghi. Em đề xuất: mở từ lúc xong chặng 1, góp bằng nhánh chiết nên cây ở vườn còn nguyên. CHỜ anh chốt.
9. Đình là **cảnh riêng** như chợ huyện, không thêm gì vô vườn nên vườn không nặng hơn.

**Máy chủ:** thêm bảng mới và hai hàm mới (coi đình, góp), không sửa bảng cũ, không đổi cách lưu vườn. Mỗi lần góp có số riêng: rớt mạng giữa chừng rồi gửi lại thì không mất xu, không tính hai lần. Vườn `TEST` dùng đình riêng. Không có mạng thì coi được hình đình lần cuối, chưa góp được. Xu nằm trong máy người chơi nên máy chủ không kiểm được túi tiền; mức 40% cũng chặn luôn chuyện góp bậy số lớn. **Chỉ tạo bảng thật sau khi anh Ares cho phép riêng.**

**31/12: bản thử v204 với máy chủ giả đã xong** (`mon204-canh.js`, `mon204-goc.js`, `t204.js`), phần máy chủ `sql/mv2_dinh.sql` đã tạo và thử bằng vườn TEST cùng ngày.

**Thứ tự:** hình năm chặng → anh duyệt → bản thử với máy chủ giả → anh cho tạo bảng → thử bằng vườn TEST → chốt giá → live.

## 4. Cần anh chốt

1. Hướng và thứ tự bốn đợt.
2. Đình làng: **anh Ares chốt 31/12: cả xóm góp chung một cái.** Cách chơi và hình đều đã duyệt 31/12.
3. Giá: chốt theo từng đợt, sau khi đo lại nguồn xu.

## 5. Rủi ro

- Cồn và đình thêm mô hình, phải đo máy nóng trên điện thoại. Đình nên là cảnh riêng như chợ huyện.
- Chỉ bốn vườn tới đoạn này. Xong mỗi đợt phải coi lại số trước khi làm đợt kế.

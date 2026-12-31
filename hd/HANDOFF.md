# Miệt Vườn 2.0 · Hồ sơ bàn giao (viết gọn lại 31/12/2026, live v206)

Đọc hết file này trước khi sửa gì. Nói chuyện với anh Ares bằng tiếng Việt. Mọi chữ trong game là tiếng Việt, giọng miền Tây.

Nhật ký từng bản từ v106 tới v205 (v206 ở mục 3.0), cách dựng và lý do: `HANDOFF-lich-su.md` (tra theo số bản, đừng đọc hết). Trong đó chỗ nào ghi "đang làm", "chờ duyệt" là trạng thái lúc viết, việc còn mở thật thì coi mục 2.

---

## 1. Trạng thái hiện tại

| Thứ | Ở đâu |
|---|---|
| Bản live | **v206** (1/1/2027), https://fungiistudio.com/mietvuon2. `main` = `mietvuon2-online` = `94d1d4b` (repo `aresle86/fungiistudio`) |
| Nguồn game | `hd/live/vuon3d.html` trên nhánh `mietvuon2-dev` (giống `live/v206.html` từng byte) |
| Cách dựng | Mỗi bản một script: `live/v205.html` → `va206.sh` (`fix206.py`) → `live/v206.html`. Bản mới làm y vậy từ v206 |
| Artifact game | https://claude.ai/artifact/DkesRLV6eCUtN56HxQnwiT (v206, version `1798757346-d5c2`) |
| Kịch bản toàn cảnh, changelog từng bản | https://claude.ai/artifact/5zrepCFVxTCYk3zmhfgAuU (mục v206 id `ms2ybv8wmkh.115655`) |
| Máy chủ | Supabase `zgfanxtjdvioxpgpbcke`. SQL trong `hd/sql/`. Sao lưu, chìa khoá, khi có chuyện: `khoiphuc.md` |
| File trong Project "Farming game" | `miet-vuon-2.0.html` còn kẹt ở v105, chỉ anh Ares cập nhật tay được |

**Bắt đầu bằng:** `git fetch origin main` rồi so `mietvuon2/index.html` ở `FETCH_HEAD` với bản dựng từ nguồn. `git fetch` trơn ở máy này chỉ lấy nhánh dev, `origin/main` trong máy là dấu CŨ, đừng tin. Live đi trước thì lấy nguồn từ live (cuối mục 4.6) rồi mới vá.

---

## 2. Việc còn mở

**Chờ anh Ares**
- Thử trên iPhone thật: tiếng, tiệm chụp hình, cồn nổi, nhà ba gian, chợ (bấm là bán), Dọn kho, đi thăm, đình làng.
- Hai chỗ giá (nêu 2/12): thưởng "Chợ cần hôm nay" ×2 đang cao hơn mọi đường bán khác; Bến bà con (×1,05 tới ×1,25) thấp hơn đơn hàng xóm (×1,3).
- Vườn thử cũ trên máy chủ: coi 31/12 còn 50 vườn, bản cất ngày 21/11 (`mv2_farms_bak_21_11`) có 161, vậy là đã dọn rồi. Còn ba vườn TEST của đình làng.
- Tép bạc dồn nhiều: từ v195 mỗi bụi lục bình vớt lên kèm 1 tép (`tepDinh`), tối đa 4 bụi mỗi lần quay lại, không có trần. Có người chơi tới 77 con (31/12), không phải lỗi dữ liệu. Anh chốt 31/12: để vậy, không đặt trần.
- Gói Supabase đang Free, anh quyết trước khi quảng bá rộng.

**Để làm sau**
- Luật Lễ Kỳ Yên khi đình xong. Cấp 30: bảng tên vườn, hình cả vườn với Ngoại (`ke-hoach-tieu-xu.md`).
- Sau cấp 30: cứ 10.000 điểm kinh nghiệm Ngoại kể một chuyện, cho một món nhỏ. Không thêm cấp 31.
- Tre trăm đốt lớn rồi chưa cho gì. Cuống dừa ở cây bẹo ("Để sau").
- Ao lớn 3×3, mùa nước nổi (`ke-hoach-cap-21-30.md`).
- Tủ đồ còn một dòng nói "cấp 21", trái luật không nói số cấp tương lai.

**Chỗ chưa đẹp đã biết:** màn 320 px, hàng nút dưới đáy vườn cách nhau 2 px (`kho-day` báo `sat 3`); trang Kho bên phải hơi trống trên màn rộng; chữ bay nhỏ bị cắt mép khi hái giùm; màn ngắn 393×640 chưa vô bộ kiểm bắt buộc.

---

## 3. Bản gần nhất, những điều phải nhớ

### 3.0 v206, Dọn kho và gác bếp (LIVE 1/1/2027)

**ĐÃ LÊN LIVE 1/1/2027**, anh Ares nhắn "Duyệt". `main` = `mietvuon2-online` = `94d1d4b`, nền `c172182`, chỉ đổi `mietvuon2/index.html`, đủ 4 file nhạc. Trang thật 2.986.085 byte, giống từng byte bản dựng; mở bằng WebKit không lỗi; các trang khác vẫn 200. Chưa thử iPhone thật.

`live/v205.html` → `va206.sh` (`fix206.py`) → `live/v206.html`. Kiểm: `t206.js <trang> <thư mục hình> [chromium|webkit]`. Hình `hinh206/1-don-kho-moi.png`.

- Lý do: anh chê Dọn kho bắt bán hết, không phân biệt gác bếp với kho lu, gác bếp quá chật mà lại gợi ý bán rau.
- Tờ Dọn kho có hai thẻ Kho lu / Gác bếp, mở đúng chỗ đang chật (`K2S`, `SHEET.s`). Chạm món rồi bán 1 · 5 · 10 · Hết như chợ, tờ nằm yên.
- "Nhờ Ngoại" (`k2Nhanh`) chỉ bán phần dư, mỗi món tối đa 10 để giá không hạ. Chợ và Sổ kho chia hai khúc (`k2Chia`).
- **Số anh đã duyệt:** `gbCapN = n => 20 + 20 * n`, `GBX_MAX = 999` (cũ +10 rồi +15, dừng ở 10 kệ, 145 chỗ). Giá kệ giữ 150 + 100 mỗi kệ đã có. Kệ đã mua tự rộng ra.

### 3.1 v205, bấm là bán (LIVE 31/12/2026)

**ĐÃ LÊN LIVE 31/12** cùng v204, anh Ares nhắn "Đẩy đi". `main` = `mietvuon2-online` = `c172182`, nền `5f5e4fa`, dựng bằng plumbing, đủ 4 file nhạc. Trang thật 2.981.921 byte, giống từng byte bản dựng; mở bằng WebKit 393×660 không lỗi; trang chủ, /work/, Shot Lab vẫn 200. **Lưu ý:** `git fetch` ở máy này chỉ lấy nhánh dev, `origin/main` trong máy là dấu CŨ; muốn biết live thì `git ls-remote origin refs/heads/main` hoặc `git fetch origin main` rồi coi `FETCH_HEAD`.

`live/v204.html` → `va205.sh` (`fix205.py`) → `live/v205.html`. Kiểm: `t205.js <trang> <thư mục hình> [chromium|webkit] [a|b]`.

- Anh Ares không lấy thanh kéo (cách A) lẫn cách B: "cảm giác bấm bán như cũ sướng hơn", chỉ cần số lượng hợp lý 1 · 5 · 10.
- Thanh bán ở Chợ: Bán 1, Bán 5, Bán 10, Hết. Bấm là bán liền, thanh nằm yên để bấm tiếp, hết hàng mới đóng. Bỏ nút Nửa, Đồ dư và nút Bán lớn. Bán phần dư nhiều món thì vẫn ở Dọn kho (giữ nguyên, chưa đổi theo mức giữ giá).
- Số ô chốt lúc mở món (`SHEET.ban.o`), bán vơi thì ô mờ chứ không dời: bấm liên tay không trúng nhầm Hết. Vừa bán hết thì `K2NGU` chặn cú bấm dư, khỏi mở và bán nhầm món nằm dưới.
- Món quý không có nút Hết. Nút nào vượt mức giữ giá thì số tiền đổi màu.
- Luật giá không đổi.

### 3.2 v204, đình làng (LIVE 31/12/2026, lên cùng v205)

`live/v203.html` → `va204.sh` (`fix204.py`) → `live/v204.html`. Kiểm: `t204.js <trang> <thư mục hình> [chromium|webkit] [a|b]` (a, b là hai nửa chạy song song), có máy chủ giả bên trong.

- `mon201-hinh.js`: khối đình đã duyệt hình. `mon204-canh.js`: ráp cảnh, `d4Gop` gộp cả sân còn chừng 70 mảnh (từ hơn 430 lần vẽ còn khoảng 66 ở máy tính, 42 ở điện thoại), bỏ mặt khuất cả máy quay lẫn mặt trời. **Góc máy và hướng nắng của cảnh đình phải giữ nguyên** (`D4NHIN`, `D4NANG`), đổi là lòi chỗ trống.
- `mon204-goc.js`: luật góp, bảng, thẻ, bản đồ. `CHM.kind = 'dinh'` dùng chung khung với chợ huyện, chợ nổi.
- Đồ góp trừ ngay, nằm trong `ST.dinh.cho` kèm số riêng tới khi máy chủ nhận. Rớt mạng thì `dnTick` gửi lại đúng số đó. Máy chủ nhận bớt thì phần dư về kho.
- Hình đình lần cuối cất ở `localStorage` `mv2-dinh`, chỉ để coi lúc mất mạng.
- Nhiều vườn góp cùng một cây: cây trồng một lần, bảng đề hết tên (em tự chọn, cần nói với anh Ares).
- Bản đồ có thêm hàng đình trên cùng, chỉ từ cấp 10.
- **Máy chủ:** anh Ares cho tạo 31/12 ("Tạo đi"), `sql/mv2_dinh.sql` ĐÃ CHẠY (migration `mv2_dinh`): 4 bảng, 6 hàm, game chỉ gọi được `mv2_dinh_xem` và `mv2_dinh_gop`. Đã thử bằng 3 vườn TEST ở xóm 0: gửi lại không tính hai lần, trần 40%, tám lần góp cùng lúc, qua chặng, tới đình xong, bản v204 nối máy chủ thật trên Chromium và WebKit đều đạt. Đình xóm 1 (vườn thật) còn trống, chặng 1; phần bà con trong truyện góp 2% mỗi ngày đã bắt đầu tính từ 31/12, đúng ngày lên live nên để nguyên. Ba vườn TEST còn nằm trên máy chủ.

### 3.3 v202 và v203 (LIVE 31/12/2026)

`live/v201.html` → `va202.sh` → `live/v202.html` → `va203.sh` → `live/v203.html`.

**v202, năm gia vị:** xem cuối `de-xuat-cho-kho-bep.md`. Luống sau hè ở x 7,95 z -0,65 nằm trong vùng chạm rộng của gốc ổi T2 nên `plotHit` nhường cho `gvHit`.

**v203, đi thăm vườn** (`mon203-tham.js`, `fix203.py`, `t203.js`):
- Đang thăm thì không vẽ củi, lục bình, sâu, mũi tên (`oddTick`), và ẩn mọi bóng chỉ không thuộc liếp (`vBubClean`: trứng, khạp, hố ủ, bến…), vì lúc thăm chỉ chạm được liếp.
- Ghim chỉ hiện ở liếp còn làm được (`vWant`, `vHaiOk`, `visWaterIds`). Hết lượt thì ghim biến mất, nút Tưới cất đi. Trước đây nút Tưới ở vườn Ngoại ghi 14 mà chỉ tưới được 3.
- Thẻ trên đầu `#vBar`: mặt chủ vườn, việc nên làm kế, rổ và thùng tưới thay cho số. Nút Tặng quà, Vườn khác, Về nhà xuống cột nút bên phải (`#vDock`).
- Luật đổi công, số lượt mỗi ngày, lời gọi máy chủ: giữ nguyên.
- Vườn mẫu của Ngoại (`mauVuon`): cấp 17 thay vì 12, có ao nhỏ, thùng ong, giàn bầu và mướp, đu đủ, mãng cầu, khóm, mía, chuồng gà mái ngói, chòi vịt lá, rào bông bụp, bốn món kiểng. Không cồn, không nhà ba gian. Món quý nhất hái được vẫn 140 xu như trước.
- Ô để đồ, ao, cây đôi: phải là `m.land[id] = {st:'own'}` và không nằm trong `m.open`, không thì nền liếp đè lên ao.
- Bài kiểm đi thăm cần máy chủ giả: trang thử đổi địa chỉ máy chủ thành 127.0.0.1:9, WebKit cấm cổng đó nên `t203.js` thay cổng.

---

## 4. Cách làm việc (bắt buộc)

### 4.1 Quy trình với anh Ares
1. **Đề xuất trước khi làm việc lớn**, từ góc nhìn người làm game có kinh nghiệm, rồi anh chốt.
2. **Thiết kế mới, mô hình mới: gửi hình cho anh duyệt trước khi gắn vào game.** Tự xem hình trước khi gửi.
3. Mỗi đợt: **QC → deploy → changelog.** Đẩy live khi anh nói "Đẩy đi", "Lên"; một lời cho một bản. Anh nói "ok / ship luôn" và không có lỗi thì đẩy live luôn.
4. Việc tạo hình/video AI: **chỉ viết prompt**, không chạy Higgsfield.
5. Số kinh tế (giá, thưởng) và hình món mới: anh chốt. Ghi lên máy chủ: hỏi trước. **Không đụng vườn người chơi thật, không in mã vườn ra, kho git công khai nên không ghi tên hay mã người chơi.**
6. Anh đã bác: giá đồ kiểng tăng theo số món đã mua, thanh kéo để chọn số lượng bán, tự đoán ngôn ngữ theo máy.

### 4.2 Luật thiết kế
- **Chỉ hiện cái làm được ở cấp hiện tại.** Thứ chưa tới cấp thì ẩn hẳn, không tô xám kèm "Cấp N". **Không bao giờ nói số cấp tương lai** trong chữ khoá ("mai mốt", "chăm vườn thêm ít bữa nữa").
- **Chỉ ẩn vì chưa tới cấp (hoặc chưa tới mùa), không ẩn vì thiếu xu.** Thiếu xu thì nút tắt kèm "còn thiếu N xu".
- Lỗi, giới hạn, xác nhận hiện bằng **toast**. Ngoại không tự nói khi đang mở bảng, Sổ, thẻ hay vòng chọn.
- Chữ **tích cực**, đúng giọng miền Tây. Không chữ tắt. Cái gì icon đã nói thì không thêm chữ giải thích.
- **Cây không bao giờ chết vì người chơi vắng.** Không bán "xây nhanh" bằng xu. Xây lớn có thời gian chờ, bạn ghé phụ thì mau hơn.
- **Không âm bass nặng.** Mọi âm thanh tạo bằng code (WebAudio), không dùng file thu.
- Mọi thứ thêm vào phải liên quan miền Tây hay Việt Nam. Thứ không liên quan thì báo anh trước.
- Đất mới luôn có mương giữa các hàng liếp. Đồ đặt trên ô nằm trên cỏ xanh, không trên đất nâu trơ.
- Thứ mới phải dễ khám phá: việc hôm nay kéo người chơi vào thứ vừa mở; nâng cấp phải thấy khác bằng mắt.
- Trên điện thoại: nút menu xếp dọc mép phải; icon không quá to.

### 4.3 Luật mô hình 3D
- Low-poly, cùng độ chi tiết với mô hình cũ. Một khối chính nghiêng 3/4, ít mặt lớn màu phẳng. Các phần chồng lên nhau, không xuyên nhau. Phần thu hoạch (trái, lá) phóng to và lộ ra. Tán cây là các chùm lá rời, thân có nhánh. Mái lá, bông phủ kín, mượt.
- **Mô hình mới phải qua 3 bước trước khi gửi anh:** (1) chụp nhiều góc, kể cả cận hai đầu và nhìn từ trên xuống; (2) chiếu tia tìm chỗ thấy xuyên ra nước hay nền; (3) dò đỉnh tìm chi tiết lòi ra ngoài vỏ hay xuyên đáy. Mẫu: `hd/tGhe3.js`.
- Thêm vật có gọi `R()` thì giữ chuỗi ngẫu nhiên: `{ const sd0 = sd; …; sd = sd0; }`. Nếu không, mọi cỏ, bụi dựng sau sẽ xê dịch.

### 4.4 Luật code
- **Vá bằng script Python có kiểm tra**: mỗi chuỗi cần thay phải khớp đúng số lần mong đợi (hàm `rep(a, b, n=1)` assert). Không sửa tay trên dòng dài. Xem các file `hd/*fix*.py`, `hd/ui106.py`.
- Không viết chú thích `//` giữa dòng dài; dùng `/* */`. (Đã mất code vì nối dòng.)
- `Date.now()` là mili-giây, bảng thời lượng trong code là giây. So sánh phải ×1000.
- Dữ liệu từ người khác (tên vườn, payload hàng xóm) luôn thoát ký tự.
- Vật sinh/xoá liên tục phải dispose geometry, material riêng. Material từ `mat()` dùng chung, không dispose.
- Bảng vẽ lại định kỳ giữ trạng thái `details` và cuộn (`sheetSoft()`).
- Chức năng thử nghiệm chỉ hiện khi URL có `?dev`.
- Code trong module chạy xen `await LDY()` (nhường máy cho màn load). Hàm gọi sớm trong lúc tải có thể chạm biến chưa khai báo (TDZ). Bọc try như `avHud` ở v106a.
- Mỗi lần deploy đổi `const BUILD = 'vNNN'` (tab mở lâu sẽ thấy nút tải bản mới).

### 4.5 Kiểm
1. `bash vaNNN.sh`: vá, `node --check`, dựng trang thử `lp/mv2_tNNN.html`, soát `uiluat.py` (phải ra `LECH LUAT 0`).
2. `(cd lp && python3 -m http.server 8777 --bind 127.0.0.1)` chạy nền, xong thì tắt đúng tiến trình đó.
3. Bài kiểm riêng của bản mới (`tNNN.js`, chromium và webkit), xem hình bằng mắt.
4. Cả bộ: `zsh cong.sh mv2_tNNN.html <thư mục tạm>`. Còn lại duy nhất `sat 3` ở 320 px là như cũ. Máy đang nặng thì `tCay176`, `t194`, `t196` hay trượt vì chờ quá giờ: chạy lại riêng từng bài rồi mới kết luận.
- Trang thử có `window.__ev(code)` chạy lệnh trong game, `window.__ready` báo đã mở xong. Vườn thử phải có `plots: {}` và `v: 1`.
- `MV_ONLINE=1 python3 gen_test2.py uihook.js live/vNNN.html lp/mv2_onNNN.html` dựng trang nối **máy chủ thật**, chỉ dùng với vườn TEST.
- Các bài trước v170 phần lớn trỏ trang thử cũ (`mv2_test.html`…), không còn trong bộ kiểm. Trang thử cũ đã dọn 31/12, cần thì dựng lại bằng `gen_test2.py` từ `live/vNNN.html`.
- macOS không có `timeout`.

### 4.6 Deploy (chỉ khi anh Ares đã nói)
1. Dựng ở thư mục tạm: `buildsite.py` + nguồn (`hd/live/vuon3d.html`) → `mietvuon2/index.html`. Chắc `const BUILD` đã đổi.
2. `git fetch origin main`, lấy `FETCH_HEAD` làm nền. So trang live với bản dựng trước đó, phải giống từng byte.
3. `cp live/vNNN.html live/vuon3d.html`, commit trên `mietvuon2-dev`.
4. Commit lên nền đó bằng `GIT_INDEX_FILE` tạm (`read-tree`, `hash-object`, `update-index`, `write-tree`, `commit-tree`), **chỉ đổi `mietvuon2/index.html`**, bốn file `mietvuon2/nhac/*.m4a` phải còn.
5. `git -c credential.helper= -c credential.helper='!gh auth git-credential' push origin mietvuon2-dev <commit>:refs/heads/main <commit>:refs/heads/mietvuon2-online`.
6. Tải trang thật tới khi giống từng byte, `node kiemlive.js <hình.png>`, coi trang chủ, `/work/`, `/shotlab/` còn mở được.
7. Đẩy `hd/live/vuon3d.html` (nguồn thuần) lên Artifact game, thêm một dòng changelog vào cuối danh sách trong Doc, sửa mục 1 của file này.

**Lấy nguồn từ live:** `mietvuon2/index.html` = phần `head` trong `buildsite.py` + nguồn (tiêu đề thêm " · Fungii") + `\n</body></html>\n`. Cắt ngược là ra nguồn, dựng lại phải ra y hệt.

---

## 5. Game là gì

- Game làm vườn low-poly three.js (0.169 qua CDN), bối cảnh miền Tây. **Một file HTML duy nhất** (~2,9 MB, nhiều dòng rất dài), không có bước build.
- Một ngày trong game = 40 phút ngoài đời. Lưu `localStorage` key `mv2-state`, đồng bộ mây qua Supabase (mã vườn + mã bí mật, ẩn danh).
- **Ngoại** dẫn dắt, chỉ hiện chữ trong bong bóng, không có giọng. Người chơi xưng "con".
- 30 cấp. Việc Ngoại dặn (QUEST) là chỗ giới thiệu thứ mới.

Kinh nghiệm để lên cấp (`XPN`): 2: 10 · 3: 30 · 4: 80 · 5: 190 · 6: 310 · 7: 800 · 8: 1.800 · 9: 3.000 · 10: 4.300 · 11: 5.800 · 12: 7.500 · 13: 9.300 · 14: 11.200 · 15: 13.300 · 16: 15.500 · 17: 18.000 · 18: 20.500 · 19: 23.500 · 20: 26.500 · 21: 31.500 · 22: 37.000 · 23: 43.000 · 24: 49.500 · 25: 56.500 · 26: 64.000 · 27: 72.000 · 28: 80.500 · 29: 89.500 · 30: 99.000.

| Cấp | Mở ra (LVFEAT) | Rau mới | Việc Ngoại dặn để lên cấp này |
|---|---|---|---|
| 1 | Gieo, tưới, hái, bán, phủ rơm | cải, hành | – |
| 2 | Việc lặt vặt | rau muống | – |
| 3 | Đơn nhà bên, bắt sâu, ghé vườn bạn | ớt | Phát 14 bụi cỏ mé mương |
| 4 | Bếp Ngoại, nhặt củi, góc vườn mới | bắp | Đắp đủ 8 liếp + giao 1 đơn |
| 5 | Mua gà, ấp trứng | cà chua | Góp 120 xu dọn góc vườn (mở không cần tải lại) |
| 6 | Chuồng vịt, cây cổ tích vú sữa | khổ qua | Ấp nở 1 con gà |
| 7 | Nong phơi, bãi hông nhà | mồng tơi, đậu bắp | Dựng chuồng vịt + lượm 2 trứng vịt |
| 8 | Khạp muối, cây trái đầu (chuối), bướm | chuối | Đắp 2 liếp bãi hông nhà + phơi 1 mẻ |
| 9 | Câu cá, mé sông, khạp nuôi cá | ổi | Muối 1 khạp + trồng 1 gốc chuối |
| 10 | Ghe chợ nổi (ghe bẹo) | khế | Khai hoang 2 ô mé sông + câu 1 con cá |
| 11 | Lò sấy, sau nhà 10 ô | xoài | Giao 1 đơn ghe + 8 đơn nhà bên |
| 12 | Hố ủ phân, món Tết | dừa | Góp 250 xu dọn tre gai sau nhà |
| 13 | Trang trí vườn, giàn nong hai tầng, thêm khạp | – | Bón 1 liếp + phơi/sấy 10 mẻ |
| 14 | Lò ấp vịt | – | Mua 1 món trang trí + nâng nong hay khạp |
| 15 | Giỏ lục bình, mái lá mới | – | Góp 400 xu lợp mái (~10 tiếng, bạn ghé phụ) |
| 16 | Đào ao cá (2×2 ô) | – | Đan 2 giỏ + nấu 8 nồi món cá |
| 17 | Nuôi ong, món mật ong | – | Đào ao cá + hái 5 vụ cây trái |
| 18 | Sửa sang nhà cửa | – | Góp 600 xu sửa nhà (~8 tiếng) |
| 19 | Ghe tam bản đặt lờ | – | Câu đủ 15 loài cá |
| 20 | Một năm ở vườn Ngoại (tổng kết) | – | Lấy lờ ghe tam bản 1 lần |

Thêm sau bảng này: quầy nước và đình làng (10), gia vị sau hè (11), 12 giống miệt vườn (13 tới 20). Từ 21: chợ huyện, tiệm may (21) · sầu riêng (22) · áo dài, lụa (23) · dừa sáp (24) · tiệm chụp hình (25) · cồn nổi (26) · nhà ba gian (27) · góp xu xây đình (28). Số cấp chính xác thì coi `LVFEAT`, `UNLOCK` trong mã.

Người chơi cũ giữ đồ đã có dù cấp mở bị dời (`ST.keep`).

**Cây cổ tích** (đặc sản của game): vú sữa, tre trăm đốt, trầu cau, dưa hấu Mai An Tiêm, khế vàng, Sọ Dừa. Đốm sáng → chạm → lớn theo giờ thật → Ngoại kể từng đoạn → Sổ cổ tích.

---

## 6. Bản đồ code (tìm theo tên)

| Chủ đề | Tên trong code |
|
| Bán, giá, chợ | `MK`, `priceAt`, `sellValue`, `act.sell`, `mkcLeft`, `k2Bar`, `k2BarH`, `k2Tap` |
| Chợ huyện, đình, chợ nổi | `CHM.kind` (`dinh`, `cn`), `DN`, `dnBar`, `CNX` |
| Cồn, nhà ba gian | `CON`, `NBG` |

Tên trong bảng trên phần lớn có từ v105, tìm không thấy thì tra `HANDOFF-lich-su.md`.

---

## 7. Tài liệu khác

| File | Để làm gì |
|---|---|
| `ke-hoach-tieu-xu.md` | Cấp 21 tới 30, chỗ tiêu xu, luật đình làng |
| `ke-hoach-cap-21-30.md` | Nguyên tắc cho đoạn cuối, ý gốc |
| `ke-hoach-tet-2027.md` | Mùa Tết, mùng 1 là 6/2/2027 |
| `ke-hoach-che-bien.md` | Công thức món, các đợt chế biến |
| `de-xuat-cho-kho-bep.md` | Luật chợ, kho, bếp, chừa đồ, gia vị |
| `hud-hethong.md` | Luật giao diện, `uiluat.py` và `uicheck.js` đo theo mục 10 |
| `khoiphuc.md` | Chìa khoá, sao lưu, khôi phục |
| `tai-lieu-cu/` | Đề xuất tháng 11 đã làm xong hoặc đã thay |

## 8. Về anh Ares
Creative director, chạy Fungii Studio (TP.HCM). Mạnh về concept, hình ảnh, trải nghiệm; không viết code. Anh chơi thử trên máy tính lẫn điện thoại và hay gửi ảnh chụp lỗi. Anh muốn game sống động (ánh sáng ngày đêm, đom đóm, lá bay, cá nhảy), kinh tế chặt và hợp lý, thứ gì phi lý là anh hỏi lại. Khi anh hỏi "m thấy sao", trả lời như người làm game có kinh nghiệm: nêu ý kiến rõ và lý do.

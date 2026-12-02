# -*- coding: utf-8 -*-
# Ghi v186 + hai điểm kinh tế chờ anh Ares chốt
import io
p = '/Users/macintoshhd/Documents/fungiistudio/hd/HANDOFF.md'
s = io.open(p, encoding='utf-8').read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:90])
    s = s.replace(a, b)

rep("| Nguồn game | `hd/live/vuon3d.html` trên nhánh **`mietvuon2-dev`** (= v185, khớp live). Mỗi bản = một script vá:",
    "| Nguồn game | `hd/live/vuon3d.html` trên nhánh **`mietvuon2-dev`** (= v185, khớp live). Bản mới nhất là **v186, đã dựng, CHƯA ĐẨY** (`live/vuon3d.html` → `fix186.py` → `live/v186.html`). Mỗi bản = một script vá:")

rep("| Việc kế tiếp | **Thêm cỡ màn ngắn vô bộ đo**",
    "| Việc kế tiếp | **Đẩy v186** khi anh Ares nhắn. Rồi **vẽ lại hình vú sữa Lò Rèn** (anh duyệt hướng rồi mới gắn — xem mục v186). Rồi **chốt hai điểm kinh tế** (món Tết không ai mua · thưởng mua chuộng ×2 · Bến bà con trả thấp hơn đơn NPC — xem mục dưới). Rồi **thêm cỡ màn ngắn vô bộ đo**")

a = "\n## v185 (24/11/2026) — ba lỗi ở chợ nổi, anh Ares báo từ iPhone thật"
assert s.count(a) == 1

them = u"""
## Hai điểm kinh tế chờ anh Ares chốt (02/12/2026)

### A. Cúc mâm xôi với dưa hấu ruột vàng gần như không ai mua

Cả hai đều `rare: 'tet'`. Mà **gần hết mọi chỗ mua đều lọc `!CROPS[k].rare`**: đơn nhà bên (`ordMakeOld`, `ordCanMake`), ghe bẹo, đơn mâm cơm, chuyến hàng ghe tam bản (`tbChuyen`), ghe NPC chợ nổi (`cnoPool`), món chợ mua chuộng (`mkcDay`), việc Ngoại nhờ, góp xóm. **Kể cả `tetOrd` — ghe chợ hoa Tết "bày mâm ngũ quả", ×1,6, đúng cái ghe sinh ra để mua đồ Tết — cũng lọc `rare` ra.**

Không có một công thức nấu / phơi / muối nào dùng tới hai món này (đã rà: chỉ xuất hiện trong `KTRAI`/`KKHAC`, tức bảng xếp nhóm trong kho).

Còn đúng hai đường ra:
1. Bán thẳng ở chợ nhà — cúc 27 xu, dưa hấu vàng 40 xu (giá nền, tụt dần)
2. Bày ở Bến bà con cho người chơi thật mua — ×1,05 đến ×1,25

Ghi chú cũ trong hồ sơ: *"Cúc thêm chỗ dùng (trà, chưng Tết, cúng) Ares chưa chọn"* — đúng cái này, treo từ hồi đó.

**Hướng đề nghị:** cho `tetOrd` nhận giống Tết (bỏ lọc `rare` riêng cho ghe chợ hoa Tết), vì đó là chỗ hợp lý nhất cả về luật lẫn về chuyện. Thêm chỗ dùng cho cúc (chưng Tết trong nhà, cúng miếu) thì là việc lớn hơn, cần anh chốt.

### B. Giá bán trực tiếp — anh muốn nó là thấp nhất; gần đúng rồi, trừ hai chỗ

Đo hệ số thật so với giá gốc `GD(k).sell`:

| Đường bán | Hệ số | Ở đâu trong mã |
|---|---|---|
| **Chợ nhà, bán thẳng** | **×1,0 → ×0,5** | `MK = { n: 10, step: .1, floor: .5 }` — mỗi 10 món trong ngày tụt 10%, sàn 50% |
| Bến bà con (người chơi thật) | ×1,05 / 1,15 / 1,25 | `CNB.PL` |
| Đơn nhà bên | ×1,3 | `ORD.mul` |
| Chuyến hàng ghe tam bản | ×1,3 | `TB.chomul` |
| Đơn giống quý | ×1,4 | `ordQuy` |
| Chuyến hàng ghe chợ nổi | ×1,45 | `cnoOrders` |
| Đơn mâm cơm | ×1,5 | `ordMam` |
| Ghe bẹo | ×1,6 | `GHE.mul` |
| Ghe chợ hoa Tết | ×1,6 | `tetOrd` |

**Vậy luật anh muốn gần như đã đúng sẵn: bán thẳng là nền, mọi đường khác 1,3–1,6 lần.** Hai chỗ phá luật:

1. **Thưởng "mua chuộng" trả ×2 ngay tại chợ nhà.** `sellValue` cộng thêm `min(mkcLeft(k), n) * GD(k).sell` — tức món nào nằm trong 3 món chợ cần hôm nay (từ cấp 3) thì phần trong hạn mức được **gấp đôi giá gốc**, cao hơn mọi đường khác trong game. Đây là chỗ duy nhất bán thẳng lại là giá cao nhất.
2. **Bến bà con (×1,05–1,25) thấp hơn đơn NPC (×1,3).** Bán cho người chơi thật đang là đường gần thấp nhất, trong khi anh muốn "bán cho hàng xóm" nằm nhóm cao.

**Hướng đề nghị:** (1) hạ thưởng mua chuộng xuống cỡ ×1,2–1,3 cho nó nằm trong nhóm, hoặc dời nó khỏi chợ nhà; (2) nâng ba nấc Bến bà con lên cho vượt đơn NPC. **Cả hai đều là số kinh tế nên chờ anh chốt, em chưa đụng.**

## v186 (02/12/2026) — ba chỗ anh Ares báo

**BẢN NHÁP — đã dựng, CHƯA ĐẨY.** `fix186.py`, v185 → v186.

### 1. Sổ cá nói mồi như luật cứng, thực ra chỉ là cá thích

Anh Ares: *"trong sổ ghi tép bạc chỉ ăn cơm nhưng có người câu được tép bạc bằng trùng"*.

Đọc lại thì game chia điều kiện câu làm **ba mức khác nhau**, mà Sổ in cả ba ngang hàng cách nhau bằng dấu `·` nên đọc thành ba điều kiện bắt buộc:

| Điều kiện | Mức | Chỗ trong mã |
|---|---|---|
| Mùa, giờ, trăng | **luật cứng** | `fAvail(f)` — lọc thẳng |
| Chỗ thả câu | cứng với cá hiếm (`tier ≥ 1` → ×0), **mềm với cá thường** (`tier 0` → ×0,15) | `fishPick` |
| **Mồi** | **mềm với mọi con** — đúng mồi ×3 | `fishPick`, `FM.bait && f.bait === FM.bait ? 3 : …` |

Tép bạc: `tier 0`, giờ `sáng` (cứng), chỗ `mé lục bình` (mềm), mồi `cơm nguội` (mềm). **Câu bằng trùn vẫn dính là đúng thiết kế.**

**Sửa chữ, không đụng cơ chế** (biến mồi thành luật cứng = ngồi câu cả buổi không dính gì vì cầm sai mồi = phạt người chơi). `fHint` đổi: cá thường thì chỗ ghi `hay ở <chỗ>`, và mồi ghi `thích mồi <mồi>`. Đo thật:

- Tép bạc — `hay ở mé lục bình · sáng · thích mồi cơm nguội`
- Cá lóc (hiếm) — `gần bến · sáng, chiều · thích mồi tép`

### 2. Nút chuyến hàng ghe tam bản nói dối

Anh Ares: *"chất rau lên chưa đủ nhưng vẫn đc thả tiền y vậy để chở đi bán"*.

**Tiền thật ra không hề được trả khi thiếu** — `tbChoGo()` chỉ cộng xu khi `o.items.every(([k, q]) => tbGot(o, k) >= q)`. Cơ chế đúng. Hỏng ở cái nút: nhãn tính bằng `okc || !okm ? 'Chở đi' : 'Chất lên ghe'`, nên **trường hợp hết đồ để chất mà vẫn chưa đủ (`okc` false, `okm` false) lại ra "Chở đi"**, kèm nguyên số xu ở dòng phụ, nhìn như sắp lãnh tiền — mà nút đang bị khoá.

Sửa thành ba trạng thái thật, đo trong trình duyệt:

| Tình huống | Trước | Sau |
|---|---|---|
| Đủ hàng chất đầy | Chở đi · 465 xu | Chở đi · 465 xu |
| Còn chất thêm được | Chất lên ghe · 465 xu | Chất lên ghe · **đủ hàng mới lãnh 465 xu** |
| Hết đồ chất, chưa đủ | **Chở đi · 465 xu** | **Chưa đủ hàng · đủ hàng mới lãnh 465 xu** |

**Chưa đụng:** rau chất lên ghe là rời kho, nằm trên ghe chờ qua ngày (`STORE(k)[k] -= c`, `B.co` giữ khi `tbGotN > 0`). Không mất, nhưng món hết mùa thì kẹt lâu. Và `gianMake` không bị `bedCap()` chặn như `act.openBed` — dựng giàn lách được hạn mức liếp; có từ trước, chưa sửa.

### 3. Chạm ô đất trống chỉ có "Đắp liếp"

Anh Ares: *"khi làm liếp đất mới hiện chỉ có lựa chọn đắp liếp thay vì cả 2"*.

Đúng: có **hai bảng khác nhau** cho ô đất trống.

- `suaHTML(id)` (chạm thường) — chỉ `UX.btn('openbed', 'Đắp liếp')`, không hề có giàn
- Hàng nút trong Sắp vườn — có cả `Liếp` lẫn `Giàn · 90 xu`

Thêm nút `Dựng giàn · 90 xu` ngay cạnh `Đắp liếp` trong `suaHTML`, chỉ hiện khi `gianOk()` (cấp đã mở giống leo giàn), khoá khi thiếu xu. Thêm nhánh `opengian` vô bộ phân việc của bảng, gọi `gianMake(id)` rồi đóng bảng. Đo thật ở ô `H1`: bảng ra **"Đắp liếp" + "Dựng giàn · 90 xu"**.

### Còn nợ: hình vú sữa Lò Rèn đụng hình dừa

Anh Ares hỏi hình dừa với vú sữa có lẫn nhau không — **có**. Dựng năm hình cạnh nhau ở đúng cỡ trong game: `dua` (Dừa) và `vusualr` (Vú sữa Lò Rèn) **cùng một bố cục** — quả tròn xanh nhạt + miếng cắt trắng bên cạnh. Ở 62 điểm còn ráng phân biệt, xuống **28 và 40 điểm (cỡ trong kho và trên thẻ) thì không phân biệt nổi**. Vú sữa tím (trái cổ tích `vusua`) khác hẳn, không sao; dừa sáp có ống hút nên ổn.

Hình vẽ bằng mã: `shot('vusualr', …)` trong khối `crop5`, hiện là cầu xanh `#79B44A` + nửa bổ ngang ruột trắng + sao tím nhạt giữa (sao đó ở cỡ nhỏ không thấy). **Chưa sửa — đợi anh chốt hướng vẽ lại.** Hướng đề nghị: đổi màu vỏ cho ngả tím hồng ở cuống + thêm lá có mặt dưới vàng đồng (đặc điểm thiệt của giống này), vì **màu đọc được ở 28 điểm còn mặt cắt hình sao thì không**.

### Cổng

`node --check` sạch · `uiluat.py` → `LECH LUAT 0 {}` · uicheck `khac nhau 0 loi trang 0` ở 390×844, 360×740, 1280×800 · `tCay176.js` **ĐẠT HẾT 13/13**. Lỗi console chỉ có `ERR_UNSAFE_PORT` của bàn thử. **Chưa thử iPhone thật.**
"""
s = s.replace(a, them + a, 1)

io.open(p, 'w', encoding='utf-8').write(s)
print('xong ghi v186')

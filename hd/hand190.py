# -*- coding: utf-8 -*-
import io
p = 'HANDOFF.md'
s = io.open(p, encoding='utf-8').read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:80])
    s = s.replace(a, b)

moi = u"""## v190 (04/12/2026) — cuống trái dừa dày lên

**BẢN NHÁP — đã dựng, CHƯA ĐẨY.** `fix190.py`, v189 → v190. Anh Ares: *"cuống dừa như cũ chỉ cho nó dầy lên xí là ok"*, rồi chọn mức *"dày 2"*.

### Sửa lại chỗ sổ này ghi sai

Mục v187 ghi **"trái dừa không có cuống nào hết"** — nói về mô hình `dua` trong bảng `ITEM` (đồ treo cây bẹo ngoài chợ nổi), đúng là trơn không cuống. Nhưng câu anh Ares nói — *"cái cuốn dừa hiện tại còn nhỏ hơn cuốn vú sữa nữa"* — là nói về **hình trong kho**, `icon('dua', …)`. Hình đó **có** cuống: một ống cong `curveTube` bán kính `.011` màu `#6E9F57`. Hai trái dừa khác nhau, lần trước gom chung làm một. **Trái trên cây bẹo vẫn chưa có cuống** — chưa hỏi, chưa làm.

### Đã sửa

Giữ nguyên hết hình cuống: cùng đường cong, cùng màu `#6E9F57`, cùng chỗ cắm trên đỉnh trái, cùng cái nhú với năm đài hoa quanh gốc. Chỉ đổi bề dày:

| | cũ | mới |
|---|---|---|
| Bán kính | `.011` đều từ gốc tới ngọn | gốc `.019` thon lên ngọn `.013` |
| Chia ống | 4 khúc · 5 cạnh | 6 khúc · 6 cạnh |

Chia ống nhiều hơn vì ống dày mà ít cạnh thì nhìn ra ống vuông. So với cuống vú sữa (`.013`–`.019`) thì giờ cuống dừa dày bằng hoặc hơn — đúng ngoài đời, buồng dừa treo trên cọng to.

Đã dựng thử ba mức để anh chọn (`hd/duyet-dua/cuong-dua-ba-muc-day.jpg`): `.016` · `.019` · `.022`. Anh chọn `.019`.

**Điều nên biết:** dày lên thì thấy được cuống, nhưng nó vẫn **xanh cùng tông với vỏ dừa** nên đứng cạnh cuống nâu của vú sữa vẫn lặng hơn. Muốn nó rõ hơn nữa thì đòn bẩy là **màu**, không phải bề dày — anh Ares chọn giữ nguyên màu.

### Cổng

`node --check` sạch · `uiluat.py` → `LECH LUAT 0 {}` · uicheck `khac nhau 0 loi trang 0` ở 390×844, 360×740, 1280×800 · cây cổ tích ĐẠT. Coi mắt thường trong kho, dừa đứng cạnh vú sữa (`hd/duyet-dua/kho-v190-dua-canh-vu-sua.jpg`). Đổi đúng 2 dòng. **Chưa thử iPhone thật.**

"""

rep(u"## v189 (03/12/2026) — phần cá trong ao đổi thành hàng thẻ\n", moi + u"## v189 (03/12/2026) — phần cá trong ao đổi thành hàng thẻ\n")

rep(u"`hd/live/vuon3d.html` trên nhánh **`mietvuon2-dev`** (= v189, khớp live, giống v189.html từng byte). Chưa có bản nháp nào chờ đẩy.",
    u"`hd/live/vuon3d.html` trên nhánh **`mietvuon2-dev`** (= v189, khớp live). Bản mới nhất là **v190, đã dựng, CHƯA ĐẨY** (`live/v189.html` → `fix190.py` → `live/v190.html`).")

rep(u"| Việc kế tiếp | **Cuống trái dừa** — trái dừa là trái duy nhất trong game không có cuống, anh Ares đã chỉ ra, chờ anh chốt có thêm cuống gỗ dày không (xem mục v187). Rồi **chốt hai điểm kinh tế**",
    u"| Việc kế tiếp | **Đẩy v190** khi anh Ares nhắn. Rồi **cuống trái dừa treo cây bẹo** — mô hình `dua` trong bảng `ITEM` vẫn trơn không cuống, chưa hỏi anh (xem mục v190). Rồi **chốt hai điểm kinh tế**")

io.open(p, 'w', encoding='utf-8').write(s)
print('xong HANDOFF', len(s))

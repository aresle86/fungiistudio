# -*- coding: utf-8 -*-
# Ghi v187 (hình vú sữa Lò Rèn) vô HANDOFF.md
import io
p = '/Users/macintoshhd/Documents/fungiistudio/hd/HANDOFF.md'
s = io.open(p, encoding='utf-8').read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:90])
    s = s.replace(a, b)

rep("| Nguồn game | `hd/live/vuon3d.html` trên nhánh **`mietvuon2-dev`** (= v186, khớp live). Mỗi bản = một script vá:",
    "| Nguồn game | `hd/live/vuon3d.html` trên nhánh **`mietvuon2-dev`** (= v186, khớp live). Bản mới nhất là **v187, đã dựng, CHƯA ĐẨY** (`live/vuon3d.html` → `fix187.py` → `live/v187.html`). Mỗi bản = một script vá:")

rep("| Việc kế tiếp | **Vẽ lại hình vú sữa Lò Rèn** (anh duyệt hướng rồi mới gắn — xem mục v186). Rồi",
    "| Việc kế tiếp | **Đẩy v187** khi anh Ares nhắn. Rồi **cuống trái dừa** — trái dừa là trái duy nhất trong game không có cuống, anh Ares đã chỉ ra, chờ anh chốt có thêm cuống gỗ dày không (xem mục v187). Rồi")

a = "\n## Hai điểm kinh tế chờ anh Ares chốt (02/12/2026)"
assert s.count(a) == 1

them = u"""
## v187 (03/12/2026) — vẽ lại hình vú sữa Lò Rèn

**BẢN NHÁP — đã dựng, CHƯA ĐẨY.** `fix187.py`, v186 → v187. Anh Ares chọn **phương án A**.

### Vì sao phải vẽ lại

Hình cũ `shot('vusualr', …)` là **cầu xanh `#79B44A` + nửa bổ ngang ruột trắng `#F6F2E6` + sao tím nhạt** — **trùng y bố cục hình Dừa** (cũng là cầu xanh nhạt + miếng cắt trắng). Dựng năm hình cạnh nhau ở đúng cỡ trong game: 62 điểm còn ráng phân biệt, **28 và 40 điểm (cỡ thiệt trong kho và trên thẻ) thì không phân biệt nổi**. Ngôi sao tím ở giữa mặt cắt thì ở cỡ nhỏ không thấy gì.

### Ba vòng thử, hai lần anh Ares bác

- **Vòng 1** — A (trái nguyên + lá hai mặt) và B (nửa trái, mặt cắt sao). B hỏng: góc máy làm mặt cắt nhìn nghiêng, ngôi sao mất hẳn.
- **Vòng 2** — A thêm vành hồng, B nhìn thẳng mặt cắt với sao tím đậm. Cả hai đọc được. Anh Ares: *"cái lá trên vú sữa lò rèn nhìn ko ra và ko đính vào đâu cả"* — đúng: lá cách cuống một khoảng hở, mà lớp màu đồng lại to hơn lớp xanh nên nhìn ra một miếng vải nâu vàng.
- **Vòng 3** — **bỏ hẳn cái lá**. Lý do không chữa mà bỏ: ở cỡ 28 điểm cái lá chỉ còn chừng 6 điểm, không hình dạng nào đọc được ở cỡ đó. A phân biệt bằng **màu**, B bằng **ngôi sao**. Anh Ares chọn **A**.

### Hình mới (phương án A)

Trái nguyên, không miếng cắt, không lá:

```js
add(p, fin(jit(new T.IcosahedronGeometry(.29, 2), .006)), '#C3DA92', 0, -.02, 0, null, [1, .9, 1]);   // vỏ xanh nhạt, hơi dẹt
add(p, fin(new T.SphereGeometry(.293, 16, 8, 0, 6.283, 0, .62)), '#D98FAE', 0, -.02, 0, null, [1, .9, 1]);   // vành hồng quanh cuống
add(p, fin(new T.CylinderGeometry(.013, .019, .105, 5)), '#7E6A3E', 0, .30, 0, [.1, 0, .14]);   // cuống nâu mảnh, hơi nghiêng
// + 5 đài hoa hình nón '#5E8A3A' quanh gốc cuống
```

Vành hồng là thiệt với giống Lò Rèn (trái ửng hồng phía cuống), và **màu thì đọc được ở 28 điểm** — khác với hình dạng. Đo lại cả bốn cỡ: không còn đụng Dừa, Vú sữa tím, Bưởi hay Dừa sáp.

Hình các vòng thử ở `hd/duyet-vusua/` (**không commit**).

### Hai chuyện kiểm thêm

**Trái trên cây ngoài vườn vẫn khớp.** Cây vú sữa trong vườn (`const vusua = p => …`, khối `NTF`) treo trái màu `#C6D872` / `#9ACD5A` — xanh nhạt, hợp với hình mới `#C3DA92`. Không phải sửa. Và lá trên cây đó **đã có mặt dưới vàng đồng sẵn** (`leafTwo(…, i % 3 ? '#C9A040' : '#B88A34', …)`) — tức cái nét anh muốn đã nằm trên cây thiệt, chỗ có đủ chỗ cho nó đọc ra; chỉ là hình biểu tượng 28 điểm không cõng nổi.

**Chưa đụng:** màu nổi lúc hái `vusualr: '#79B44A'` vẫn là xanh cũ, không đổi (nó là màu thân trái, vẫn đúng).

### Còn nợ: trái dừa không có cuống

Anh Ares: *"cái cuốn dừa hiện tại còn nhỏ hơn cuốn vú sữa nữa m dò lại coi"*. Dò rồi — **còn hơn vậy: trái dừa không có cuống nào hết**. Mô hình trái dừa đúng một khối cầu bẹp:

```js
dua: g => M(sph(.095, 8, 6), '#3F7F3A', 0, 0, 0, { p: g, s: [1.25, 1, 1] })
```

So với `bi` (có `cyl(.012, .016, .05, 5)` làm cuống), vú sữa tím và bưởi đều có cuống nâu rõ. Cái nhú xanh nhỏ trên hình dừa không phải cuống. Ngoài đời buồng dừa treo trên cọng to, nên **trái sai là trái dừa chứ không phải vú sữa**. **Chưa sửa** — đụng vô hình đã duyệt từ trước, chờ anh chốt.

### Cổng

`node --check` sạch · `uiluat.py` → `LECH LUAT 0 {}` · uicheck `khac nhau 0 loi trang 0` ở 390×844, 360×740, 1280×800 · `tCay176.js` **ĐẠT HẾT 13/13**. Đo hình thật trong trình duyệt ở cả bốn cỡ. Thêm 15 dòng đổi. **Chưa thử iPhone thật.**
"""
s = s.replace(a, them + a, 1)

io.open(p, 'w', encoding='utf-8').write(s)
print('xong ghi v187')

# -*- coding: utf-8 -*-
# v187: vẽ lại hình vú sữa Lò Rèn (anh Ares chọn phương án A).
# Hình cũ là "quả tròn xanh + nửa bổ ngang ruột trắng" — đụng y hệt bố cục hình Dừa,
# ở cỡ 28 và 40 điểm (cỡ thiệt trong kho) không phân biệt nổi.
# Hình mới: trái nguyên, vỏ xanh nhạt, vành hồng quanh cuống, cuống nâu mảnh cắm giữa
# năm đài hoa. Bỏ hẳn miếng cắt trắng, và không có lá (ở 28 điểm lá chỉ còn 6 điểm,
# không đọc ra — bản thử vòng 1 và 2 anh Ares nhận xét "nhìn ko ra và ko đính vào đâu cả").
import io, sys
src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:90])
    s = s.replace(a, b)

rep("const BUILD = 'v186'", "const BUILD = 'v187'")

m0, m1 = "shot('vusualr', p => {", "  // ---- SẦU RIÊNG"
assert s.count(m0) == 1 and s.count(m1) == 1, 'moc khong duy nhat'
i, j = s.find(m0), s.find(m1)
assert 0 < i < j, 'moc sai thu tu'

moi = u"""shot('vusualr', p => { add(p, fin(jit(new T.IcosahedronGeometry(.29, 2), .006)), '#C3DA92', 0, -.02, 0, null, [1, .9, 1]);
    add(p, fin(new T.SphereGeometry(.293, 16, 8, 0, 6.283, 0, .62)), '#D98FAE', 0, -.02, 0, null, [1, .9, 1]);
    add(p, fin(new T.CylinderGeometry(.013, .019, .105, 5)), '#7E6A3E', 0, .30, 0, [.1, 0, .14]);
    for (let k = 0; k < 5; k++){ const a = k * 1.2566; add(p, fin(new T.ConeGeometry(.03, .08, 3)), '#5E8A3A', Math.cos(a) * .045, .235, Math.sin(a) * .045, [Math.sin(a) * 1.45, 0, -Math.cos(a) * 1.45]); } }, V(.15, .32, 1));
  """
cu = s[i:j]
s = s[:i] + moi + s[j:]

# chú thích phía trên cho khớp hình mới
rep("  // ---- VÚ SỮA LÒ RÈN: trái tròn xanh bóng, nửa bổ ngang ruột trắng sữa, sao tím nhạt giữa ----",
    "  // ---- VÚ SỮA LÒ RÈN: trái nguyên vỏ xanh nhạt, vành hồng quanh cuống, cuống nâu mảnh giữa năm đài hoa ----")

io.open(dst, 'w', encoding='utf-8').write(s)
print('xong', dst, len(s), 'ky tu · khoi cu dai', len(cu), '· khoi moi dai', len(moi))

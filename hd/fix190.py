# -*- coding: utf-8 -*-
# v190: cuống trái dừa dày lên.
# Anh Ares: "cuống dừa như cũ chỉ cho nó dầy lên xí là ok".
# Hình cuống giữ nguyên hết: cùng đường cong, cùng màu xanh #6E9F57, cùng chỗ cắm
# trên đỉnh trái, cùng cái nhú với năm đài hoa quanh gốc. Chỉ đổi bề dày.
#   cũ: bán kính .011 đều từ gốc tới ngọn (mảnh hơn cả cuống vú sữa .013–.019,
#       lại cùng tông xanh với vỏ dừa nên nhìn vô là lẫn mất).
#   mới: gốc .019 thon lên ngọn .013 — dày gần gấp đôi ở gốc, vẫn thon, không thành cành.
# Ống chia 6 khúc 6 cạnh thay vì 4 khúc 5 cạnh: ống dày mà ít cạnh thì nhìn ra ống vuông.
# Đây là hình trái dừa trong kho/chợ. Trái dừa treo trên cây bẹo ngoài chợ nổi là mô hình
# khác, vẫn chưa có cuống — chờ anh Ares chốt, không gom vô bản này.
import io, sys
src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:90])
    s = s.replace(a, b)

rep("const BUILD = 'v189'", "const BUILD = 'v190'")

rep("curveTube(p, [tp.clone(), tp.clone().add(V(.02, .08, 0)), tp.clone().add(V(.06, .14, 0))], () => .011, '#6E9F57', 4, 5);",
    "curveTube(p, [tp.clone(), tp.clone().add(V(.02, .08, 0)), tp.clone().add(V(.06, .14, 0))], t => .019 - t * .006, '#6E9F57', 6, 6);")

io.open(dst, 'w', encoding='utf-8').write(s)
print('xong', dst, len(s), 'ky tu')

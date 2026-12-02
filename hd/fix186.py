# -*- coding: utf-8 -*-
# v186: ba chỗ anh Ares báo
#   1. Sổ cá nói mồi như luật cứng, thực ra chỉ là cá thích (×3), mồi nào cũng câu được.
#      Chỗ thả câu cũng mềm với cá thường (×0,15 nếu sai chỗ), cứng với cá hiếm.
#      Chỉ mùa / giờ / trăng mới là luật cứng (fAvail). Sửa chữ cho đúng mức độ.
#   2. Nút chuyến hàng ghe tam bản: hết đồ chất mà chưa đủ thì nút vẫn ghi "Chở đi" kèm
#      nguyên số xu, nhìn như sắp lãnh tiền, mà bấm không được. Tiền thật ra KHÔNG hề
#      được trả khi thiếu — chỉ cái nút nói dối.
#   3. Chạm ô đất trống chỉ có "Đắp liếp", phải vô Sắp vườn mới dựng giàn được.
#      Thêm nút "Dựng giàn" ngay cạnh, khi cấp đã mở giống leo giàn.
import io, sys
src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:90])
    s = s.replace(a, b)

rep("const BUILD = 'v185'", "const BUILD = 'v186'")

# 1. Sổ cá: "mồi cơm nguội" -> "thích mồi cơm nguội"; chỗ của cá thường -> "hay ở ..."
rep("  return `${s2} · ${g} · mồi ${BAITN[f.bait]}${f.mua ? ' · ' + MUAN[f.mua] : ''}${f.tide ? ' · hay ra lúc ' + NUOCN[f.tide] : ''}${f.moon ? ' · ' + TRANGN[f.moon] : ''}`; };",
    "  return `${f.tier ? s2 : 'hay ở ' + s2} · ${g} · thích mồi ${BAITN[f.bait]}${f.mua ? ' · ' + MUAN[f.mua] : ''}${f.tide ? ' · hay ra lúc ' + NUOCN[f.tide] : ''}${f.moon ? ' · ' + TRANGN[f.moon] : ''}`; };   /* mùa, giờ, trăng là luật cứng; chỗ mềm với cá thường; mồi chỉ là cá thích (×3) */")

# 2. Nút ghe: nói đúng trạng thái, số xu là cái đích chứ không phải tiền đang chờ
rep("UX.cta([UX.btn('tbcho', okc || !okm ? 'Chở đi' : 'Chất lên ghe', { g: 1, img: UIC.coin, dis: !okc && !okm, sub: `${o.xu} xu` })])",
    "UX.cta([UX.btn('tbcho', okc ? 'Chở đi' : okm ? 'Chất lên ghe' : 'Chưa đủ hàng', { g: 1, img: UIC.coin, dis: !okc && !okm, sub: okc ? `${o.xu} xu` : `đủ hàng mới lãnh ${o.xu} xu` })])")

# 3. Ô đất trống: thêm nút dựng giàn cạnh nút đắp liếp
rep("    h += UX.cta([UX.btn('openbed', 'Đắp liếp', { g: 1, img: UIC.seedbag })]); if (sapOk()){",
    "    h += UX.cta([UX.btn('openbed', 'Đắp liếp', { g: 1, img: UIC.seedbag })].concat(gianOk() ? [UX.btn('opengian', L135(`Dựng giàn · ${GIANXU} xu`, `Trellis · ${GIANXU} coins`), { img: ICON[gianOk()], dis: ST.xu < GIANXU })] : []));   /* trước đây chỉ có đắp liếp, phải vô Sắp vườn mới dựng giàn được */\n    if (sapOk()){")

rep("  else if (a === 'openbed'){ act.openBed(id); }",
    "  else if (a === 'openbed'){ act.openBed(id); } else if (a === 'opengian'){ if (gianMake(id)) closeSheet(); }")

io.open(dst, 'w', encoding='utf-8').write(s)
print('xong', dst, len(s), 'ky tu')

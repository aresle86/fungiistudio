# -*- coding: utf-8 -*-
# Vá phần hình của v198 (áo dài, phòng chụp). fix198.py gọi lại hàm va() này sau khi anh Ares duyệt hình.
import io
def va(s):
    def rep(s, a, b, n=1):
        c = s.count(a); assert c == n, 'khop %d lan, can %d: %s' % (c, n, a[:110]); return s.replace(a, b)
    H = io.open('mon198-hinh.js', encoding='utf-8').read()
    s = rep(s, "function avBuild(g, a, o = {}){", H + "function avBuild(g, a, o = {}){")
    s = rep(s, "OM = a.cut === 'om', SU = a.cut === 'suong';", "AD = a.cut === 'aodai', OM = a.cut === 'om' || (AD && a.adk === 'nu'), SU = a.cut === 'suong';")
    s = rep(s, "    else { M(ball(.24, 1), SH, 0, .46, 0,", "    else if (AD) adAo(g, { nu: a.adk === 'nu', col: a.shirt, pat: a.pat, vien: a.vien }, M);\n    else { M(ball(.24, 1), SH, 0, .46, 0,")
    s = rep(s, "    for (const fz of [1, -1]) M(box(OM ? .3 : .36,", "    if (!AD) for (const fz of [1, -1]) M(box(OM ? .3 : .36,")
    s = rep(s, "/* tay dài (bà ba nữ hơi loe) */ M(new T.TorusGeometry(.074,", "/* tay dài (bà ba nữ hơi loe) */ if (AD) M(new T.TorusGeometry(OM ? .088 : .078, .007, 4, 14), a.vien || '#E8C25A', 0, -.224, 0, { p: ar, r: [Math.PI / 2, 0, 0], cast: false }); else M(new T.TorusGeometry(.074,")
    s = rep(s, "SH = a.fab ? FABM(", "SH = a.cut === 'aodai' ? adVai(a.shirt, a.pat, 2, 1) : a.fab ? FABM(")
    s = rep(s, "  // tóc\n  M(ball(.315, 2), HR,", "  if (a.hat === 'khandong' || a.hat === 'man') adKhan(h, a.hat, a.kcol || a.shirt, M);\n  // tóc\n  M(ball(.315, 2), HR,")
    # Ngoại
    s = rep(s, "AO = OF.fab ? FABM(OF.fab, AO0, OF.pat) : AO0,", "NAD = OF.cut === 'aodai', AO = NAD ? adVai(AO0, OF.pat, 2, 1) : OF.fab ? FABM(OF.fab, AO0, OF.pat) : AO0,")
    s = rep(s, "QUAN = OF.quan === 'lanh' ? FABM('lanh', '#1A181E') : '#2B3446',", "QUAN = OF.quan === 'lanh' ? FABM('lanh', '#1A181E') : OF.quan || '#2B3446',")
    s = rep(s, "    M(ball(.25, 1), AO, 0, .45, 0, { p: g, s: [1, .92, .9] });", "    if (NAD) adAo(g, { da: 1, nu: 1, col: AO0, pat: OF.pat, vien: OF.vien, bay: o.hop ? .32 : 0 }, M); else {\n    M(ball(.25, 1), AO, 0, .45, 0, { p: g, s: [1, .92, .9] });")
    s = rep(s, "M(box(.07, .05, .04), k % 2 ? KA : KB, .17, .54 - k * .05, .17, { p: g });\n", "M(box(.07, .05, .04), k % 2 ? KA : KB, .17, .54 - k * .05, .17, { p: g }); }\n")
    s = rep(s, "    khan(h){ HAIR_BASE(h);", "    vandong(h){ HAIR_BASE(h); adKhan(h, 'khandong', OF.kcol || '#' + new T.Color(AO0).multiplyScalar(.5).getHexString(), M); },\n    bui(h){ HAIR_BASE(h); M(ball(.13, 1), HAIRL, 0, .13, -.32, { p: h }); M(cyl(.011, .011, .34, 5), '#C9952A', 0, .19, -.33, { p: h, r: [0, 0, 1.35] }); for (const q of [-1, 1]) M(ball(.02, 1), '#5E9A6A', q * .315, -.075, .03, { p: h }); },\n    khan(h){ HAIR_BASE(h);")
    s = rep(s, "  const shot = (name, build, dir = new T.Vector3(.3, .18, 1)) =>", "  if (OF.vao){ body(OF.vao, false, { arm: .3 }); face(head(OF.vao, HAIRS[OF.hat || 'non']), 'vui'); return OUT; }   /* dựng thẳng vô cảnh, không chụp */\n  const shot = (name, build, dir = new T.Vector3(.3, .18, 1)) =>")
    return s

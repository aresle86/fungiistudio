# -*- coding: utf-8 -*-
# Dựng lp/mv2_nhip.html: trang thử có bot và nhịp rau đổi được (chỉ để đo, không phải bản game)
import subprocess, sys, tempfile, os
src = sys.argv[1] if len(sys.argv) > 1 else 'live/v191.html'; d = tempfile.mkdtemp(); out = 'lp/mv2_nhip.html'
def va(s, L):
    for a, b in L:
        assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
    return s
goc = open(src, encoding='utf-8').read(); moi = 'const gaBr = ' in goc   # từ v192 nhịp mới nằm sẵn trong game: chạy kiểu 'nay'
s = va(goc, [
 ("/ (CROPS[p.crop].kind === 'patch' ? 150 : 180) : 1;", "/ (CROPS[p.crop].kind === 'patch' ? 150 : 180) : (p.nk || 1);"),
 ("dead: false, cut: 0, fast: 0, kho: 0, nw:", "dead: false, cut: 0, fast: 0, nk: window.__NK(k, ST.lv || 1), kho: 0, nw:"),
 *([] if moi else [("b.t >= GA.brood", "b.t >= (window.__GA && !g.hatched ? 1200 : GA.brood)")]),
 ("harvest(id, bonus = 1){", "harvest(id, bonus = 1){ window.__cnt = (window.__cnt || 0) + 1;")])
b = va(open('botx.js', encoding='utf-8').read(), [
 ("t = Math.max(c.grow, gap)", "t = Math.max(c.grow / ((ST.lv || 1) <= 4 ? 12 : window.__NK(k, ST.lv || 1)), gap)"),
 ("function animals(){ if (gaOn()){", "function animals(){ if (gaOn()){ if (window.__GA && (ST.lv || 1) >= 5 && !ST.ga.hatched && !ST.ga.brood && ST.ga.eggs < 2) ST.ga.eggs = 2;")])
open(d + '/s.html', 'w', encoding='utf-8').write(s); open(d + '/h.js', 'w', encoding='utf-8').write(open('x40f.js', encoding='utf-8').read() + '\n' + b)
subprocess.check_call([sys.executable, 'gen_test2.py', d + '/h.js', d + '/s.html', out]); print('xong', out)

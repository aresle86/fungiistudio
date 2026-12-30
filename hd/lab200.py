# Dựng trang thử cho hình đợt 3: python3 lab200.py -> lp/mv2_lab200.html (v199, tách nhà cũ, bếp cũ, đống củi ra để giấu được)
import subprocess, tempfile, os
s = open('live/v199.html', encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a); s = s.replace(a, b)
rep("house(); const BEPW = bepHut(5.15, .05)", "window.__H0 = DYN(house()); const BEPW = bepHut(5.15, .05)")
rep("function bepHut(x, z){ const g = G(x, 0, z, 0);", "function bepHut(x, z){ const g = window.__BEP = DYN(G(x, 0, z, 0));")
rep("firewood(4.05, -.35, Math.PI / 2);", "{ const pr = ROOT; ROOT = window.__CUI = DYN(G()); firewood(4.05, -.35, Math.PI / 2); ROOT = pr; }")
f = tempfile.mktemp('.html'); open(f, 'w', encoding='utf-8').write(s); subprocess.check_call(['python3', 'gen_test2.py', 'uihook.js', f, 'lp/mv2_lab200.html']); os.remove(f)

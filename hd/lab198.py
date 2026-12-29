# Trang thử hình đợt 1 tiêu xu: python3 lab198.py -> lp/mv2_lab198.html
import io, subprocess, hinh198
T = '/private/tmp/claude-501/s/183941367551/scratchpad/lab198.html'
s = hinh198.va(io.open('live/v197.html', encoding='utf-8').read())
io.open(T, 'w', encoding='utf-8').write(s); subprocess.check_call(['python3', 'gen_test2.py', 'uihook.js', T, 'lp/mv2_lab198.html'])

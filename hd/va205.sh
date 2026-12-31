set -e
python3 fix205.py live/v204.html live/v205.html
python3 - <<'P'
import re
t=open('live/v205.html',encoding='utf8').read(); m=max(re.findall(r'<script type="module">(.*?)</script>',t,re.S),key=len); open('/private/tmp/claude-501/s/183941367551/scratchpad/m.mjs','w',encoding='utf8').write(m)
P
node --check /private/tmp/claude-501/s/183941367551/scratchpad/m.mjs && python3 gen_test2.py uihook.js live/v205.html lp/mv2_t205.html && python3 uiluat.py live/v205.html | tail -1

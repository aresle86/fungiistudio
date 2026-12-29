set -e
python3 fix195.py live/v194.html live/v195.html
python3 - <<'P'
import re
t=open('live/v195.html',encoding='utf8').read(); m=max(re.findall(r'<script type="module">(.*?)</script>',t,re.S),key=len); open('/private/tmp/claude-501/s/183941367551/scratchpad/m.mjs','w',encoding='utf8').write(m)
P
node --check /private/tmp/claude-501/s/183941367551/scratchpad/m.mjs && python3 gen_test2.py uihook.js live/v195.html lp/mv2_t195.html && python3 uiluat.py live/v195.html | tail -1

set -e
python3 fix202.py live/v201.html live/v202.html
python3 - <<'P'
import re
t=open('live/v202.html',encoding='utf8').read(); m=max(re.findall(r'<script type="module">(.*?)</script>',t,re.S),key=len); open('/private/tmp/claude-501/s/183941367551/scratchpad/m.mjs','w',encoding='utf8').write(m)
P
node --check /private/tmp/claude-501/s/183941367551/scratchpad/m.mjs && python3 gen_test2.py uihook.js live/v202.html lp/mv2_t202.html && python3 uiluat.py live/v202.html | tail -1

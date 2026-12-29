# Trang thử hình món đợt B: python3 lab196.py -> lp/mv2_lab196.html, hình lớn nằm ở window.__LAB
import io, subprocess
s = io.open('live/v195.html', encoding='utf-8').read(); H = io.open('mon196-hinh.js', encoding='utf-8').read()
a = "[0, .14, 0); add(sp, new T.SphereGeometry(.06, 8, 6), '#D4D8DC', 0, -.06, 0, null, [1, 1.3, .35]); };\n  return O;\n};"
a = "null, [1, 1.3, .35]); };\n  return O;\n};"; assert s.count(a) == 1
s = s.replace(a, a.replace("  return O;", H + "  return O;"))
a = "ICON[k] = toonURL(); } catch (e) { console.warn('ic119', k, e); } } }"; assert s.count(a) == 1
s = s.replace(a, "ICON[k] = toonURL(); if (/^(mamca|mamcaB|laumam|goixoai|gioqua|gio)$/.test(k)){ ri.setSize(640, 640); toonRender(ri, sc, cm); (window.__LAB = window.__LAB || {})[k] = toonURL(); ri.setSize(160, 160); } } catch (e) { console.warn('ic119', k, e); (window.__LABE = window.__LABE || []).push(k + ' ' + e.message); } } }")
io.open('/private/tmp/claude-501/s/183941367551/scratchpad/lab196.html', 'w', encoding='utf-8').write(s)
subprocess.check_call(['python3', 'gen_test2.py', 'uihook.js', '/private/tmp/claude-501/s/183941367551/scratchpad/lab196.html', 'lp/mv2_lab196.html'])

# Trang thử hình món đợt C: python3 lab197.py -> lp/mv2_lab197.html, hình lớn nhiều góc nằm ở window.__LAB
import io, subprocess
T = '/private/tmp/claude-501/s/183941367551/scratchpad/lab197.html'
s = io.open('live/v196.html', encoding='utf-8').read(); H = io.open('mon197-hinh.js', encoding='utf-8').read()
a = "  return O;\n};"; assert s.count(a) == 1; s = s.replace(a, H + a)
a = "ICON[k] = toonURL(); } catch (e) { console.warn('ic119', k, e); } } }"; assert s.count(a) == 1
s = s.replace(a, "ICON[k] = toonURL(); if (/^(luonum|catrekho|langnuong|khocadua|bonghap)$/.test(k)){ ri.setSize(640, 640); const W = window.__LAB = window.__LAB || {}; for (const [n, x, y, z] of [['', .3, .4, 1], ['_trai', -1, .4, .5], ['_phai', 1, .4, .3], ['_sau', -.3, .4, -1], ['_tren', .1, 1.6, .5]]){ cm.position.copy(c).add(new T.Vector3(x, y, z).normalize().multiplyScalar(20)); cm.lookAt(c); toonRender(ri, sc, cm); W[k + n] = toonURL(); } ri.setSize(160, 160); } } catch (e) { console.warn('ic119', k, e); (window.__LABE = window.__LABE || []).push(k + ' ' + e.message); } } }")
io.open(T, 'w', encoding='utf-8').write(s); subprocess.check_call(['python3', 'gen_test2.py', 'uihook.js', T, 'lp/mv2_lab197.html'])

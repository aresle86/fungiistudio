#!/usr/bin/env python3
"""Make the pictures shown when a link is shared: media/share/home.jpg and one for each vertical film.
Run: python3 tools/share/make.py [id ...]   (Mac, needs Google Chrome and a network for the fonts)
A film marked "vertical" in data/site.js gets a 1200x630 card with its whole poster; tools/build-work.py picks it up if the file exists."""
import json, os, subprocess, sys, tempfile, urllib.parse
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
OUT = os.path.join(ROOT, 'media', 'share')
src = open(os.path.join(ROOT, 'data', 'site.js'), encoding='utf-8').read()
work = json.loads(src.split('/*DATA*/')[1].split('/*END*/')[0])['work']
jobs = {'home': {'k': 'home', 'img': 'tools/share/home-bg.jpg'}}
for w in work:
    if w.get('vertical'):
        jobs[w['id']] = {'t': w['title'], 'm': w['format'].split('·')[0].strip() + ' · ' + w['format'].split('·')[-1].strip(), 'img': w['poster']}
os.makedirs(OUT, exist_ok=True)


def render(name):
    with tempfile.TemporaryDirectory() as t:
        png = os.path.join(t, 's.png')
        url = 'file://' + urllib.parse.quote(os.path.join(ROOT, 'tools/share/card.html')) + '?' + urllib.parse.urlencode(jobs[name])
        subprocess.run([CHROME, '--headless=new', '--user-data-dir=' + os.path.join(t, 'p'), '--hide-scrollbars', '--force-device-scale-factor=1',
                        '--window-size=1200,630', '--virtual-time-budget=8000', '--screenshot=' + png, url], check=True, capture_output=True, timeout=90)
        subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '88', png, '--out', os.path.join(OUT, name + '.jpg')], check=True, capture_output=True)
    return name


with ThreadPoolExecutor(3) as ex:
    for n in ex.map(render, sys.argv[1:] or jobs):
        print(n)

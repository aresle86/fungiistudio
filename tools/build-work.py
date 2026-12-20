# Build the readable pages in work/ from data/site.js (and work/stories/*.md).
# Usage:  python3 tools/build-work.py            -> work/index.html, work/<id>.html, work/feed.xml, sitemap.xml
#         python3 tools/build-work.py --preview  -> the same, but draft write-ups are shown with a pink "draft" note
# No build runs on GitHub: run this after editing data/site.js or a story, and commit what it writes.
import html, json, os, re, sys, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://fungiistudio.com'
PREVIEW = '--preview' in sys.argv
E = lambda s: html.escape(str(s or ''), quote=True)


def load():
    t = open(os.path.join(ROOT, 'data', 'site.js'), encoding='utf-8').read()
    a, b = t.index('/*DATA*/') + 8, t.index('/*END*/')
    return json.loads(t[a:b])


def ymd(s):
    m = re.match(r'(\d{4})-(\d{2})(?:-(\d{2}))?', str(s or ''))
    return datetime.date(int(m[1]), int(m[2]), int(m[3] or 1)) if m else None


def when(it):
    d = ymd(it.get('date') or it.get('added'))
    return d.strftime('%b %Y') if d else str(it.get('year', ''))


def newest(items):
    return [x for _, x in sorted(enumerate(items), key=lambda p: (-(ymd(p[1].get('added')) or datetime.date.min).toordinal(), p[0]))]


def yt_id(u):
    m = re.search(r'(?:youtu\.be/|v=|shorts/|embed/)([\w-]{11})', u or '')
    return m[1] if m else ''


def shelf(it):
    return 'client' if it.get('shelf') == 'client' else 'orig'


SHELF = {'client': 'Client work', 'orig': 'Fungii original'}


# ---------- a small Markdown reader for the write-ups (headings, paragraphs, lists, quotes, images, links) ----------
def inline(s):
    s = E(s)
    s = re.sub(r'!\[([^\]]*)\]\(([^)\s]+)\)', lambda m: '<img src="%s" alt="%s" loading="lazy">' % (m[2], m[1]), s)
    s = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lambda m: '<a href="%s"%s>%s</a>' % (m[2], ' rel="noopener" target="_blank"' if m[2].startswith('http') else '', m[1]), s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', s)
    return s


def markdown(src):
    out, para, lst = [], [], None

    def flush():
        nonlocal para, lst
        if para:
            out.append('<p>%s</p>' % inline(' '.join(para)))
            para = []
        if lst:
            out.append('<%s>%s</%s>' % (lst[0], ''.join('<li>%s</li>' % inline(i) for i in lst[1]), lst[0]))
            lst = None

    for raw in src.split('\n'):
        line = raw.rstrip()
        if not line.strip():
            flush(); continue
        m = re.match(r'(#{2,3})\s+(.*)', line)
        if m:
            flush(); out.append('<h%d>%s</h%d>' % (len(m[1]), inline(m[2]), len(m[1]))); continue
        m = re.match(r'!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)\s*$', line)
        if m:
            flush(); out.append('<figure><img src="%s" alt="%s" loading="lazy">%s</figure>' % (E(m[2]), E(m[1]), '<figcaption>%s</figcaption>' % inline(m[3]) if m[3] else '')); continue
        if line.startswith('> '):
            flush(); out.append('<blockquote>%s</blockquote>' % inline(line[2:])); continue
        m = re.match(r'\s*(?:([-*])|(\d+)\.)\s+(.*)', line)
        if m:
            if para:
                out.append('<p>%s</p>' % inline(' '.join(para))); para = []
            kind = 'ul' if m[1] else 'ol'
            if not lst or lst[0] != kind:
                flush(); lst = (kind, [])
            lst[1].append(m[3]); continue
        if lst:
            flush()
        para.append(line.strip())
    flush()
    return '\n'.join(out)


def story(id_):
    p = os.path.join(ROOT, 'work', 'stories', id_ + '.md')
    if not os.path.exists(p):
        return None, False
    src = open(p, encoding='utf-8').read()
    draft = False
    m = re.match(r'---\n(.*?)\n---\n', src, re.S)
    if m:
        draft = bool(re.search(r'^status:\s*draft\s*$', m[1], re.M))
        src = src[m.end():]
    return markdown(src), draft


# ---------- page parts ----------
FONTS = 'https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Instrument+Serif:ital@0;1&family=Silkscreen&display=swap'
CSP = ("default-src 'self'; script-src 'self'; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; "
       "img-src 'self' data:; media-src 'self'; frame-src https://www.youtube-nocookie.com; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'")


def head(title, desc, url, image, extra=''):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}"><meta name="theme-color" content="#F5F5F3">
<link rel="canonical" href="{E(url)}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{E(url)}"><meta property="og:image" content="{E(image)}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="alternate" type="application/rss+xml" title="Fungii Studio · new work" href="feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="work.css">{extra}
</head>
<body>
'''


def topbar(on, base='index.html'):
    links = [(base + '#work', 'Work', 'work', ''), (base + '#playground', 'Playground', 'play', ' class="opt"'),
             (base + '#studio', 'Studio', 'studio', ''), (base + '#contact', 'Contact', 'contact', '')]
    nav = ''.join('<a href="%s"%s>%s</a>' % (h, ' class="on"' if k == on else c, l) for h, l, k, c in links)
    return f'''<header class="top"><div class="wrap"><a class="logo" href="index.html" aria-label="Fungii Studio, work"><img src="logo.svg" alt="Fungii Studio" width="64" height="42"></a>
<nav aria-label="Site">{nav}<a class="d3" href="../" title="The 3D studio, best on a laptop">3D studio ↗</a></nav></div></header>
<div class="lite" hidden><div class="wrap">This browser could not run our 3D studio, so here is the simple version of the site: every film, the studio and how to reach us.</div></div>
'''


def foot(D):
    c = D['contact']
    year = datetime.date.today().year
    return f'''<footer><div class="wrap"><span>© {year} Fungii Studio · Saigon</span><span><a href="feed.xml">New work by RSS</a> · <a href="../">The 3D studio</a> · <a href="mailto:{E(c['email'])}">{E(c['email'])}</a></span></div></footer>
<script src="../data/site.js"></script>
<script src="work.js"></script>
</body>
</html>
'''


def card(it):
    tags = ' · '.join(it.get('tags', [])[:3])
    return (f'<li data-id="{E(it["id"])}" data-shelf="{shelf(it)}"><a class="card" href="{E(it["id"])}.html" data-loop="../{E(it.get("loop", ""))}">'
            f'<span class="th"><img src="../{E(it["poster"])}" alt="" loading="lazy" width="400" height="500"><span class="nw" hidden>New</span></span>'
            f'<span class="tx"><span class="lab">{E(when(it))} · {SHELF[shelf(it)]}</span><h3>{E(it["title"])}</h3><p>{E(it.get("line", ""))}</p>'
            f'<span class="cl">{E(it.get("client", ""))}{(" · " + E(tags)) if tags else ""}</span></span></a></li>')


def index_page(D):
    W = newest(D['work'])
    nC = sum(1 for it in W if shelf(it) == 'client')
    r, st, c = D['reel'], D['studio'], D['contact']
    play = ''.join(
        f'<a class="card" href="../{E(p.get("site", ""))}"><span class="th"><img src="../{E(p.get("backdrop") or p.get("backLogo") or p.get("poster") or "")}" alt="" loading="lazy"></span>'
        f'<span class="tx"><span class="lab">{E(" · ".join(p.get("tags", [])))}</span><h3>{E(p["name"])}</h3><p>{E(p.get("line", ""))}</p><span class="cl">{E(p.get("note", ""))}</span></span></a>'
        for p in D['play'])
    bio = lambda b: f'<div class="bio"><h3>{E(b["name"].title())}</h3><span class="lab">{E(b["role"])}</span><p class="q">{E(b["quote"])}</p><ul>{"".join("<li>%s</li>" % E(x) for x in b["points"])}</ul></div>'
    wa = re.sub(r'\D', '', c['whatsapp'])
    desc = 'Every film by Fungii, a two-person AI film studio in Saigon, newest first: client work, originals and experiments.'
    s = head('Work · Fungii Studio · AI film, properly directed', desc, SITE + '/work/', SITE + '/og.jpg')
    s += topbar('work', '')
    s += f'''<main>
<section class="hero"><div class="wrap">
 <div><span class="lab">AI film · properly directed · Saigon</span><h1>Fungii Studio</h1>
  <p class="lead">A two-person AI film studio. Every film we have made, newest first.</p>
  <p class="fresh" hidden></p>
  <a class="btn" href="#work">See the films ↓</a></div>
 <a class="reel" href="{E(r['youtube'])}" target="_blank" rel="noopener"><img src="../{E(r['poster'])}" alt="Still from the Fungii showreel" width="1280" height="720"><span class="go">▶ {E(r['title'])} · {E(r['format'].split('·')[-1].strip())}</span></a>
</div></section>
<section class="sec" id="work"><div class="wrap">
 <div class="bar"><h2>Work</h2><div class="chips" role="group" aria-label="Show">
  <button type="button" data-k="all" aria-pressed="true">All <i>{len(W)}</i></button><button type="button" data-k="client" aria-pressed="false">Client work <i>{nC}</i></button><button type="button" data-k="orig" aria-pressed="false">Fungii originals <i>{len(W) - nC}</i></button></div></div>
 <ol class="grid">
{chr(10).join(card(it) for it in W)}
 </ol>
</div></section>
<section class="sec" id="playground"><div class="wrap">
 <div class="bar"><h2>Playground</h2><span class="lab">Things we build for fun, free to use</span></div>
 <div class="play">{play}</div>
</div></section>
<section class="sec studio" id="studio"><div class="wrap">
 <h2>Studio</h2><p class="lead">{E(st['title'])}</p>
 <div class="bios">{bio(st['ares'])}{bio(st['nou'])}</div>
</div></section>
<section class="sec contact" id="contact"><div class="wrap">
 <h2>{E(' '.join(c['title']))}</h2><p class="lead">{E(c['lead'])}</p>
 <ul class="clist">
  <li><span class="lab">Email</span><a href="mailto:{E(c['email'])}">{E(c['email'])}</a></li>
  <li><span class="lab">Instagram</span><a href="https://instagram.com/{E(c['instagram'])}" target="_blank" rel="noopener">@{E(c['instagram'])}</a></li>
  <li><span class="lab">WhatsApp</span><a href="https://wa.me/{wa}" target="_blank" rel="noopener">{E(c['whatsapp'])}</a></li>
 </ul>
 <p class="place">{E(c['place'])}</p>
</div></section>
</main>
'''
    return s + foot(D)


def job_page(D, it, prev, nxt):
    v = bool(it.get('vertical'))
    body, draft = story(it['id'])
    url = SITE + '/work/' + it['id'] + '.html'
    s = head(f'{it["title"]} · Fungii Studio', it.get('line') or it.get('desc', ''), url, SITE + '/' + it['poster'])
    s += topbar('')
    yid = yt_id(it.get('youtube'))
    dur = (it.get('format') or '').split('·')[-1].strip()
    watch = (f'<a class="btn pink" href="{E(it["youtube"])}" target="_blank" rel="noopener" data-yt="{E(yid)}" data-title="{E(it["title"])}">▶ Watch the film{(" · " + E(dur)) if dur else ""}</a>' if it.get('youtube') else '')
    tags = ''.join('<span>%s</span>' % E(t) for t in it.get('tags', []))
    s += f'''<main class="wrap"><article data-id="{E(it['id'])}">
<p class="crumb"><a href="index.html#work">Work</a> / {SHELF[shelf(it)]}</p>
<div class="job-head{' v' if v else ''}">
 <div class="media"><video src="../{E(it.get('loop', ''))}" poster="../{E(it['poster'])}" autoplay muted loop playsinline preload="metadata" aria-label="A silent clip from {E(it['title'])}"></video>{watch}</div>
 <div class="info">
  <span class="lab">{E(when(it))} · {SHELF[shelf(it)]} <span class="nw" hidden>New</span></span>
  <h1>{E(it['title'])}</h1>
  <p class="line">{E(it.get('line', ''))}</p>
  <dl class="facts"><dt>Client</dt><dd>{E(it.get('client', ''))}</dd><dt>Format</dt><dd>{E(it.get('format', ''))}</dd>{('<dt>Fungii did</dt><dd class="tags">' + tags + '</dd>') if tags else ''}</dl>
  <p class="desc">{E(it.get('desc', ''))}</p>
  {('<a class="btn plain" href="' + E(it['youtube']) + '" target="_blank" rel="noopener">Watch on YouTube ↗</a>') if it.get('youtube') else ''}
 </div>
</div>
'''
    if body and (not draft or PREVIEW):
        note = '<div class="draft"><b>Draft · not on the live site</b>This write-up is a placeholder. It goes live once the draft line is removed from its file.</div>' if draft else ''
        s += f'<section class="story" aria-label="The story">{note}{body}</section>\n'
    pn = ''
    if prev:
        pn += f'<a class="pv" href="{E(prev["id"])}.html"><span class="lab">← Newer</span><b>{E(prev["title"])}</b></a>'
    if nxt:
        pn += f'<a class="nx" href="{E(nxt["id"])}.html"><span class="lab">Older →</span><b>{E(nxt["title"])}</b></a>'
    c = D['contact']
    s += f'''<nav class="pn" aria-label="More films">{pn}</nav>
<aside class="brief"><p>Got a brief?</p><a class="btn" href="mailto:{E(c['email'])}">{E(c['email'])}</a></aside>
</article></main>
'''
    return s + foot(D)


def feed(D):
    items = ''
    for it in newest(D['work']):
        d = ymd(it.get('added')) or datetime.date.today()
        pub = datetime.datetime(d.year, d.month, d.day, 9, 0).strftime('%a, %d %b %Y %H:%M:%S +0700')
        link = SITE + '/work/' + it['id'] + '.html'
        items += f'<item><title>{E(it["title"])}</title><link>{link}</link><guid>{link}</guid><pubDate>{pub}</pubDate><description>{E(it.get("line", ""))}</description></item>\n'
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel><title>Fungii Studio · new work</title><link>{SITE}/work/</link><description>New films from Fungii, an AI film studio in Saigon.</description><language>en</language>
{items}</channel></rss>
'''


def sitemap(D):
    urls = [SITE + '/', SITE + '/work/'] + [SITE + '/work/' + it['id'] + '.html' for it in newest(D['work'])]
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join('<url><loc>%s</loc></url>\n' % u for u in urls) + '</urlset>\n'


def main():
    D = load()
    ids = [it['id'] for it in D['work']]
    assert len(ids) == len(set(ids)), 'two films share an id'
    for it in D['work']:
        assert re.fullmatch(r'[a-z0-9-]+', it['id']), 'film id must be lower-case letters, digits or -: ' + it['id']
        assert ymd(it.get('added')), 'film needs an "added" date (YYYY-MM-DD): ' + it['id']
    W = newest(D['work'])
    out = os.path.join(ROOT, 'work')
    write = lambda n, t: open(os.path.join(out, n), 'w', encoding='utf-8').write(t)
    write('index.html', index_page(D))
    for i, it in enumerate(W):
        write(it['id'] + '.html', job_page(D, it, W[i - 1] if i else None, W[i + 1] if i + 1 < len(W) else None))
    write('feed.xml', feed(D))
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(sitemap(D))
    print('built work/index.html and %d film pages%s' % (len(W), ' (preview: drafts shown)' if PREVIEW else ''))


if __name__ == '__main__':
    main()

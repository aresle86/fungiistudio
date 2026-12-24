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
        # a YouTube film inside a write-up: ::youtube <link> <poster> [v] ["caption"]; it plays in place when pressed
        m = re.match(r'::youtube\s+(\S+)\s+(\S+)(\s+v)?(?:\s+"([^"]*)")?\s*$', line)
        if m:
            flush(); cap = m[4] or ''
            out.append('<figure class="ytf%s"><button type="button" class="ytb" data-yt="%s" aria-label="%s"><img src="%s" alt="" loading="lazy"><span class="pb">&#9654;&#xFE0E; Play</span></button>%s</figure>'
                       % (' v' if m[3] else '', E(yt_id(m[1])), E('Play: ' + (cap or 'film')), E(m[2]), '<figcaption>%s</figcaption>' % inline(cap) if cap else ''))
            continue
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
# v2 (Dec 2026): the readable site is a full site of its own, set like an editorial studio site:
# a scroll-through "film roll" with huge type, a work feed, what we do, playground, studio, contact, a black footer.
FONTS = 'https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@0,62..125,100..900;1,62..125,100..900&family=Instrument+Serif:ital@0;1&family=Silkscreen:wght@400;700&family=Tiny5&family=Share+Tech+Mono&family=Shrikhand&display=swap'
# the same mix as the 3D studio: a wide black grotesk, an italic serif, a pixel face and a mono, one letter at a time in 'Properly'
PROP = ['si', 'px', 'gw', 'si', 'mo', 'gc', 'pxb', 'si']
CSP = ("default-src 'self'; script-src 'self'; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; "
       "img-src 'self' data:; media-src 'self'; frame-src https://www.youtube-nocookie.com; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'")
ORDER = ['Idea', 'Script', 'Storyboard', 'Art direction', 'Product design', 'Direction', '3D blocking', 'Shoot', 'AI generation', 'Animation', 'VFX', 'Sound']


# ---------- the label on the back of the page: what this page is, written for search engines ----------
# It is a data block, not code, so the Content-Security-Policy above leaves it alone.
def ld(*nodes):
    g = {'@context': 'https://schema.org', '@graph': list(nodes)}
    body = json.dumps(g, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    return '\n<script type="application/ld+json">%s</script>' % body


def iso_dur(fmt):
    # "AI short film · 16:9 · 1:27" -> PT1M27S, the way a search engine writes a running time
    m = re.search(r'(\d+):([0-5]\d)\s*$', str(fmt or ''))
    return 'PT%dM%dS' % (int(m[1]), int(m[2])) if m else ''


def org(D):
    c = D['contact']
    return {'@type': 'Organization', '@id': SITE + '/#studio', 'name': 'Fungii Studio', 'alternateName': 'Fungii',
            'url': SITE + '/', 'logo': SITE + '/apple-touch-icon.png', 'image': SITE + '/media/share/home.jpg',
            'email': c['email'], 'telephone': c['whatsapp'],
            'description': 'A two-person AI film studio in Saigon, Vietnam. Commercials, brand films and original shorts, directed end to end.',
            'address': {'@type': 'PostalAddress', 'addressLocality': 'Ho Chi Minh City', 'addressCountry': 'VN'},
            'sameAs': ['https://instagram.com/' + c['instagram']]}


def crumbs(*pairs):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': k + 1, 'name': n, 'item': u} for k, (n, u) in enumerate(pairs)]}


def video_ld(it):
    d = ymd(it.get('date') or it.get('added')) or datetime.date.today()
    v = {'@type': 'VideoObject', 'name': it['title'],
         'description': it.get('desc') or it.get('line', ''),
         'thumbnailUrl': SITE + '/' + it['poster'],
         # a full moment with Saigon's offset: a bare date is read as invalid, the same 09:00 as the feed
         'uploadDate': datetime.datetime(d.year, d.month, d.day, 9, 0).strftime('%Y-%m-%dT%H:%M:%S+07:00'),
         'url': SITE + '/work/' + it['id'] + '.html',
         'publisher': {'@id': SITE + '/#studio'}, 'creator': {'@id': SITE + '/#studio'},
         'inLanguage': 'en', 'isFamilyFriendly': True}
    dur = iso_dur(it.get('format'))
    if dur:
        v['duration'] = dur
    yid = yt_id(it.get('youtube'))
    if yid:
        v['embedUrl'] = 'https://www.youtube-nocookie.com/embed/' + yid
    return v


def head(title, desc, url, image, extra='', cls=''):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}"><meta name="theme-color" content="#FFFFFF">
<link rel="canonical" href="{E(url)}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{E(url)}"><meta property="og:image" content="{E(image)}">{'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">' if '/media/share/' in image else ''}<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="alternate" type="application/rss+xml" title="Fungii Studio · new work" href="feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="work.css">{extra}
</head>
<body class="{cls}">
"""


def topbar(on, base='index.html'):
    links = [(base + '#work', 'Work', 'work'), (base + '#playground', 'Playground', 'play'), (base + '#studio', 'Studio', 'studio'), (base + '#contact', 'Contact', 'contact')]
    nav = ''.join('<a href="%s"%s>%s</a>' % (h, ' aria-current="true"' if k == on else '', l) for h, l, k in links)
    return f"""<a class="skip" href="#main">Skip to the work</a>
<header class="top"><a class="logo" href="index.html" aria-label="Fungii Studio, home"><img src="logo.svg" alt="Fungii Studio" width="96" height="62"></a>
<nav class="nav" aria-label="Site">{nav}</nav>
<div class="tr">
<div class="ver" role="group" aria-label="Choose a version of the site"><a href="index.html" aria-current="page" data-ver="read">2D</a><a href="../?v=3d" data-ver="3d" title="The 3D studio, best on a laptop">3D</a></div>
<button class="mbtn" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Menu"><span class="bg" aria-hidden="true"><i></i><i></i></span></button></div></header>
<div class="mnav" id="mnav" data-tone="dark" hidden><nav aria-label="Site">{nav}</nav>
<p class="mver"><a href="index.html" aria-current="page" data-ver="read">2D</a> <a href="../?v=3d" data-ver="3d">3D</a></p></div>
<div class="lite" data-tone="dark" hidden>This browser could not run our 3D studio, so here is the readable version of the site: every film, the studio and how to reach us.</div>
"""


def foot(D):
    c = D['contact']
    year = datetime.date.today().year
    wa = re.sub(r'\D', '', c['whatsapp'])
    return f"""<footer class="foot" data-tone="dark">
<div class="fgrid">
 <p class="k">Contact us</p><p><a href="mailto:{E(c['email'])}">{E(c['email'])}</a><br><a href="https://wa.me/{wa}" target="_blank" rel="noopener">{E(c['whatsapp'])}</a></p>
 <p class="k">Work with us</p><p>{E(c['lead'])}</p>
 <p class="r">{E(c['place'])}</p>
 <p class="k">Follow us</p><p><a href="https://instagram.com/{E(c['instagram'])}" target="_blank" rel="noopener">Instagram</a></p>
 <p class="k">Pages</p><p><a href="index.html#work">Work</a><br><a href="index.html#playground">Playground</a><br><a href="index.html#studio">Studio</a><br><a href="index.html#contact">Contact</a></p>
 <p class="r"><span class="k">Versions</span><br><a href="index.html" data-ver="read">2D</a><br><a href="../?v=3d" data-ver="3d">3D ↗</a></p>
</div>
<p class="mark" aria-hidden="true"><span>FUNGII STUDIO</span></p>
<div class="fbot"><span>© {year} Fungii Studio</span><span class="clock" aria-label="Studio time, Saigon">Saigon</span></div>
</footer>
<script src="../data/site.js"></script>
<script src="work.js"></script>
</body>
</html>
"""


def has_story(it):
    # a film with a write-up opens its own page (film on top, write-up under it) rather than the in-page player
    body, draft = story(it['id'])
    return bool(body) and (not draft or PREVIEW)


def flag(it):
    return ('Client · ' + it['client'].split('·')[0].strip()) if shelf(it) == 'client' else 'Original'


def card(it, i):
    v = 'v' if it.get('vertical') else 'h'
    return (f'<li data-id="{E(it["id"])}" data-shelf="{shelf(it)}"><a class="card {v}{' gr' if it.get('grain') else ''}" href="{E(it["id"])}.html"{' data-story="1"' if has_story(it) else ''} data-loop="../{E(it.get("loop", ""))}">'
            f'<span class="th"><img src="../{E(it["poster"])}" alt="" loading="lazy" width="400" height="{500 if v == "v" else 267}"><span class="flag">{E(flag(it))}</span><span class="nw" hidden>New</span><span class="play" aria-hidden="true">{'▶︎ Watch &amp; read' if has_story(it) else '▶︎ Play'}</span></span>'
            f'<span class="meta"><span>{i:02d}</span><span>{E(when(it))}</span></span>'
            f'<h3>{E(it["title"])}</h3><p>{E(it.get("line", ""))}</p></a></li>')


def index_page(D):
    W = newest(D['work'])
    nC = sum(1 for it in W if shelf(it) == 'client')
    st, c = D['studio'], D['contact']
    # the films on the roll at the top: data/site.js "roll" lists them by id; without it, the five newest
    ids = {x['id']: x for x in W}
    roll = [ids[i] for i in D.get('roll', []) if i in ids] or W[:5]
    slides = ''.join(f'<div class="slide{" v" if it.get("vertical") else ""}{" gr" if it.get("grain") else ""}" data-loop="../{E(it.get("loop", ""))}"><div class="in"><img src="../{E(it["poster"])}" alt="" {"" if k == 0 else "loading=\"lazy\" "}width="1280" height="720"></div></div>' for k, it in enumerate(roll))
    names = ''.join(f'<li><a href="{E(it["id"])}.html" data-id="{E(it["id"])}"{' data-story="1"' if has_story(it) else ''} data-cap="{E(flag(it))} · {E(when(it))}" data-line="{E(it.get("line", ""))}">{E(it.get("short") or it["title"])}</a></li>' for it in roll)
    count = {}
    for it in W:
        for t in it.get('tags', []):
            count[t] = count.get(t, 0) + 1
    does = ''.join(f'<li>{E(t)}<sup>{count[t]}</sup></li>' for t in ORDER if t in count)
    def pcard(p):
        im = p.get('backdrop') or p.get('backLogo') or p.get('poster') or ''
        logo = not p.get('backdrop') and p.get('backLogo')
        return (f'<a class="pcard" href="../{E(p.get("site", ""))}"><span class="th{" logo" if logo else ""}"><img src="../{E(im)}" alt="" loading="lazy"></span>'
                f'<h3>{E(p["name"].title() if p["name"].isupper() and len(p["name"]) > 6 else p["name"])}</h3><p>{E(p.get("about") or p.get("line", ""))}</p>'
                f'<span class="tags">{"".join("<span>%s</span>" % E(t) for t in p.get("tags", []))}</span></a>')
    # the playground: each thing we built gets a room of its own, shown the way it is used
    # (a product concept as a wall of its pictures, a tool you can try right here, a game in its cartridge)
    P = {p['id']: p for p in D['play']}
    nP = len(D['play'])
    rk = lambda k, p: f'<p class="rk"><b>{k:02d} / {nP:02d}</b>{" · ".join(E(t) for t in p.get("tags", []))}</p>'
    rtx = lambda p: f'<p class="rln">{E(p.get("line", ""))}</p><p class="ra">{E(p.get("about", ""))}</p>'
    def room_vivera(k, p):
        # laid out like the gallery page of the VIVERA site: pictures and loops of every size scattered round the name
        # (each visit scatters them afresh, in work.js; without it they sit in a plain grid)
        cards = []
        for f in ['front', 'bloom.mp4', 'viridian', 'him', 'macro.mp4', 'flower', 'frame-macro', 'face.mp4', 'muse', 'glow', 'lily', 'cd-fungi']:
            if f.endswith('.mp4'):
                b2 = f[:-4]
                inner = f'<video src="../vivera/media/{b2}.mp4" poster="../vivera/media/{b2}.jpg" muted loop playsinline preload="none"></video>'
            else:
                inner = f'<img src="../media/play/vivera-{f}.jpg" alt="" loading="lazy">'
            cards.append(f'<span class="vc">{inner}</span>')
        yt = p.get('youtube')
        return (f'<article class="room rv" data-room="vivera" aria-label="{E(p["name"])}"><div class="vgal" aria-hidden="true">{"".join(cards)}</div>'
                f'<div class="vmid">{rk(k, p)}<h3 class="rvn">{E(p["name"])}</h3>{rtx(p)}<div class="rbt"><a class="pill" href="../{E(p.get("site", ""))}">Visit the VIVERA site</a>'
                + (f'<a class="pill pl2" href="{E(yt)}" target="_blank" rel="noopener">Watch the film</a>' if yt else '')
                + f'</div><p class="rnote">{E(p.get("note", ""))}</p></div></article>')
    def room_shotlab(k, p):
        # the same cartridge as the game: the tool's name on a little screen, then the words and the way in
        return (f'<article class="room rs" data-room="shotlab" data-tone="light" aria-label="{E(p["name"])}">{rk(k, p)}<div class="rmg">'
                f'<a class="cart" href="../{E(p.get("site", ""))}" aria-label="Open {E(p["name"])}"><span class="cscr lab"><img src="../{E(p.get("backLogo", ""))}" alt="" width="718" height="101">'
                f'<span class="rec">REC</span><span class="press">Call the shot</span></span><span class="pad" aria-hidden="true"><i></i><b></b><b></b></span></a>'
                f'<div class="rtx"><h3 class="rmn">{E(p["name"])}</h3>{rtx(p)}'
                f'<div class="rbt"><a class="pill" href="../{E(p.get("site", ""))}">Open Shot Lab</a></div><p class="rnote">{E(p.get("note", ""))}</p></div></div></article>')
    def room_mietvuon(k, p):
        return (f'<article class="room rm" data-room="mietvuon" data-tone="light" aria-label="{E(p["name"])}">{rk(k, p)}<div class="rmg">'
                f'<a class="cart" href="../{E(p.get("site", ""))}" aria-label="Play {E(p["name"])}"><span class="cscr"><img src="../{E(p.get("backdrop", ""))}" alt="" loading="lazy" width="880" height="1100">'
                f'<span class="press">Press start</span></span><span class="pad" aria-hidden="true"><i></i><b></b><b></b></span></a>'
                f'<div class="rtx"><h3 class="rmn">{E(p["name"])}</h3>{rtx(p)}'
                f'<div class="rbt"><a class="pill" href="../{E(p.get("site", ""))}">Play now</a></div><p class="rnote">{E(p.get("note", ""))}</p></div></div></article>')
    tabs = ''.join(f'<button type="button" data-i="{k}" aria-pressed="{"true" if k == 0 else "false"}">{E(p["name"])}</button>' for k, p in enumerate(D['play']))
    rooms = {'vivera': room_vivera, 'shotlab': room_shotlab, 'mietvuon': room_mietvuon}
    play = ''.join((rooms.get(p['id']) or (lambda k, q: pcard(q)))(k + 1, p) for k, p in enumerate(D['play']))
    # what Fungii does: the services in data/site.js "services", as two lines of big type that slide past each other with the scroll
    used = D.get('services') or []
    half = (len(used) + 1) // 2
    word = lambda tg: f'<span>{E(tg)}</span><i aria-hidden="true">✦</i>'
    row = lambda ts, d: f'<div class="drow" data-dir="{d}" aria-hidden="true">' + ''.join(word(x) for x in ts) * 3 + '</div>'
    does = (f'<section class="does" aria-label="What Fungii does"><p class="k">What we do</p>'
            f'<p class="sr">{E(", ".join(used))}</p>'
            + row(used[:half], -1) + row(used[half:], 1) + '</section>') if used else ''
    bio = lambda b, who: (f'<article class="bio"><canvas class="glyph" data-art="{who}" role="img" aria-label="A {who}, drawn in tiles"></canvas><h3>{E(b["name"].title())}<span>{E(b["role"])}</span></h3><p class="q">{E(b["quote"])}</p>'
                     f'<ul>{"".join("<li>%s</li>" % E(x) for x in b["points"])}</ul></article>')
    wa = re.sub(r'\D', '', c['whatsapp'])
    desc = 'Fungii is a two-person AI film studio in Saigon. Every film we have made, newest first: client work, originals and experiments.'
    films = {'@type': 'ItemList', 'name': 'Films by Fungii Studio', 'numberOfItems': len(W),
             'itemListElement': [{'@type': 'ListItem', 'position': k + 1, 'url': SITE + '/work/' + it['id'] + '.html', 'name': it['title']}
                                 for k, it in enumerate(W)]}
    page = {'@type': 'CollectionPage', '@id': SITE + '/work/#page', 'url': SITE + '/work/',
            'name': 'Work · Fungii Studio', 'description': desc, 'isPartOf': {'@id': SITE + '/#studio'},
            'mainEntity': films}
    s = head('Fungii Studio · AI film, properly directed', desc, SITE + '/work/', SITE + '/media/share/home.jpg',
             extra=ld(org(D), page, crumbs(('Fungii Studio', SITE + '/'), ('Work', SITE + '/work/'))), cls='home')
    s += topbar('', '')
    s += f"""<main id="main">
<section class="roll" data-tone="dark" aria-label="Latest films">
 <div class="stage">
  <div class="slides" aria-hidden="true">{slides}</div>
  <ol class="names">{names}</ol>
  <div class="note" aria-live="polite"><p class="nn"><span class="nno">01</span> <span class="nnt">{E(roll[0].get("short") or roll[0]["title"])}</span></p><p class="nl">{E(roll[0].get("line", ""))}</p><a class="np" href="{E(roll[0]["id"])}.html" data-id="{E(roll[0]["id"])}">▶︎ Play the film</a></div>
  <p class="bar" aria-hidden="true"><i></i></p>
  <p class="rclock clock" aria-label="Studio time, Saigon">Saigon</p>
  <p class="cap"><span class="ci">01 / {len(roll):02d}</span><span class="ct">{E(flag(roll[0]))} · {E(when(roll[0]))}</span></p>
 </div>
</section>
<section class="say" aria-label="About Fungii">
 <h1 class="sayh" data-rv="lines"><span class="w1">AI film.</span><span class="w3 prop">{''.join('<span class="%s m%d">%s</span>' % (PROP[k % 8], k % 8, E(ch)) for k, ch in enumerate('Properly'))}</span><span class="w4">directed.</span></h1>
 <div class="sayp"><p>A two-person AI film studio in Saigon. Welcome to our imaginary world.</p><a class="pill" href="#studio">Get to know us</a><p class="fresh" hidden></p></div>
</section>
<section class="feed" id="work">
 <div class="fbar"><h2 data-rv>Work <span class="cnt">{len(W)} films</span></h2><div class="chips" role="group" aria-label="Show">
  <button type="button" data-k="all" aria-pressed="true">All {len(W)}</button><button type="button" data-k="client" aria-pressed="false">Client {nC}</button><button type="button" data-k="orig" aria-pressed="false">Originals {len(W) - nC}</button></div></div>
 <ol class="grid">
{chr(10).join(card(it, k + 1) for k, it in enumerate(W))}
 </ol>
</section>
{does}
<section class="playg" data-tone="dark" id="playground">
 <h2 data-rv="lines"><span>Playground</span><span class="sub">Things we build for fun, free to use</span></h2>
 <div class="pnav"><div class="ptabs">{tabs}</div><div class="parr"><button type="button" class="pprev" aria-label="Previous">←</button><span class="pcount">01 / {nP:02d}</span><button type="button" class="pnext" aria-label="Next">→</button></div></div>
 <div class="rooms" tabindex="0" aria-label="Playground, one project at a time">{play}</div>
</section>
<section class="studio" id="studio">
 <div class="stl"><h2 data-rv="lines"><span>Two heads.</span> <span>One studio.</span></h2><p>{E(st['title'])}</p></div>
 <div class="str">{bio(st['ares'], 'flame')}{bio(st['nou'], 'sword')}</div>
</section>
<section class="brief" id="contact">
 <h2 class="gab" data-rv><span>{E(c['title'][0])}</span> <span class="si">{E(c['title'][1])}</span> <span class="px2">{E(c['title'][2])}</span></h2>
 <p class="lead">{E(c['lead'])}</p>
 <ul class="stack">
  <li><a href="mailto:{E(c['email'])}"><span class="day"><b>Mail</b>@</span><span class="tx"><b>{E(c['email'])}</b><i>{E(c['lead'])}</i></span><span class="now2">now</span></a></li>
  <li><a href="https://instagram.com/{E(c['instagram'])}" target="_blank" rel="noopener"><span class="ico">IG</span><span class="tx"><b>@{E(c['instagram'])}</b><i>Instagram</i></span></a></li>
  <li><a href="https://wa.me/{wa}" target="_blank" rel="noopener"><span class="ico">WA</span><span class="tx"><b>{E(c['whatsapp'])}</b><i>WhatsApp</i></span></a></li>
 </ul>
</section>
</main>
"""
    return s + foot(D)


def share_image(it):
    # the picture shown when the link is shared: a wide card (tools/share/make.py) if there is one, else the poster
    card = 'media/share/' + it['id'] + '.jpg'
    return card if os.path.exists(os.path.join(ROOT, card)) else it['poster']


def job_page(D, it, prev, nxt):
    v = bool(it.get('vertical'))
    body, draft = story(it['id'])
    url = SITE + '/work/' + it['id'] + '.html'
    s = head(f'{it["title"]} · Fungii Studio', it.get('line') or it.get('desc', ''), url, SITE + '/' + share_image(it),
             extra=ld(org(D), video_ld(it),
                      crumbs(('Fungii Studio', SITE + '/'), ('Work', SITE + '/work/'), (it['title'], url))),
             cls='film')
    s += topbar('work')
    yid = yt_id(it.get('youtube'))
    dur = (it.get('format') or '').split('·')[-1].strip()
    watch = (f'<a class="watch" href="{E(it["youtube"])}" target="_blank" rel="noopener" data-yt="{E(yid)}" data-title="{E(it["title"])}">▶︎ Watch on YouTube{(" · " + E(dur)) if dur else ""}</a>' if it.get('youtube') else '')
    tags = ''.join('<span>%s</span>' % E(t) for t in it.get('tags', []))
    story_html = ''
    if body and (not draft or PREVIEW):
        note = '<div class="draft"><b>Draft · not on the live site</b>This write-up is a placeholder. It goes live once the draft line is removed from its file.</div>' if draft else ''
        story_html = f'<div class="story">{note}{body}</div>'
    pn = ''
    for cls_, lab, x in (('pv', '← Newer', prev), ('nx', 'Older →', nxt)):
        if x:
            pn += (f'<a class="{cls_}" href="{E(x["id"])}.html"><span class="pth{" v" if x.get("vertical") else ""}"><img src="../{E(x["poster"])}" alt="" loading="lazy"></span>'
                   f'<span class="k">{lab}</span><b>{E(x["title"])}</b></a>')
    c = D['contact']
    s += f"""<main id="main"><article data-id="{E(it['id'])}">
<div class="fmedia{' v' if v else ''}"><div class="media" data-tone="dark">{'<img class="blur" src="../' + E(it['poster']) + '" alt="">' if v else ''}<div class="frame{' gr' if it.get('grain') else ''}" data-yt="{E(yid)}" data-title="{E(it['title'])}"><video src="../{E(it.get('loop', ''))}" poster="../{E(it['poster'])}" autoplay muted loop playsinline preload="metadata" aria-label="A silent clip from {E(it['title'])}"></video></div>{watch}</div></div>
<header class="fhead">
 <p class="pills"><span>{E(flag(it))}</span><span>{E(when(it))}</span><span class="nw" hidden>New</span></p>
 <h1 data-rv>{E(it['title'])}</h1>
 <div class="fsub"><p class="fline">{E(it.get('line', ''))}</p>
  <p class="fcred">Client: {E(it.get('client', ''))}<br>Format: {E(it.get('format', ''))}</p></div>
</header>
<section class="fbody">
 <p class="k side">{SHELF[shelf(it)]}</p>
 <div class="fr">
  <p class="k">Background</p>
  <p class="big">{E(it.get('desc', ''))}</p>
  {story_html}
  {('<p class="k">Fungii did</p><p class="chipsx">' + tags + '</p>') if tags else ''}
  {('<p class="k">Watch</p><p><a class="ext" href="' + E(it['youtube']) + '" target="_blank" rel="noopener">↳ YouTube</a></p>') if it.get('youtube') else ''}
 </div>
</section>
<nav class="pn" aria-label="More films">{pn}</nav>
<aside class="fbrief"><p class="gab" data-rv><span>{E(c['title'][0])}</span> <span class="si">{E(c['title'][1])}</span> <span class="px2">{E(c['title'][2])}</span></p><a class="pill" href="mailto:{E(c['email'])}">{E(c['email'])}</a></aside>
</article></main>
"""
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
    W = newest(D['work'])
    dates = [d for d in (ymd(it.get('date') or it.get('added')) for it in W) if d]
    last = max(dates) if dates else datetime.date.today()
    # the bare address bounces on to /work/, so only the page that actually answers is listed
    rows = [(SITE + '/work/', last)]
    rows += [(SITE + '/work/' + it['id'] + '.html', ymd(it.get('date') or it.get('added')) or last) for it in W]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + ''.join('<url><loc>%s</loc><lastmod>%s</lastmod></url>\n' % (u, d.isoformat()) for u, d in rows)
            + '</urlset>\n')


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
    for old_id, new_id in D.get('moved', {}).items():  # a film that left the list: its old address opens where it went
        write(old_id + '.html', '<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><title>Fungii Studio</title>'
              f'<meta name="robots" content="noindex"><link rel="canonical" href="{SITE}/work/{new_id}.html">'
              f'<meta http-equiv="refresh" content="0; url={new_id}.html"></head><body><p><a href="{new_id}.html">This film now lives here.</a></p></body></html>\n')
    write('feed.xml', feed(D))
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(sitemap(D))
    print('built work/index.html and %d film pages%s' % (len(W), ' (preview: drafts shown)' if PREVIEW else ''))


if __name__ == '__main__':
    main()

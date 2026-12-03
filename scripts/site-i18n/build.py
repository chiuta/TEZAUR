#!/usr/bin/env python3
"""Inject the language-switcher data + runtime into index.html (idempotent).
   Source strings come from extract.py (leaf blocks of the Romanian page); translations from t1..t6.py."""
import json, os, re, sys, html
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
HERE = os.path.dirname(__file__)
LANGS = ["ro", "en", "fr", "it", "es", "pt", "de", "hu"]
NAMES = {"ro": "Română", "en": "English", "fr": "Français", "it": "Italiano", "es": "Español", "pt": "Português", "de": "Deutsch", "hu": "Magyar"}
path = os.path.join(ROOT, "index.html")
src = open(path, encoding="utf-8").read()
START, END = "<!--site-i18n:start-->", "<!--site-i18n:end-->"
src = re.sub(r'<style id="site-i18n-style">.*?</style>\n', '', src, flags=re.S)
if START in src:
    a, b = src.index(START), src.index(END) + len(END)
    src = src[:a].rstrip("\n") + "\n" + src[b:].lstrip("\n")

def leaf_blocks(page):
    from html.parser import HTMLParser
    INL = {'b','em','code','a','span','kbd','i','strong','small','br','sub','sup','u','mark'}
    VOID = {'br','img','input','meta','link','hr','canvas','source','track'}
    start = page.index('<body>\n<a class="skip"')
    body = page[start:]
    for tag in ('script', 'style', 'svg'):
        body = re.sub(r'<%s\b.*?</%s>' % (tag, tag), '', body, flags=re.S)
    offs = [0]
    for l in body.split('\n'): offs.append(offs[-1] + len(l) + 1)
    out = []
    class P(HTMLParser):
        def __init__(s): super().__init__(convert_charrefs=False); s.st = []
        def handle_starttag(s, t, a):
            if t in VOID: return
            pos = s.getpos(); off = offs[pos[0]-1] + pos[1]
            s.st.append({'t': t, 'e': off + len(s.get_starttag_text()), 'blk': t not in INL, 'cb': False})
            if t not in INL:
                for f in s.st[:-1]: f['cb'] = True
        def handle_endtag(s, t):
            if t in VOID or not s.st: return
            f = s.st.pop()
            if f['blk'] and not f['cb']:
                pos = s.getpos(); end = offs[pos[0]-1] + pos[1]
                inner = body[f['e']:end]
                if re.search(r'[A-Za-zĂÂÎȘȚăâîșț]{3}', re.sub(r'<[^>]+>', '', inner)): out.append(inner.strip())
    P().feed(body)
    return list(dict.fromkeys(out))

strings = leaf_blocks(src)
# t1..t4 are keyed by position in ro_index.json (the Romanian blocks they were written against); t7+ are keyed by the Romanian html itself
RO_INDEX = json.load(open(os.path.join(HERE, "ro_index.json"), encoding="utf-8"))
tr = {}
for n in "t1 t2 t3 t4".split():
    ns = {}; exec(open(os.path.join(HERE, n + ".py"), encoding="utf-8").read(), ns)
    for k, v in ns["T"].items():
        assert len(v) == 7, (n, k)
        tr[RO_INDEX[k]] = v
for n in sorted(f[:-3] for f in os.listdir(HERE) if re.fullmatch(r"t[7-9]\.py", f)):
    ns = {}; exec(open(os.path.join(HERE, n + ".py"), encoding="utf-8").read(), ns)
    for k, v in ns["T"].items():
        assert len(v) == 7, (n, k)
        tr[k] = v
ns = {}; exec(open(os.path.join(HERE, "t5.py"), encoding="utf-8").read(), ns)
A, HEAD, DYN, EXTRA = ns["A"], ns["HEAD"], ns["DYN"], ns["EXTRA"]
ns6 = {}; exec(open(os.path.join(HERE, "t6.py"), encoding="utf-8").read(), ns6); FR = ns6["FR"]

pairs = {}   # ro html -> 7 translations
for i, s in enumerate(strings):
    if s in tr: pairs[s] = tr[s]
    else:
        # code blocks: build from fragments
        v = [s] * 7; hit = False
        for ro, t in FR.items():
            if ro in s:
                hit = True
                v = [x.replace(ro, t[j]) for j, x in enumerate(v)]
        if hit: pairs[s] = v
pairs.update(EXTRA)
# attribute values: explicit table + reuse of block translations
attrs = dict(A)
for s, v in pairs.items():
    if '<' not in s: attrs.setdefault(s, v)
missing = [s for s in strings if s not in pairs and re.search(r'[ăâîșțĂÂÎȘȚ]|\b(și|cu|de|pe|la|în|nu|este|sunt)\b', s) ]
data = {"langs": LANGS, "names": NAMES, "pairs": pairs, "attrs": attrs, "head": HEAD, "dyn": DYN}
js = open(os.path.join(HERE, "runtime.js"), encoding="utf-8").read()
css = open(os.path.join(HERE, "lang.css"), encoding="utf-8").read()
blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
block = f'{START}\n<script type="application/json" id="site-i18n">{blob}</script>\n<script>\n{js}\n</script>\n{END}\n'
head_style = f'<style id="site-i18n-style">\n{css}</style>\n'
anchor = '<body>\n'
i = src.index(anchor, src.index('<a class="skip"') - 20) + len(anchor)
src = src[:i] + block + src[i:]
j = src.index("</head>")
src = src[:j] + head_style + src[j:]
open(path, "w", encoding="utf-8").write(src)
print(f"{len(strings)} blocuri, {len(pairs)} traduse, {len(attrs)} atribute, {len(DYN)} dinamice")
if missing: print("NETRADUSE (text simplu):", *missing, sep="\n  ")

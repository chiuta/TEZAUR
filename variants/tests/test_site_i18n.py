#!/usr/bin/env python3
"""Pagina de prezentare (index.html): comutatorul de limbi. Rulare: python3 variants/tests/test_site_i18n.py"""
import os, re, sys
from playwright.sync_api import sync_playwright
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
URL = "file://" + os.path.join(ROOT, "index.html")
LANGS = ["ro", "en", "fr", "it", "es", "pt", "de", "hu"]
RO_WORDS = re.compile(r"\b(și|pentru|este|sunt|fiecare|pagină|pagina|sursă|sursa|până|dacă|doar|nicio|către)\b", re.I)
fails = []
def ok(c, m):
    print(("ok   " if c else "FAIL ") + m)
    if not c: fails.append(m)
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(locale="en-US", viewport={"width": 1280, "height": 800}); pg = ctx.new_page()
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(URL); pg.wait_for_selector("#tzl-b")
    ok(pg.evaluate("document.documentElement.lang") == "en", "limba din browser (en) e aplicată la prima vizită")
    pg.evaluate("localStorage.clear()")
    ro_html = None
    for l in ["ro"] + LANGS[1:]:
        pg.click("#tzl-b"); pg.click(f'#tzl-m button[data-l="{l}"]'); pg.wait_for_timeout(150)
        ok(pg.evaluate("document.documentElement.lang") == l, f"{l}: <html lang> setat")
        ok(pg.evaluate("localStorage.getItem('tezaur.lang')") == l, f"{l}: alegerea e memorată")
        title = pg.title(); h1 = pg.inner_text("#s2 h2") if pg.query_selector("#s2 h2") else ""
        txt = pg.evaluate("document.body.innerText")
        left = len(RO_WORDS.findall(txt))
        if l == "ro": ro_html = pg.evaluate("['s3','s5','s6','s14'].map(i=>document.getElementById(i).innerHTML).join()"); ok(left > 20, "ro: textul românesc rămâne")
        else:
            ok(left < 40, f"{l}: cuvinte românești rămase = {left}")
            ok(title != "", f"{l}: titlu «{title[:40]}»")
        # demo audit
        pg.evaluate("document.querySelector('#claim').value='Perioada de adaptare poate dura cinci ani. [p. 47]';document.querySelector('#claim').dispatchEvent(new Event('input'))")
        note = pg.inner_text("#vnote"); ok(pg.evaluate("document.querySelector('#badge').textContent") == "number-mismatch", f"{l}: demo audit → number-mismatch")
        if l != "ro": ok(not re.search(r"Fraza afirmă", note), f"{l}: nota demo tradusă")
        ok(pg.query_selector("#stats") is not None and pg.query_selector("#ncat") is not None, f"{l}: ids dinamice păstrate")
    pg.click("#tzl-b"); pg.click('#tzl-m button[data-l="ro"]'); pg.wait_for_timeout(150)
    ok(pg.evaluate("['s3','s5','s6','s14'].map(i=>document.getElementById(i).innerHTML).join()") == ro_html, "întoarcerea la ro restaurează exact pagina")
    # tastatură
    pg.focus("#tzl-b"); pg.keyboard.press("ArrowDown"); pg.keyboard.press("ArrowDown"); pg.keyboard.press("Enter"); pg.wait_for_timeout(150)
    ok(pg.evaluate("document.documentElement.lang") == "en", "tastatură: ↓↓ Enter alege en")
    pg.keyboard.press("Escape")
    # persistență
    pg.reload(); pg.wait_for_selector("#tzl-b"); pg.wait_for_timeout(150)
    ok(pg.evaluate("document.documentElement.lang") == "en", "alegerea persistă după reîncărcare")
    ok(pg.evaluate("document.querySelector('#tzl-b b').textContent") == "EN", "butonul arată EN")
    # telefon
    m = b.new_context(viewport={"width": 390, "height": 760}, device_scale_factor=1, locale="ro-RO").new_page(); m.goto(URL); m.wait_for_selector("#tzl-b")
    r = m.evaluate("(()=>{const r=document.querySelector('#tzl').getBoundingClientRect();return [r.left>=0,r.right<=innerWidth,document.documentElement.scrollWidth<=innerWidth+1]})()")
    ok(all(r), "telefon: comutatorul încape, fără derulare orizontală")
    ok(not errs, f"fără erori JS {errs[:2]}")
    b.close()
print("\n%d eșecuri" % len(fails)); sys.exit(1 if fails else 0)

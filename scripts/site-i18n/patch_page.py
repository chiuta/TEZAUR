#!/usr/bin/env python3
"""Hooks the page's own JavaScript into TZ.t(...) (defined by the injected runtime) so that messages built at run time follow the chosen language. Idempotent."""
import os, sys
p = os.path.join(os.path.dirname(__file__), "..", "..", "index.html")
s = open(p, encoding="utf-8").read(); n = 0
def rep(a, b):
    global s, n
    if b in s: return
    if s.count(a) != 1: sys.exit(f"patch_page: ancora negăsită ({s.count(a)}): {a[:70]}")
    s = s.replace(a, b); n += 1
rep("""  const el=$('#typed'), full='Fiecare afirmație, legată de o pagină.';
  if(reduce){el.textContent=full;return}
  let i=0;(function t(){el.textContent=full.slice(0,++i);if(i<full.length)setTimeout(t,38+Math.random()*40)})();""",
"""  const el=$('#typed'), RO='Fiecare afirmație, legată de o pagină.';
  let done=false;TZ.on(()=>{if(done)el.textContent=TZ.t(RO)});
  if(reduce){el.textContent=TZ.t(RO);done=true;return}
  let i=0;(function t(){const full=TZ.t(RO);el.textContent=full.slice(0,++i);if(i<full.length)setTimeout(t,38+Math.random()*40);else done=true})();""")
rep("note:'Fără citare. Adaugă [p. N] la sfârșitul frazei.'","note:TZ.t('Fără citare. Adaugă [p. N] la sfârșitul frazei.')")
rep("note:'Sursa de demonstrație are doar paginile 12, 47 și 88.'","note:TZ.t('Sursa de demonstrație are doar paginile 12, 47 și 88.')")
rep("note=`${Math.round(sup*100)}% din termenii frazei apar în pasajul citat.`","note=TZ.t('%1% din termenii frazei apar în pasajul citat.',[Math.round(sup*100)])")
rep("note=`Pagina citată acoperă ${Math.round(sup*100)}%, dar p. ${anyp} din aceeași sursă acoperă ${Math.round(any*100)}% — probabil p. ${anyp}.`","note=TZ.t('Pagina citată acoperă %1%, dar p. %2 din aceeași sursă acoperă %3% — probabil p. %2.',[Math.round(sup*100),anyp,Math.round(any*100)])")
rep("note=`Doar ${Math.round(sup*100)}% din termeni apar în pasajul citat.`","note=TZ.t('Doar %1% din termeni apar în pasajul citat.',[Math.round(sup*100)])")
rep("note=`Doar ${Math.round(any*100)}% din termeni apar undeva în sursă.`","note=TZ.t('Doar %1% din termeni apar undeva în sursă.',[Math.round(any*100)])")
rep("note=`Fraza afirmă „${[...new Set(miss)].join(', ')}”, dar pasajul citat nu conține această cifră.`","note=TZ.t('Fraza afirmă „%1”, dar pasajul citat nu conține această cifră.',[[...new Set(miss)].join(', ')])")
rep("lim='Limită cunoscută: auditul mecanic nu vede negația. Cu <code>--semantic</code>, modelul tău local ar marca „contradicted”.'","lim=TZ.t('Limită cunoscută: auditul mecanic nu vede negația. Cu <code>--semantic</code>, modelul tău local ar marca „contradicted”.')")
rep("lim='Limită cunoscută: parafraza folosește alte cuvinte. Aici ajută <code>--semantic</code>, nu suprapunerea de termeni.'","lim=TZ.t('Limită cunoscută: parafraza folosește alte cuvinte. Aici ajută <code>--semantic</code>, nu suprapunerea de termeni.')")
rep("claimEl.addEventListener('input',render);","claimEl.addEventListener('input',render);TZ.on(render);")
rep("$('#tplay').textContent='❚❚ oprește redarea'","$('#tplay').textContent=TZ.t('❚❚ oprește redarea')")
rep("$('#tplay').textContent='▶ redare automată'","$('#tplay').textContent=TZ.t('▶ redare automată')")
rep("more.textContent=more.getAttribute('aria-expanded')==='true'?'Mai puține':'Arată toate cele '+figs.length+' tutoriale'}","more.textContent=more.getAttribute('aria-expanded')==='true'?TZ.t('Mai puține'):TZ.t('Arată toate cele %1 tutoriale',[figs.length])}")
rep("g.after(more);sm.addEventListener('change',fold);fold();","g.after(more);sm.addEventListener('change',fold);fold();TZ.on(fold);")
rep("$('#stats').textContent=`${L.length} variante · ${n('r')} rulate · ${n('s')} simulate · ${n('w')} scrise`;","$('#stats').textContent=TZ.t('%1 variante · %2 rulate · %3 simulate · %4 scrise',[L.length,n('r'),n('s'),n('w')]);")
rep("  draw();\n","  draw();TZ.on(draw);\n")
rep('title="${STX[c[3]]}"></i>${esc(c[1])}</b>${c[2]?`<span>${esc(c[2])}</span>','title="${TZ.t(STX[c[3]])}"></i>${esc(TZ.t(c[1]))}</b>${c[2]?`<span>${esc(TZ.t(c[2]))}</span>')
rep("$('#tbadge').textContent=e.kindLabel;","$('#tbadge').textContent=TZ.t(e.kindLabel);")
rep("$('#ttitle').textContent=e.title;$('#tcat').textContent=e.cat;$('#ttext').textContent=e.text;$('#thow').textContent=e.how;","$('#ttitle').textContent=TZ.t(e.title);$('#tcat').textContent=TZ.t(e.cat);$('#ttext').textContent=TZ.t(e.text);$('#thow').textContent=TZ.t(e.how);")
rep("img.alt=e.title+' — '+e.kindLabel;","img.alt=TZ.t(e.title)+' — '+TZ.t(e.kindLabel);")
rep("  $('#tplay').onclick=()=>timer?stop():play();","  $('#tplay').onclick=()=>timer?stop():play();TZ.on(()=>{show(pos);dots();$('#tplay').textContent=TZ.t(timer?'❚❚ oprește redarea':'▶ redare automată')});")
open(p, "w", encoding="utf-8").write(s)
print(f"{n} modificări")

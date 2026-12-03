/* TEZAUR · comutator de limbă pentru pagina de prezentare (generat de scripts/site-i18n/build.py; textele sursă sunt cele românești din pagină) */
(function(){
  var raw=document.getElementById('site-i18n'); if(!raw) return;
  var D=JSON.parse(raw.textContent), L=D.langs, STORE='tezaur.lang';
  var cur='ro', busy=false, subs=[];
  function ok(l){return L.indexOf(l)>=0}
  function pick(){
    var s=null; try{s=localStorage.getItem(STORE)}catch(e){}
    if(ok(s)) return s;
    var n=((navigator.languages&&navigator.languages[0])||navigator.language||'ro').slice(0,2).toLowerCase();
    return ok(n)?n:'ro';
  }
  function idx(l){return L.indexOf(l)-1}                       // 0 = en … 6 = hu
  function sub(s,a){return s.replace(/%(\d)/g,function(_,i){return a&&a[i-1]!=null?a[i-1]:''})}
  /* TZ.t(textRomânesc, [argumente]) — pentru mesajele create din JavaScript */
  window.TZ={
    get lang(){return cur},
    t:function(ro,a){var v=D.dyn[ro]; return sub(cur==='ro'||!v?ro:v[idx(cur)],a)},
    on:function(f){subs.push(f)}
  };
  var tmp=document.createElement('div');
  function strip(h){return h.replace(/(<(\w+)[^>]*\sid="[^"]*"[^>]*>)[\s\S]*?(<\/\2>)/g,'$1$3')}   /* conținutul elementelor cu id îl scrie JS-ul paginii */
  function norm(h){tmp.innerHTML=h; return strip(tmp.innerHTML.trim())}
  var P={}, blocks=[], attrEls=[], textNodes=[];
  function init(){
    Object.keys(D.pairs).forEach(function(k){P[norm(k)]=D.pairs[k]});
    var A=D.attrs;
    /* blocuri: cel mai de sus element al cărui innerHTML e o cheie */
    (function walk(el){
      for(var c=el.firstElementChild;c;c=c.nextElementSibling){
        var t=c.tagName; if(t==='SCRIPT'||t==='STYLE'||t==='SVG'||t==='svg'||c.id==='tzl') continue;
        var h=strip(c.innerHTML.trim());
        if(h&&P[h]){blocks.push({el:c,ro:c.innerHTML,v:P[h]})} else walk(c);
      }
    })(document.body);
    var sel='[aria-label],[title],[alt],[placeholder],[data-title]';
    document.querySelectorAll(sel).forEach(function(el){
      if(el.closest('#tzl')) return;
      var o={}, any=false;
      ['aria-label','title','alt','placeholder','data-title'].forEach(function(n){
        var v=el.getAttribute(n); if(v!==null&&A[v]){o[n]=v;any=true}
      });
      if(any) attrEls.push({el:el,o:o});
    });
    scanText(document.body);
  }
  function dynKey(core){
    if(D.dyn[core]) return {k:core,rest:''};
    var m=core.match(/^(.*?)( · \d+)$/); if(m&&D.dyn[m[1]]) return {k:m[1],rest:m[2]};
    return null;
  }
  function scanText(root){
    var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(n){
      var p=n.parentNode; if(!p) return 2; var t=p.nodeName;
      if(t==='SCRIPT'||t==='STYLE'||(p.closest&&p.closest('#tzl'))) return 2; return 1}});
    var n; while((n=w.nextNode())){
      if(n._k) continue;
      var core=n.nodeValue.trim(); if(!core) continue;
      var d=dynKey(core); if(!d) continue;
      n._k=d; n._ro=n.nodeValue; textNodes.push(n);
      if(cur!=='ro') setText(n);
    }
  }
  function setText(n){
    var d=n._k, tr=D.dyn[d.k][idx(cur)];
    n._cur=n._ro.replace(d.k+d.rest,tr+d.rest); n.nodeValue=n._cur;
  }
  function apply(l){
    busy=true; cur=l;
    var i=idx(l), de=document.documentElement; de.setAttribute('lang',l);
    blocks.forEach(function(b){
      var keep=[].slice.call(b.el.querySelectorAll('[id]'));
      b.el.innerHTML=(l==='ro')?b.ro:b.v[i];
      keep.forEach(function(o){var n=b.el.querySelector('#'+o.id); if(n&&n!==o) n.replaceWith(o)});
    });
    attrEls.forEach(function(a){for(var n in a.o){var t=D.attrs[a.o[n]]; a.el.setAttribute(n,l==='ro'?a.o[n]:t[i])}});
    textNodes=textNodes.filter(function(n){return n.isConnected});
    textNodes.forEach(function(n){ if(l==='ro') {n.nodeValue=n._ro} else setText(n)});
    var H=D.head, set=function(sel,attr,ro,k){var e=document.querySelector(sel); if(!e) return; if(!e._ro) e._ro=attr?e.getAttribute(attr):e.textContent;
      var v=l==='ro'?e._ro:H[k][i]; attr?e.setAttribute(attr,v):(e.textContent=v)};
    set('title',null,0,'title'); set('meta[name="description"]','content',0,'description');
    set('meta[property="og:title"]','content',0,'title'); set('meta[property="og:description"]','content',0,'ogdesc');
    busy=false;
    try{localStorage.setItem(STORE,l)}catch(e){}
    try{localStorage.setItem('tezaur.vlang',l)}catch(e){}
    var gb=document.querySelector('.gb[data-l="'+l+'"]'); if(gb) gb.click();
    label(); subs.forEach(function(f){try{f(l)}catch(e){}});
  }
  /* meniul */
  var btn,menu,wrap;
  function label(){ if(btn){btn.querySelector('b').textContent=cur.toUpperCase(); [].forEach.call(menu.querySelectorAll('button'),function(b){b.setAttribute('aria-checked',b.dataset.l===cur)})} }
  var UI={ro:'Limba',en:'Language',fr:'Langue',it:'Lingua',es:'Idioma',pt:'Língua',de:'Sprache',hu:'Nyelv'};
  function build(){
    wrap=document.createElement('div'); wrap.id='tzl';
    wrap.innerHTML='<button id="tzl-b" type="button" aria-haspopup="true" aria-expanded="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.7 3.9 5.7 3.9 9s-1.3 6.3-3.9 9c-2.6-2.7-3.9-5.7-3.9-9S9.4 5.7 12 3z"/></svg><b></b></button><ul id="tzl-m" role="menu" hidden></ul>';
    document.body.appendChild(wrap);
    btn=wrap.querySelector('#tzl-b'); menu=wrap.querySelector('#tzl-m');
    L.forEach(function(l){
      var li=document.createElement('li'); li.setAttribute('role','none');
      li.innerHTML='<button type="button" role="menuitemradio" data-l="'+l+'" lang="'+l+'">'+D.names[l]+' <code>'+l.toUpperCase()+'</code></button>';
      menu.appendChild(li);
    });
    function open(o){menu.hidden=!o; btn.setAttribute('aria-expanded',o); if(o){var c=menu.querySelector('[aria-checked="true"]')||menu.querySelector('button'); c.focus()}}
    btn.addEventListener('click',function(e){e.stopPropagation(); open(menu.hidden)});
    menu.addEventListener('click',function(e){var b=e.target.closest('button'); if(!b) return; apply(b.dataset.l); open(false); btn.focus()});
    document.addEventListener('click',function(e){if(!wrap.contains(e.target)) open(false)});
    wrap.addEventListener('keydown',function(e){
      var bs=[].slice.call(menu.querySelectorAll('button')), i=bs.indexOf(document.activeElement);
      if(e.key==='Escape'&&!menu.hidden){e.stopPropagation(); open(false); btn.focus()}
      else if(e.key==='ArrowDown'&&!menu.hidden){e.preventDefault(); bs[(i+1)%bs.length].focus()}
      else if(e.key==='ArrowUp'&&!menu.hidden){e.preventDefault(); bs[(i-1+bs.length)%bs.length].focus()}
      else if((e.key==='ArrowDown'||e.key==='ArrowUp')&&menu.hidden){e.preventDefault(); open(true)}
      e.stopPropagation();   // săgețile/F ale prezentării nu trebuie să răspundă cât timp meniul e în uz
    });
    btn.title=UI[cur]; label();
  }
  function ready(){
    init(); build();
    var l=pick(); if(l!=='ro') apply(l); else label();
    new MutationObserver(function(ms){
      if(busy) return;
      var any=false;
      ms.forEach(function(m){ m.addedNodes.forEach(function(n){ if(n.nodeType===3){ if(n.parentNode) scanText(n.parentNode) } else if(n.nodeType===1) scanText(n)}) });
    }).observe(document.body,{childList:true,subtree:true});
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',ready); else ready();
})();

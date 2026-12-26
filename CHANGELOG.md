# Jurnal de modificări — TEZAUR

## 0.7.0 — 2026-12-26

- Actualizare automată v2: bara „Este disponibilă o versiune nouă” apare în cele 8 limbi ale interfeței, versiunea nouă se caută la deschidere și la revenirea în filă, iar orice republicare a paginii (nu doar schimbarea numărului de versiune) e detectată; pagina se reîncarcă doar după „Actualizează”.
- Instalabilă ca aplicație (PWA): manifest, icoane-monogramă și service worker; după prima deschidere funcționează și offline. Deschisă din fișier (file://) rămâne la fel ca înainte.

## Nepublicat

- Securitate: politica CSP din `<meta>` a paginii de prezentare (`index.html`) nu mai permite `'unsafe-inline'` la `script-src`; cele 7 scripturi inline sunt permise prin hash-uri SHA-256 (fără `'self'`, pagina nu încarcă fișiere JavaScript proprii), iar excepția `script-unsafe-inline` din `fff.config.json` a fost scoasă. `style-src` rămâne neschimbat. Verificat în Chromium (desktop și mobil): 0 încălcări CSP înainte și după, același comportament (limbi, tur, galerie, demo, dialogul „Calitate și securitate”); scripturile injectate, handlerele inline și `javascript:` sunt acum blocate. După orice modificare a unui script inline din `index.html` hash-urile se recalculează cu `fixcsp` (fff-kit).

- Securitate: `tezaur serve` nu mai trimite `Access-Control-Allow-Origin: *` pe `/api/mesh/*` când nodul nu are `--token`; înainte, orice pagină web deschisă în același browser putea citi documentele partajate, lista de peers și pachetul Mesh. Cu `--token`, CORS rămâne (peerii din browser trimit Bearer). Teste: `variants/tests/test_security.py`.

## 0.6.0 — 2026-11-19

- Variantele HTML (`tezaur.html`, `index.html`, `pwa/index.html`) primesc stratul de compatibilitate cu browsere mai vechi (Chrome/Edge 55+, Firefox 52+, Safari 10.1+/iOS 10.3+): rezerve pentru API-urile care lipsesc în motoarele vechi și sintaxă JavaScript compatibilă ES2017. Fără modificări de funcționalitate intenționate. Verificat cu parser ES2017 și într-un motor vechi simulat, nu pe dispozitive reale.
- Corectat: numele cache-ului service worker-ului din `pwa/sw.js` se actualizează acum împreună cu pagina (`variants/build-pwa.py`), ca să primească modificarea și copiile deja instalate.

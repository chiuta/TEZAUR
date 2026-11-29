# TEZAUR

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · **Romani čhib** · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

Versia: 0.6.0 · Vazdime nevo: 2026-11-22

Jekh lokalo ajutor pe kercipe vash te ramol jekh disertacia, so si zhutime pe citaturi. Jekh binaro Rust.
Ti cărți thaj ti articole ashen pe ti mashina: khanchi na bichhalel pe khanchi khaj, dojekh te na chalós jekh dal e komandi online save kamen te ashunes len (dikh "Folosirea e rețeaoski").

```
PDF / EPUB / DOCX / txt ──► chunk (page-tagged) ──► index (BM25 + optional embeddings)
   question or section title ──► retrieve ──► local model writes ONLY from the excerpts, with [n] citations
                                             └─► post-check flags invented citations, builds the reference list
```

## Sostar rodipen, na "sikljovipe pe e cărți"

Jekh laptop na šaj te sikavel jekh model pe jekh biblioteka, thaj jekh model sikado pale bi te bruvdel
izvora. O rodipen del o opozit garantia: sa o lafi sikavel pe jekh pasaj (fișier + fața) save
šaj te phravares thaj te dikhes, thaj o model si zorales te phenel so e biblioteka *na* ahal ande late.

## Instalarea andar e depozite e pachetenge (kerde thaj publikuime katar CI pe sa push)

Pe sa push kerdon neve kala depozite pe GitHub Pages thaj instalin pe andar lende ande kuče containere angla te publikuin pe (dikh `.github/workflows/pages.yml`).

```bash
BASE=https://chiuta.github.io/TEZAUR
# Debian / Ubuntu  -- if $BASE/apt/tezaur.gpg exists the repository is signed (preferred):
curl -fsSL $BASE/apt/tezaur.gpg | sudo tee /usr/share/keyrings/tezaur.gpg >/dev/null
echo "deb [signed-by=/usr/share/keyrings/tezaur.gpg] $BASE/apt ./" | sudo tee /etc/apt/sources.list.d/tezaur.list && sudo apt update && sudo apt install tezaur
#   (unsigned fallback: echo "deb [trusted=yes] $BASE/apt ./" ...)
# Fedora / RHEL    (the .repo file sets gpgcheck=1 when the repository is signed, gpgcheck=0 otherwise -- read it before installing)
sudo curl -o /etc/yum.repos.d/tezaur.repo $BASE/rpm/tezaur.repo && sudo dnf install tezaur
# Flatpak
flatpak remote-add --user tezaur $BASE/flatpak/tezaur.flatpakrepo && flatpak install tezaur tf.trom.Tezaur
# Android: add  $BASE/fdroid/repo  as a repository in the F-Droid app
```
Semnatura: e depozite si semnuime GPG numai dojekh o ingrijitorio dela o secret `GPG_PRIVATE_KEY` (dikh `deploy/signing/README.md`); dži atunči si bi semnatura. E mašinăria si probuime ande CI le jekhe cheia so shudel pe pe jekh drom. E arhivi e eliberimaske thaj e fișiere `.deb` si le atestări Sigstore pe proveniența e construcciake, bi cheia: `gh attestation verify FILE -R chiuta/TEZAUR`. O index F-Droid si semnuime le jekhe cheia so shudel pe, kerdi pe sa construcția, so ar phirdel Android te mangel te instalis pale kana parruvel pe.

## Video-sikljovipa

13 cine video-sikljovipa (web aplicația, CLI, tabele/ecuații ande PDF, audit, MCP, API e servereske, Mesh, instalarea) le subtitluri ande anglicko, romanes, frantuzitko, italiko, spaniko, portugaliko, nemcko thaj ungriko si kerde le skriptosa `scripts/tutorials/make.py` (dikh `scripts/tutorials/README.md`). E video korkori si ande `assets/tutorials/` (jekh `.mp4` le 8 subtitluri save šaj te alosarel pe + 8 `.vtt`) thaj kheldon pe e pagina e prezentaciaki, tezaur.chiuta.ro (e web aplicația save šaj te instalis pe si tele `/app/`). O terminal si čačo; o model ande e demonstracii si jekh model-fals, thaj e traduceri si bi verificime mašinale traduceri.

## Backend-uri e modelengere

TEZAUR kamel jekh lokalo model-server vash o dujipe (na vash `search`, `sources`, `ingest`).

| `--api`  | Server | Adresa implicita |
|----------|--------|-----------------|
| `ollama` | Ollama | `http://localhost:11434` |
| `jan`    | [Jan](https://jan.ai) — Settings → Local API Server → Start Server | `http://127.0.0.1:1337/v1` |
| `openai` | LM Studio, llama.cpp `llama-server`, vLLM… (de `--host`) | `http://127.0.0.1:8080/v1` |

```bash
tezaur --api jan models            # lists the model ids Jan serves; use one as --model
tezaur --api jan --model <id> ask "…"
```
Vaj thov `api = jan` thaj `model = <id>` ande `Data/settings/tezaur.conf` (portabil) te na kamen pe flag-uri.
Le Jan/LM Studio o prozor e kontekstoski si jekh setare e modeloski othe, na khanchi so šaj te mangel TEZAUR.
E embedding-uri (`--embed-model`) kerdon buti numai te o server del jekh endpoint vash embedding-uri; te na, ingest ašarel
ti documente thaj o rodipen pe lava-cheie, thaj phenel kadja.

## Setarea (misal le Ollama)

```bash
cargo build --release                      # binary: target/release/tezaur
ollama pull llama3.1:8b                    # generation; bigger model = better and slower
ollama pull bge-m3                         # optional: multilingual embeddings (Romanian/English/French)
tezaur ingest ~/thesis/library --embed-model bge-m3
```

Intrări: **pdf, docx, epub, txt, md, html, tex**. Te chales pale `ingest` kerel buti numai pe e fișiere nevi vaj parruvde;
pestar o upgrade le TEZAUR, chal `ingest --force` jekh drom te chitines sa pale le neve chunking thaj le neve cititoritorenca.
E pasaje si ćhinde pe e kharimata e propozicijenge kana šaj; e EPUB-uri si chitime ande e ordine e cititoski la korkori e cărtyaki.

## Komande

```bash
tezaur search "burden of proof"                  # passages only, no model; shows % of query terms matched
tezaur ask "Who bears the burden of proof?"      # cited answer;  --decompose first splits the question into queries
tezaur compare "How is X defined?"               # positions, agreements, disagreements across sources
tezaur gaps "recognition of qualifications"      # what is established / weak / unanswered / missing
tezaur summarize "smith2019"                     # whole-document summary (map-reduce, slow, page references)
tezaur outline "Recognition of qualifications"   # chapter skeleton, marks sections lacking sources
tezaur draft "Principles" --notes $'burden\ncompensation' -o draft.md --lang română
tezaur draft "Recognition" --kind lit-review     # also: introduction, critical-review (default: section)
tezaur flashcards "burden of proof" -o cards.tsv # study cards; each answer must cite a source; imports into Anki
tezaur doctor [--generate]                       # checks server, model, embeddings, index, BibTeX; says what to fix
tezaur sources                                   # what is indexed (+ BibTeX citation)
tezaur serve                                     # local web server: web app + API + OCR + model proxy (variants/README.md)
tezaur export draft.md --to tex|docx|html|pdf|odt|epub   # LaTeX with \cite{} (+ --bib-name), Word, HTML; pdf needs pdflatex, odt/epub need pandoc
tezaur bib --to ris|csl-json|bibtex              # your bibliography for Zotero, Mendeley, pandoc, Word
tezaur bib --duplicates [--json]                 # entries that share a DOI or ISBN (reported, never merged unless --unify-duplicates)
tezaur oai https://repo.example/oai --prefix oai_dc [--set S] [--from D] [--until D] [--max N] [--max-requests N] [--incremental] [-o out.bib [--force]]
                                                 # opt-in ONLINE harvest of an OAI-PMH repository into BibTeX (records from the repository leave nothing of yours); an existing -o file is refused unless --incremental (append) or --force (replace); stops after --max-requests (default 200) or when the archive repeats a resumption token / keeps sending empty pages
tezaur mesh share smith; tezaur mesh add ana http://192.168.1.20:8787 --token X; tezaur mesh search "burden of proof"; tezaur mesh pull
                                                 # peer-to-peer exchange with colleagues, opt-in (variants/MESH.md)
tezaur audit draft.md [--fail]                   # check each [@key, p. 3] against the cited page; quotes word-for-word; no model needed
tezaur audit draft.md --semantic                 # + second opinion from your local model per citation (paraphrases, negations); slow, can be wrong
tezaur refs draft.md [--online]                  # cited keys found nowhere, .bib/library entries never cited; --online checks DOIs/retractions (OpenAlex, Crossref)
tezaur lit "mutual recognition" [--bibtex]       # opt-in ONLINE literature search (OpenAlex, Crossref fallback); the query leaves your computer
tezaur eval cases.jsonl                          # recall@1/3/10 + MRR of the search on YOUR library: {"q": "...", "doc": "key", "page": 12}
tezaur coverage outline.md                       # which sections have sources (well-covered / thin / empty)
tezaur novelty paper.pdf                         # what a text adds beyond your library (covered / partly / new)
tezaur ask "…" --receipt r.json; tezaur receipt r.json; tezaur declare r.json --lang ro
                                                 # tamper-evident receipt per answer, and an AI-use statement from receipts
tezaur zotero                                    # BibTeX from Zotero's local API + its attachments
tezaur ask "…" --rerank --verify                 # model re-orders passages; model checks each cited sentence
tezaur mcp                                       # MCP server on stdio: your library as tools in Claude Desktop/Code (see variants/README.md)
tezaur                                           # no command: interactive mode (/ingest, /only, free-text questions)
```

- `--only smith` (ande interaktivo: `/only smith`) ašarel sa numai pe e documente save o nav, o drom vaj e citatura
  si ladi — e izvora jekhe kapitolosko jekhe drom, sar jekh than e butyako.
- **BibTeX**: shut jekh export `.bib` dendar Zotero / Better BibTeX paše le indexosa (portabil: kajso ande `Data/`).
  Jekh fișier si ladino le cheiasa e citaturake = o nav le fișierosko, vaj le polosa `file` le intrarako. Atunči e citaturi sikaven pe
  "Smith & Doe (2019), p. 3" thaj e lista e referințenge si la plini detalii. Na kamel pe pale indexarea.
- **Avertizarea vash lashi-bi potrivire**: ande modul numai cu lava-cheie, TEZAUR avertizil kana o majlačho pasaj ašarel tele sar 40% dendar e termeni e
  rodipnaske, ando than te mukel o model te improvizuil pe khanchi.

Setări (flag-uri / env / `tezaur.conf`): `--api/TEZAUR_API`, `--host/TEZAUR_HOST` (Ollama vi `OLLAMA_HOST`),
`--api-key/TEZAUR_API_KEY`, `--model/TEZAUR_MODEL`, `--embed-model/TEZAUR_EMBED_MODEL`,
`--num-ctx/TEZAUR_NUM_CTX` (Ollama), `--index/TEZAUR_INDEX`, `--only`, `--bib`.

Intrări vash bibliografia thaj rodipna (sa offline, kaj na si phendo aver):

- **Formate**: paše `.bib`, e fișiere save agorin pe ande `.ris` thaj `.csl.json` ando dosar e bibliografiako si chide vi von
  (`--bib file.json` chidel pe sar phenel pe kajso fișier CSL JSON). E tipuri e referințenge si mapuime prin CSL JSON;
  si chitime BibTeX `@string`, konkatenarea `#` thaj mostenirea `crossref`. DOI, ISBN, ISSN thaj ORCID iD
  si trade avri thaj lengi cifre e verificarivake si verificime; `--unify-duplicates` mukel e intrări le jekhe DOI/ISBN
  te del jevreske pe e cheie e citaturenge.
- **Fraze thaj apropiere** (opt-in): le `--phrases` (vaj `TEZAUR_PHRASES=1`), `"exact phrase"` ande `search`, `ask` thaj
  API potrivil e lava ande ordine thaj `"a b"~5` ande 5 lava jekh dojekhestar; e pasaje bi e fraza si čhivde avri,
  thaj jekh `~k` bi formako ašarel o rodipen le jekhe greshala. Bi o flag, e semne e citaturenge si semne
  normale e punctuacijake, sar angla, aso e phučimata ande natural limba le citaturenca ašen la partiala potrivire.
  O potrivipe si bi diakritice, bi litere mare/cikne thaj bi forma Unicode (o cache BM25 kerel pe pale jekh drom pestar upgrade).
- **Localizatori** ande `audit`: `[@key, p. 3]`, `pp. 3-5`, `p. 12 ff.`, cifre romane, etichete `ch.`/`sec.`; jekh interval
  si verificime pe sa e fețe save si ande leste (`page-out-of-range`, `bad-range`).
- **EPUB**: e numere e fețengere ćhinde (page-list / `epub:type="pagebreak"`) si ke ande sar numere e fețengere kana e cărți si len.
- **Chitări (receipts)**: `ask --receipt` ramol `tezaur-receipt/1`, sar angla. Thov `TEZAUR_RECEIPT_FORMAT=2` te ramol
  `tezaur-receipt/2` ando than (CLI, HTTP API thaj MCP jevreske): o digest thaj o opcional HMAC (`TEZAUR_RECEIPT_KEY`)
  si atunči pe e forma kanonika RFC 8785, aso e reformatarea le fișieroski na si važno. E documente si anavime le SHA-256
  (ramome ande ingestie ande jekh nevo fișier `<index>.sha256` paše le indexosa; o fișier le indexosko korkoro si bait-bait jevreske
  sar angla, thaj o fișier ajutatori si ramome numai kana si ramome jekh index, khajek katar e komandi numai-citire). E documente save si dejas ande
  jekh index kerdo bi leste si markuime "weak identity" dži kana si ingestime pale le `--force`; jekh simplo `ingest` e fișierengo bi parruvdipe
  na thol les. `PUT`/`GET /api/index` kopiin numai o fișier le indexosko, aso jekh sincronizuime kopia si bi identitate SHA-256.
  Dujen e versii e chitărenge si verificime, kaj si alosardo akana.
- **Politeța le Crossref-oske** (`refs --online`, `lit`): `--mailto you@example.org` (vaj `TEZAUR_MAILTO`) thol ti adresa
  ande User-Agent vash o "polite pool" le Crossref-oski; e kerimata ashunen e headere e vitezake le serveroski, ashen pale pe 429, ashen pe 403,
  thaj e javape si cache-uime pe disk (30 dive vash e hit-uri, 1 dive vash e miss-uri); `--refresh-online` trecel o cache.

## Lanțul e izvorengo (envelope-uri FFF, offline)

TEZAUR si o dujto pas jekhe lanțosko save lel jekh scanuime document dži kaj jekh referința te šaj te si citime bi jekh rețea:
`legatorocr scan.png --ocr --author "Name, Given" --fff-year 1999 --fff-out doc.fff.json` -> `tezaur ingest --fff-in doc.fff.json` -> `tezaur bib --fff-out bib.fff.json` -> `veriga --fff-in bib.fff.json --fff-out checked.fff.json` -> AcademiSearch (Library -> Receive).

- `ingest --fff-in FILE` (šaj te ripines) lel jekh envelope le tiposke `document/ocr` (text pe fața, autor, berš, SHA-256 le scanoski), `text/plain` vaj `text/markdown`. O envelope si kopiuime ande `fff-inbox/` paše le indexosa, jekh intrare BibTeX `fff-<key>.bib` si ramome paše le indexosa (autor, berš, titlu, `note = sha256:…`), thaj e feți si indexime, aso e citaturi `[@key, p. N]` kerdon buti thaj `tezaur audit` šaj te verificil len. E simple fișiere `.fff.json` ande jekh dosar dino le `ingest` si indexime vi von.
- `bib --fff-out FILE` (vaj `--to fff`) ramol e bibliografia sar jekh envelope `citation/csl`, vash VERIGA vaj AcademiSearch.
- Limiti: e greshale OCR ande o text si indexime sar si; o autor/berš e intrarako si so dija pe le angleste pasoske, na verificime; o format le envelope-oske si `docs/FFF-ENVELOPE.md` ande github.com/chiuta/chiuta.github.io.

## Portabil (formatul PortableApps.com)

```
build-portable.bat      # Windows: builds and assembles dist\TezaurPortable   (build-portable.sh on Linux/macOS)
```

```
TezaurPortable/
  TezaurPortable.exe            launcher (src/launcher.rs): sets TEZAUR_DATA, starts bundled Ollama if present
  help.html
  App/AppInfo/appinfo.ini, appicon*.png/.ico, Launcher/TezaurPortable.ini   (PortableApps.com metadata)
  App/Tezaur/tezaur.exe         the application
  App/Ollama/ollama.exe         OPTIONAL: unzip the official portable Ollama here
  Data/                         everything that is yours: tezaur.idx, Library/, settings/tezaur.conf, Output/, ollama/models
  Other/Source/
```

Te chalos `tezaur.exe` bi komanda putrel o interaktivo modul. E documente andar `Data/` si ladine pe
relativo drom, aso o dosar šaj te phirel maškar e diskuri thaj e mašini. Khanchi na ramol pe ande registry,
`%APPDATA%` vaj ande profilo le manušeskoro. Te chales Jan ando than Ollama, Jan ašarel pesko korkoro dosar le datengo (šaj te si
mutuime ande e setări le Jan-oske); numai o rig le TEZAUR-oski si portabil.

## Versia ande jekh fișier HTML

`tezaur.html` si i ista idea ande jekh offline fișier: putar les ande jekh browser, thov ti fișiere, sikav les kaj Ollama / Jan /
LM Studio. Rodipen BM25 (bi embedding-uri), ask / compare / gaps / summarize / outline / draft / flashcards, BibTeX,
verificarea e citaturenge, export ande Anki. O index bešel ando browser (IndexedDB). E PDF-uri kamen pdf.js, anglo jekh drom dendar jekh CDN.
O model-server si trebul te mukel o access andar o browser (CORS): Ollama `OLLAMA_ORIGINS=*`, Jan → Local API Server → CORS.

### Aver droma te chales les

Dikh `variants/README.md`: MCP server, browser extension (Chrome/Firefox), desktop aplikacii Electron thaj Tauri, `.deb`, Docker,
YunoHost, plugin-uri vash DokuWiki / WordPress / MediaWiki / Vim / Neovim / Emacs / Sublime / Notepad++ / Obsidian / VS Code / Joplin / Logseq /
Zotero / LibreOffice / Google Docs / Calibre, botovi vash Slack / Discord / WhatsApp / Telegram / Matrix / e-mail, klientura PyPI + npm, recete systemd / Helm /
Raspberry Pi / Termux / NixOS, thaj **Mesh** (peer-to-peer ušaripe maškar e rodyarde, `variants/MESH.md`) — le jekhe čačuno status vash sakone.

### Android / telefon

- **`pwa/`**: i ista pagina sar jekh web aplicația save šaj te instalis pe (manifest + service worker). Thov o dosar pe kajso HTTPS host
  (misal ti YunoHost) thaj chal Chrome → "Install app". Kerel buti offline pestar o primo dikhipe (i pagina thaj o citipe le PDF-oskoro; o model-server si alag, thaj o dictarea ando browser lel pesko model dendar o internet kana si chali).
- **`android/`**: jekh cikno WebView proiekto so thol `tezaur.html` ande jekh APK. Na kamel pe lokalo toolchain:
  GitHub → Actions → *android-apk* → Run workflow → telecharin `Tezaur-apk` (debug-semnuime, šaj te instalis). Vaj putar
  `android/` ande Android Studio. **Mek na si kerdo vaj chaldo** (o SDK na šaj te si telecharime ande miri sandbox).
  O model-server si trebul te si ashundo katar o telefon (Ollama / Jan pe ti PC, i ista Wi-Fi) le CORS-osa.

## Verificări so khanchi aver instrument na del (thaj lengere limiti)

- **`audit`** chitil ti čorna, arakhel sa e citaturi pandoc `[@key, p. 3]`, dikhel *kodi fața* e *kole izvorosko* thaj phenel e propozicii save i
  fața na ašarel len (`unsupported`, `weak`), jekh majbut-sar-ašarel fața (`wrong-page`), e cheie save na potrivin khanci documentosa, feți pe avri le lungimatar le documentoski,
  lungi phendimata bi citatura, thaj e semne e citaturenge kaske text na si lava-pe-lava ande izvor. Si jekh test pe lava save si jekhe: jekh parafraza save
  chalel aver lava lel tele punctaj, thaj jekh propozicija save repetil e čače lava le fals sensosa lel opral punctaj. Phenel tuke kaj te putares i cărtya.
- **`audit --semantic`** (v0.3) phučel ti lokalo model, vash sakone citime propozicija, te o pasaj phenel o isto (SUPPORTS / PARTIAL / CONTRADICTS / UNRELATED).
  Šaj te zhutil jekh čači parafraza thaj te araklol jekh negacia save e potrivirea e lavengi lel la; sa verdictul so parruvel les si markuime `[model]` ande nota.
  Si numai sa lašo sar o model save chales, thaj si probuime kathe numai pe jekh scriptuime lokho (dikh REVIEW.md).
- **`refs`** si kontabilitate: citime cheie save si ni ande `.bib` ni ande biblioteka, intrări `.bib` thaj indexime documente save ti text khanci na citil.
  `refs --online`, `lit` thaj `oai` (OAI-PMH harvest dendar o URL le depozitosko save des) si **e korkore** komande save kontaktin o internet (OpenAlex, Crossref; `TEZAUR_MAILTO` vash lengo polite pool;
  `TEZAUR_OPENALEX` / `TEZAUR_CROSSREF` te sikaves pe jekh mirror). Khanci na chalon pe implicit thaj tipărin jekh notica angla te bichhalen khanchi.
- **Tabele thaj ecuații ande PDF** (v0.4): `ingest` ašarel jekh tabel kupe sar jekh Markdown pasaj (angla o titlu, o header ripime te trebul te si ćhindo) thaj ramol
  e display ecuații sar `[equation] $$ LaTeX $$ (eq. N)`; `tezaur tables FILE [--csv|--json|-o DIR]` thaj `tezaur equations FILE` exportin len. E pagini le duje kolonenca si chitime kolona pe kolona.
  Si jekh **euristika pe o text-strat le poppler-oski** (kamel `pdftotext`; bi leste ingest peľel pe simplo text): e kolone si arakhle andar e kharimata le 2+ spații,
  aso e but strimte tabele, e jekhe/but-rindende kileli, e tabele save si poze, e fraktii pe-jekh-pe-aver, e matrici thaj e sub/superscripte (flatuime: `pi ti`) na si ricostruime. Na ladel o than jekhe OCR modelosko sar Nougat vaj MinerU.
- **`eval`** kerel dendar "o rodipen dičol lačho" numere pe ti korkori phučimata.
- O index le rodipnaskoro ašarel jekh cache BM25 paše le fișierosa le indexoski (`<index>.bm25`, kerdo pale korkoro kana parruvel pe i biblioteka): jekh CLI rodipen pe 6 M lava gelo dendar ~4,5 s pe ~0,2 s (mečirdo pale 2026-10-30 pe 6 M sintetike lava, ande kaja sandbox; o primo rodipen pestar jekh ingest pharadel ~4,5 s vash te kerel o cache).
- **`coverage`** thaj **`novelty`** pherin jekh plan vaj jekh nevo text le so čače si ti biblioteka.
- **Chitări (receipts)** (`ask --receipt`): SHA-256 pe o phučipen, o model, o javap thaj sa e pasaje; `receipt` verificil les pale thaj kaj kala pasaje si ande o index bi parruvdipe
  ande o index. Te si thodo `TEZAUR_RECEIPT_KEY` si lenca vi jekh HMAC. Kava si sikavipe vash parruvdipe, na jekh semnatura e identitetoski, thaj na dokaz kaj jekh javap si čačo.
  `declare` kerel e chitărendar jekh simplo deklaracia vash o chaliben le AI (romanes vaj anglicko) le jekhe rindosa so tu korkoro si trebul te confirmines.
- **Notebook-uri**: `%load_ext tezaur_client.magics` ande Jupyter del `%tezaur_ask`, `%%tezaur_audit`, `%%tezaur_coverage`; `python -m tezaur_client.notebook thesis.ipynb` kerel audit pe e proza jekhe notebook-oski.

Dikh [COMPETITION.md](COMPETITION.md) vash sar sikavel pe le instrumentenca katar akana, thaj [REVIEW.md](REVIEW.md) vash jekh mesurime, bi-lachardo review pe so si thaj so na si doveditno (numere e acurateciake le audit-oski, scala, aratimata e sigurancake).

## Čače limiti

- **Na si jekh ramodaro e disertaciake.** Kerel čorne dendar ti izvora; ti si le argumentoski, le strukturaki thaj le verificarea e patronimi.
- I verificarea e citaturenge si mehanika: arakhel e numere e pasajenge save na si thaj e lungi paragrafuri bi citatura,
  numa na šaj te phenel te jekh citime pasaj čače sprijinil jekh propozicija. **Putar i fața.**
- `summarize` lel e referințe e fețenge prin but chemări e modeloske; TEZAUR verificil kaj si ande o document,
  na kaj sakone si lipime la čači propozicija. Verifică pe mostre.
- `gaps` dikhel numai e arakhle pasaje: phenel so kala pasaje ašaven putardo, na sa so kamel.
- E cikne modelurya parafrazin laso-laso. E bare modelurya (thaj e pe-mali chalarimata) si but majčače.
- E scanuime PDF-uri kamen angla OCR (misal `ocrmypdf`); si phende sar "bi text-strat".
- EPUB/DOCX na si le numere e fețengere, aso lengi citaturi na si le fața. E kapitolurya EPUB si chitime ande ordina spine e cărtyaki korkori.
- E chunk-uri si prozorya cu ~200 lava (40 suprapunere) ćhinde pe agor e propozicijenge, na kapitol-sikavde. E tabele thaj e ecuații ande PDF si arakhle numai euristik (dikh opral).
- I kvalitatea le rodipnaski si o tavan: te `search` na lel avri o čačo pasaj, `ask` na šaj te chal les.

- **Flashcards** ašaren jekh karta numai te lakero javap citil jekh pasaj save si; e aver si čhivde avri thaj linge.
  O `.tsv` si le rindura header `#separator:tab` / `#html:false` thaj duj kolone (angla, pale + izvor); me na šaj ginom te
  probuvav o import ande Anki korkoro.
- **E felurya e čorňenge** parruvon o brief le ramipnaskoro, na e reguli: sakone felo pale citil pasaje, thaj `introduction`
  ašarel ti korkori skopuri sar jekh placeholder `[AUTHOR: …]` ando than te kerel len.

## Katar avile e idei

Dikhle: AnythingLLM, GPT4All LocalDocs, Kotaemon, Khoj, NotebookLM, PrivateGPT, e ajutatorya pe Zotero thaj
(akana ašarde) UberStudent distribuția Linux vash e studenturya. Dendar UberStudent: jekh meniu organizuime pe e akademike skili
(chit / rod / ram / siklyov — o aranžaripe `/help`), e ajutatorya vash siklyovipe pe Anki, e šabloni vash e akademike buti
(`draft --kind`) thaj jekh vodič le primone chalaripeske (`doctor`, o "next step" hint). UberStudent chalelas vi live dendar jekh USB stick,
vash kodi si e portabili struktura.

## CI

- `.github/workflows/ci.yml` — pe sa push/PR: build, `cargo test`, build pe sa e plugin-uri thaj chal sa o integrare suit (`variants/tests/run-all.sh`, le poppler thaj pdflatex instalime te chalon e PDF teste); kerel build thaj test vi pe Windows thaj macOS.
- `.github/workflows/release.yml` — le vastesa vaj pe jekh tag `v*`: CLI (3 OS), .deb, .rpm, Electron, Tauri, Windows installer, extension-uri, Obsidian/VS Code/Office, Capacitor APK, thaj sakone plugin/integrare (`variants/build-plugins.sh`); pe jekh tag, jekh agoruno job thol sa artefaktele thaj jekh `SHA256SUMS.txt` ando GitHub release.
- `portable.yml`, `android.yml`, `docker.yml`, `pages.yml` — Windows PortableApps dosar, Android, Docker image, PWA pe GitHub Pages.

**Khajek katar kala workflow-uri na chalas pe GitHub mek** (numai lengere pasa si probuime lokalo pe Linux); ašunge te si trebul te vindeces jekh drom vaj jekh pachet so na si pe o primo chalaripe, specialo vash Windows, macOS, Electron, Tauri, iOS thaj Android.

## Ando gindo na kerdo

- **Te ašares e javapa e modeloske palpale ande biblioteka sar izvora**: o aver javap šaj atunči te citil o korkoro
  angluno text e modeloski sar te avela dovedo. Ašar e čorne le `-o`, thaj ingestin len numai te zhutines kaj kava si.
- **Cloud embedding-uri / reranking servicuri**: pe o opozit le skopurya jekhe lokale instrumentoske. Jekh lokalo reranker si jekh šaj
  avutno ađaripen.

## Teste

`cargo test` (61 teste, vi vektori SHA-256/HMAC thaj e logika audit/receipt) thaj `variants/tests/run-all.sh` — tokenizer/diacritice, BM25, rank fusion, filtr vash documente, chunking, citipe DOCX/EPUB, parsarea thaj potrivirea
BibTeX, parsarea e citaturenge thaj rescrierea e fețenge, parsarea REPL, portabili struktura, thaj o klientos e modeloski
vash e duj protokolurya (Ollama NDJSON, OpenAI SSE) pe fals servera ande e proces.

## Licenca

MIT © 2026 Alexio (https://trom.tf) — dikh [LICENSE](LICENSE).

## Benchmark vash o audit e citaturenge thaj verificarea e referințenge

`python3 variants/tests/audit_bench.py target/release/tezaur --check` mesurel o mehanikano `audit` pe 24 bruvde pasaje x 7 felurya phendimata = 168 verificări (lava-pe-lava, parafraza, cifra ramome averthar, parruvdi cifra vaj lav, negacia, fals izvor, na-pe-leske). Si **sintetik thaj kerdo pe šablon**: sikavel so šaj te dikhel thaj so na šaj i leksikali verificare, na i acurateca pe čače disertacii. Palutno chalaripe:

| Felo phendimaske | Ašunlo | Čačo | Rata |
|---|---|---|---|
| verbatim | trebul te si lino | 24/24 | 100 % |
| paraphrase | bičhalde ko manuš (na si ginime) | 24/24 | 100 % |
| figure-form | trebul te si lino | 22/24 | 92 % |
| figure-swap | trebul te si markuime | 19/19 | 100 % |
| negation | trebul te si markuime | 1/24 | 4 % |
| wrong-source | trebul te si markuime | 24/24 | 100 % |
| unrelated | trebul te si markuime | 24/24 | 100 % |
| word-swap | trebul te si markuime | 2/5 | 40 % |

Sa: recall markuime-kana-trebul 73 % (70/96); preciziune 97 % (70/72); fals alarme pe e čače phendimata 2/48.

Sar te chitis les: e fals izvora, e propozicii na-pe-leske thaj e parruvde cifre si arakhle; e negacii thaj e jekhe parruvde lava **na** si (chal `audit --semantic` le jekhe lokalo modelosa, kaski kvalitate le čače modelosa si na probuime); e parafrazi si bichhalde ko manuš pe ginde.

`tezaur audit draft.md --online [--fail]` verificil vi kaj sakone citime referința si thaj na si retractime (OpenAlex/Crossref). Si opt-in, tipărel so bichhalel pe stderr, thaj bichhalel numai o DOI/titlu e citime intrărengo `.bib`. Probuime pe mock servicuri; e čače servicuri na sas ashunde katar e development sandbox.

## Folosirea e rețeaoski thaj e exteriorne instrumentura

pdf.js 3.11.174 (Apache-2.0) si lokalo ande PWA (`pwa/vendor/pdfjs`, ande cache le service worker-eski), ande browser extension (`variants/build-extension.sh` kopiil les thaj `build-web.py --local-pdfjs` sikavel la pagina pe leste) thaj ande YunoHost varianta; o jekhe-fișierosko `tezaur.html`, thaj e aver wrapper-uri kerde le `build-web.py`, chalen les dendar jsDelivr le Subresource Integrity hash (o PDF worker na si verificime vash integritate). transformers.js (jsDelivr, dynamic import, SRI na šaj) thaj o model Whisper tiny (Hugging Face) si mek chalde dendar o internet; e botovi bichhalen e mesaji prin servicuri e trito. "Lokalo" aso si vash ti documente thaj o index le rodipnaskoro, na vash sakone variante sa o than. E funkcii PDF thaj OCR kamen `pdftotext`, `pdftoppm` thaj `tesseract` instalime. E rekomandime modeluri (`llama3.1:8b`, `bge-m3`) na si pe lende thaj si len peske licenci (Llama 3.1 si la korkori licenca e komunitetoski le limiturenca pe chaliben). Proveniența: `docs/clean-room/PROVENANCE.md`.

## Suporto

Trade-free: bi urmarire, bi reklame. Te si lashi tuke, šaj te zhutis e autor: https://buymeacoffee.com/echo.of.the.strings

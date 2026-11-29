# TEZAUR

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · **Esperanto** · [Latina](README.la.md)

Versio: 0.6.0 · Laste ĝisdatigita: 2026-11-22

Loka esplora asistanto por verki tezon, bazita sur citaĵoj. Unu Rust-a binaro.
Viaj libroj kaj artikoloj restas en via maŝino: nenio estas sendata ien, krom se vi ruligas unu el la malnepraj retaj komandoj (vidu «Uzo de reto»).

```
PDF / EPUB / DOCX / txt ──► chunk (page-tagged) ──► index (BM25 + optional embeddings)
   question or section title ──► retrieve ──► local model writes ONLY from the excerpts, with [n] citations
                                             └─► post-check flags invented citations, builds the reference list
```

## Kial serĉado anstataŭ «trejnado per la libroj»

Tekokomputilo ne povas fajnagordi (fine-tune) modelon per biblioteko, kaj fajnagordita modelo tamen elpensus
fontojn. Serĉado donas la kontraŭan garantion: ĉiu aserto montras al trairejo (dosiero + paĝo), kiun vi
povas malfermi kaj kontroli, kaj la modelo estas devigata diri tion, kion la biblioteko *ne* enhavas.

## Instali el la pakaĵaj deponejoj (konstruitaj kaj publikigitaj de CI je ĉiu push)

Je ĉiu push tiuj deponejoj estas rekonstruataj en GitHub Pages kaj instalataj el ili en puraj ujoj antaŭ la publikigo (vidu `.github/workflows/pages.yml`).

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
Subskribado: la deponejoj estas GPG-subskribataj nur kiam la prizorganto aldonas la sekreton `GPG_PRIVATE_KEY` (vidu `deploy/signing/README.md`); ĝis tiam ili estas nesubskribitaj. La maŝinaro estas testata en CI per forĵetebla ŝlosilo. La eldonaj arkivoj kaj la dosieroj `.deb` portas senŝlosilajn (keyless) Sigstore-atestojn pri konstruprovenenco: `gh attestation verify FILE -R chiuta/TEZAUR`. La indekso de F-Droid estas subskribata per forĵetebla ŝlosilo generita je ĉiu konstruo, do Android petos reinstali kiam ĝi ŝanĝiĝos.

## Videaj lerniloj

13 mallongaj lerniloj (retaplikaĵo, CLI, PDF-tabeloj/ekvacioj, revizio, MCP, servila API, Mesh, instalado) kun subtekstoj en la angla, rumana, franca, itala, hispana, portugala, germana kaj hungara estas generataj de `scripts/tutorials/make.py` (vidu `scripts/tutorials/README.md`). La videoj mem troviĝas en `assets/tutorials/` (unu `.mp4` kun 8 elekteblaj subtekstaj spuroj + po 8 `.vtt`) kaj estas ludataj en la prezenta paĝo, tezaur.chiuta.ro (la instalebla retaplikaĵo estas sub `/app/`). La terminala eligo estas reala; la modelo en la demonstroj estas imitaĵo (mock), kaj la tradukoj estas nerevizitaj maŝintradukoj.

## Modelaj backendoj

TEZAUR bezonas lokan modelservilon por respondoj (ne por `search`, `sources`, `ingest`).

| `--api`  | Servilo | Defaŭlta adreso |
|----------|--------|-----------------|
| `ollama` | Ollama | `http://localhost:11434` |
| `jan`    | [Jan](https://jan.ai) — Settings → Local API Server → Start Server | `http://127.0.0.1:1337/v1` |
| `openai` | LM Studio, llama.cpp `llama-server`, vLLM… (donu `--host`) | `http://127.0.0.1:8080/v1` |

```bash
tezaur --api jan models            # lists the model ids Jan serves; use one as --model
tezaur --api jan --model <id> ask "…"
```
Aŭ metu `api = jan` kaj `model = <id>` en `Data/settings/tezaur.conf` (portebla), por ke flagoj ne necesu.
Ĉe Jan/LM Studio la kuntekstfenestro estas agordo de la modelo tie, ne io, kion TEZAUR povas peti.
Enkonstruoj (embeddings, `--embed-model`) funkcias nur se la servilo ofertas finpunkton por enkonstruoj; se ne, ingest konservas
viajn dokumentojn kaj ŝlosilvortan serĉon, kaj diras tion.

## Agordo (ekzemplo kun Ollama)

```bash
cargo build --release                      # binary: target/release/tezaur
ollama pull llama3.1:8b                    # generation; bigger model = better and slower
ollama pull bge-m3                         # optional: multilingual embeddings (Romanian/English/French)
tezaur ingest ~/thesis/library --embed-model bge-m3
```

Enigoj: **pdf, docx, epub, txt, md, html, tex**. Reruligo de `ingest` prilaboras nur novajn aŭ ŝanĝitajn dosierojn;
post ĝisdatigo de TEZAUR, ruligu `ingest --force` unufoje por relegi ĉion per la pli nova distranĉado kaj legiloj.
Trairejoj estas distranĉataj ĉe frazlimoj kiam eble; EPUB-oj estas legataj laŭ la propra legordo de la libro.

## Komandoj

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

- `--only smith` (interage: `/only smith`) limigas ĉion al dokumentoj, kies titolo, vojo aŭ
  citaĵo kongruas — la fontoj de unu ĉapitro samtempe, kiel laborspaco.
- **BibTeX**: metu eksporton de Zotero / Better BibTeX `.bib` apud la indekso (portebla: ie ajn en `Data/`).
  Dosiero estas kongruigata per citŝlosilo = dosiernomo, aŭ per la kampo `file` de la ero. Citaĵoj tiam aperas kiel
  «Smith & Doe (2019), p. 3», kaj la referenclisto portas plenajn detalojn. Reindeksado ne necesas.
- **Averto pri malforta kongruo**: en reĝimo nur kun ŝlosilvortoj TEZAUR avertas kiam la plej bona trairejo kovras malpli ol 40 % de la
  terminoj de la demando, anstataŭ lasi la modelon improvizi ĉirkaŭ nenio.

Agordoj (flagoj / env / `tezaur.conf`): `--api/TEZAUR_API`, `--host/TEZAUR_HOST` (Ollama ankaŭ `OLLAMA_HOST`),
`--api-key/TEZAUR_API_KEY`, `--model/TEZAUR_MODEL`, `--embed-model/TEZAUR_EMBED_MODEL`,
`--num-ctx/TEZAUR_NUM_CTX` (Ollama), `--index/TEZAUR_INDEX`, `--only`, `--bib`.

Bibliografia enigo kaj demandoj (ĉio senrete, krom se dirite alie):

- **Formatoj**: apud `.bib`, dosieroj finiĝantaj per `.ris` kaj `.csl.json` en la bibliografia dosierujo ankaŭ estas ŝargataj
  (`--bib file.json` eksplicite ŝargas ajnan CSL JSON-dosieron). Referencospecoj estas mapataj per CSL JSON;
  BibTeX `@string`, kunmetado per `#` kaj heredo per `crossref` estas legataj. DOI-oj, ISBN-oj, ISSN-oj kaj ORCID iD-oj
  estas ĉerpataj kaj iliaj kontrolciferoj kontrolataj; `--unify-duplicates` lasas erojn kun sama DOI/ISBN
  respondi al la citŝlosiloj de unu la alian.
- **Frazoj kaj proksimeco** (malnepre): per `--phrases` (aŭ `TEZAUR_PHRASES=1`), `"exact phrase"` en `search`, `ask` kaj
  la API kongruigas la vortojn laŭ ordo kaj `"a b"~5` ene de 5 vortoj unu de la alia; trairejoj sen la frazo estas
  forĵetataj, kaj misformita `~k` haltigas la demandon per eraro. Sen la flago citiloj estas ordinara
  interpunkcio, ĝuste kiel antaŭe, tiel ke demandoj en natura lingvo enhavantaj citilojn konservas siajn partajn kongruojn.
  La kongruigo ignoras supersignojn, usklecon kaj Unikodan formon (la BM25-kaŝmemoro rekonstruiĝas unufoje post ĝisdatigo).
- **Lokigiloj** en `audit`: `[@key, p. 3]`, `pp. 3-5`, `p. 12 ff.`, romiaj ciferoj, etikedoj `ch.`/`sec.`; intervalo
  estas kontrolata kontraŭ ĉiu paĝo, kiun ĝi nomas (`page-out-of-range`, `bad-range`).
- **EPUB**: presitaj paĝnumeroj (page-list / `epub:type="pagebreak"`) estas uzataj kiel paĝnumeroj kiam la libro havas ilin.
- **Kvitancoj (Receipts)**: `ask --receipt` skribas `tezaur-receipt/1`, kiel antaŭe. Starigu `TEZAUR_RECEIPT_FORMAT=2` por skribi
  `tezaur-receipt/2` anstataŭe (CLI, HTTP API kaj MCP same): la kontrolsumo (digest) kaj la malnepra HMAC (`TEZAUR_RECEIPT_KEY`)
  tiam estas super la kanona formo laŭ RFC 8785, do reformatado de la dosiero ne gravas. Dokumentoj estas nomataj per SHA-256
  (registrita dum ingestado en nova dosiero `<index>.sha256` apud la indekso; la indeksa dosiero mem estas bajt-identa al tiu
  de antaŭe, kaj la kromdosiero estas skribata nur kiam indekso estas skribata, neniam de nurlegaj komandoj). Dokumentoj jam en
  indekso konstruita sen ĝi estas markataj «malforta identeco» ĝis ili estas re-ingestataj per `--force`; simpla `ingest` de neŝanĝitaj
  dosieroj ne aldonas ĝin. `PUT`/`GET /api/index` kopias nur la indeksan dosieron, do sinkronigita kopio ne havas SHA-256-identecojn.
  Ambaŭ kvitancaj versioj kontroliĝas, kiu ajn formato estas nuntempe elektita.
- **Ĝentileco al Crossref** (`refs --online`, `lit`): `--mailto you@example.org` (aŭ `TEZAUR_MAILTO`) metas vian adreson
  en la User-Agent por la «ĝentila grupo» (polite pool) de Crossref; petoj sekvas la ritmajn kapojn de la servilo, retiriĝas ĉe 429, ĉesas ĉe 403,
  kaj respondoj estas kaŝmemorataj sur disko (30 tagoj por trafoj, 1 tago por maltrafoj); `--refresh-online` preterpasas la kaŝmemoron.

## Fontĉeno (FFF-kovertoj, senrete)

TEZAUR estas la dua paŝo de ĉeno, kiu kondukas skanitan dokumenton al citebla referenco sen reto:
`legatorocr scan.png --ocr --author "Name, Given" --fff-year 1999 --fff-out doc.fff.json` -> `tezaur ingest --fff-in doc.fff.json` -> `tezaur bib --fff-out bib.fff.json` -> `veriga --fff-in bib.fff.json --fff-out checked.fff.json` -> AcademiSearch (Library -> Receive).

- `ingest --fff-in FILE` (ripetebla) akceptas koverton de tipo `document/ocr` (teksto laŭ paĝo, aŭtoro, jaro, SHA-256 de la skano), `text/plain` aŭ `text/markdown`. La koverto estas kopiata en `fff-inbox/` apud la indekso, BibTeX-ero `fff-<key>.bib` estas skribata apud la indekso (aŭtoro, jaro, titolo, `note = sha256:…`), kaj la paĝoj estas indeksataj, do citaĵoj `[@key, p. N]` funkcias kaj `tezaur audit` povas kontroli ilin. Ordinaraj `.fff.json`-dosieroj en dosierujo donita al `ingest` ankaŭ estas indeksataj.
- `bib --fff-out FILE` (aŭ `--to fff`) skribas la bibliografion kiel koverton `citation/csl`, por VERIGA aŭ AcademiSearch.
- Limoj: OCR-eraroj en la teksto estas indeksataj kiel ili estas; aŭtoro/jaro de la ero estas tio, kion la antaŭa paŝo ricevis, ne kontrolita; la koverta formato estas `docs/FFF-ENVELOPE.md` en github.com/chiuta/chiuta.github.io.

## Portebla (formato PortableApps.com)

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

Ruligo de `tezaur.exe` sen komando malfermas la interagan reĝimon. Dokumentoj ene de `Data/` estas konservataj laŭ
relativa vojo, do la dosierujo povas movi sin inter diskoj kaj maŝinoj. Nenio estas skribata en la registron,
`%APPDATA%` aŭ la uzantoprofilon. Se vi uzas Jan anstataŭ Ollama, Jan konservas sian propran datumdosierujon (ĝi povas esti
translokigita en la agordoj de Jan); nur la flanko de TEZAUR estas portebla.

## Unudosiera HTML-versio

`tezaur.html` estas la sama ideo en unu senreta dosiero: malfermu ĝin en foliumilo, aldonu viajn dosierojn, direktu ĝin al Ollama / Jan /
LM Studio. BM25-serĉo (sen enkonstruoj), ask / compare / gaps / summarize / outline / draft / flashcards, BibTeX,
kontrolo de citaĵoj, Anki-eksporto. La indekso loĝas en la foliumilo (IndexedDB). PDF-oj bezonas pdf.js, elŝutitan unufoje el CDN.
La modelservilo devas permesi foliumilan aliron (CORS): Ollama `OLLAMA_ORIGINS=*`, Jan → Local API Server → CORS.

### Aliaj manieroj ruligi ĝin

Vidu `variants/README.md`: MCP-servilo, foliumila etendaĵo (Chrome/Firefox), labortablaj aplikaĵoj Electron kaj Tauri, `.deb`, Docker,
YunoHost, kromaĵoj por DokuWiki / WordPress / MediaWiki / Vim / Neovim / Emacs / Sublime / Notepad++ / Obsidian / VS Code / Joplin / Logseq /
Zotero / LibreOffice / Google Docs / Calibre, robotoj por Slack / Discord / WhatsApp / Telegram / Matrix / retpoŝto, klientoj por PyPI + npm, receptoj por systemd / Helm /
Raspberry Pi / Termux / NixOS, kaj **Mesh** (samrangulo-al-samrangulo interŝanĝo inter esploristoj, `variants/MESH.md`) — kun honesta stato por ĉiu.

### Android / telefono

- **`pwa/`**: la sama paĝo kiel instalebla retaplikaĵo (manifest + service worker). Metu la dosierujon sur ajnan HTTPS-gastigon
  (ekz. vian YunoHost) kaj uzu Chrome → «Install app». Funkcias senrete post la unua vizito (paĝo kaj PDF-legado; la modelservilo estas aparta, kaj la foliumila dikto elŝutas sian modelon el la interreto kiam uzata).
- **`android/`**: malgranda WebView-projekto, kiu pakas `tezaur.html` en APK. Neniu loka ilĉeno (toolchain) necesas:
  GitHub → Actions → *android-apk* → Run workflow → elŝutu `Tezaur-apk` (sencimiga subskribo, instalebla). Aŭ malfermu
  `android/` en Android Studio. **Ankoraŭ ne konstruita nek ruligita** (la SDK ne povas esti elŝutita en mia sandbox).
  La modelservilo devas esti atingebla de la telefono (Ollama / Jan en via komputilo, sama Wi-Fi) kun ebligita CORS.

## Kontroloj, kiujn neniu alia ilo donas (kaj iliaj limoj)

- **`audit`** legas vian malnetan, trovas ĉiun pandoc-stilan `[@key, p. 3]`, serĉas *tiun paĝon* de *tiu fonto* kaj raportas frazojn, kiujn la
  paĝo ne kovras (`unsupported`, `weak`), pli verŝajnan paĝon (`wrong-page`), ŝlosilojn kiuj kongruas kun neniu dokumento, paĝojn preter la longo de la dokumento,
  longajn asertojn sen citaĵo, kaj citilojn, kies teksto ne estas laŭvorta en la fonto. Ĝi estas testo de termina interkovro: parafrazo, kiu
  uzas aliajn vortojn, ricevos malaltan poenton, kaj frazo, kiu ripetas la ĝustajn vortojn kun malĝusta signifo, ricevos altan. Ĝi diras al vi, kie malfermi la libron.
- **`audit --semantic`** (v0.3) demandas vian lokan modelon, por ĉiu citita frazo, ĉu la trairejo diras la samon (SUPPORTS / PARTIAL / CONTRADICTS / UNRELATED).
  Ĝi povas savi ĝustan parafrazon kaj kapti negacion, kiun vortinterkovro akceptas; ĉiu verdikto, kiun ĝi ŝanĝas, estas markata `[model]` en la noto.
  Ĝi estas same bona kiel la modelo, kiun vi ruligas, kaj estis testita ĉi tie nur kontraŭ skriptita anstataŭaĵo (vidu REVIEW.md).
- **`refs`** estas librotenado: citataj ŝlosiloj, kiuj ekzistas nek en la `.bib` nek en la biblioteko, `.bib`-eroj kaj indeksitaj dokumentoj, kiujn via teksto neniam citas.
  `refs --online`, `lit` kaj `oai` (OAI-PMH-rikolto de la deponeja URL, kiun vi donas) estas la **solaj** komandoj, kiuj kontaktas la interreton (OpenAlex, Crossref; `TEZAUR_MAILTO` por ilia ĝentila grupo;
  `TEZAUR_OPENALEX` / `TEZAUR_CROSSREF` por direkti al spegulo). Ili neniam ruliĝas implicite kaj presas avizon antaŭ ol sendi ion ajn.
- **Tabeloj kaj ekvacioj en PDF-oj** (v0.4): `ingest` tenas tabelon kune kiel unu Markdown-trairejon (unue la subskribo, la kapo ripetata se ĝi devas esti disigita) kaj
  skribas vidigatajn ekvaciojn kiel `[equation] $$ LaTeX $$ (eq. N)`; `tezaur tables FILE [--csv|--json|-o DIR]` kaj `tezaur equations FILE` eksportas ilin. Dukolumnaj paĝoj estas legataj kolumno post kolumno.
  Ĝi estas **heŭristiko super la teksta tavolo de poppler** (bezonas `pdftotext`; sen ĝi ingest revenas al simpla teksto): kolumnoj estas rekuperataj el interspacoj de 2+ spacoj,
  do tre densaj tabeloj, kunfanditaj/plurlinaj ĉeloj, tabeloj kiuj estas bildoj, stakigitaj frakcioj, matricoj kaj sub-/supersignoj (platigitaj: `pi ti`) ne estas rekonstruataj. Ĝi ne anstataŭas OCR-modelon kiel Nougat aŭ MinerU.
- **`eval`** turnas «la serĉo ŝajnas bona» en nombrojn pri viaj propraj demandoj.
- La serĉindekso tenas BM25-kaŝmemoron apud la indeksa dosiero (`<index>.bm25`, aŭtomate rekonstruata kiam la biblioteko ŝanĝiĝas): CLI-serĉo super 6 M vortoj iris de ~4,5 s al ~0,2 s (remezurita 2026-10-30 sur 6 M sintezaj vortoj, en ĉi tiu sandbox; la unua serĉo post ingest pagas la ~4,5 s konstruon de la kaŝmemoro).
- **`coverage`** kaj **`novelty`** komparas skizon aŭ novan tekston kun tio, kion via biblioteko fakte enhavas.
- **Kvitancoj (Receipts)** (`ask --receipt`): SHA-256 super la demando, modelo, respondo kaj ĉiu eltiraĵo; `receipt` poste kontrolas ĝin kaj ke tiuj eltiraĵoj ankoraŭ ekzistas neŝanĝitaj
  en la indekso. Kun `TEZAUR_RECEIPT_KEY` agordita ili portas ankaŭ HMAC. Tio estas pruvo pri malobservo (tamper evidence), ne subskribo de identeco, kaj ne pruvo, ke respondo estas vera.
  `declare` turnas kvitancojn en simplan deklaron pri uzo de AI (rumane aŭ angle) kun linio, kiun vi mem devas konfirmi.
- **Kajeroj (Notebooks)**: `%load_ext tezaur_client.magics` en Jupyter donas `%tezaur_ask`, `%%tezaur_audit`, `%%tezaur_coverage`; `python -m tezaur_client.notebook thesis.ipynb` revizias la prozon de kajero.

Vidu [COMPETITION.md](COMPETITION.md) pri kiel ĝi komparas kun nuntempaj iloj, kaj [REVIEW.md](REVIEW.md) por mezurita, senflata recenzo pri tio, kio estas kaj ne estas pruvita (precizecaj nombroj de audit, skalo, sekurecaj trovoj).

## Honestaj limoj

- **Ne estas tezoverkanto.** Ĝi skizas el viaj fontoj; vi posedas la argumenton, la strukturon kaj la kontrolon.
- La kontrolo de citaĵoj estas mekanika: ĝi kaptas neekzistantajn eltiraĵnumerojn kaj necititajn longajn alineojn,
  sed ĝi ne povas diri, ĉu citita trairejo vere subtenas frazon. **Malfermu la paĝon.**
- `summarize` portas paĝreferencojn tra pluraj modelaj vokoj; TEZAUR kontrolas, ke ili ekzistas en la dokumento,
  ne ke ĉiu estas alkroĉita al la ĝusta frazo. Faru stikprobajn kontrolojn.
- `gaps` vidas nur la ĉerpitajn eltiraĵojn: ĝi raportas tion, kion tiuj trairejoj lasas malfermita, ne ĉion mankantan.
- Malgrandaj modeloj parafrazas malrigore. Pli grandaj modeloj (kaj pli malrapidaj ruligoj) estas rimarkinde pli fidelaj.
- Skanitaj PDF-oj bezonas unue OCR (ekz. `ocrmypdf`); ili estas raportataj kiel «sen teksta tavolo».
- EPUB/DOCX ne havas paĝnumerojn, do iliaj citaĵoj portas neniun paĝon. EPUB-ĉapitroj estas legataj laŭ la propra spino (spine) de la libro.
- Pecoj estas ~200-vortaj fenestroj (40 interkovro) distranĉitaj ĉe frazfinoj, ne konsciaj pri ĉapitroj. Tabeloj kaj ekvacioj en PDF-oj estas rekuperataj nur heŭristike (vidu supre).
- Serĉkvalito estas la plafono: se `search` ne surfacigas la ĝustan trairejon, `ask` ne povas uzi ĝin.

- **Flashcards** konservas karton nur se ĝia respondo citas eltiraĵon, kiu ekzistas; la ceteraj estas forĵetataj kaj kalkulataj.
  La `.tsv` havas kaplinojn `#separator:tab` / `#html:false` kaj du kolumnojn (fronto, dorso + fonto); mi ne povis
  testi la importon en Anki mem.
- **Skizospecoj (Draft kinds)** ŝanĝas la verkinstrukcion, ne la regulojn: ĉiu speco ankoraŭ citas eltiraĵojn, kaj `introduction`
  lasas viajn proprajn celojn kiel lokokupilon `[AUTHOR: …]` anstataŭ elpensi ilin.

## De kie venis la ideoj

Esploritaj: AnythingLLM, GPT4All LocalDocs, Kotaemon, Khoj, NotebookLM, PrivateGPT, Zotero-bazitaj asistantoj, kaj la
(nun prirezignita) Linuksa distribuo UberStudent por studentoj. El UberStudent: menuo organizita laŭ akademia kapablo
(read / research / write / study — la aranĝo de `/help`), studhelpiloj ĉirkaŭ Anki, ŝablonoj por akademia laboro
(`draft --kind`), kaj unuaruliga gvidilo (`doctor`, la sugesto «sekva paŝo»). UberStudent ankaŭ ruliĝis viva de USB-bastoneto,
por kio servas la portebla aranĝo.

## CI

- `.github/workflows/ci.yml` — je ĉiu push/PR: konstruo, `cargo test`, konstruo de ĉiuj kromaĵoj kaj ruligo de la tuta integriga serio (`variants/tests/run-all.sh`, kun poppler kaj pdflatex instalitaj por ke la PDF-testoj ruliĝu); ankaŭ konstruas kaj testas en Windows kaj macOS.
- `.github/workflows/release.yml` — permane aŭ per etikedo `v*`: CLI (3 OS), .deb, .rpm, Electron, Tauri, Windows-instalilo, etendaĵoj, Obsidian/VS Code/Office, Capacitor APK, kaj ĉiu kromaĵo/integriĝo (`variants/build-plugins.sh`); ĉe etikedo, fina tasko almetas ĉiujn artefaktojn kaj `SHA256SUMS.txt` al la GitHub-eldono.
- `portable.yml`, `android.yml`, `docker.yml`, `pages.yml` — Windows PortableApps-dosierujo, Android, Docker-bildo, PWA en GitHub Pages.

**Neniu el tiuj workflow-oj ankoraŭ ruliĝis en GitHub** (nur iliaj paŝoj estis provitaj loke en Linukso); atendu ripari vojon aŭ mankantan pakaĵon ĉe la unua ruligo, precipe por Windows, macOS, Electron, Tauri, iOS kaj Android.

## Intence ne konstruita

- **Konservi modelajn respondojn reen en la bibliotekon kiel fontojn**: la sekva respondo tiam povus citi la propran
  pli fruan tekston de la modelo kvazaŭ pruvon. Konservu skizojn per `-o`, kaj ingestu ilin nur se vi akceptas tion.
- **Nubaj servoj por enkonstruoj / reordigo**: kontraŭ la senco de loka ilo. Loka reordigilo (reranker) estas ebla
  estonta aldono.

## Testoj

`cargo test` (61 testoj, inkluzive de SHA-256/HMAC-vektoroj kaj la logiko de audit/receipt) kaj `variants/tests/run-all.sh` — tokenigilo/diakritikoj, BM25, rangofuzio, dokumentfiltrilo, distranĉado, legado de DOCX/EPUB, analizo
kaj kongruigo de BibTeX, analizo de citaĵoj kaj reskribo de paĝoj, analizo de REPL, portebla aranĝo, kaj la modelkliento
por ambaŭ protokoloj (Ollama NDJSON, OpenAI SSE) kontraŭ ene-procesaj falsaj serviloj.

## Licenco

MIT © 2026 Alexio (https://trom.tf) — vidu [LICENSE](LICENSE).

## Mezurilo pri citaĵa revizio kaj kontrolo de referencoj

`python3 variants/tests/audit_bench.py target/release/tezaur --check` mezuras la mekanikan `audit` super 24 elpensitaj trairejoj x 7 specoj de aserto = 168 kontroloj (laŭvorta, parafrazo, nombro skribita alie, ŝanĝita nombro aŭ vorto, negacio, malĝusta fonto, senrilata). Ĝi estas **sinteza kaj ŝablone konstruita**: ĝi montras, kion la leksika kontrolo povas kaj ne povas vidi, ne precizecon sur realaj tezoj. Lasta ruligo:

| Speco de aserto | Atendita | Ĝusta | Procento |
|---|---|---|---|
| verbatim | devus esti akceptita | 24/24 | 100 % |
| paraphrase | sendita al homo (ne poentata) | 24/24 | 100 % |
| figure-form | devus esti akceptita | 22/24 | 92 % |
| figure-swap | devus esti markita | 19/19 | 100 % |
| negation | devus esti markita | 1/24 | 4 % |
| wrong-source | devus esti markita | 24/24 | 100 % |
| unrelated | devus esti markita | 24/24 | 100 % |
| word-swap | devus esti markita | 2/5 | 40 % |

Entute: revoko (recall) de markita-kiam-devus 73 % (70/96); precizeco 97 % (70/72); falsaj alarmoj pri ĝustaj asertoj 2/48.

Legado: malĝustaj fontoj, senrilataj frazoj kaj ŝanĝitaj nombroj estas kaptataj; negacioj kaj unuopaj interŝanĝitaj vortoj **ne** estas kaptataj (uzu `audit --semantic` kun loka modelo, kies kvalito estas netestita per reala modelo); parafrazoj estas sendataj al homo laŭ projekto.

`tezaur audit draft.md --online [--fail]` plie kontrolas, ke ĉiu citita referenco ekzistas kaj ne estas retirita (OpenAlex/Crossref). Ĝi estas malnepra, presas al stderr tion, kion ĝi sendas, kaj sendas nur la DOI/titolon de citataj `.bib`-eroj. Testita kontraŭ imitaj servoj; la realaj servoj ne estis atingeblaj el la evolua sandbox.

## Uzo de reto kaj eksteraj iloj

pdf.js 3.11.174 (Apache-2.0) estas loke kunpakita en la PWA (`pwa/vendor/pdfjs`, kaŝmemorata de ĝia service worker), en la foliumila etendaĵo (`variants/build-extension.sh` kopias ĝin kaj `build-web.py --local-pdfjs` direktas la paĝon al ĝi) kaj en la YunoHost-variaĵo; la unudosiera `tezaur.html`, kaj la aliaj envolvaĵoj konstruitaj per `build-web.py`, ŝargas ĝin el jsDelivr kun Subresource Integrity-haŝo (la PDF-worker ne estas integrece kontrolata). transformers.js (jsDelivr, dinamika importo, SRI ne eblas) kaj la modelo Whisper tiny (Hugging Face) ankoraŭ estas elŝutataj el la interreto; robotoj transsendas mesaĝojn tra triaj servoj. «Loka» tial validas por viaj dokumentoj kaj la serĉindekso, ne por ĉiu variaĵo ĉiam. PDF- kaj OCR-funkcioj bezonas instalitajn `pdftotext`, `pdftoppm` kaj `tesseract`. La rekomenditaj modeloj (`llama3.1:8b`, `bge-m3`) ne estas kunpakitaj kaj portas proprajn licencojn (Llama 3.1 havas propran komunuman licencon kun uzlimigoj). Deveno: `docs/clean-room/PROVENANCE.md`.

## Subteno

Sen komerco (trade-free): sen spurado, sen reklamoj. Se ĝi estas utila al vi, vi povas subteni la aŭtoron: https://buymeacoffee.com/echo.of.the.strings

# TEZAUR

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · **Shqip** · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

Versioni: 0.6.0 · Përditësuar së fundi: 2026-11-22

Një asistent kërkimor lokal, i bazuar në citime, për shkrimin e një teze. Një skedar i vetëm binar në Rust.
Librat dhe artikujt tuaj mbeten në kompjuterin tuaj: asgjë nuk dërgohet askund, përveç nëse ekzekutoni një nga komandat opsionale në linjë (shihni „Përdorimi i rrjetit”).

```
PDF / EPUB / DOCX / txt ──► chunk (page-tagged) ──► index (BM25 + optional embeddings)
   question or section title ──► retrieve ──► local model writes ONLY from the excerpts, with [n] citations
                                             └─► post-check flags invented citations, builds the reference list
```

## Pse kërkim, në vend të „stërvitjes mbi librat”

Një laptop nuk mund ta përshtatë (fine-tune) një model mbi një bibliotekë të tërë, dhe një model i përshtatur përsëri do të trillonte
burime. Kërkimi jep garancinë e kundërt: çdo pohim tregon një pasazh (skedar + faqe) që mund
ta hapni dhe ta verifikoni, dhe modeli detyrohet të thotë çfarë *nuk* përmban biblioteka.

## Instalimi nga depot e paketave (ndërtohen dhe publikohen nga CI në çdo push)

Çdo push i rindërton këto depo në GitHub Pages dhe instalon prej tyre në kontejnerë të pastër përpara publikimit (shihni `.github/workflows/pages.yml`).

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
Nënshkrimi: depot nënshkruhen me GPG vetëm pasi mirëmbajtësi të shtojë sekretin `GPG_PRIVATE_KEY` (shihni `deploy/signing/README.md`); deri atëherë janë të pa nënshkruara. Mekanizmi testohet në CI me një çelës njëpërdorimësh. Arkivat e botimit dhe skedarët `.deb` mbajnë dëshmi origjine të ndërtimit Sigstore pa çelës: `gh attestation verify FILE -R chiuta/TEZAUR`. Indeksi i F-Droid nënshkruhet me një çelës njëpërdorimësh të gjeneruar për çdo ndërtim, ndaj Android do t'ju kërkojë ta instaloni sërish kur ai ndryshon.

## Video mësime

13 mësime të shkurtra video (aplikacioni web, CLI, tabelat/ekuacionet në PDF, auditimi, MCP, API i serverit, Mesh, instalimi) me titra në anglisht, rumanisht, frëngjisht, italisht, spanjisht, portugalisht, gjermanisht dhe hungarisht gjenerohen nga `scripts/tutorials/make.py` (shihni `scripts/tutorials/README.md`). Vetë videot ndodhen në `assets/tutorials/` (një `.mp4` me 8 pista titrash të zgjedhshme + 8 `.vtt`) dhe luhen në faqen e prezantimit, tezaur.chiuta.ro (aplikacioni web i instalueshëm është te `/app/`). Dalja e terminalit është e vërtetë; modeli në demonstrime është i simuluar (mock), dhe përkthimet janë përkthime automatike të pashqyrtuara.

## Backend-et e modeleve

TEZAUR ka nevojë për një server lokal modeli për përgjigjet (jo për `search`, `sources`, `ingest`).

| `--api`  | Serveri | Adresa e parazgjedhur |
|----------|--------|-----------------|
| `ollama` | Ollama | `http://localhost:11434` |
| `jan`    | [Jan](https://jan.ai) — Settings → Local API Server → Start Server | `http://127.0.0.1:1337/v1` |
| `openai` | LM Studio, llama.cpp `llama-server`, vLLM… (jepni `--host`) | `http://127.0.0.1:8080/v1` |

```bash
tezaur --api jan models            # lists the model ids Jan serves; use one as --model
tezaur --api jan --model <id> ask "…"
```
Ose shkruani `api = jan` dhe `model = <id>` te `Data/settings/tezaur.conf` (version portativ) që të mos duhen flamuj.
Me Jan/LM Studio dritarja e kontekstit është një cilësim i modelit atje, jo diçka që TEZAUR mund ta kërkojë.
Embeddings (`--embed-model`) funksionojnë vetëm nëse serveri ofron një pikë fundore për embeddings; nëse jo, ingest ruan
dokumentet tuaja dhe kërkimin me fjalë kyçe, dhe e thotë këtë.

## Konfigurimi (shembull me Ollama)

```bash
cargo build --release                      # binary: target/release/tezaur
ollama pull llama3.1:8b                    # generation; bigger model = better and slower
ollama pull bge-m3                         # optional: multilingual embeddings (Romanian/English/French)
tezaur ingest ~/thesis/library --embed-model bge-m3
```

Hyrjet: **pdf, docx, epub, txt, md, html, tex**. Rinisja e `ingest` përpunon vetëm skedarët e rinj ose të ndryshuar;
pas përditësimit të TEZAUR, ekzekutoni një herë `ingest --force` për të rilexuar gjithçka me ndarjen në pjesë dhe lexuesit më të rinj.
Pasazhet priten në kufijtë e fjalive kur është e mundur; EPUB-et lexohen sipas rendit të leximit të vetë librit.

## Komandat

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

- `--only smith` (në mënyrën interaktive: `/only smith`) kufizon gjithçka te dokumentet titulli, rruga ose
  citimi i të cilave përputhet — burimet e një kapitulli në një kohë, si një hapësirë pune.
- **BibTeX**: vendosni një eksport `.bib` nga Zotero / Better BibTeX pranë indeksit (në versionin portativ: kudo te `Data/`).
  Një skedar përputhet sipas çelësit të citimit = emri i skedarit, ose sipas fushës `file` të regjistrimit. Atëherë citimet lexohen
  „Smith & Doe (2019), f. 3”, dhe lista e referencave mban detajet e plota. Nuk nevojitet riindeksim.
- **Paralajmërimi për përputhje të dobët**: në mënyrën vetëm me fjalë kyçe, TEZAUR paralajmëron kur pasazhi më i mirë mbulon më pak se 40% të
  termave të pyetjes, në vend që ta lërë modelin të improvizojë rreth asgjëje.

Cilësimet (flamuj / ndryshore mjedisi / `tezaur.conf`): `--api/TEZAUR_API`, `--host/TEZAUR_HOST` (Ollama edhe `OLLAMA_HOST`),
`--api-key/TEZAUR_API_KEY`, `--model/TEZAUR_MODEL`, `--embed-model/TEZAUR_EMBED_MODEL`,
`--num-ctx/TEZAUR_NUM_CTX` (Ollama), `--index/TEZAUR_INDEX`, `--only`, `--bib`.

Hyrja e bibliografisë dhe pyetjet (të gjitha jashtë linje, përveç kur thuhet ndryshe):

- **Formatet**: pranë `.bib`, ngarkohen edhe skedarët që mbarojnë me `.ris` dhe `.csl.json` në dosjen e bibliografisë
  (`--bib file.json` ngarkon në mënyrë eksplicite çdo skedar CSL JSON). Llojet e referencave përshkruhen përmes CSL JSON;
  lexohen `@string` i BibTeX, bashkimi me `#` dhe trashëgimia `crossref`. DOI-t, ISBN-të, ISSN-të dhe ORCID iD-të
  nxirren dhe shifrat e tyre kontrolluese verifikohen; `--unify-duplicates` lejon që regjistrimet me të njëjtin DOI/ISBN
  t'u përgjigjen çelësave të citimit të njëra-tjetrës.
- **Fraza dhe afërsia** (opsionale): me `--phrases` (ose `TEZAUR_PHRASES=1`), `"exact phrase"` në `search`, `ask` dhe
  API përputh fjalët sipas radhës dhe `"a b"~5` brenda 5 fjalëve nga njëra-tjetra; pasazhet pa frazën
  hiqen, dhe një `~k` i gabuar e ndalon pyetjen me një gabim. Pa flamurin, thonjëzat janë shenja të zakonshme
  pikësimi, saktësisht si më parë, ndaj pyetjet në gjuhë natyrore me thonjëza ruajnë përputhjet e pjesshme.
  Përputhja nuk dallon theksat, shkronjat e mëdha/të vogla dhe format Unicode (cache-i BM25 rindërtohet një herë pas përditësimit).
- **Lokatorët** në `audit`: `[@key, p. 3]`, `pp. 3-5`, `p. 12 ff.`, numrat romakë, etiketat `ch.`/`sec.`; një interval
  kontrollohet kundrejt çdo faqeje që emërton (`page-out-of-range`, `bad-range`).
- **EPUB**: numrat e faqeve të shtypura (page-list / `epub:type="pagebreak"`) përdoren si numra faqesh kur libri i ka.
- **Faturat (receipts)**: `ask --receipt` shkruan `tezaur-receipt/1`, si më parë. Vendosni `TEZAUR_RECEIPT_FORMAT=2` për të shkruar
  `tezaur-receipt/2` në vend të tij (CLI, HTTP API dhe MCP njësoj): përmbledhja (digest) dhe HMAC-i opsional (`TEZAUR_RECEIPT_KEY`)
  llogariten atëherë mbi formën kanonike RFC 8785, ndaj ri-formatimi i skedarit nuk ka rëndësi. Dokumentet emërtohen me SHA-256
  (regjistruar gjatë ingest në një skedar të ri `<index>.sha256` pranë indeksit; vetë skedari i indeksit është bajt për bajt i njëjtë me
  më parë, dhe skedari ndihmës shkruhet vetëm kur shkruhet një indeks, kurrë nga komandat vetëm-për-lexim). Dokumentet që janë tashmë në
  një indeks të ndërtuar pa të shënohen „weak identity” derisa të ri-ingest-ohen me `--force`; një `ingest` i thjeshtë i skedarëve të pandryshuar
  nuk e shton. `PUT`/`GET /api/index` kopjojnë vetëm skedarin e indeksit, ndaj një kopje e sinkronizuar nuk ka identitete SHA-256.
  Të dyja versionet e faturës verifikohen, cilido format të jetë i zgjedhur aktualisht.
- **Mirësjellja ndaj Crossref** (`refs --online`, `lit`): `--mailto you@example.org` (ose `TEZAUR_MAILTO`) vendos adresën tuaj
  në User-Agent për „polite pool” të Crossref; kërkesat ndjekin kokat e kufizimit të ritmit të serverit, tërhiqen te 429, ndalojnë te 403,
  dhe përgjigjet ruhen në disk (30 ditë për gjetjet, 1 ditë për mosgjetjet); `--refresh-online` anashkalon cache-in.

## Zinxhiri i burimeve (zarfet FFF, jashtë linje)

TEZAUR është hapi i dytë i një zinxhiri që e çon një dokument të skanuar te një referencë e citueshme pa rrjet:
`legatorocr scan.png --ocr --author "Name, Given" --fff-year 1999 --fff-out doc.fff.json` -> `tezaur ingest --fff-in doc.fff.json` -> `tezaur bib --fff-out bib.fff.json` -> `veriga --fff-in bib.fff.json --fff-out checked.fff.json` -> AcademiSearch (Library -> Receive).

- `ingest --fff-in FILE` (i përsëritshëm) pranon një zarf të llojit `document/ocr` (tekst për faqe, autor, vit, SHA-256 i skanimit), `text/plain` ose `text/markdown`. Zarfi kopjohet te `fff-inbox/` pranë indeksit, një regjistrim BibTeX `fff-<key>.bib` shkruhet pranë indeksit (autor, vit, titull, `note = sha256:…`), dhe faqet indeksohen, ndaj citimet `[@key, p. N]` funksionojnë dhe `tezaur audit` mund t'i kontrollojë. Skedarët e thjeshtë `.fff.json` në një dosje të dhënë `ingest` indeksohen gjithashtu.
- `bib --fff-out FILE` (ose `--to fff`) e shkruan bibliografinë si zarf `citation/csl`, për VERIGA ose AcademiSearch.
- Kufizime: gabimet OCR në tekst indeksohen siç janë; autori/viti i regjistrimit janë ato që iu dhanë hapit të mëparshëm, të pakontrolluara; formati i zarfit është `docs/FFF-ENVELOPE.md` në github.com/chiuta/chiuta.github.io.

## Portativ (formati PortableApps.com)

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

Ekzekutimi i `tezaur.exe` pa komandë hap mënyrën interaktive. Dokumentet brenda `Data/` ruhen sipas
rrugës relative, ndaj dosja mund të lëvizë mes disqeve dhe makinave. Asgjë nuk shkruhet në regjistër,
në `%APPDATA%` ose në profilin e përdoruesit. Nëse përdorni Jan në vend të Ollama, Jan ruan dosjen e vet të të dhënave (mund të
zhvendoset te cilësimet e Jan); vetëm ana e TEZAUR është portative.

## Versioni HTML me një skedar të vetëm

`tezaur.html` është e njëjta ide në një skedar jashtë linje: hapeni në një shfletues, shtoni skedarët tuaj, drejtojeni te Ollama / Jan /
LM Studio. Kërkim BM25 (pa embeddings), ask / compare / gaps / summarize / outline / draft / flashcards, BibTeX,
kontrolli i citimeve, eksport për Anki. Indeksi jeton në shfletues (IndexedDB). PDF-të kërkojnë pdf.js, i marrë një herë nga një CDN.
Serveri i modelit duhet të lejojë qasjen nga shfletuesi (CORS): Ollama `OLLAMA_ORIGINS=*`, Jan → Local API Server → CORS.

### Mënyra të tjera për ta ekzekutuar

Shihni `variants/README.md`: server MCP, shtesë shfletuesi (Chrome/Firefox), aplikacione desktop Electron dhe Tauri, `.deb`, Docker,
YunoHost, shtesa për DokuWiki / WordPress / MediaWiki / Vim / Neovim / Emacs / Sublime / Notepad++ / Obsidian / VS Code / Joplin / Logseq /
Zotero / LibreOffice / Google Docs / Calibre, bot-e për Slack / Discord / WhatsApp / Telegram / Matrix / e-mail, klientë PyPI + npm, receta systemd / Helm /
Raspberry Pi / Termux / NixOS, dhe **Mesh** (shkëmbim peer-to-peer mes studiuesve, `variants/MESH.md`) — me një status të ndershëm për secilën.

### Android / telefon

- **`pwa/`**: e njëjta faqe si aplikacion web i instalueshëm (manifest + service worker). Vendoseni dosjen në çdo host HTTPS
  (p.sh. YunoHost-in tuaj) dhe përdorni Chrome → „Install app”. Funksionon jashtë linje pas vizitës së parë (faqja dhe leximi i PDF; serveri i modelit është i veçantë, dhe diktimi në shfletues e merr modelin e vet nga interneti kur përdoret).
- **`android/`**: një projekt i vogël WebView që paketon `tezaur.html` në një APK. Nuk nevojitet asnjë zinxhir veglash lokal:
  GitHub → Actions → *android-apk* → Run workflow → shkarkoni `Tezaur-apk` (i nënshkruar për debug, i instalueshëm). Ose hapni
  `android/` në Android Studio. **Ende i pandërtuar dhe i pa ekzekutuar** (SDK nuk mund të shkarkohet në sandbox-in tim).
  Serveri i modelit duhet të jetë i arritshëm nga telefoni (Ollama / Jan në PC-në tuaj, i njëjti Wi-Fi) me CORS të aktivizuar.

## Kontrolle që asnjë mjet tjetër nuk ju jep (dhe kufijtë e tyre)

- **`audit`** lexon draftin tuaj, gjen çdo `[@key, p. 3]` në stilin pandoc, kërkon *atë faqe* të *atij burimi* dhe raporton fjali që
  faqja nuk i mbulon (`unsupported`, `weak`), një faqe më të mundshme (`wrong-page`), çelësa që nuk përputhen me asnjë dokument, faqe përtej gjatësisë së dokumentit,
  pohime të gjata pa citim, dhe thonjëza teksti i të cilave nuk është fjalë për fjalë në burim. Është një test mbivendosjeje termash: një parafrazim që
  përdor fjalë të tjera do të marrë pikë të ulëta, dhe një fjali që përsërit fjalët e duhura me kuptim të gabuar do të marrë pikë të larta. Ju tregon ku ta hapni librin.
- **`audit --semantic`** (v0.3) pyet modelin tuaj lokal, për çdo fjali të cituar, nëse pasazhi thotë të njëjtën gjë (SUPPORTS / PARTIAL / CONTRADICTS / UNRELATED).
  Mund të shpëtojë një parafrazim të saktë dhe të kapë një mohim që mbivendosja e fjalëve e pranon; çdo verdikt që ndryshon shënohet `[model]` në shënim.
  Është aq i mirë sa modeli që ekzekutoni, dhe këtu është testuar vetëm kundrejt një zëvendësuesi të skriptuar (shihni REVIEW.md).
- **`refs`** është kontabilitet: çelësa të cituar që ekzistojnë as në `.bib` as në bibliotekë, regjistrime `.bib` dhe dokumente të indeksuara që teksti juaj nuk i citon kurrë.
  `refs --online`, `lit` dhe `oai` (mbledhje OAI-PMH nga URL-ja e depozitës që jepni) janë **të vetmet** komanda që kontaktojnë internetin (OpenAlex, Crossref; `TEZAUR_MAILTO` për „polite pool” të tyre;
  `TEZAUR_OPENALEX` / `TEZAUR_CROSSREF` për të treguar një pasqyrë). Nuk ekzekutohen kurrë në mënyrë implicite dhe shtypin një njoftim përpara se të dërgojnë ndonjë gjë.
- **Tabelat dhe ekuacionet në PDF** (v0.4): `ingest` e mban një tabelë së bashku si një pasazh Markdown (së pari titulli, kokat e përsëritura nëse duhet ndarë) dhe i shkruan
  ekuacionet e shfaqura si `[equation] $$ LaTeX $$ (eq. N)`; `tezaur tables FILE [--csv|--json|-o DIR]` dhe `tezaur equations FILE` i eksportojnë. Faqet me dy kolona lexohen kolonë pas kolone.
  Është një **heuristikë mbi shtresën e tekstit të poppler** (kërkon `pdftotext`; pa të ingest kthehet te teksti i thjeshtë): kolonat rikuperohen nga hapësira prej 2+ boshësh, ndaj tabelat shumë të ngjeshura,
  qelizat e bashkuara/shumërreshtore, tabelat që janë imazhe, thyesat e shtresuara, matricat dhe nënshkrimet/mbishkrimet (të sheshuara: `pi ti`) nuk rindërtohen. Nuk zëvendëson një model OCR si Nougat ose MinerU.
- **`eval`** e kthen „kërkimi duket mirë” në numra mbi pyetjet tuaja.
- Indeksi i kërkimit mban një cache BM25 pranë skedarit të indeksit (`<index>.bm25`, rindërtohet automatikisht kur ndryshon biblioteka): një kërkim CLI mbi 6 M fjalë zbriti nga ~4,5 s në ~0,2 s (matur sërish më 2026-10-30 mbi 6 M fjalë sintetike, në këtë sandbox; kërkimi i parë pas një ingest paguan ~4,5 s të ndërtimit të cache-it).
- **`coverage`** dhe **`novelty`** krahasojnë një skicë ose një tekst të ri me atë që biblioteka juaj përmban realisht.
- **Faturat** (`ask --receipt`): SHA-256 mbi pyetjen, modelin, përgjigjen dhe çdo pasazh; `receipt` e verifikon më vonë dhe që ato pasazhe ekzistojnë ende të pandryshuara
  në indeks. Me `TEZAUR_RECEIPT_KEY` të vendosur ato mbartin edhe një HMAC. Kjo është dëshmi e ndërhyrjes, jo nënshkrim identiteti, dhe jo provë që një përgjigje është e vërtetë.
  `declare` i kthen faturat në një deklaratë të thjeshtë të përdorimit të IA-së (rumanisht ose anglisht) me një rresht që duhet ta konfirmoni vetë.
- **Fletoret**: `%load_ext tezaur_client.magics` në Jupyter jep `%tezaur_ask`, `%%tezaur_audit`, `%%tezaur_coverage`; `python -m tezaur_client.notebook thesis.ipynb` auditon prozën e një fletoreje.

Shihni [COMPETITION.md](COMPETITION.md) për krahasimin me mjetet e sotme, dhe [REVIEW.md](REVIEW.md) për një shqyrtim të matur, jo lajkatar të asaj që është dhe nuk është provuar (numrat e saktësisë së auditit, shkalla, gjetjet e sigurisë).

## Kufijtë e ndershëm

- **Nuk është shkrues tezash.** Harton drafte nga burimet tuaja; argumenti, struktura dhe verifikimi janë tuajat.
- Kontrolli i citimeve është mekanik: kap numrat e pasazheve që nuk ekzistojnë dhe paragrafët e gjatë pa citim,
  por nuk mund të thotë nëse një pasazh i cituar e mbështet vërtet një fjali. **Hapni faqen.**
- `summarize` mbart referencat e faqeve përmes disa thirrjeve të modelit; TEZAUR kontrollon që ato ekzistojnë në dokument,
  jo që secila është lidhur me fjalinë e duhur. Bëni kontrolle të rastësishme.
- `gaps` sheh vetëm pasazhet e rikthyera: raporton çfarë lënë të hapur ato pasazhe, jo gjithçka që mungon.
- Modelet e vogla parafrazojnë lirshëm. Modelet më të mëdha (dhe ekzekutimet më të ngadalta) janë dukshëm më besnike.
- PDF-të e skanuara kërkojnë së pari OCR (p.sh. `ocrmypdf`); raportohen si „no text layer”.
- EPUB/DOCX nuk kanë numra faqesh, ndaj citimet e tyre nuk mbajnë faqe. Kapitujt e EPUB lexohen sipas rendit spine të vetë librit.
- Pjesët (chunks) janë dritare ~200 fjalësh (40 mbivendosje) të prera në fund të fjalive, jo të vetëdijshme për kapitujt. Tabelat dhe ekuacionet në PDF rikuperohen vetëm heuristikisht (shihni më lart).
- Cilësia e rikthimit është tavani: nëse `search` nuk nxjerr pasazhin e duhur, `ask` nuk mund ta përdorë.

- **Flashcards** e mbajnë një kartë vetëm nëse përgjigja e saj citon një pasazh që ekziston; të tjerat hidhen poshtë dhe numërohen.
  `.tsv` ka rreshtat e kokës `#separator:tab` / `#html:false` dhe dy kolona (para, prapa + burimi); nuk munda ta
  testoj importin në vetë Anki.
- **Llojet e draftit** ndryshojnë porosinë e shkrimit, jo rregullat: çdo lloj ende citon pasazhe, dhe `introduction`
  i lë qëllimet tuaja si vendmbajtëse `[AUTHOR: …]` në vend që t'i shpikë.

## Nga erdhën idetë

U shqyrtuan: AnythingLLM, GPT4All LocalDocs, Kotaemon, Khoj, NotebookLM, PrivateGPT, asistentët e bazuar në Zotero dhe
shpërndarja Linux për studentë UberStudent (tashmë e braktisur). Nga UberStudent: një meny e organizuar sipas aftësive akademike
(lexo / kërko / shkruaj / mëso — struktura e `/help`), ndihma për mësim të ndërtuara rreth Anki, shabllone për punë akademike
(`draft --kind`) dhe një udhëzues për nisjen e parë (`doctor`, sugjerimi „hapi tjetër”). UberStudent funksiononte edhe drejtpërdrejt nga një USB,
dhe për këtë shërben struktura portative.

## CI

- `.github/workflows/ci.yml` — në çdo push/PR: build, `cargo test`, ndërton të gjitha shtesat dhe ekzekuton gjithë suitën e integrimit (`variants/tests/run-all.sh`, me poppler dhe pdflatex të instaluar që testet PDF të ekzekutohen); ndërton dhe teston edhe në Windows dhe macOS.
- `.github/workflows/release.yml` — me dorë ose në një etiketë `v*`: CLI (3 OS), .deb, .rpm, Electron, Tauri, instalues Windows, shtesa, Obsidian/VS Code/Office, Capacitor APK dhe çdo shtesë/integrim (`variants/build-plugins.sh`); në një etiketë, një punë përfundimtare bashkëngjit të gjitha artefaktet dhe një `SHA256SUMS.txt` te botimi në GitHub.
- `portable.yml`, `android.yml`, `docker.yml`, `pages.yml` — dosja PortableApps për Windows, Android, imazhi Docker, PWA në GitHub Pages.

**Asnjë nga këto workflow nuk është ekzekutuar ende në GitHub** (vetëm hapat e tyre u provuan lokalisht në Linux); prisni të duhet të korrigjoni një rrugë ose një paketë që mungon në ekzekutimin e parë, sidomos për Windows, macOS, Electron, Tauri, iOS dhe Android.

## Qëllimisht të pandërtuara

- **Ruajtja e përgjigjeve të modelit përsëri në bibliotekë si burime**: përgjigjja tjetër mund të citonte atëherë tekstin e mëparshëm
  të vetë modelit sikur të ishte provë. Ruani draftet me `-o`, dhe ingest-ojini vetëm nëse e pranoni këtë.
- **Shërbimet cloud për embeddings / rerank**: kundër qëllimit të një mjeti lokal. Një reranker lokal është një shtesë e mundshme
  në të ardhmen.

## Testet

`cargo test` (61 teste, përfshirë vektorët SHA-256/HMAC dhe logjikën audit/receipt) dhe `variants/tests/run-all.sh` — tokenizuesi/diakritikët, BM25, bashkimi i renditjeve, filtri i dokumenteve, ndarja në pjesë, leximi DOCX/EPUB, analizimi
dhe përputhja BibTeX, analizimi i citimeve dhe rishkrimi i faqeve, analizimi REPL, struktura portative dhe klienti i modelit
për të dy protokollet (Ollama NDJSON, OpenAI SSE) kundrejt serverave të rremë brenda procesit.

## Licenca

MIT © 2026 Alexio (https://trom.tf) — shihni [LICENSE](LICENSE).

## Benchmark i auditit të citimeve dhe kontrolli i referencave

`python3 variants/tests/audit_bench.py target/release/tezaur --check` mat `audit` mekanik mbi 24 pasazhe të shpikura x 7 lloje pohimesh = 168 kontrolle (fjalë për fjalë, parafrazim, shifër e shkruar ndryshe, shifër ose fjalë e ndryshuar, mohim, burim i gabuar, i palidhur). Është **sintetik dhe i ndërtuar me shabllone**: tregon çfarë mund dhe çfarë nuk mund të shohë kontrolli leksikor, jo saktësinë mbi teza reale. Ekzekutimi i fundit:

| Lloji i pohimit | I pritshëm | Saktë | Përqindja |
|---|---|---|---|
| verbatim | duhet pranuar | 24/24 | 100 % |
| paraphrase | dërgohet te njeriu (nuk vlerësohet) | 24/24 | 100 % |
| figure-form | duhet pranuar | 22/24 | 92 % |
| figure-swap | duhet shënuar | 19/19 | 100 % |
| negation | duhet shënuar | 1/24 | 4 % |
| wrong-source | duhet shënuar | 24/24 | 100 % |
| unrelated | duhet shënuar | 24/24 | 100 % |
| word-swap | duhet shënuar | 2/5 | 40 % |

Në total: rikujtimi (recall) i shënimit kur duhet shënuar 73 % (70/96); precizioni 97 % (70/72); alarme të rreme mbi pohime të sakta 2/48.

Si lexohet: burimet e gabuara, fjalitë e palidhura dhe shifrat e ndryshuara kapen; mohimet dhe fjalët e vetme të ndërruara **nuk** kapen (përdorni `audit --semantic` me një model lokal, cilësia e të cilit nuk është testuar me një model real); parafrazimet dërgohen te njeriu me projektim.

`tezaur audit draft.md --online [--fail]` kontrollon përveç kësaj që çdo referencë e cituar ekziston dhe nuk është tërhequr (OpenAlex/Crossref). Është opsional, shtyp në stderr çfarë dërgon, dhe dërgon vetëm DOI/titullin e regjistrimeve `.bib` të cituara. Testuar kundrejt shërbimeve të rreme; shërbimet reale nuk ishin të arritshme nga sandbox-i i zhvillimit.

## Përdorimi i rrjetit dhe mjetet e jashtme

pdf.js 3.11.174 (Apache-2.0) është i përfshirë lokalisht në PWA (`pwa/vendor/pdfjs`, ruajtur në cache nga service worker-i i tij), në shtesën e shfletuesit (`variants/build-extension.sh` e kopjon dhe `build-web.py --local-pdfjs` drejton faqen te ai) dhe në variantin YunoHost; `tezaur.html` me një skedar të vetëm, dhe mbështjellësit e tjerë të ndërtuar me `build-web.py`, e ngarkojnë nga jsDelivr me një hash Subresource Integrity (worker-i PDF nuk kontrollohet për integritet). transformers.js (jsDelivr, import dinamik, SRI i pamundur) dhe modeli Whisper tiny (Hugging Face) merren ende nga interneti; bot-et i përcjellin mesazhet përmes shërbimeve të palëve të treta. „Lokal” pra vlen për dokumentet tuaja dhe indeksin e kërkimit, jo për çdo variant në çdo kohë. Funksionet PDF dhe OCR kërkojnë `pdftotext`, `pdftoppm` dhe `tesseract` të instaluar. Modelet e rekomanduara (`llama3.1:8b`, `bge-m3`) nuk përfshihen dhe kanë licencat e tyre (Llama 3.1 ka licencën e vet të komunitetit me kufizime përdorimi). Origjina: `docs/clean-room/PROVENANCE.md`.

## Mbështetje

Trade-free: pa gjurmim, pa reklama. Nëse ju hyn në punë, mund ta mbështesni autorin: https://buymeacoffee.com/echo.of.the.strings

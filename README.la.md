# TEZAUR

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · **Latina**

Versio: 0.6.0 · Novissime renovatum: 2026-11-22

Adiutor investigationis localis ad thesim scribendam, in citationibus fundatus. Unum binarium Rust.
Libri et commentarii tui in machina tua manent: nihil usquam mittitur, nisi unum ex mandatis in rete sponte electis exsequeris (vide «Usus retis»).

```
PDF / EPUB / DOCX / txt ──► chunk (page-tagged) ──► index (BM25 + optional embeddings)
   question or section title ──► retrieve ──► local model writes ONLY from the excerpts, with [n] citations
                                             └─► post-check flags invented citations, builds the reference list
```

## Cur recuperatio potius quam «institutio per libros»

Computatrum portabile modelum per bibliothecam perficere (fine-tune) non potest, et modelus perfectus tamen fontes
fingeret. Recuperatio contrariam praestat cautionem: omnis assertio ad locum (fasciculus + pagina) refert, quem
aperire et verificare potes, et modelus cogitur dicere quid bibliotheca *non* contineat.

## Ex repositoriis fasciculorum instalare (a CI in omni push aedificatis et editis)

In omni push haec repositoria in GitHub Pages denuo aedificantur et ex eis in vasis puris instalantur antequam edantur (vide `.github/workflows/pages.yml`).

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
Subscriptio: repositoria GPG subscribuntur tantum cum curator secretum `GPG_PRIVATE_KEY` addiderit (vide `deploy/signing/README.md`); usque tum non subscripta sunt. Apparatus in CI clave ad unum usum facta probatur. Archiva editionum et fasciculi `.deb` testimonia originis aedificationis Sigstore sine clave (keyless) ferunt: `gh attestation verify FILE -R chiuta/TEZAUR`. Index F-Droid clave ad unum usum in omni aedificatione generata subscribitur, itaque Android iterum instalare petet cum mutabitur.

## Tutoria visiva

13 tutoria brevia (applicatio interretialis, CLI, tabulae/aequationes PDF, recognitio, MCP, API servitoris, Mesh, installatio) cum subtitulis Anglice, Romanice, Gallice, Italice, Hispanice, Lusitane, Germanice et Hungarice a `scripts/tutorials/make.py` generantur (vide `scripts/tutorials/README.md`). Ipsa pelliculae in `assets/tutorials/` sunt (unum `.mp4` cum 8 semitis subtitulorum eligibilibus + 8 `.vtt` singulis) et in pagina praesentationis, tezaur.chiuta.ro, ludi possunt (applicatio interretialis instalabilis sub `/app/` est). Exitus terminalis verus est; modelus in demonstrationibus simulatus (mock) est, et translationes sunt translationes machinales non recognitae.

## Modelorum backendes

TEZAUR servitore modeli locali ad responsa eget (non ad `search`, `sources`, `ingest`).

| `--api`  | Servitor | Inscriptio praedefinita |
|----------|--------|-----------------|
| `ollama` | Ollama | `http://localhost:11434` |
| `jan`    | [Jan](https://jan.ai) — Settings → Local API Server → Start Server | `http://127.0.0.1:1337/v1` |
| `openai` | LM Studio, llama.cpp `llama-server`, vLLM… (da `--host`) | `http://127.0.0.1:8080/v1` |

```bash
tezaur --api jan models            # lists the model ids Jan serves; use one as --model
tezaur --api jan --model <id> ask "…"
```
Vel pone `api = jan` et `model = <id>` in `Data/settings/tezaur.conf` (portabile), ut vexilla (flags) non opus sint.
Apud Jan/LM Studio fenestra contextus ibi modeli est configuratio, non res quam TEZAUR petere possit.
Immersiones (embeddings, `--embed-model`) tantum operantur si servitor terminum ad immersiones praebet; si non, ingest documenta tua
et quaestionem per verba clavia servat, idque dicit.

## Configuratio (exemplum cum Ollama)

```bash
cargo build --release                      # binary: target/release/tezaur
ollama pull llama3.1:8b                    # generation; bigger model = better and slower
ollama pull bge-m3                         # optional: multilingual embeddings (Romanian/English/French)
tezaur ingest ~/thesis/library --embed-model bge-m3
```

Ingressus: **pdf, docx, epub, txt, md, html, tex**. Iterum `ingest` exsequi tantum fasciculos novos vel mutatos tractat;
post renovationem TEZAUR, semel `ingest --force` exsequere ut omnia nova sectione et lectoribus novioribus iterum legantur.
Loci, ubi fieri potest, ad fines sententiarum secantur; EPUB secundum ordinem lectionis ipsius libri leguntur.

## Mandata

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

- `--only smith` (modo interactivo: `/only smith`) omnia ad documenta restringit quorum titulus, via vel
  citatio congruit — fontes unius capitis simul, sicut spatium operis.
- **BibTeX**: pone exportationem Zotero / Better BibTeX `.bib` iuxta indicem (portabile: ubicumque in `Data/`).
  Fasciculus congruitur per clavem citationis = nomen fasciculi, vel per campum `file` ingressus. Citationes tunc sic leguntur
  «Smith & Doe (2019), p. 3», et index referentiarum plena detalia fert. Nulla reindexatio necessaria est.
- **Monitio de congruentia debili**: in modo solis verbis claviis TEZAUR monet cum locus optimus minus quam 40% terminorum
  quaesitionis comprehendit, ne modelus circa nihil improvisaret.

Configurationes (vexilla / env / `tezaur.conf`): `--api/TEZAUR_API`, `--host/TEZAUR_HOST` (Ollama etiam `OLLAMA_HOST`),
`--api-key/TEZAUR_API_KEY`, `--model/TEZAUR_MODEL`, `--embed-model/TEZAUR_EMBED_MODEL`,
`--num-ctx/TEZAUR_NUM_CTX` (Ollama), `--index/TEZAUR_INDEX`, `--only`, `--bib`.

Ingressus bibliographicus et quaesitiones (omnia sine rete nisi aliter dicitur):

- **Formae**: iuxta `.bib`, fasciculi in `.ris` et `.csl.json` desinentes in plica bibliographiae etiam onerantur
  (`--bib file.json` quemvis fasciculum CSL JSON expresse onerat). Genera referentiarum per CSL JSON describuntur;
  BibTeX `@string`, concatenatio per `#` et hereditas per `crossref` leguntur. DOI, ISBN, ISSN et ORCID iD
  extrahuntur et eorum cifrae probationis verificantur; `--unify-duplicates` sinit ingressus eodem DOI/ISBN
  clavibus citationis inter se respondere.
- **Locutiones et propinquitas** (sponte electae): cum `--phrases` (vel `TEZAUR_PHRASES=1`), `"exact phrase"` in `search`, `ask` et
  API verba ordine congruit et `"a b"~5` intra 5 verba ab invicem; loci sine locutione
  omittuntur, et `~k` male formatum quaesitionem cum errore sistit. Sine vexillo signa citationis (virgulae) sunt
  interpunctio ordinaria, prorsus ut antea, ita ut quaestiones lingua naturali cum signis citationis congruentias partiales retineant.
  Congruentia accentuum, litterarum maiorum et formae Unicode non curat (cella BM25 post renovationem semel reaedificatur).
- **Locatores** in `audit`: `[@key, p. 3]`, `pp. 3-5`, `p. 12 ff.`, numeri Romani, titulae `ch.`/`sec.`; ambitus
  contra omnem paginam quam nominat probatur (`page-out-of-range`, `bad-range`).
- **EPUB**: numeri paginarum impressi (page-list / `epub:type="pagebreak"`) pro numeris paginarum adhibentur cum liber eos habet.
- **Apochae (Receipts)**: `ask --receipt` scribit `tezaur-receipt/1`, ut antea. Pone `TEZAUR_RECEIPT_FORMAT=2` ut scribat
  `tezaur-receipt/2` potius (CLI, HTTP API et MCP pariter): digestum et HMAC sponte electus (`TEZAUR_RECEIPT_KEY`)
  tunc supra formam canonicam secundum RFC 8785 sunt, ita ut reformatio fasciculi nihil referat. Documenta per SHA-256 nominantur
  (in ingestione in novo fasciculo `<index>.sha256` iuxta indicem notatum; ipse fasciculus indicis byte-idem est ac
  antea, et fasciculus comes scribitur tantum cum index scribitur, numquam a mandatis legendi tantum). Documenta iam in
  indice sine eo constructo «identitate debili» notantur donec cum `--force` iterum ingerantur; simplex `ingest` fasciculorum immutatorum
  eam non addit. `PUT`/`GET /api/index` solum fasciculum indicis copiant, itaque exemplar synchronizatum identitates SHA-256 non habet.
  Ambae versiones apocharum verificantur, quaecumque forma nunc electa est.
- **Urbanitas erga Crossref** (`refs --online`, `lit`): `--mailto you@example.org` (vel `TEZAUR_MAILTO`) inscriptionem tuam ponit
  in User-Agent pro «piscina urbana» (polite pool) Crossref; petitiones capita frequentiae servitoris sequuntur, ad 429 recedunt, ad 403 desinunt,
  et responsa in disco cella reponuntur (30 dies pro successibus, 1 dies pro defectibus); `--refresh-online` cellam praeterit.

## Catena fontium (involucra FFF, sine rete)

TEZAUR est secundus gradus catenae quae documentum scansum ad referentiam citabilem sine rete ducit:
`legatorocr scan.png --ocr --author "Name, Given" --fff-year 1999 --fff-out doc.fff.json` -> `tezaur ingest --fff-in doc.fff.json` -> `tezaur bib --fff-out bib.fff.json` -> `veriga --fff-in bib.fff.json --fff-out checked.fff.json` -> AcademiSearch (Library -> Receive).

- `ingest --fff-in FILE` (iterabile) involucrum generis `document/ocr` (textus per paginam, auctor, annus, SHA-256 scansionis), `text/plain` vel `text/markdown` accipit. Involucrum in `fff-inbox/` iuxta indicem copiatur, ingressus BibTeX `fff-<key>.bib` iuxta indicem scribitur (auctor, annus, titulus, `note = sha256:…`), et paginae indexantur, itaque citationes `[@key, p. N]` operantur et `tezaur audit` eas probare potest. Fasciculi `.fff.json` simplices in plica ad `ingest` data etiam indexantur.
- `bib --fff-out FILE` (vel `--to fff`) bibliographiam ut involucrum `citation/csl` scribit, pro VERIGA vel AcademiSearch.
- Limites: errores OCR in textu ut sunt indexantur; auctor/annus ingressus ea sunt quae gradui priori data sunt, non probata; forma involucri est `docs/FFF-ENVELOPE.md` in github.com/chiuta/chiuta.github.io.

## Portabile (forma PortableApps.com)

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

`tezaur.exe` sine mandato exsequi modum interactivum aperit. Documenta intra `Data/` per
viam relativam servantur, itaque plica inter discos et machinas moveri potest. Nihil in registrum,
`%APPDATA%` vel profilum usoris scribitur. Si Jan pro Ollama uteris, Jan plicam datorum propriam servat (in
configurationibus Jan transferri potest); tantum pars TEZAUR portabilis est.

## Versio HTML in uno fasciculo

`tezaur.html` eadem idea in uno fasciculo sine rete est: aperi eum in navigatro, adde fasciculos tuos, dirige eum ad Ollama / Jan /
LM Studio. Quaestio BM25 (sine immersionibus), ask / compare / gaps / summarize / outline / draft / flashcards, BibTeX,
probatio citationum, exportatio Anki. Index in navigatro habitat (IndexedDB). PDF pdf.js requirunt, semel ex CDN allato.
Servitor modeli accessum navigatri permittere debet (CORS): Ollama `OLLAMA_ORIGINS=*`, Jan → Local API Server → CORS.

### Aliae viae ad eum exsequendum

Vide `variants/README.md`: servitor MCP, extensio navigatri (Chrome/Firefox), applicationes desktop Electron et Tauri, `.deb`, Docker,
YunoHost, addita pro DokuWiki / WordPress / MediaWiki / Vim / Neovim / Emacs / Sublime / Notepad++ / Obsidian / VS Code / Joplin / Logseq /
Zotero / LibreOffice / Google Docs / Calibre, bots Slack / Discord / WhatsApp / Telegram / Matrix / epistularum electronicarum, clientes PyPI + npm, recepta systemd / Helm /
Raspberry Pi / Termux / NixOS, et **Mesh** (commutatio inter pares inter investigatores, `variants/MESH.md`) — cum statu sincero pro unoquoque.

### Android / telephonum

- **`pwa/`**: eadem pagina ut applicatio interretialis instalabilis (manifest + service worker). Pone plicam in quovis hospite HTTPS
  (e.g. YunoHost tuo) et utere Chrome → «Install app». Sine rete post primam visitationem operatur (pagina et lectio PDF; servitor modeli separatus est, et dictatio navigatri modelum suum ex interrete affert cum adhibetur).
- **`android/`**: parvum propositum WebView quod `tezaur.html` in APK includit. Nulla catena instrumentorum localis (toolchain) necessaria est:
  GitHub → Actions → *android-apk* → Run workflow → allata `Tezaur-apk` (subscriptione debug, instalabile). Vel aperi
  `android/` in Android Studio. **Nondum aedificatum nec exsecutum** (SDK in sandbox meo allatum esse non potest).
  Servitor modeli a telephono attingi debet (Ollama / Jan in computatro tuo, eadem Wi-Fi) cum CORS activato.

## Probationes quas nullum aliud instrumentum praebet (et eorum limites)

- **`audit`** schema tuum legit, omnia `[@key, p. 3]` stilo pandoc invenit, *illam paginam* *illius fontis* inspicit et sententias refert quas
  pagina non comprehendit (`unsupported`, `weak`), paginam probabiliorem (`wrong-page`), claves quae nulli documento congruunt, paginas ultra longitudinem documenti,
  longas assertiones sine citatione, et signa citationis quorum textus non est verbatim in fonte. Est probatio congruentiae terminorum: paraphrasis quae
  aliis verbis utitur humile punctum accipiet, et sententia quae verba recta cum sensu perverso repetit altum accipiet. Dicit tibi ubi librum aperias.
- **`audit --semantic`** (v0.3) modelum tuum localem interrogat, pro omni sententia citata, num locus idem dicat (SUPPORTS / PARTIAL / CONTRADICTS / UNRELATED).
  Paraphrasim rectam servare potest et negationem deprehendere quam congruentia verborum accipit; omne iudicium quod mutat in nota `[model]` notatur.
  Tam bonus est quam modelus quem exsequeris, et hic tantum contra vicarium scriptum probatus est (vide REVIEW.md).
- **`refs`** est rationarium: claves citatae quae nec in `.bib` nec in bibliotheca exstant, ingressus `.bib` et documenta indexata quae textus tuus numquam citat.
  `refs --online`, `lit` et `oai` (messis OAI-PMH ex URL repositorii quem das) sunt **sola** mandata quae interrete contingunt (OpenAlex, Crossref; `TEZAUR_MAILTO` pro piscina urbana eorum;
  `TEZAUR_OPENALEX` / `TEZAUR_CROSSREF` ut ad speculum dirigas). Numquam implicite exsequuntur et nuntium imprimunt antequam quidquam mittunt.
- **Tabulae et aequationes in PDF** (v0.4): `ingest` tabulam unam passagium Markdown conservat (titulo primo, capite repetito si dividenda est) et
  aequationes expositas scribit ut `[equation] $$ LaTeX $$ (eq. N)`; `tezaur tables FILE [--csv|--json|-o DIR]` et `tezaur equations FILE` eas exportant. Paginae duarum columnarum columna per columnam leguntur.
  Est **heuristica supra stratum textus poppler** (`pdftotext` requirit; sine eo ingest ad textum simplicem recurrit): columnae ex intervallis 2+ spatiorum recuperantur,
  itaque tabulae valde artae, cellae coniunctae/multilineae, tabulae quae imagines sunt, fractiones stipatae, matrices et indices inferiores/superiores (complanati: `pi ti`) non reconstruuntur. Modelum OCR ut Nougat vel MinerU non substituit.
- **`eval`** «quaestio bona videtur» in numeros de quaestionibus tuis vertit.
- Index quaestionis cellam BM25 iuxta fasciculum indicis servat (`<index>.bm25`, automatice reaedificatur cum bibliotheca mutatur): quaestio CLI super 6 M verba a ~4,5 s ad ~0,2 s descendit (iterum mensurata 2026-10-30 in 6 M verbis syntheticis, in hac sandbox; prima quaestio post ingest aedificationem cellae ~4,5 s solvit).
- **`coverage`** et **`novelty`** schema vel textum novum cum eo quod bibliotheca tua revera continet comparant.
- **Apochae (Receipts)** (`ask --receipt`): SHA-256 super quaestionem, modelum, responsum et omnem excerptum; `receipt` postea id verificat et illa excerpta adhuc immutata exstare
  in indice. Cum `TEZAUR_RECEIPT_KEY` posito etiam HMAC ferunt. Hoc est testimonium contra violationem (tamper evidence), non subscriptio identitatis, nec probatio responsum verum esse.
  `declare` apochas in simplicem declarationem usus AI (Romanice vel Anglice) vertit cum linea quam ipse confirmare debes.
- **Libelli (Notebooks)**: `%load_ext tezaur_client.magics` in Jupyter dat `%tezaur_ask`, `%%tezaur_audit`, `%%tezaur_coverage`; `python -m tezaur_client.notebook thesis.ipynb` prosam libelli recognoscit.

Vide [COMPETITION.md](COMPETITION.md) ut cum instrumentis hodiernis comparetur, et [REVIEW.md](REVIEW.md) pro recensione mensurata, non adulatoria, de eo quod probatum est et non probatum est (numeri accurationis audit, magnitudo, inventa securitatis).

## Limites sinceri

- **Non est scriptor thesis.** Ex fontibus tuis schema facit; argumentum, structuram et verificationem tu possides.
- Probatio citationum mechanica est: numeros excerptorum non exstantes et paragraphos longas non citatas deprehendit,
  sed dicere non potest num locus citatus sententiam vere sustineat. **Aperi paginam.**
- `summarize` referentias paginarum per plures vocationes modeli portat; TEZAUR probat eas in documento exstare,
  non unamquamque sententiae rectae adnexam esse. Per specimina proba.
- `gaps` tantum excerpta recuperata videt: refert quid illi loci apertum relinquant, non omnia quae desunt.
- Modeli parvi laxe paraphrasim faciunt. Modeli maiores (et cursus tardiores) notabiliter fideliores sunt.
- PDF scansa OCR primum requirunt (e.g. `ocrmypdf`); referuntur ut «sine strato textus».
- EPUB/DOCX numeros paginarum non habent, itaque citationes eorum paginam non ferunt. Capita EPUB secundum ordinem (spine) ipsius libri leguntur.
- Fragmenta sunt fenestrae ~200 verborum (40 superpositionis) ad fines sententiarum sectae, capitum non conscia. Tabulae et aequationes in PDF tantum heuristice recuperantur (vide supra).
- Qualitas recuperationis est limes superior: si `search` locum rectum non profert, `ask` eo uti non potest.

- **Flashcards** schedam tantum servant si responsum eius excerptum quod exstat citat; reliquae omittuntur et numerantur.
  `.tsv` lineas capitis `#separator:tab` / `#html:false` et duas columnas (frons, tergum + fons) habet; importationem in Anki ipso
  probare non potui.
- **Genera schematis (Draft kinds)** mandatum scribendi mutant, non regulas: omne genus adhuc excerpta citat, et `introduction`
  proposita tua propria ut locum tenentem `[AUTHOR: …]` relinquit pro eo quod ea fingeret.

## Unde ideae venerunt

Perscrutata: AnythingLLM, GPT4All LocalDocs, Kotaemon, Khoj, NotebookLM, PrivateGPT, adiutores in Zotero fundati, et
(nunc derelicta) distributio Linux UberStudent pro discipulis. Ex UberStudent: tabula optionum secundum artem academicam ordinata
(read / research / write / study — dispositio `/help`), auxilia studendi circa Anki, exemplaria pro opere academico
(`draft --kind`), et ductus primi cursus (`doctor`, monitum «gradus proximus»). UberStudent etiam vivus ex clavi USB currebat,
cui rei dispositio portabilis servit.

## CI

- `.github/workflows/ci.yml` — in omni push/PR: aedificatio, `cargo test`, aedificatio omnium additorum et exsecutio totius seriei integrationis (`variants/tests/run-all.sh`, cum poppler et pdflatex instalatis ut probationes PDF currant); etiam in Windows et macOS aedificat et probat.
- `.github/workflows/release.yml` — manu vel in tag `v*`: CLI (3 OS), .deb, .rpm, Electron, Tauri, instalator Windows, extensiones, Obsidian/VS Code/Office, Capacitor APK, et omne additum/integratio (`variants/build-plugins.sh`); in tag, opus finale omnia artefacta et `SHA256SUMS.txt` ad editionem GitHub adnectit.
- `portable.yml`, `android.yml`, `docker.yml`, `pages.yml` — plica Windows PortableApps, Android, imago Docker, PWA in GitHub Pages.

**Nullum horum workflow in GitHub adhuc cucurrit** (tantum gradus eorum localiter in Linux exerciti sunt); exspecta viam vel fasciculum deficientem in primo cursu corrigendum esse, praesertim pro Windows, macOS, Electron, Tauri, iOS et Android.

## De industria non aedificatum

- **Responsa modeli in bibliothecam ut fontes reservare**: responsum proximum tunc textum modeli prius ipsum
  ut testimonium citare posset. Schemata cum `-o` serva, et ea tantum ingere si hoc accipis.
- **Servitia immersionum / reordinationis in nube**: contra rationem instrumenti localis. Reordinator localis (reranker) possibilis est
  additio futura.

## Probationes

`cargo test` (61 probationes, inclusis vectoribus SHA-256/HMAC et logica audit/receipt) et `variants/tests/run-all.sh` — tokenizator/diacritica, BM25, fusio graduum, filtrum documentorum, sectio, lectio DOCX/EPUB, analysis
et congruentia BibTeX, analysis citationum et rescriptio paginarum, analysis REPL, dispositio portabilis, et cliens modeli
pro ambobus protocollis (Ollama NDJSON, OpenAI SSE) contra servitores simulatos in processu.

## Licentia

MIT © 2026 Alexio (https://trom.tf) — vide [LICENSE](LICENSE).

## Mensura recognitionis citationum et probatio referentiarum

`python3 variants/tests/audit_bench.py target/release/tezaur --check` `audit` mechanicum mensurat in 24 locis fictis x 7 generibus assertionum = 168 probationes (verbatim, paraphrasis, numerus aliter scriptus, numerus vel verbum mutatum, negatio, fons erroneus, nihil ad rem). **Syntheticum est et ex exemplaribus aedificatum**: ostendit quid probatio lexicalis videre possit et non possit, non accurationem in thesibus veris. Cursus novissimus:

| Genus assertionis | Exspectatum | Rectum | Ratio |
|---|---|---|---|
| verbatim | accipiendum | 24/24 | 100 % |
| paraphrase | ad hominem missum (non aestimatum) | 24/24 | 100 % |
| figure-form | accipiendum | 22/24 | 92 % |
| figure-swap | notandum | 19/19 | 100 % |
| negation | notandum | 1/24 | 4 % |
| wrong-source | notandum | 24/24 | 100 % |
| unrelated | notandum | 24/24 | 100 % |
| word-swap | notandum | 2/5 | 40 % |

Summa: recall notationis-cum-debet 73 % (70/96); praecisio 97 % (70/72); falsa signa in assertionibus rectis 2/48.

Lectio: fontes erronei, sententiae nihil ad rem et numeri mutati deprehenduntur; negationes et verba singula permutata **non** deprehenduntur (utere `audit --semantic` cum modelo locali, cuius qualitas cum modelo vero non probata est); paraphrases consilio ad hominem mittuntur.

`tezaur audit draft.md --online [--fail]` insuper probat unamquamque referentiam citatam exstare nec esse retractatam (OpenAlex/Crossref). Sponte eligitur, quod mittit in stderr imprimit, et tantum DOI/titulum ingressuum `.bib` citatorum mittit. Contra servitia simulata probatum; servitia vera ex sandbox evolutionis attingi non potuerunt.

## Usus retis et instrumenta externa

pdf.js 3.11.174 (Apache-2.0) localiter in PWA inclusum est (`pwa/vendor/pdfjs`, a service worker eius cella repositum), in extensione navigatri (`variants/build-extension.sh` id copiat et `build-web.py --local-pdfjs` paginam ad id dirigit) et in varianti YunoHost; `tezaur.html` in uno fasciculo, et alia involucra cum `build-web.py` aedificata, id ex jsDelivr cum hash Subresource Integrity onerant (PDF worker integritate non probatur). transformers.js (jsDelivr, importatio dynamica, SRI fieri non potest) et modelus Whisper tiny (Hugging Face) adhuc ex interrete afferuntur; bots nuntios per servitia tertiarum partium transmittunt. «Locale» igitur ad documenta tua et indicem quaestionis pertinet, non ad omnem variantem omni tempore. Functiones PDF et OCR `pdftotext`, `pdftoppm` et `tesseract` instalata requirunt. Modeli commendati (`llama3.1:8b`, `bge-m3`) non includuntur et licentias suas ferunt (Llama 3.1 licentiam communitatis propriam cum restrictionibus usus habet). Origo: `docs/clean-room/PROVENANCE.md`.

## Auxilium

Sine mercatura (trade-free): sine vestigiis, sine publicitate. Si tibi utile est, auctorem sustinere potes: https://buymeacoffee.com/echo.of.the.strings

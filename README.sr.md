# TEZAUR

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · **Српски** · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

Верзија: 0.6.0 · Последње ажурирање: 2026-11-22

Локални истраживачки помоћник за писање тезе, заснован на цитатима. Једна извршна датотека написана у Rust-у.
Ваше књиге и чланци остају на вашем рачунару: ништа се нигде не шаље осим ако не покренете једну од онлајн команди које се укључују по жељи (погледајте „Употреба мреже“).

```
PDF / EPUB / DOCX / txt ──► chunk (page-tagged) ──► index (BM25 + optional embeddings)
   question or section title ──► retrieve ──► local model writes ONLY from the excerpts, with [n] citations
                                             └─► post-check flags invented citations, builds the reference list
```

## Зашто претраживање уместо „обуке на књигама“

Лаптоп не може да дотренира модел на читавој библиотеци, а дотрениран модел би и даље измишљао
изворе. Претраживање пружа супротну гаранцију: свака тврдња упућује на одломак (датотека + страница) који можете
отворити и проверити, а модел је принуђен да каже шта библиотека *не* садржи.

## Инсталација из репозиторијума пакета (CI их гради и објављује при сваком push-у)

При сваком push-у ови репозиторијуми се поново граде на GitHub Pages-у и пре објављивања се инсталира из њих у чистим контејнерима (погледајте `.github/workflows/pages.yml`).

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
Потписивање: репозиторијуми се потписују GPG-ом тек када одржавалац дода тајну `GPG_PRIVATE_KEY` (погледајте `deploy/signing/README.md`); до тада нису потписани. Механизам се у CI-ју тестира једнократним кључем. Архиве издања и датотеке `.deb` садрже атестације о пореклу изградње Sigstore без кључева: `gh attestation verify FILE -R chiuta/TEZAUR`. F-Droid индекс се потписује једнократним кључем који се генерише при свакој изградњи, па ће Android тражити поновну инсталацију када се он промени.

## Видео упутства

13 кратких упутстава (веб-апликација, CLI, табеле/једначине у PDF-у, ревизија, MCP, серверски API, Mesh, инсталација) са титловима на енглеском, румунском, француском, италијанском, шпанском, португалском, немачком и мађарском генеришу се скриптом `scripts/tutorials/make.py` (погледајте `scripts/tutorials/README.md`). Сами видео-снимци налазе се у `assets/tutorials/` (један `.mp4` са 8 титлова који се могу бирати + по 8 `.vtt`) и репродукују се на страници за представљање, tezaur.chiuta.ro (веб-апликација која се може инсталирати налази се у `/app/`). Излаз терминала је стваран; модел у демонстрацијама је имитација, а преводи су непроверени машински преводи.

## Бекенди модела

TEZAUR-у је за одговоре потребан локални сервер модела (не и за `search`, `sources`, `ingest`).

| `--api`  | Сервер | Подразумевана адреса |
|----------|--------|----------------------|
| `ollama` | Ollama | `http://localhost:11434` |
| `jan`    | [Jan](https://jan.ai) — Settings → Local API Server → Start Server | `http://127.0.0.1:1337/v1` |
| `openai` | LM Studio, llama.cpp `llama-server`, vLLM… (наведите `--host`) | `http://127.0.0.1:8080/v1` |

```bash
tezaur --api jan models            # lists the model ids Jan serves; use one as --model
tezaur --api jan --model <id> ask "…"
```
Или ставите `api = jan` и `model = <id>` у `Data/settings/tezaur.conf` (преносива верзија) да заставице не би биле потребне.
Код Jan-а/LM Studio-а величина контекстног прозора је подешавање самог модела тамо, а не нешто што TEZAUR може да затражи.
Угњежђивања (`--embed-model`) раде само ако сервер нуди крајњу тачку за угњежђивања; ако не нуди, ingest чува
ваше документе и претрагу по кључним речима и то саопштава.

## Подешавање (пример са Ollama-ом)

```bash
cargo build --release                      # binary: target/release/tezaur
ollama pull llama3.1:8b                    # generation; bigger model = better and slower
ollama pull bge-m3                         # optional: multilingual embeddings (Romanian/English/French)
tezaur ingest ~/thesis/library --embed-model bge-m3
```

Улазни формати: **pdf, docx, epub, txt, md, html, tex**. Поновно покретање `ingest` обрађује само нове или измењене датотеке;
након надоградње TEZAUR-а једном покрените `ingest --force` да бисте све поново прочитали новим дељењем на одломке и новим читачима.
Одломци се по могућности секу на границама реченица; EPUB-ови се читају редоследом читања саме књиге.

## Команде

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

- `--only smith` (у интерактивном режиму: `/only smith`) ограничава све на документе чији се наслов, путања или
  цитат поклапају — извори једног поглавља у датом тренутку, као радни простор.
- **BibTeX**: ставите извоз из Zotero-а / Better BibTeX-а у формату `.bib` поред индекса (у преносивој верзији: било где у `Data/`).
  Датотека се упарује по кључу цитирања = називу датотеке или по пољу `file` уноса. Цитати тада гласе
  „Smith & Doe (2019), p. 3“, а листа литературе садржи потпуне податке. Поновно индексирање није потребно.
- **Упозорење о слабом поклапању**: у режиму само по кључним речима TEZAUR упозорава када најбољи одломак покрива мање од 40 %
  речи упита, уместо да допусти моделу да импровизује ни из чега.

Подешавања (заставице / променљиве окружења / `tezaur.conf`): `--api/TEZAUR_API`, `--host/TEZAUR_HOST` (за Ollama и `OLLAMA_HOST`),
`--api-key/TEZAUR_API_KEY`, `--model/TEZAUR_MODEL`, `--embed-model/TEZAUR_EMBED_MODEL`,
`--num-ctx/TEZAUR_NUM_CTX` (Ollama), `--index/TEZAUR_INDEX`, `--only`, `--bib`.

Библиографски улаз и упити (све ван мреже осим ако је другачије наведено):

- **Формати**: поред `.bib`, учитавају се и датотеке са наставцима `.ris` и `.csl.json` у фасцикли библиографије
  (`--bib file.json` изричито учитава било коју датотеку CSL JSON). Типови извора се мапирају кроз CSL JSON;
  читају се BibTeX `@string`, надовезивање помоћу `#` и наслеђивање помоћу `crossref`. DOI-јеви, ISBN-ови, ISSN-ови и ORCID iD-ови
  се издвајају, а њихове контролне цифре проверавају; `--unify-duplicates` омогућава да унос са истим DOI-јем/ISBN-ом
  одговара на кључеве цитирања један другог.
- **Фразе и близина** (по жељи): са `--phrases` (или `TEZAUR_PHRASES=1`), `"exact phrase"` у `search`, `ask` и
  API-ју поклапа речи тим редом, а `"a b"~5` у размаку од највише 5 речи; одломци без фразе
  се одбацују, а погрешно написан `~k` зауставља упит са грешком. Без заставице наводници су обични
  знаци интерпункције, као и раније, па упити на природном језику са наводницима задржавају делимична поклапања.
  Поклапање не зависи од акцената, великих и малих слова ни од Unicode облика (BM25 кеш се једном поново гради након надоградње).
- **Локатори** у `audit`: `[@key, p. 3]`, `pp. 3-5`, `p. 12 ff.`, римски бројеви, ознаке `ch.`/`sec.`; опсег
  се проверава према свакој страници коју именује (`page-out-of-range`, `bad-range`).
- **EPUB**: одштампани бројеви страница (page-list / `epub:type="pagebreak"`) користе се као бројеви страница када их књига има.
- **Признанице**: `ask --receipt` записује `tezaur-receipt/1`, као и раније. Поставите `TEZAUR_RECEIPT_FORMAT=2` да бисте уместо тога писали
  `tezaur-receipt/2` (подједнако у CLI-ју, HTTP API-ју и MCP-у): сажетак и необавезни HMAC (`TEZAUR_RECEIPT_KEY`)
  тада се рачунају над канонским обликом RFC 8785, па преформатирање датотеке нема значаја. Документи се именују по SHA-256
  (бележи се при ингестији у нову датотеку `<index>.sha256` поред индекса; сама датотека индекса је бајт по бајт идентична
  ранијој, а пратећа датотека се пише само када се пише индекс, никад командама само за читање). Документи који су већ
  у индексу изграђеном без ње означавају се као „weak identity“ („слаб идентитет“) све док се поново не ингестују са `--force`; обичан `ingest` непромењених
  датотека је не додаје. `PUT`/`GET /api/index` копирају само датотеку индекса, па синхронизована копија нема SHA-256 идентитете.
  Обе верзије признаница се проверавају, без обзира на то који је формат тренутно изабран.
- **Љубазност према Crossref-у** (`refs --online`, `lit`): `--mailto you@example.org` (или `TEZAUR_MAILTO`) ставља вашу адресу
  у User-Agent за Crossref-ов „љубазни пул“; захтеви поштују серверска заглавља о ограничењу учесталости, повлаче се при 429, заустављају при 403,
  а одговори се кешира на диску (30 дана за погодке, 1 дан за промашаје); `--refresh-online` заобилази кеш.

## Ланац извора (FFF омотнице, ван мреже)

TEZAUR је други корак у ланцу који скенирани документ без мреже претвара у референцу која се може цитирати:
`legatorocr scan.png --ocr --author "Name, Given" --fff-year 1999 --fff-out doc.fff.json` -> `tezaur ingest --fff-in doc.fff.json` -> `tezaur bib --fff-out bib.fff.json` -> `veriga --fff-in bib.fff.json --fff-out checked.fff.json` -> AcademiSearch (Library -> Receive).

- `ingest --fff-in FILE` (може се понављати) прихвата омотницу типа `document/ocr` (текст по страницама, аутор, година, SHA-256 скена), `text/plain` или `text/markdown`. Омотница се копира у `fff-inbox/` поред индекса, поред индекса се записује BibTeX унос `fff-<key>.bib` (аутор, година, наслов, `note = sha256:…`), а странице се индексирају, па цитати `[@key, p. N]` раде и `tezaur audit` може да их провери. Обичне датотеке `.fff.json` у фасцикли прослеђеној `ingest`-у такође се индексирају.
- `bib --fff-out FILE` (или `--to fff`) записује библиографију као омотницу `citation/csl`, за VERIGA или AcademiSearch.
- Ограничења: OCR грешке у тексту индексирају се какве јесу; аутор/година уноса су оно што је претходном кораку дато, не проверавају се; формат омотнице је `docs/FFF-ENVELOPE.md` у github.com/chiuta/chiuta.github.io.

## Преносива верзија (формат PortableApps.com)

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

Покретање `tezaur.exe` без команде отвара интерактивни режим. Документи унутар `Data/` чувају се по
релативној путањи, па се фасцикла може преносити између дискова и рачунара. Ништа се не уписује у регистар,
`%APPDATA%` нити кориснички профил. Ако уместо Ollama-е користите Jan, Jan чува сопствену фасциклу са подацима (може се
преместити у Jan-овим подешавањима); преносива је само страна TEZAUR-а.

## Верзија у једној HTML датотеци

`tezaur.html` је иста идеја у једној датотеци ван мреже: отворите је у прегледачу, додајте своје датотеке, упутите је на Ollama / Jan /
LM Studio. BM25 претрага (без угњежђивања), ask / compare / gaps / summarize / outline / draft / flashcards, BibTeX,
провера цитата, извоз за Anki. Индекс живи у прегледачу (IndexedDB). За PDF-ове је потребан pdf.js, који се једном преузима са CDN-а.
Сервер модела мора да дозвољава приступ из прегледача (CORS): за Ollama `OLLAMA_ORIGINS=*`, за Jan → Local API Server → CORS.

### Остали начини покретања

Погледајте `variants/README.md`: MCP сервер, проширење за прегледач (Chrome/Firefox), десктоп апликације у Electron-у и Tauri-ју, `.deb`, Docker,
YunoHost, додатке за DokuWiki / WordPress / MediaWiki / Vim / Neovim / Emacs / Sublime / Notepad++ / Obsidian / VS Code / Joplin / Logseq /
Zotero / LibreOffice / Google Docs / Calibre, ботове за Slack / Discord / WhatsApp / Telegram / Matrix / е-пошту, клијенте PyPI + npm, рецепте за systemd / Helm /
Raspberry Pi / Termux / NixOS и **Mesh** (директна размена међу истраживачима, `variants/MESH.md`) — са искреним стањем за сваки од њих.

### Android / телефон

- **`pwa/`**: иста страница као веб-апликација која се може инсталирати (манифест + service worker). Ставите фасциклу на било који HTTPS хост
  (нпр. свој YunoHost) и користите Chrome → „Install app“. Ради ван мреже након прве посете (страница и читање PDF-ова; сервер модела је засебан, а диктирање у прегледачу при употреби преузима свој модел са интернета).
- **`android/`**: мали WebView пројекат који пакује `tezaur.html` у APK. Локални алати за изградњу нису потребни:
  GitHub → Actions → *android-apk* → Run workflow → преузмите `Tezaur-apk` (потписан кључем за отклањање грешака, може се инсталирати). Или отворите
  `android/` у Android Studio-ју. **Још није изграђен ни покренут** (SDK се не може преузети у мом пешчанику).
  Сервер модела мора бити доступан са телефона (Ollama / Jan на вашем рачунару, иста Wi-Fi мрежа) уз укључен CORS.

## Провере које не пружа ниједан други алат (и њихова ограничења)

- **`audit`** чита ваш нацрт, налази сваки `[@key, p. 3]` у pandoc стилу, тражи *ту страницу* *тог извора* и пријављује реченице које
  страница не покрива (`unsupported`, `weak`), вероватнију страницу (`wrong-page`), кључеве који не одговарају ниједном документу, странице изван дужине документа,
  дуге изјаве без цитата и наводнике чији текст није дословно у извору. То је тест преклапања термина: парафраза која
  користи друге речи добиће ниску оцену, а реченица која понавља праве речи са погрешним значењем добиће високу. Он вам каже где да отворите књигу.
- **`audit --semantic`** (v0.3) пита ваш локални модел, за сваку цитирану реченицу, да ли одломак каже исто (SUPPORTS / PARTIAL / CONTRADICTS / UNRELATED).
  Може да спасе исправну парафразу и ухвати негацију коју преклапање речи прихвата; сваки вердикт који измени означен је са `[model]` у напомени.
  Добар је тек колико и модел који покрећете, а овде је тестиран само на унапред написаној замени (погледајте REVIEW.md).
- **`refs`** је рачуноводство: цитирани кључеви којих нема ни у `.bib` ни у библиотеци, уноси `.bib` и индексирани документи које ваш текст никад не цитира.
  `refs --online`, `lit` и `oai` (OAI-PMH прикупљање са URL-а репозиторијума који наведете) су **једине** команде које контактирају интернет (OpenAlex, Crossref; `TEZAUR_MAILTO` за њихов „љубазни пул“;
  `TEZAUR_OPENALEX` / `TEZAUR_CROSSREF` да упутите на огледало). Никад се не покрећу имплицитно и пре слања било чега исписују обавештење.
- **Табеле и једначине у PDF-овима** (v0.4): `ingest` држи табелу на окупу као један Markdown одломак (прво натпис, заглавље се понавља ако табела мора да се подели) и записује
  истакнуте једначине као `[equation] $$ LaTeX $$ (eq. N)`; `tezaur tables FILE [--csv|--json|-o DIR]` и `tezaur equations FILE` их извозе. Странице са две колоне читају се колону по колону.
  То је **хеуристика над текстуалним слојем poppler-а** (потребан је `pdftotext`; без њега ingest прелази на обичан текст): колоне се рекреирају из размака од 2 или више празнина,
  па врло збијене табеле, спојене/вишередне ћелије, табеле које су слике, сложени разломци, матрице и индекси/експоненти (спљошти се: `pi ti`) нису реконструисани. Не замењује OCR модел као што су Nougat или MinerU.
- **`eval`** претвара „претрага изгледа добро“ у бројеве на вашим сопственим питањима.
- Индекс претраге држи BM25 кеш поред датотеке индекса (`<index>.bm25`, аутоматски се поново гради када се библиотека промени): CLI претрага над 6 M речи убрзана је са ~4,5 s на ~0,2 s (поново измерено 2026-10-30 на 6 M синтетичких речи, у овом пешчанику; прва претрага након ingest-а плаћа ~4,5 s изградње кеша).
- **`coverage`** и **`novelty`** упоређују план или нови текст са оним што ваша библиотека заиста садржи.
- **Признанице** (`ask --receipt`): SHA-256 над питањем, моделом, одговором и сваким одломком; `receipt` касније проверава њега и да ти одломци у индексу и даље постоје непромењени.
  Када је постављен `TEZAUR_RECEIPT_KEY`, носе и HMAC. То је доказ о неовлашћеној измени, а не потпис идентитета, нити доказ да је одговор тачан.
  `declare` претвара признанице у једноставну изјаву о употреби вештачке интелигенције (на румунском или енглеском) са редом који морате сами да потврдите.
- **Бележнице**: `%load_ext tezaur_client.magics` у Jupyter-у даје `%tezaur_ask`, `%%tezaur_audit`, `%%tezaur_coverage`; `python -m tezaur_client.notebook thesis.ipynb` проверава текст бележнице.

Погледајте [COMPETITION.md](COMPETITION.md) за поређење са данашњим алатима и [REVIEW.md](REVIEW.md) за измерену, нелицемерну оцену онога што јесте и што није доказано (бројеви тачности ревизије, размера, безбедносни налази).

## Искрена ограничења

- **Није писац тезе.** Он саставља нацрте из ваших извора; аргументација, структура и провера остају ваше.
- Провера цитата је механичка: хвата непостојеће бројеве одломака и дуге пасусе без цитата,
  али не може да утврди да ли цитирани одломак заиста поткрепљује реченицу. **Отворите страницу.**
- `summarize` преноси референце на странице кроз неколико позива модела; TEZAUR проверава да оне постоје у документу,
  а не да је свака везана за праву реченицу. Проверавајте насумично.
- `gaps` види само преузете одломке: пријављује шта ти одломци остављају отвореним, а не све што недостаје.
- Мали модели парафразирају нетачно. Већи модели (и спорија извршавања) приметно су вернији.
- Скенирани PDF-ови прво захтевају OCR (нпр. `ocrmypdf`); за њих се пријављује „no text layer“.
- EPUB/DOCX немају бројеве страница, па њихови цитати не носе страницу. Поглавља EPUB-а читају се редоследом spine-а саме књиге.
- Одломци су прозори од ~200 речи (40 преклапања) резани на крајевима реченица, без обзира на поглавља. Табеле и једначине у PDF-овима рекреирају се само хеуристички (погледајте горе).
- Квалитет претраге је плафон: ако `search` не изнесе прави одломак, `ask` не може да га употреби.

- **Картице** задржавају картицу само ако њен одговор цитира одломак који постоји; остале се одбацују и броје.
  `.tsv` има заглавне редове `#separator:tab` / `#html:false` и две колоне (предња страна, наличје + извор); нисам могао
  да тестирам увоз у сам Anki.
- **Врсте нацрта** мењају задатак писања, а не правила: свака врста и даље цитира одломке, а `introduction`
  оставља ваше сопствене циљеве као чувар места `[AUTHOR: …]` уместо да их измишља.

## Одакле су дошле идеје

Прегледани су: AnythingLLM, GPT4All LocalDocs, Kotaemon, Khoj, NotebookLM, PrivateGPT, помоћници засновани на Zotero-у и
(сада напуштена) Linux дистрибуција за студенте UberStudent. Од UberStudent-а: мени организован по академским вештинама
(читај / истражуј / пиши / учи — распоред `/help`), помагала за учење заснована на Anki-ју, шаблони за академске радове
(`draft --kind`) и водич за прво покретање (`doctor`, наговештај „следећи корак“). UberStudent се такође покретао непосредно са USB меморије,
чему служи преносиви распоред.

## CI

- `.github/workflows/ci.yml` — при сваком push-у/PR-у: изградња, `cargo test`, изградња свих додатака и покретање читавог интеграционог скупа (`variants/tests/run-all.sh`, са инсталираним poppler-ом и pdflatex-ом да би се PDF тестови извршили); такође гради и тестира на Windows-у и macOS-у.
- `.github/workflows/release.yml` — ручно или на ознаку `v*`: CLI (3 ОС), .deb, .rpm, Electron, Tauri, Windows инсталер, проширења, Obsidian/VS Code/Office, Capacitor APK и сваки додатак/интеграција (`variants/build-plugins.sh`); на ознаку, завршни посао прикачињује све артефакте и `SHA256SUMS.txt` на GitHub издање.
- `portable.yml`, `android.yml`, `docker.yml`, `pages.yml` — Windows PortableApps фасцикла, Android, Docker слика, PWA на GitHub Pages-у.

**Ниједан од ових радних токова још није покренут на GitHub-у** (само су њихови кораци испробани локално на Linux-у); очекујте да ћете при првом покретању морати да поправите путању или недостајући пакет, посебно за Windows, macOS, Electron, Tauri, iOS и Android.

## Намерно није направљено

- **Чување одговора модела назад у библиотеку као извора**: следећи одговор би тада могао да цитира
  сопствени ранији текст модела као да је доказ. Чувајте нацрте са `-o` и ингестирајте их само ако прихватате то.
- **Облачне услуге угњежђивања / поновног рангирања**: противно сврси локалног алата. Локални поновни рангер је могући
  будући додатак.

## Тестови

`cargo test` (61 тест, укључујући SHA-256/HMAC векторе и логику audit/receipt) и `variants/tests/run-all.sh` — токенизатор/дијакритици, BM25, спајање рангова, филтер докумената, дељење на одломке, читање DOCX/EPUB, парсирање и поклапање
BibTeX-а, парсирање цитата и преписивање страница, парсирање REPL-а, преносиви распоред и клијент модела
за оба протокола (Ollama NDJSON, OpenAI SSE) према лажним серверима унутар процеса.

## Лиценца

MIT © 2026 Alexio (https://trom.tf) — погледајте [LICENSE](LICENSE).

## Мерило ревизије цитата и провера референци

`python3 variants/tests/audit_bench.py target/release/tezaur --check` мери механички `audit` на 24 измишљена одломка x 7 врста тврдњи = 168 провера (дословно, парафраза, број написан другачије, промењен број или реч, погрешан извор, неповезано). **Синтетички је и направљен по шаблону**: показује шта лексичка провера може и не може да види, а не тачност на стварним тезама. Последње покретање:

| Врста тврдње | Очекује се | Тачно | Стопа |
|---|---|---|---|
| verbatim | треба да буде прихваћено | 24/24 | 100 % |
| paraphrase | прослеђује се човеку (не оцењује се) | 24/24 | 100 % |
| figure-form | треба да буде прихваћено | 22/24 | 92 % |
| figure-swap | треба да буде означено | 19/19 | 100 % |
| negation | треба да буде означено | 1/24 | 4 % |
| wrong-source | треба да буде означено | 24/24 | 100 % |
| unrelated | треба да буде означено | 24/24 | 100 % |
| word-swap | треба да буде означено | 2/5 | 40 % |

Укупно: одзив означавања онога што треба да буде означено 73 % (70/96); прецизност 97 % (70/72); лажни аларми на исправним тврдњама 2/48.

Како читати: погрешни извори, неповезане реченице и промењени бројеви се хватају; негације и појединачне замењене речи **не** (користите `audit --semantic` са локалним моделом, чији квалитет са стварним моделом није тестиран); парафразе се по дизајну прослеђују човеку.

`tezaur audit draft.md --online [--fail]` додатно проверава да ли свака цитирана референца постоји и није повучена (OpenAlex/Crossref). Укључује се по жељи, на stderr исписује шта шаље и шаље само DOI/наслов цитираних уноса `.bib`. Тестирано према лажним услугама; праве услуге нису биле доступне из развојног пешчаника.

## Употреба мреже и спољни алати

pdf.js 3.11.174 (Apache-2.0) је локално укључен у PWA (`pwa/vendor/pdfjs`, кешира га његов service worker), у проширење за прегледач (`variants/build-extension.sh` га копира, а `build-web.py --local-pdfjs` усмерава страницу на њега) и у YunoHost варијанту; појединачна датотека `tezaur.html` и остали омотачи грађени помоћу `build-web.py` учитавају га са jsDelivr-а са Subresource Integrity хешом (PDF worker се не проверава на интегритет). transformers.js (jsDelivr, динамички увоз, SRI није могућ) и модел Whisper tiny (Hugging Face) и даље се преузимају са интернета; ботови прослеђују поруке преко услуга трећих страна. „Локално“ се зато односи на ваше документе и индекс претраге, а не на све варијанте у сваком тренутку. За PDF и OCR функције потребни су инсталирани `pdftotext`, `pdftoppm` и `tesseract`. Препоручени модели (`llama3.1:8b`, `bge-m3`) нису укључени и имају сопствене лиценце (Llama 3.1 има сопствену лиценцу заједнице са ограничењима употребе). Порекло: `docs/clean-room/PROVENANCE.md`.

## Подршка

Без трговине: без праћења, без реклама. Ако вам је од користи, можете подржати аутора: https://buymeacoffee.com/echo.of.the.strings

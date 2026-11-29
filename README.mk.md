# TEZAUR

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · **Македонски** · [Esperanto](README.eo.md) · [Latina](README.la.md)

Верзија: 0.6.0 · Последно ажурирање: 2026-11-22

Локален истражувачки асистент за пишување теза, втемелен на цитати. Една Rust извршна датотека.
Вашите книги и статии остануваат на вашиот компјутер: ништо не се испраќа никаде освен ако не извршите една од опционалните команди што работат на интернет (видете „Користење на мрежа“).

```
PDF / EPUB / DOCX / txt ──► chunk (page-tagged) ──► index (BM25 + optional embeddings)
   question or section title ──► retrieve ──► local model writes ONLY from the excerpts, with [n] citations
                                             └─► post-check flags invented citations, builds the reference list
```

## Зошто пребарување наместо „тренирање на книгите“

Лаптоп не може да го дотренира (fine-tune) моделот врз библиотека, а дотрениран модел сепак би
измислувал извори. Пребарувањето дава спротивна гаранција: секое тврдење упатува на пасус (датотека + страница) што
можете да го отворите и проверите, а моделот е принуден да каже што библиотеката *не* содржи.

## Инсталирање од пакетните складишта (градени и објавувани од CI при секој push)

При секој push овие складишта се градат одново на GitHub Pages и се инсталираат од нив во чисти контејнери пред објавувањето (видете `.github/workflows/pages.yml`).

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
Потпишување: складиштата се потпишуваат со GPG дури откако одржувачот ќе ја додаде тајната `GPG_PRIVATE_KEY` (видете `deploy/signing/README.md`); дотогаш се непотпишани. Механизмот се тестира во CI со еднократен клуч. Архивите за издание и датотеките `.deb` носат Sigstore потврди за потеклото на градбата без клуч (keyless): `gh attestation verify FILE -R chiuta/TEZAUR`. Индексот на F-Droid се потпишува со еднократен клуч генериран при секоја градба, па Android ќе побара повторна инсталација кога тој ќе се промени.

## Видео упатства

13 кратки упатства (веб-апликација, CLI, PDF табели/равенки, ревизија, MCP, серверски API, Mesh, инсталација) со преводи на англиски, романски, француски, италијански, шпански, португалски, германски и унгарски се генерираат со `scripts/tutorials/make.py` (видете `scripts/tutorials/README.md`). Самите видеа се во `assets/tutorials/` (по една `.mp4` со 8 избирливи патеки за преводи + по 8 `.vtt`) и се пуштаат на страницата за претставување, tezaur.chiuta.ro (веб-апликацијата што може да се инсталира е под `/app/`). Излезот од терминалот е вистински; моделот во демонстрациите е лажен (mock), а преводите се непрегледани машински преводи.

## Бекенди за модели

TEZAUR бара локален сервер за модел за одговорите (не и за `search`, `sources`, `ingest`).

| `--api`  | Сервер | Стандардна адреса |
|----------|--------|-----------------|
| `ollama` | Ollama | `http://localhost:11434` |
| `jan`    | [Jan](https://jan.ai) — Settings → Local API Server → Start Server | `http://127.0.0.1:1337/v1` |
| `openai` | LM Studio, llama.cpp `llama-server`, vLLM… (задајте `--host`) | `http://127.0.0.1:8080/v1` |

```bash
tezaur --api jan models            # lists the model ids Jan serves; use one as --model
tezaur --api jan --model <id> ask "…"
```
Или ставете `api = jan` и `model = <id>` во `Data/settings/tezaur.conf` (преносливо) за да не ви требаат знамиња (flags).
Кај Jan/LM Studio контекстниот прозорец е поставка на моделот таму, а не нешто што TEZAUR може да го побара.
Вградувањата (embeddings, `--embed-model`) работат само ако серверот нуди крајна точка за вградувања; ако не, ingest ги задржува
вашите документи и пребарувањето по клучни зборови, и го кажува тоа.

## Поставување (пример со Ollama)

```bash
cargo build --release                      # binary: target/release/tezaur
ollama pull llama3.1:8b                    # generation; bigger model = better and slower
ollama pull bge-m3                         # optional: multilingual embeddings (Romanian/English/French)
tezaur ingest ~/thesis/library --embed-model bge-m3
```

Влезови: **pdf, docx, epub, txt, md, html, tex**. Повторното извршување на `ingest` ги обработува само новите или изменетите датотеки;
по надградба на TEZAUR, извршете `ingest --force` еднаш за сѐ да се прочита одново со поновото сечење на пасуси и читачите.
Пасусите се сечат на граници на реченици кога е можно; EPUB-овите се читаат по редоследот на самата книга.

## Команди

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

- `--only smith` (интерактивно: `/only smith`) ги ограничува сите операции на документи чиј наслов, патека или
  цитат се совпаѓа — извори на едно по едно поглавје, како работен простор.
- **BibTeX**: ставете извоз од Zotero / Better BibTeX `.bib` покрај индексот (преносливо: каде било во `Data/`).
  Датотеката се совпаѓа по клуч на цитат = име на датотека, или по полето `file` на записот. Цитатите потоа гласат
  „Smith & Doe (2019), p. 3“, а списокот на референци носи целосни податоци. Не е потребно повторно индексирање.
- **Предупредување за слабо совпаѓање**: во режим само со клучни зборови TEZAUR предупредува кога најдобриот пасус покрива под 40% од
  термините на барањето, наместо да дозволи моделот да импровизира околу ништо.

Поставки (знамиња / env / `tezaur.conf`): `--api/TEZAUR_API`, `--host/TEZAUR_HOST` (за Ollama и `OLLAMA_HOST`),
`--api-key/TEZAUR_API_KEY`, `--model/TEZAUR_MODEL`, `--embed-model/TEZAUR_EMBED_MODEL`,
`--num-ctx/TEZAUR_NUM_CTX` (Ollama), `--index/TEZAUR_INDEX`, `--only`, `--bib`.

Внесување библиографија и барања (сѐ офлајн освен ако не е наведено поинаку):

- **Формати**: покрај `.bib`, се вчитуваат и датотеки што завршуваат на `.ris` и `.csl.json` во папката со библиографија
  (`--bib file.json` вчитува која било CSL JSON датотека изрично). Типовите на референци се мапираат преку CSL JSON;
  се читаат BibTeX `@string`, спојување со `#` и наследување преку `crossref`. DOI, ISBN, ISSN и ORCID iD
  се извлекуваат и им се проверуваат контролните цифри; `--unify-duplicates` дозволува записи со ист DOI/ISBN
  да одговараат на клучевите на цитат еден на друг.
- **Фрази и блискост** (опционално): со `--phrases` (или `TEZAUR_PHRASES=1`), `"exact phrase"` во `search`, `ask` и
  API-то ги совпаѓа зборовите по редослед, а `"a b"~5` во рамки од 5 збора еден од друг; пасусите без фразата се
  отфрлаат, а неисправно `~k` го запира барањето со грешка. Без знамето наводниците се обична
  интерпункција, точно како досега, така што прашањата на природен јазик што содржат наводници ги задржуваат делумните совпаѓања.
  Совпаѓањето е нечувствително на акценти, големина на букви и Unicode-форма (BM25 кешот се обновува еднаш по надградбата).
- **Локатори** во `audit`: `[@key, p. 3]`, `pp. 3-5`, `p. 12 ff.`, римски броеви, ознаки `ch.`/`sec.`; опсегот
  се проверува спрема секоја страница што ја именува (`page-out-of-range`, `bad-range`).
- **EPUB**: отпечатените броеви на страници (page-list / `epub:type="pagebreak"`) се користат како броеви на страници кога книгата ги има.
- **Потврди (Receipts)**: `ask --receipt` запишува `tezaur-receipt/1`, како и порано. Поставете `TEZAUR_RECEIPT_FORMAT=2` за да запишува
  `tezaur-receipt/2` наместо тоа (CLI, HTTP API и MCP подеднакво): сумарот (digest) и опционалниот HMAC (`TEZAUR_RECEIPT_KEY`)
  тогаш се над канонската форма според RFC 8785, па преформатирањето на датотеката не е важно. Документите се именуваат по SHA-256
  (запишан при ингестија во нова датотека `<index>.sha256` покрај индексот; самата датотека на индексот е бајт по бајт иста како
  пред тоа, а придружната датотека се запишува само кога се запишува индекс, никогаш од команди само за читање). Документите што веќе се во
  индекс изграден без неа се означени „слаб идентитет“ додека не се повторно внесат со `--force`; обично `ingest` на непроменети
  датотеки не ја додава. `PUT`/`GET /api/index` копираат само датотеката на индексот, па синхронизираната копија нема SHA-256 идентитети.
  Двете верзии на потврди се верификуваат, без оглед на тоа кој формат е моментално избран.
- **Учтивост кон Crossref** (`refs --online`, `lit`): `--mailto you@example.org` (или `TEZAUR_MAILTO`) ја става вашата адреса
  во User-Agent за „учтивиот базен“ (polite pool) на Crossref; барањата ги следат заглавијата за стапка на серверот, се повлекуваат при 429, запираат при 403,
  а одговорите се кешираат на диск (30 дена за погодоци, 1 ден за промашувања); `--refresh-online` го заобиколува кешот.

## Синџир на извори (FFF пликови, офлајн)

TEZAUR е вториот чекор од синџир што скениран документ го води до референца што може да се цитира без мрежа:
`legatorocr scan.png --ocr --author "Name, Given" --fff-year 1999 --fff-out doc.fff.json` -> `tezaur ingest --fff-in doc.fff.json` -> `tezaur bib --fff-out bib.fff.json` -> `veriga --fff-in bib.fff.json --fff-out checked.fff.json` -> AcademiSearch (Library -> Receive).

- `ingest --fff-in FILE` (може да се повторува) прифаќа плик од тип `document/ocr` (текст по страница, автор, година, SHA-256 на скенот), `text/plain` или `text/markdown`. Пликот се копира во `fff-inbox/` покрај индексот, BibTeX запис `fff-<key>.bib` се запишува покрај индексот (автор, година, наслов, `note = sha256:…`), а страниците се индексираат, па цитатите `[@key, p. N]` работат и `tezaur audit` може да ги проверува. Обични `.fff.json` датотеки во папка дадена на `ingest` се индексираат исто така.
- `bib --fff-out FILE` (или `--to fff`) ја запишува библиографијата како плик `citation/csl`, за VERIGA или AcademiSearch.
- Ограничувања: OCR грешките во текстот се индексираат како што се; авторот/годината на записот се оние што му биле дадени на претходниот чекор, не се проверуваат; форматот на пликот е `docs/FFF-ENVELOPE.md` во github.com/chiuta/chiuta.github.io.

## Преносливо (формат PortableApps.com)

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

Извршувањето на `tezaur.exe` без команда го отвора интерактивниот режим. Документите во `Data/` се чуваат по
релативна патека, па папката може да се селиди меѓу дискови и машини. Ништо не се запишува во регистарот,
`%APPDATA%` или корисничкиот профил. Ако користите Jan наместо Ollama, Jan си ја држи сопствената папка со податоци (може да се
премести во поставките на Jan); пренослива е само страната на TEZAUR.

## Верзија во една HTML датотека

`tezaur.html` е истата идеја во една офлајн датотека: отворете ја во прелистувач, додајте ги вашите датотеки, насочете ја кон Ollama / Jan /
LM Studio. BM25 пребарување (без вградувања), ask / compare / gaps / summarize / outline / draft / flashcards, BibTeX,
проверка на цитати, извоз за Anki. Индексот живее во прелистувачот (IndexedDB). За PDF е потребен pdf.js, преземен еднаш од CDN.
Серверот за модел мора да дозволува пристап од прелистувач (CORS): Ollama `OLLAMA_ORIGINS=*`, Jan → Local API Server → CORS.

### Други начини на користење

Видете `variants/README.md`: MCP сервер, додаток за прелистувач (Chrome/Firefox), десктоп апликации во Electron и Tauri, `.deb`, Docker,
YunoHost, приклучоци за DokuWiki / WordPress / MediaWiki / Vim / Neovim / Emacs / Sublime / Notepad++ / Obsidian / VS Code / Joplin / Logseq /
Zotero / LibreOffice / Google Docs / Calibre, ботови за Slack / Discord / WhatsApp / Telegram / Matrix / е-пошта, клиенти за PyPI + npm, рецепти за systemd / Helm /
Raspberry Pi / Termux / NixOS, и **Mesh** (peer-to-peer размена меѓу истражувачи, `variants/MESH.md`) — со искрен статус за секој.

### Android / телефон

- **`pwa/`**: истата страница како веб-апликација што може да се инсталира (manifest + service worker). Ставете ја папката на кој било HTTPS хост
  (на пр. вашиот YunoHost) и користете Chrome → „Install app“. Работи офлајн по првата посета (страницата и читањето PDF; серверот за модел е посебен, а диктирањето во прелистувачот го презема својот модел од интернет кога се користи).
- **`android/`**: мал WebView проект што го пакува `tezaur.html` во APK. Не е потребен локален toolchain:
  GitHub → Actions → *android-apk* → Run workflow → преземете `Tezaur-apk` (потпишан за дебагирање, може да се инсталира). Или отворете го
  `android/` во Android Studio. **Сѐ уште не е изграден ниту извршен** (SDK не може да се преземе во мојот sandbox).
  Серверот за модел мора да биде достапен од телефонот (Ollama / Jan на вашиот компјутер, истата Wi-Fi мрежа) со овозможен CORS.

## Проверки што ги нема ниту една друга алатка (и нивните граници)

- **`audit`** го чита вашиот нацрт, ги наоѓа сите pandoc-стил `[@key, p. 3]`, ја бара *таа страница* од *тој извор* и пријавува реченици што
  страницата не ги покрива (`unsupported`, `weak`), поверојатна страница (`wrong-page`), клучеви што не одговараат на ниту еден документ, страници надвор од должината на документот,
  долги изјави без цитат, и наводници чиј текст не е збор по збор во изворот. Тоа е тест на преклопување на термини: парафраза што
  користи други зборови ќе добие низок резултат, а реченица што ги повторува вистинските зборови со погрешно значење ќе добие висок. Ви кажува каде да ја отворите книгата.
- **`audit --semantic`** (v0.3) го прашува вашиот локален модел, за секоја цитирана реченица, дали пасусот го кажува истото (SUPPORTS / PARTIAL / CONTRADICTS / UNRELATED).
  Може да спаси точна парафраза и да фати негација што преклопувањето на зборови ја прифаќа; секоја пресуда што ја менува е означена `[model]` во забелешката.
  Добар е колку што е добар моделот што го користите, и е тестиран овде само спрема скриптиран заменик (видете REVIEW.md).
- **`refs`** е книговодство: цитирани клучеви што не постојат ниту во `.bib` ниту во библиотеката, `.bib` записи и индексирани документи што вашиот текст никогаш не ги цитира.
  `refs --online`, `lit` и `oai` (OAI-PMH жетва од URL-то на складиштето што го давате) се **единствените** команди што контактираат со интернет (OpenAlex, Crossref; `TEZAUR_MAILTO` за нивниот учтив базен;
  `TEZAUR_OPENALEX` / `TEZAUR_CROSSREF` за насочување кон огледало). Никогаш не се извршуваат имплицитно и печатат известување пред да испратат било што.
- **Табели и равенки во PDF** (v0.4): `ingest` ја задржува табелата заедно како еден Markdown пасус (прво натписот, заглавието се повторува ако мора да се подели) и
  ги запишува истакнатите равенки како `[equation] $$ LaTeX $$ (eq. N)`; `tezaur tables FILE [--csv|--json|-o DIR]` и `tezaur equations FILE` ги извезуваат. Страниците со две колони се читаат колона по колона.
  Тоа е **хеуристика врз текстуалниот слој на poppler** (бара `pdftotext`; без него ingest се враќа на обичен текст): колоните се обновуваат од празнини од 2+ празни места,
  па многу тесни табели, споени/повеќередни ќелии, табели што се слики, наредени дропки, матрици и долни/горни индекси (измазнети: `pi ti`) не се реконструираат. Не заменува OCR модел како Nougat или MinerU.
- **`eval`** го претвора „пребарувањето изгледа добро“ во бројки за вашите сопствени прашања.
- Индексот за пребарување чува BM25 кеш покрај датотеката на индексот (`<index>.bm25`, автоматски се обновува кога библиотеката се менува): CLI пребарување над 6 M зборови од ~4,5 s падна на ~0,2 s (повторно измерено 2026-10-30 на 6 M синтетички зборови, во овој sandbox; првото пребарување по ingest ја плаќа градбата на кешот од ~4,5 s).
- **`coverage`** и **`novelty`** го споредуваат нацртот или нов текст со она што вашата библиотека навистина го содржи.
- **Потврди (Receipts)** (`ask --receipt`): SHA-256 над прашањето, моделот, одговорот и секој извадок; `receipt` подоцна верификува дека тие извадоци сѐ уште постојат непроменети
  во индексот. Со поставен `TEZAUR_RECEIPT_KEY` носат и HMAC. Ова е доказ за дирање (tamper evidence), не потпис на идентитет, и не е доказ дека одговорот е точен.
  `declare` ги претвора потврдите во обична изјава за користење на ВИ (на романски или англиски) со ред што мора сами да го потврдите.
- **Тетратки (Notebooks)**: `%load_ext tezaur_client.magics` во Jupyter дава `%tezaur_ask`, `%%tezaur_audit`, `%%tezaur_coverage`; `python -m tezaur_client.notebook thesis.ipynb` ја ревидира прозата на тетратката.

Видете [COMPETITION.md](COMPETITION.md) за споредба со денешните алатки, и [REVIEW.md](REVIEW.md) за измерен, неласкав преглед на она што е и што не е докажано (бројки за точност на audit, размер, безбедносни наоди).

## Искрени ограничувања

- **Не е писател на теза.** Пишува нацрти од вашите извори; аргументот, структурата и проверката се ваши.
- Проверката на цитати е механичка: фаќа непостоечки броеви на извадоци и нецитирани долги пасуси,
  но не може да каже дали цитиран пасус навистина поддржува реченица. **Отворете ја страницата.**
- `summarize` носи упатувања на страници низ неколку повици до моделот; TEZAUR проверува дека тие постојат во документот,
  а не дека секое е прикачено на вистинската реченица. Проверувајте на случаен избор.
- `gaps` гледа само во преземените извадоци: пријавува што тие пасуси оставаат отворено, не сѐ што недостасува.
- Малите модели парафразираат лабаво. Поголемите модели (и побавните извршувања) се приметно поверни.
- Скенираните PDF бараат прво OCR (на пр. `ocrmypdf`); се пријавуваат како „без текстуален слој“.
- EPUB/DOCX немаат броеви на страници, па нивните цитати не носат страница. Поглавјата на EPUB се читаат по редоследот (spine) на самата книга.
- Пасусите се прозорци од ~200 збора (40 преклопување) сечени на крајот на реченици, не се свесни за поглавја. Табелите и равенките во PDF се обновуваат само хеуристички (видете погоре).
- Квалитетот на пребарувањето е таванот: ако `search` не го извади вистинскиот пасус, `ask` не може да го користи.

- **Flashcards** задржуваат картичка само ако нејзиниот одговор цитира извадок што постои; останатите се отфрлаат и се бројат.
  `.tsv` има заглавни редови `#separator:tab` / `#html:false` и две колони (предна страна, задна страна + извор); не можев да
  го тестирам увозот во самиот Anki.
- **Видовите нацрт (Draft kinds)** го менуваат упатството за пишување, не правилата: секој вид сѐ уште цитира извадоци, а `introduction`
  ги остава вашите сопствени цели како `[AUTHOR: …]` место за пополнување наместо да ги измислува.

## Од каде дојдоа идеите

Прегледани: AnythingLLM, GPT4All LocalDocs, Kotaemon, Khoj, NotebookLM, PrivateGPT, асистенти засновани на Zotero, и
(сега напуштената) Linux дистрибуција UberStudent за студенти. Од UberStudent: мени организирано по академска вештина
(read / research / write / study — распоредот на `/help`), помагала за учење околу Anki, шаблони за академска работа
(`draft --kind`), и водич за прво стартување (`doctor`, наговесокот „следен чекор“). UberStudent исто така се извршуваше во живо од USB стик,
за што служи преносливиот распоред.

## CI

- `.github/workflows/ci.yml` — при секој push/PR: градба, `cargo test`, градба на сите приклучоци и извршување на целиот интеграциски комплет (`variants/tests/run-all.sh`, со инсталирани poppler и pdflatex за да се извршат PDF тестовите); градби и тестови и на Windows и macOS.
- `.github/workflows/release.yml` — рачно или на таг `v*`: CLI (3 ОС), .deb, .rpm, Electron, Tauri, инсталатор за Windows, додатоци, Obsidian/VS Code/Office, Capacitor APK, и секој приклучок/интеграција (`variants/build-plugins.sh`); на таг, завршна задача ги прикачува сите артефакти и `SHA256SUMS.txt` на GitHub изданието.
- `portable.yml`, `android.yml`, `docker.yml`, `pages.yml` — папка Windows PortableApps, Android, Docker слика, PWA на GitHub Pages.

**Ниту еден од овие workflow-и сѐ уште не е извршен на GitHub** (само нивните чекори се пробани локално на Linux); очекувајте да исправате патека или недостасувачки пакет при првото извршување, особено за Windows, macOS, Electron, Tauri, iOS и Android.

## Намерно не е изградено

- **Зачувување на одговорите на моделот назад во библиотеката како извори**: следниот одговор потоа би можел да го цитира сопствениот
  претходен текст на моделот како доказ. Зачувувајте нацрти со `-o`, и внесувајте ги само ако го прифаќате тоа.
- **Облак услуги за вградувања / повторно рангирање**: против смислата на локална алатка. Локален рерангер е можно
  идно дополнување.

## Тестови

`cargo test` (61 тест, вклучувајќи SHA-256/HMAC вектори и логиката на audit/receipt) и `variants/tests/run-all.sh` — токенизатор/дијакритици, BM25, спојување на рангирања, филтер на документи, сечење на пасуси, читање DOCX/EPUB, парсирање
и совпаѓање на BibTeX, парсирање на цитати и препишување на страници, парсирање на REPL, пренослив распоред, и клиентот за модел
за двата протоколи (Ollama NDJSON, OpenAI SSE) спрема лажни сервери во процес.

## Лиценца

MIT © 2026 Alexio (https://trom.tf) — видете [LICENSE](LICENSE).

## Мерило за ревизија на цитати и проверка на референци

`python3 variants/tests/audit_bench.py target/release/tezaur --check` го мери механичкиот `audit` врз 24 измислени пасуси x 7 видови тврдења = 168 проверки (дословно, парафраза, бројка запишана на друг начин, променета бројка или збор, негација, погрешен извор, неповрзано). **Синтетичко е и изградено од шаблони**: покажува што лексичката проверка може и не може да види, не точност врз вистински тези. Последно извршување:

| Вид тврдење | Очекувано | Точно | Стапка |
|---|---|---|---|
| verbatim | треба да се прифати | 24/24 | 100 % |
| paraphrase | се праќа кај човек (не се оценува) | 24/24 | 100 % |
| figure-form | треба да се прифати | 22/24 | 92 % |
| figure-swap | треба да се означи | 19/19 | 100 % |
| negation | треба да се означи | 1/24 | 4 % |
| wrong-source | треба да се означи | 24/24 | 100 % |
| unrelated | треба да се означи | 24/24 | 100 % |
| word-swap | треба да се означи | 2/5 | 40 % |

Вкупно: полнота (recall) на означено-кога-треба 73 % (70/96); прецизност 97 % (70/72); лажни аларми кај точни тврдења 2/48.

Читање: погрешните извори, неповрзаните реченици и променетите бројки се фаќаат; негациите и единечните заменети зборови **не** се фаќаат (користете `audit --semantic` со локален модел, чиј квалитет е нетестиран со вистински модел); парафразите се праќаат кај човек по дизајн.

`tezaur audit draft.md --online [--fail]` дополнително проверува дека секоја цитирана референца постои и не е повлечена (OpenAlex/Crossref). Опционално е, печати што испраќа на stderr, и испраќа само DOI/наслов на цитираните `.bib` записи. Тестирано спрема лажни услуги; вистинските услуги не беа достапни од развојниот sandbox.

## Користење на мрежа и надворешни алатки

pdf.js 3.11.174 (Apache-2.0) е локално приложен во PWA (`pwa/vendor/pdfjs`, кеширан од неговиот service worker), во додатокот за прелистувач (`variants/build-extension.sh` го копира и `build-web.py --local-pdfjs` ја насочува страницата кон него) и во YunoHost варијантата; едно-датотечниот `tezaur.html`, и другите обвивки изградени со `build-web.py`, го вчитуваат од jsDelivr со Subresource Integrity хеш (PDF worker-от не е проверуван со интегритет). transformers.js (jsDelivr, динамичен увоз, SRI не е возможен) и моделот Whisper tiny (Hugging Face) сѐ уште се преземаат од интернет; ботовите проследуваат пораки преку услуги на трети страни. „Локално“ затоа важи за вашите документи и индексот за пребарување, не за секоја варијанта во секое време. Функциите за PDF и OCR бараат инсталирани `pdftotext`, `pdftoppm` и `tesseract`. Препорачаните модели (`llama3.1:8b`, `bge-m3`) не се приложени и носат свои лиценци (Llama 3.1 има своја заедничка лиценца со ограничувања на користењето). Потекло: `docs/clean-room/PROVENANCE.md`.

## Поддршка

Без трговија (trade-free): без следење, без реклами. Ако ви е корисно, можете да го поддржите авторот: https://buymeacoffee.com/echo.of.the.strings

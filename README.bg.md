# TEZAUR

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · **Български** · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

Версия: 0.6.0 · Последна актуализация: 2026-11-22

Локален изследователски помощник за писане на дисертация, основан на цитати. Един изпълним файл на Rust.
Вашите книги и статии остават на вашия компютър: нищо не се изпраща никъде, освен ако не стартирате една от онлайн командите, които се включват по желание (вижте „Използване на мрежата“).

```
PDF / EPUB / DOCX / txt ──► chunk (page-tagged) ──► index (BM25 + optional embeddings)
   question or section title ──► retrieve ──► local model writes ONLY from the excerpts, with [n] citations
                                             └─► post-check flags invented citations, builds the reference list
```

## Защо търсене вместо „обучение върху книгите“

Лаптопът не може да дообучи модел върху цяла библиотека, а дообучен модел пак би измисляли
източници. Търсенето дава обратната гаранция: всяко твърдение сочи към откъс (файл + страница), който можете
да отворите и проверите, а моделът е принуден да каже какво библиотеката *не* съдържа.

## Инсталиране от хранилищата за пакети (изграждат се и се публикуват от CI при всеки push)

При всеки push тези хранилища се изграждат наново в GitHub Pages и преди публикуване се инсталира от тях в чисти контейнери (вижте `.github/workflows/pages.yml`).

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
Подписване: хранилищата се подписват с GPG едва когато поддържащият добави тайния ключ `GPG_PRIVATE_KEY` (вижте `deploy/signing/README.md`); дотогава са неподписани. Механизмът се тества в CI с еднократен ключ. Архивите на изданията и файловете `.deb` носят безключови атестации за произхода на изграждането на Sigstore: `gh attestation verify FILE -R chiuta/TEZAUR`. Индексът на F-Droid се подписва с еднократен ключ, генериран при всяко изграждане, така че Android ще поиска преинсталиране, когато той се промени.

## Видеоуроци

13 кратки урока (уеб приложение, CLI, таблици/уравнения в PDF, одит, MCP, сървърен API, Mesh, инсталиране) със субтитри на английски, румънски, френски, италиански, испански, португалски, немски и унгарски се генерират от скрипта `scripts/tutorials/make.py` (вижте `scripts/tutorials/README.md`). Самите видеа са в `assets/tutorials/` (един `.mp4` с 8 избираеми субтитърни писти + по 8 `.vtt`) и се възпроизвеждат на страницата за представяне, tezaur.chiuta.ro (инсталируемото уеб приложение е в `/app/`). Изходът от терминала е истински; моделът в демонстрациите е имитация, а преводите са непроверени машинни преводи.

## Бекенди на модели

TEZAUR се нуждае от локален сървър на модел за отговорите (не и за `search`, `sources`, `ingest`).

| `--api`  | Сървър | Адрес по подразбиране |
|----------|--------|-----------------------|
| `ollama` | Ollama | `http://localhost:11434` |
| `jan`    | [Jan](https://jan.ai) — Settings → Local API Server → Start Server | `http://127.0.0.1:1337/v1` |
| `openai` | LM Studio, llama.cpp `llama-server`, vLLM… (задайте `--host`) | `http://127.0.0.1:8080/v1` |

```bash
tezaur --api jan models            # lists the model ids Jan serves; use one as --model
tezaur --api jan --model <id> ask "…"
```
Или задайте `api = jan` и `model = <id>` в `Data/settings/tezaur.conf` (преносима версия), за да не са нужни флагове.
При Jan/LM Studio размерът на контекстния прозорец е настройка на самия модел там, а не нещо, което TEZAUR може да поиска.
Влагането (`--embed-model`) работи само ако сървърът предлага крайна точка за влагане; ако не, ingest запазва
вашите документи и търсенето по ключови думи и го съобщава.

## Настройка (пример с Ollama)

```bash
cargo build --release                      # binary: target/release/tezaur
ollama pull llama3.1:8b                    # generation; bigger model = better and slower
ollama pull bge-m3                         # optional: multilingual embeddings (Romanian/English/French)
tezaur ingest ~/thesis/library --embed-model bge-m3
```

Входни формати: **pdf, docx, epub, txt, md, html, tex**. Повторното стартиране на `ingest` обработва само нови или променени файлове;
след надграждане на TEZAUR стартирайте `ingest --force` веднъж, за да се прочете всичко наново с по-новото разделяне на откъси и по-новите четци.
Откъсите се режат по възможност на границите на изреченията; EPUB се чете в собствения ред на четене на книгата.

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

- `--only smith` (в интерактивен режим: `/only smith`) ограничава всичко до документите, чието заглавие, път или
  цитат съвпада — източниците на една глава наведнъж, като работно пространство.
- **BibTeX**: сложете експорт от Zotero / Better BibTeX във формат `.bib` до индекса (в преносимата версия: навсякъде в `Data/`).
  Файлът се съпоставя по ключ за цитиране = име на файла или по полето `file` на записа. Тогава цитатите гласят
  „Smith & Doe (2019), p. 3“, а списъкът с литература съдържа пълните данни. Не е нужно повторно индексиране.
- **Предупреждение за слабо съвпадение**: в режим само с ключови думи TEZAUR предупреждава, когато най-добрият откъс покрива под 40 %
  от думите на заявката, вместо да остави модела да импровизира от нищо.

Настройки (флагове / променливи на средата / `tezaur.conf`): `--api/TEZAUR_API`, `--host/TEZAUR_HOST` (за Ollama и `OLLAMA_HOST`),
`--api-key/TEZAUR_API_KEY`, `--model/TEZAUR_MODEL`, `--embed-model/TEZAUR_EMBED_MODEL`,
`--num-ctx/TEZAUR_NUM_CTX` (Ollama), `--index/TEZAUR_INDEX`, `--only`, `--bib`.

Библиографски вход и заявки (всичко офлайн, освен ако не е указано друго):

- **Формати**: освен `.bib` се зареждат и файловете с разширения `.ris` и `.csl.json` в папката с библиографията
  (`--bib file.json` зарежда изрично всеки файл CSL JSON). Типовете източници се съпоставят през CSL JSON;
  четат се BibTeX `@string`, конкатенация с `#` и наследяване чрез `crossref`. DOI, ISBN, ISSN и идентификаторите ORCID iD
  се извличат, а контролните им цифри се проверяват; `--unify-duplicates` позволява на записи със същия DOI/ISBN
  да отговарят на ключовете за цитиране един на друг.
- **Фрази и близост** (по желание): с `--phrases` (или `TEZAUR_PHRASES=1`) `"exact phrase"` в `search`, `ask` и
  API-то съвпада с думите в същия ред, а `"a b"~5` в рамките на 5 думи една от друга; откъсите без фразата
  се отхвърлят, а грешно записано `~k` спира заявката с грешка. Без флага кавичките са обикновени
  препинателни знаци, точно както преди, така че заявки на естествен език с кавички запазват частичните си съвпадения.
  Съпоставянето не зависи от диакритиците, регистъра и формата на Unicode (кешът BM25 се изгражда наново веднъж след надграждане).
- **Локатори** в `audit`: `[@key, p. 3]`, `pp. 3-5`, `p. 12 ff.`, римски цифри, етикети `ch.`/`sec.`; диапазонът
  се проверява спрямо всяка страница, която назовава (`page-out-of-range`, `bad-range`).
- **EPUB**: печатните номера на страници (page-list / `epub:type="pagebreak"`) се използват като номера на страници, когато книгата ги има.
- **Разписки**: `ask --receipt` записва `tezaur-receipt/1`, както досега. Задайте `TEZAUR_RECEIPT_FORMAT=2`, за да се записва
  `tezaur-receipt/2` вместо това (еднакво в CLI, HTTP API и MCP): контролната сума и незадължителният HMAC (`TEZAUR_RECEIPT_KEY`)
  тогава се изчисляват върху каноничната форма по RFC 8785, така че преформатирането на файла няма значение. Документите се именуват по SHA-256
  (записва се при ингестиране в нов файл `<index>.sha256` до индекса; самият файл на индекса е байт по байт идентичен
  с предишния, а допълнителният файл се записва само когато се записва индекс, никога от команди само за четене). Документи, които вече са
  в индекс, изграден без него, се маркират като „weak identity“ („слаба идентичност“), докато не бъдат ингестирани отново с `--force`; обикновен `ingest` на непроменени
  файлове не го добавя. `PUT`/`GET /api/index` копират само файла на индекса, така че синхронизирано копие няма идентичности SHA-256.
  И двете версии на разписките се проверяват, независимо кой формат е избран в момента.
- **Учтивост към Crossref** (`refs --online`, `lit`): `--mailto you@example.org` (или `TEZAUR_MAILTO`) поставя вашия адрес
  в User-Agent за „учтивия пул“ на Crossref; заявките следват заглавните части на сървъра за ограничаване на скоростта, отстъпват при 429, спират при 403,
  а отговорите се кешират на диска (30 дни за намерените, 1 ден за ненамерените); `--refresh-online` заобикаля кеша.

## Верига на източниците (пликове FFF, офлайн)

TEZAUR е втората стъпка от верига, която без мрежа превръща сканиран документ в цитируема референция:
`legatorocr scan.png --ocr --author "Name, Given" --fff-year 1999 --fff-out doc.fff.json` -> `tezaur ingest --fff-in doc.fff.json` -> `tezaur bib --fff-out bib.fff.json` -> `veriga --fff-in bib.fff.json --fff-out checked.fff.json` -> AcademiSearch (Library -> Receive).

- `ingest --fff-in FILE` (може да се повтаря) приема плик от тип `document/ocr` (текст по страници, автор, година, SHA-256 на сканирането), `text/plain` или `text/markdown`. Пликът се копира в `fff-inbox/` до индекса, до индекса се записва запис BibTeX `fff-<key>.bib` (автор, година, заглавие, `note = sha256:…`), а страниците се индексират, така че цитатите `[@key, p. N]` работят и `tezaur audit` може да ги проверява. Обикновени файлове `.fff.json` в папка, подадена на `ingest`, също се индексират.
- `bib --fff-out FILE` (или `--to fff`) записва библиографията като плик `citation/csl`, за VERIGA или AcademiSearch.
- Ограничения: грешките от OCR в текста се индексират такива, каквито са; авторът/годината на записа са това, което е било подадено на предишната стъпка, не се проверяват; форматът на плика е `docs/FFF-ENVELOPE.md` в github.com/chiuta/chiuta.github.io.

## Преносима версия (формат PortableApps.com)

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

Стартирането на `tezaur.exe` без команда отваря интерактивния режим. Документите вътре в `Data/` се съхраняват по
относителен път, така че папката може да се премества между дискове и машини. Нищо не се записва в регистъра,
`%APPDATA%` или потребителския профил. Ако използвате Jan вместо Ollama, Jan пази собствена папка с данни (може да бъде
преместена в настройките на Jan); преносима е само страната на TEZAUR.

## Версия в един HTML файл

`tezaur.html` е същата идея в един офлайн файл: отворете го в браузър, добавете файловете си, насочете го към Ollama / Jan /
LM Studio. Търсене BM25 (без влагане), ask / compare / gaps / summarize / outline / draft / flashcards, BibTeX,
проверка на цитати, експорт за Anki. Индексът живее в браузъра (IndexedDB). PDF файловете изискват pdf.js, който се изтегля веднъж от CDN.
Сървърът на модела трябва да позволява достъп от браузър (CORS): за Ollama `OLLAMA_ORIGINS=*`, за Jan → Local API Server → CORS.

### Други начини за стартиране

Вижте `variants/README.md`: MCP сървър, разширение за браузър (Chrome/Firefox), настолни приложения на Electron и Tauri, `.deb`, Docker,
YunoHost, приставки за DokuWiki / WordPress / MediaWiki / Vim / Neovim / Emacs / Sublime / Notepad++ / Obsidian / VS Code / Joplin / Logseq /
Zotero / LibreOffice / Google Docs / Calibre, ботове за Slack / Discord / WhatsApp / Telegram / Matrix / имейл, клиенти за PyPI + npm, рецепти за systemd / Helm /
Raspberry Pi / Termux / NixOS и **Mesh** (директен обмен между изследователи, `variants/MESH.md`) — с честен статус за всеки от тях.

### Android / телефон

- **`pwa/`**: същата страница като инсталируемо уеб приложение (манифест + service worker). Сложете папката на всеки хост с HTTPS
  (напр. вашия YunoHost) и използвайте Chrome → „Инсталиране на приложението“. Работи офлайн след първото посещение (страницата и четенето на PDF; сървърът на модела е отделен, а диктуването в браузъра при употреба изтегля своя модел от интернет).
- **`android/`**: малък WebView проект, който пакетира `tezaur.html` в APK. Не са нужни локални инструменти за изграждане:
  GitHub → Actions → *android-apk* → Run workflow → изтеглете `Tezaur-apk` (подписан с ключ за отстраняване на грешки, инсталируем). Или отворете
  `android/` в Android Studio. **Все още не е изграден и пуснат** (SDK не може да се изтегли в моята пясъчна среда).
  Сървърът на модела трябва да е достъпен от телефона (Ollama / Jan на вашия компютър, същата Wi-Fi мрежа) с включен CORS.

## Проверки, които никой друг инструмент не дава (и техните граници)

- **`audit`** чете вашата чернова, намира всяко `[@key, p. 3]` в стил pandoc, търси *тази страница* на *този източник* и съобщава изречения, които
  страницата не покрива (`unsupported`, `weak`), по-вероятна страница (`wrong-page`), ключове, които не съвпадат с никой документ, страници извън дължината на документа,
  дълги твърдения без цитат и кавички, чийто текст не е дословно в източника. Това е тест за припокриване на термини: перифраза, която
  използва други думи, ще получи ниска оценка, а изречение, което повтаря правилните думи с грешен смисъл, ще получи висока. Той ви казва къде да отворите книгата.
- **`audit --semantic`** (v0.3) пита вашия локален модел за всяко цитирано изречение дали откъсът казва същото (SUPPORTS / PARTIAL / CONTRADICTS / UNRELATED).
  Може да спаси вярна перифраза и да хване отрицание, което припокриването на думи приема; всяка присъда, която промени, е маркирана с `[model]` в бележката.
  Той е толкова добър, колкото е моделът, който стартирате, и тук е тестван само срещу предварително написан заместител (вижте REVIEW.md).
- **`refs`** е счетоводство: цитирани ключове, които не съществуват нито в `.bib`, нито в библиотеката, записи в `.bib` и индексирани документи, които вашият текст никога не цитира.
  `refs --online`, `lit` и `oai` (събиране по OAI-PMH от URL адреса на хранилището, който зададете) са **единствените** команди, които се свързват с интернет (OpenAlex, Crossref; `TEZAUR_MAILTO` за техния „учтив пул“;
  `TEZAUR_OPENALEX` / `TEZAUR_CROSSREF` за насочване към огледало). Те никога не се изпълняват имплицитно и отпечатват известие, преди да изпратят каквото и да е.
- **Таблици и уравнения в PDF** (v0.4): `ingest` държи таблицата заедно като един откъс в Markdown (първо надписът, заглавният ред се повтаря, ако трябва да се раздели) и записва
  отделните уравнения като `[equation] $$ LaTeX $$ (eq. N)`; `tezaur tables FILE [--csv|--json|-o DIR]` и `tezaur equations FILE` ги експортират. Страниците с две колони се четат колона по колона.
  Това е **евристика върху текстовия слой на poppler** (изисква `pdftotext`; без него ingest превключва на обикновен текст): колоните се възстановяват от разстояния от 2 или повече интервала,
  така че много плътни таблици, слети/многоредови клетки, таблици, които са изображения, подредени дроби, матрици и долни/горни индекси (сплескани: `pi ti`) не се реконструират. Не замества OCR модел като Nougat или MinerU.
- **`eval`** превръща „търсенето изглежда добре“ в числа върху вашите собствени въпроси.
- Индексът за търсене пази кеш BM25 до файла на индекса (`<index>.bm25`, изгражда се автоматично наново, когато библиотеката се промени): търсене през CLI в 6 M думи се ускори от ~4,5 s на ~0,2 s (измерено повторно на 2026-10-30 върху 6 M синтетични думи, в тази пясъчна среда; първото търсене след ingest плаща ~4,5 s за изграждането на кеша).
- **`coverage`** и **`novelty`** сравняват план или нов текст с това, което вашата библиотека действително съдържа.
- **Разписки** (`ask --receipt`): SHA-256 върху въпроса, модела, отговора и всеки откъс; `receipt` по-късно проверява това и че тези откъси още съществуват непроменени
  в индекса. При зададен `TEZAUR_RECEIPT_KEY` те носят и HMAC. Това е доказателство за намеса, не подпис на самоличност и не доказателство, че отговорът е верен.
  `declare` превръща разписките в просто изявление за употреба на ИИ (на румънски или английски) с ред, който трябва сами да потвърдите.
- **Тетрадки**: `%load_ext tezaur_client.magics` в Jupyter дава `%tezaur_ask`, `%%tezaur_audit`, `%%tezaur_coverage`; `python -m tezaur_client.notebook thesis.ipynb` проверява прозата на тетрадката.

Вижте [COMPETITION.md](COMPETITION.md) как се сравнява с днешните инструменти и [REVIEW.md](REVIEW.md) за измерен, нелицеприятен преглед на това, което е и което не е доказано (числа за точността на одита, мащаб, находки за сигурността).

## Честни ограничения

- **Не е писач на дисертации.** Той изготвя чернови от вашите източници; аргументацията, структурата и проверката остават ваши.
- Проверката на цитатите е механична: хваща несъществуващи номера на откъси и дълги абзаци без цитат,
  но не може да каже дали цитираният откъс наистина подкрепя изречението. **Отворете страницата.**
- `summarize` пренася препратки към страници през няколко извиквания на модела; TEZAUR проверява, че те съществуват в документа,
  а не че всяка е прикрепена към правилното изречение. Проверявайте на извадка.
- `gaps` вижда само извлечените откъси: съобщава какво тези откъси оставят отворено, а не всичко, което липсва.
- Малките модели перифразират свободно. По-големите модели (и по-бавните изпълнения) са забележимо по-верни.
- Сканираните PDF първо се нуждаят от OCR (напр. `ocrmypdf`); съобщават се като „no text layer“.
- EPUB/DOCX нямат номера на страници, така че цитатите им не носят страница. Главите на EPUB се четат в собствения ред на spine на книгата.
- Откъсите са прозорци от ~200 думи (40 припокриване), рязани в края на изреченията, без отчитане на главите. Таблиците и уравненията в PDF се възстановяват само евристично (вижте по-горе).
- Качеството на извличането е таванът: ако `search` не изведе правилния откъс, `ask` не може да го използва.

- **Флашкарти** запазват карта само ако отговорът ѝ цитира съществуващ откъс; останалите се отхвърлят и броят.
  `.tsv` има заглавни редове `#separator:tab` / `#html:false` и две колони (лице, гръб + източник); не можах
  да тествам импортирането в самия Anki.
- **Видовете чернови** променят задачата за писане, не правилата: всеки вид пак цитира откъси, а `introduction`
  оставя вашите собствени цели като заместител `[AUTHOR: …]`, вместо да ги измисля.

## Откъде дойдоха идеите

Прегледани: AnythingLLM, GPT4All LocalDocs, Kotaemon, Khoj, NotebookLM, PrivateGPT, асистенти, базирани на Zotero, и
(вече изоставената) Linux дистрибуция за студенти UberStudent. От UberStudent: меню, организирано по академични умения
(чети / изследвай / пиши / учи — оформлението на `/help`), помощни средства за учене около Anki, шаблони за академична работа
(`draft --kind`) и ръководство за първо стартиране (`doctor`, подсказката „следваща стъпка“). UberStudent също се стартираше директно от USB флаш памет,
за което е предназначено преносимото оформление.

## CI

- `.github/workflows/ci.yml` — при всеки push/PR: изграждане, `cargo test`, изграждане на всички приставки и изпълнение на целия интеграционен набор (`variants/tests/run-all.sh`, с инсталирани poppler и pdflatex, за да се изпълнят тестовете с PDF); изгражда и тества също на Windows и macOS.
- `.github/workflows/release.yml` — ръчно или при таг `v*`: CLI (3 ОС), .deb, .rpm, Electron, Tauri, инсталатор за Windows, разширения, Obsidian/VS Code/Office, Capacitor APK и всяка приставка/интеграция (`variants/build-plugins.sh`); при таг финална задача прикачва всички артефакти и `SHA256SUMS.txt` към изданието в GitHub.
- `portable.yml`, `android.yml`, `docker.yml`, `pages.yml` — папка Windows PortableApps, Android, образ на Docker, PWA в GitHub Pages.

**Нито един от тези работни процеси още не е стартирал в GitHub** (локално на Linux са изпробвани само стъпките им); очаквайте да се наложи да поправите път или липсващ пакет при първото изпълнение, особено за Windows, macOS, Electron, Tauri, iOS и Android.

## Умишлено неизградено

- **Записване на отговорите на модела обратно в библиотеката като източници**: следващият отговор би могъл тогава да цитира
  по-ранния текст на самия модел като доказателство. Запазвайте черновите с `-o` и ги ингестирайте само ако приемате това.
- **Облачни услуги за влагане / преподреждане**: противоречат на смисъла на локален инструмент. Локален преподреждащ модел е възможно
  бъдещо допълнение.

## Тестове

`cargo test` (61 теста, вкл. вектори SHA-256/HMAC и логиката на audit/receipt) и `variants/tests/run-all.sh` — токенизатор/диакритики, BM25, сливане на рангове, филтър на документи, разделяне на откъси, четене на DOCX/EPUB, разбор и съпоставяне на BibTeX,
разбор на цитати и пренаписване на страници, разбор на REPL, преносимо оформление и клиентът на модела
за двата протокола (Ollama NDJSON, OpenAI SSE) срещу фалшиви сървъри в рамките на процеса.

## Лиценз

MIT © 2026 Alexio (https://trom.tf) — вижте [LICENSE](LICENSE).

## Бенчмарк за одит на цитати и проверка на референции

`python3 variants/tests/audit_bench.py target/release/tezaur --check` измерва механичния `audit` върху 24 измислени откъса x 7 вида твърдения = 168 проверки (дословно, перифраза, число, записано по друг начин, променено число или дума, отрицание, грешен източник, несвързано). Той е **синтетичен и построен по шаблони**: показва какво лексикалната проверка може и не може да види, а не точност върху реални дисертации. Последно изпълнение:

| Вид твърдение | Очаква се | Вярно | Дял |
|---|---|---|---|
| verbatim | трябва да бъде прието | 24/24 | 100 % |
| paraphrase | изпратено на човек (не се оценява) | 24/24 | 100 % |
| figure-form | трябва да бъде прието | 22/24 | 92 % |
| figure-swap | трябва да бъде маркирано | 19/19 | 100 % |
| negation | трябва да бъде маркирано | 1/24 | 4 % |
| wrong-source | трябва да бъде маркирано | 24/24 | 100 % |
| unrelated | трябва да бъде маркирано | 24/24 | 100 % |
| word-swap | трябва да бъде маркирано | 2/5 | 40 % |

Общо: пълнота на маркирането на това, което трябва да бъде маркирано, 73 % (70/96); точност 97 % (70/72); фалшиви тревоги върху верни твърдения 2/48.

Как да се чете: грешни източници, несвързани изречения и променени числа се хващат; отрицания и единични заменени думи **не** (използвайте `audit --semantic` с локален модел, чието качество с реален модел не е тествано); перифразите се изпращат на човек по замисъл.

`tezaur audit draft.md --online [--fail]` допълнително проверява дали всяка цитирана референция съществува и не е оттеглена (OpenAlex/Crossref). Включва се по желание, отпечатва в stderr какво изпраща и изпраща само DOI/заглавието на цитираните записи в `.bib`. Тествано срещу фалшиви услуги; реалните услуги не бяха достъпни от пясъчната среда за разработка.

## Използване на мрежата и външни инструменти

pdf.js 3.11.174 (Apache-2.0) е включен локално в PWA (`pwa/vendor/pdfjs`, кешира се от неговия service worker), в разширението за браузър (`variants/build-extension.sh` го копира, а `build-web.py --local-pdfjs` насочва страницата към него) и във варианта за YunoHost; едно-файловият `tezaur.html` и другите обвивки, изградени с `build-web.py`, го зареждат от jsDelivr с хеш Subresource Integrity (работникът на PDF не се проверява за цялостност). transformers.js (jsDelivr, динамичен импорт, без възможност за SRI) и моделът Whisper tiny (Hugging Face) все още се изтеглят от интернет; ботовете препращат съобщения през услуги на трети страни. Затова „локално“ се отнася до вашите документи и индекса за търсене, а не до всеки вариант във всеки момент. Функциите за PDF и OCR изискват инсталирани `pdftotext`, `pdftoppm` и `tesseract`. Препоръчаните модели (`llama3.1:8b`, `bge-m3`) не са включени и носят собствени лицензи (Llama 3.1 има собствен лиценз на общността с ограничения за употреба). Произход: `docs/clean-room/PROVENANCE.md`.

## Подкрепа

Trade-free: без проследяване, без реклами. Ако ви е полезно, можете да подкрепите автора: https://buymeacoffee.com/echo.of.the.strings

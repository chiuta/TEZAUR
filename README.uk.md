# TEZAUR

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · **Українська** · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

Версія: 0.6.0 · Останнє оновлення: 2026-11-22

Локальний дослідницький помічник для написання дисертації, що спирається на цитати. Один виконуваний файл на Rust.
Ваші книги та статті залишаються на вашому комп'ютері: ніщо нікуди не надсилається, доки ви не запустите одну з онлайн-команд, що вмикаються за бажанням (див. «Використання мережі»).

```
PDF / EPUB / DOCX / txt ──► chunk (page-tagged) ──► index (BM25 + optional embeddings)
   question or section title ──► retrieve ──► local model writes ONLY from the excerpts, with [n] citations
                                             └─► post-check flags invented citations, builds the reference list
```

## Чому пошук замість «навчання на книгах»

Ноутбук не може дотренувати модель на цілій бібліотеці, а дотренована модель усе одно вигадувала б
джерела. Пошук дає протилежну гарантію: кожне твердження вказує на уривок (файл + сторінка), який ви
можете відкрити й перевірити, а модель змушена казати, чого бібліотека *не* містить.

## Встановлення зі сховищ пакетів (збираються та публікуються CI після кожного push)

Після кожного push ці сховища перебудовуються на GitHub Pages, а перед публікацією з них виконується встановлення в чистих контейнерах (див. `.github/workflows/pages.yml`).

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
Підпис: сховища підписуються GPG лише після того, як супровідник додасть секрет `GPG_PRIVATE_KEY` (див. `deploy/signing/README.md`); до того часу вони непідписані. Механізм перевіряється в CI з одноразовим ключем. Архіви випусків і файли `.deb` містять атестації походження збірки Sigstore без ключів: `gh attestation verify FILE -R chiuta/TEZAUR`. Індекс F-Droid підписується одноразовим ключем, що створюється для кожної збірки, тому Android попросить перевстановити застосунок, коли він зміниться.

## Відеоуроки

13 коротких відеоуроків (вебзастосунок, CLI, таблиці/рівняння в PDF, аудит, MCP, серверний API, Mesh, встановлення) із субтитрами англійською, румунською, французькою, італійською, іспанською, португальською, німецькою та угорською мовами створюються скриптом `scripts/tutorials/make.py` (див. `scripts/tutorials/README.md`). Самі відео лежать у `assets/tutorials/` (один `.mp4` з 8 доступними для вибору доріжками субтитрів + 8 файлів `.vtt`) і відтворюються на сторінці презентації tezaur.chiuta.ro (вебзастосунок, який можна встановити, знаходиться за адресою `/app/`). Вивід термінала справжній; модель у демонстраціях — макет, а переклади — неперевірені машинні переклади.

## Бекенди моделей

TEZAUR потребує локального сервера моделей для відповідей (не для `search`, `sources`, `ingest`).

| `--api`  | Сервер | Адреса за замовчуванням |
|----------|--------|-----------------|
| `ollama` | Ollama | `http://localhost:11434` |
| `jan`    | [Jan](https://jan.ai) — Settings → Local API Server → Start Server | `http://127.0.0.1:1337/v1` |
| `openai` | LM Studio, llama.cpp `llama-server`, vLLM… (вкажіть `--host`) | `http://127.0.0.1:8080/v1` |

```bash
tezaur --api jan models            # lists the model ids Jan serves; use one as --model
tezaur --api jan --model <id> ask "…"
```
Або запишіть `api = jan` і `model = <id>` у `Data/settings/tezaur.conf` (портативна версія), щоб не потрібні були прапорці.
У Jan/LM Studio вікно контексту є налаштуванням моделі там, а не тим, що TEZAUR може запитати.
Ембединги (`--embed-model`) працюють, лише якщо сервер надає кінцеву точку ембедингів; якщо ні, ingest зберігає
ваші документи та пошук за ключовими словами й повідомляє про це.

## Налаштування (приклад з Ollama)

```bash
cargo build --release                      # binary: target/release/tezaur
ollama pull llama3.1:8b                    # generation; bigger model = better and slower
ollama pull bge-m3                         # optional: multilingual embeddings (Romanian/English/French)
tezaur ingest ~/thesis/library --embed-model bge-m3
```

Вхідні формати: **pdf, docx, epub, txt, md, html, tex**. Повторний запуск `ingest` обробляє лише нові або змінені файли;
після оновлення TEZAUR один раз запустіть `ingest --force`, щоб перечитати все новішими засобами розбиття та читання.
Уривки за можливості розрізаються на межах речень; EPUB читаються в порядку читання самої книги.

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

- `--only smith` (в інтерактивному режимі: `/only smith`) обмежує все документами, у назві, шляху або
  цитуванні яких є збіг, — джерела одного розділу за раз, як робочий простір.
- **BibTeX**: покладіть експорт `.bib` з Zotero / Better BibTeX поруч з індексом (у портативній версії: будь-де в `Data/`).
  Файл зіставляється за ключем цитування = назва файлу або за полем `file` запису. Тоді цитування мають вигляд
  «Smith & Doe (2019), p. 3», а список літератури містить повні відомості. Повторне індексування не потрібне.
- **Попередження про слабкий збіг**: у режимі лише ключових слів TEZAUR попереджає, коли найкращий уривок охоплює менш ніж 40 % термінів
  запиту, замість того щоб дозволити моделі імпровізувати на порожньому місці.

Налаштування (прапорці / змінні середовища / `tezaur.conf`): `--api/TEZAUR_API`, `--host/TEZAUR_HOST` (Ollama також `OLLAMA_HOST`),
`--api-key/TEZAUR_API_KEY`, `--model/TEZAUR_MODEL`, `--embed-model/TEZAUR_EMBED_MODEL`,
`--num-ctx/TEZAUR_NUM_CTX` (Ollama), `--index/TEZAUR_INDEX`, `--only`, `--bib`.

Бібліографічні вхідні дані та запити (усе офлайн, якщо не зазначено інше):

- **Формати**: окрім `.bib`, завантажуються також файли із закінченням `.ris` і `.csl.json` у теці бібліографії
  (`--bib file.json` явно завантажує будь-який файл CSL JSON). Типи джерел зіставляються через CSL JSON;
  читаються BibTeX `@string`, конкатенація `#` та успадкування `crossref`. DOI, ISBN, ISSN та ідентифікатори ORCID iD
  витягуються, а їхні контрольні цифри перевіряються; `--unify-duplicates` дає змогу записам з однаковим DOI/ISBN
  відповідати на ключі цитування один одного.
- **Фрази та близькість** (за бажанням): з `--phrases` (або `TEZAUR_PHRASES=1`) `"exact phrase"` у `search`, `ask` та
  API збігається зі словами в заданому порядку, а `"a b"~5` — у межах 5 слів одне від одного; уривки без фрази
  відкидаються, а некоректне `~k` зупиняє запит з помилкою. Без прапорця лапки є звичайними
  розділовими знаками, як і раніше, тож запитання природною мовою з лапками зберігають часткові збіги.
  Зіставлення не залежить від діакритики, регістру та форми Unicode (кеш BM25 один раз перебудовується після оновлення).
- **Локатори** в `audit`: `[@key, p. 3]`, `pp. 3-5`, `p. 12 ff.`, римські цифри, мітки `ch.`/`sec.`; діапазон
  перевіряється за кожною названою в ньому сторінкою (`page-out-of-range`, `bad-range`).
- **EPUB**: друковані номери сторінок (page-list / `epub:type="pagebreak"`) використовуються як номери сторінок, якщо книга їх має.
- **Квитанції**: `ask --receipt` записує `tezaur-receipt/1`, як і раніше. Задайте `TEZAUR_RECEIPT_FORMAT=2`, щоб натомість записувати
  `tezaur-receipt/2` (однаково для CLI, HTTP API та MCP): дайджест і необов'язковий HMAC (`TEZAUR_RECEIPT_KEY`)
  тоді обчислюються за канонічною формою RFC 8785, тож переформатування файлу не має значення. Документи іменуються за SHA-256
  (записується під час приймання в новий файл `<index>.sha256` поруч з індексом; сам файл індексу побайтово ідентичний
  попередньому, а допоміжний файл записується лише тоді, коли записується індекс, але ніколи — командами лише для читання). Документи, що вже є
  в індексі, побудованому без нього, позначаються як «слабка ідентичність» (weak identity), доки їх не буде повторно прийнято з `--force`; звичайний `ingest` незмінених
  файлів його не додає. `PUT`/`GET /api/index` копіюють лише файл індексу, тож синхронізована копія не має ідентифікаторів SHA-256.
  Обидві версії квитанцій перевіряються незалежно від того, який формат вибрано зараз.
- **Ввічливість щодо Crossref** (`refs --online`, `lit`): `--mailto you@example.org` (або `TEZAUR_MAILTO`) вписує вашу адресу
  в User-Agent для «ввічливого пулу» Crossref; запити дотримуються заголовків швидкості сервера, відступають за коду 429, зупиняються за 403,
  а відповіді кешуються на диску (30 днів для знайдених, 1 день для незнайдених); `--refresh-online` обходить кеш.

## Ланцюг джерел (конверти FFF, офлайн)

TEZAUR — другий крок ланцюга, що веде від сканованого документа до цитованого джерела без мережі:
`legatorocr scan.png --ocr --author "Name, Given" --fff-year 1999 --fff-out doc.fff.json` -> `tezaur ingest --fff-in doc.fff.json` -> `tezaur bib --fff-out bib.fff.json` -> `veriga --fff-in bib.fff.json --fff-out checked.fff.json` -> AcademiSearch (Library -> Receive).

- `ingest --fff-in FILE` (можна повторювати) приймає конверт типу `document/ocr` (текст по сторінках, автор, рік, SHA-256 скану), `text/plain` або `text/markdown`. Конверт копіюється до `fff-inbox/` поруч з індексом, поруч з індексом записується запис BibTeX `fff-<key>.bib` (автор, рік, назва, `note = sha256:…`), а сторінки індексуються, тож цитування `[@key, p. N]` працюють, і `tezaur audit` може їх перевірити. Прості файли `.fff.json` у теці, переданій `ingest`, також індексуються.
- `bib --fff-out FILE` (або `--to fff`) записує бібліографію як конверт `citation/csl` для VERIGA або AcademiSearch.
- Обмеження: помилки OCR у тексті індексуються як є; автор/рік запису — це те, що було подано попередньому кроку, вони не перевіряються; формат конверта описано в `docs/FFF-ENVELOPE.md` у github.com/chiuta/chiuta.github.io.

## Портативна версія (формат PortableApps.com)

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

Запуск `tezaur.exe` без команди відкриває інтерактивний режим. Документи всередині `Data/` зберігаються за
відносним шляхом, тож теку можна переносити між дисками та комп'ютерами. Нічого не записується в реєстр,
`%APPDATA%` чи профіль користувача. Якщо ви використовуєте Jan замість Ollama, Jan зберігає власну теку даних (її можна
перенести в налаштуваннях Jan); портативною є лише сторона TEZAUR.

## Версія з одного HTML-файлу

`tezaur.html` — та сама ідея в одному офлайн-файлі: відкрийте його в браузері, додайте свої файли, вкажіть Ollama / Jan /
LM Studio. Пошук BM25 (без ембедингів), ask / compare / gaps / summarize / outline / draft / flashcards, BibTeX,
перевірка цитат, експорт в Anki. Індекс зберігається в браузері (IndexedDB). Для PDF потрібен pdf.js, який один раз завантажується з CDN.
Сервер моделей має дозволяти доступ з браузера (CORS): Ollama `OLLAMA_ORIGINS=*`, Jan → Local API Server → CORS.

### Інші способи запуску

Див. `variants/README.md`: сервер MCP, розширення для браузерів (Chrome/Firefox), настільні застосунки Electron і Tauri, `.deb`, Docker,
YunoHost, плагіни для DokuWiki / WordPress / MediaWiki / Vim / Neovim / Emacs / Sublime / Notepad++ / Obsidian / VS Code / Joplin / Logseq /
Zotero / LibreOffice / Google Docs / Calibre, боти для Slack / Discord / WhatsApp / Telegram / Matrix / електронної пошти, клієнти PyPI + npm, рецепти для systemd / Helm /
Raspberry Pi / Termux / NixOS та **Mesh** (однорангова взаємодія між дослідниками, `variants/MESH.md`) — з чесним станом для кожного.

### Android / телефон

- **`pwa/`**: та сама сторінка як вебзастосунок, що встановлюється (маніфест + service worker). Покладіть теку на будь-який HTTPS-хост
  (наприклад, ваш YunoHost) і скористайтеся Chrome → «Встановити застосунок». Працює офлайн після першого відвідування (сторінка та читання PDF; сервер моделей окремий, а диктування в браузері під час використання завантажує свою модель з інтернету).
- **`android/`**: невеликий проєкт WebView, що вбудовує `tezaur.html` в APK. Локальний набір інструментів не потрібен:
  GitHub → Actions → *android-apk* → Run workflow → завантажте `Tezaur-apk` (підписаний налагоджувальним ключем, придатний до встановлення). Або відкрийте
  `android/` в Android Studio. **Ще не зібрано й не запущено** (SDK не можна завантажити в моєму пісочному середовищі).
  Сервер моделей має бути доступним з телефону (Ollama / Jan на вашому ПК, та сама мережа Wi-Fi) з увімкненим CORS.

## Перевірки, яких не дає жоден інший інструмент (та їхні межі)

- **`audit`** читає вашу чернетку, знаходить кожне цитування в стилі pandoc `[@key, p. 3]`, переглядає *цю сторінку* *цього джерела* і повідомляє про речення, які
  сторінка не підтверджує (`unsupported`, `weak`), імовірнішу сторінку (`wrong-page`), ключі, що не відповідають жодному документу, сторінки за межами довжини документа,
  довгі твердження без цитування та лапки, текст у яких не збігається дослівно з джерелом. Це перевірка за перетином термінів: переказ, що
  використовує інші слова, отримає низьку оцінку, а речення, що повторює правильні слова з хибним змістом, отримає високу. Вона підказує, де відкрити книгу.
- **`audit --semantic`** (v0.3) для кожного цитованого речення питає вашу локальну модель, чи говорить уривок те саме (SUPPORTS / PARTIAL / CONTRADICTS / UNRELATED).
  Вона може врятувати правильний переказ і виявити заперечення, яке пропускає збіг слів; кожен вердикт, який вона змінює, позначається в примітці як `[model]`.
  Вона настільки хороша, наскільки хороша модель, яку ви запускаєте, і тут її перевіряли лише на скриптованому замінникові (див. REVIEW.md).
- **`refs`** — це облік: цитовані ключі, яких немає ні в `.bib`, ні в бібліотеці, записи `.bib` та індексовані документи, яких ваш текст ніколи не цитує.
  `refs --online`, `lit` і `oai` (збір OAI-PMH за URL сховища, який ви вказали) — **єдині** команди, що звертаються до інтернету (OpenAlex, Crossref; `TEZAUR_MAILTO` для їхнього ввічливого пулу;
  `TEZAUR_OPENALEX` / `TEZAUR_CROSSREF` для вказання дзеркала). Вони ніколи не запускаються неявно й виводять повідомлення перед надсиланням будь-чого.
- **Таблиці та рівняння в PDF** (v0.4): `ingest` зберігає таблицю цілою як один уривок Markdown (спочатку підпис, заголовок повторюється, якщо її треба розділити) і записує
  відображувані рівняння як `[equation] $$ LaTeX $$ (eq. N)`; `tezaur tables FILE [--csv|--json|-o DIR]` і `tezaur equations FILE` експортують їх. Двоколонкові сторінки читаються колонка за колонкою.
  Це **евристика над текстовим шаром poppler** (потрібен `pdftotext`; без нього ingest переходить на простий текст): колонки відновлюються за проміжками з 2+ пробілів,
  тож дуже щільні таблиці, об'єднані/багаторядкові клітинки, таблиці-зображення, складені дроби, матриці та нижні/верхні індекси (сплощені: `pi ti`) не відновлюються. Вона не замінює модель OCR на кшталт Nougat або MinerU.
- **`eval`** перетворює «пошук, здається, працює нормально» на числа на ваших власних запитаннях.
- Індекс пошуку зберігає кеш BM25 поруч з файлом індексу (`<index>.bm25`, автоматично перебудовується, коли змінюється бібліотека): пошук через CLI по 6 млн слів прискорився з ~4,5 с до ~0,2 с (повторно виміряно 2026-10-30 на 6 млн синтетичних слів у цьому пісочному середовищі; перший пошук після ingest платить ~4,5 с за побудову кешу).
- **`coverage`** і **`novelty`** порівнюють план або новий текст з тим, що справді містить ваша бібліотека.
- **Квитанції** (`ask --receipt`): SHA-256 від запитання, моделі, відповіді та кожного уривка; `receipt` пізніше перевіряє його та те, що ці уривки досі існують у незмінному вигляді
  в індексі. Якщо задано `TEZAUR_RECEIPT_KEY`, вони також містять HMAC. Це свідчення втручання, а не підпис особи і не доказ того, що відповідь правдива.
  `declare` перетворює квитанції на простий висновок про використання ШІ (румунською або англійською) з рядком, який ви маєте підтвердити самі.
- **Блокноти**: `%load_ext tezaur_client.magics` у Jupyter дає `%tezaur_ask`, `%%tezaur_audit`, `%%tezaur_coverage`; `python -m tezaur_client.notebook thesis.ipynb` перевіряє прозовий текст блокнота.

Див. [COMPETITION.md](COMPETITION.md), щоб порівняти його з сучасними інструментами, і [REVIEW.md](REVIEW.md) — виміряний, непідсолоджений огляд того, що доведено, а що ні (числа точності audit, масштаб, результати перевірки безпеки).

## Чесні обмеження

- **Не автор дисертації.** Він складає чернетки з ваших джерел; аргументація, структура та перевірка залишаються за вами.
- Перевірка цитат механічна: вона виявляє неіснуючі номери уривків і нецитовані довгі абзаци,
  але не може сказати, чи цитований уривок справді підтверджує речення. **Відкрийте сторінку.**
- `summarize` переносить посилання на сторінки через кілька викликів моделі; TEZAUR перевіряє, що вони існують у документі,
  а не що кожне прикріплене до правильного речення. Перевіряйте вибірково.
- `gaps` бачить лише знайдені уривки: він повідомляє, що ці уривки залишають відкритим, а не все, чого бракує.
- Малі моделі переказують вільно. Більші моделі (та повільніші запуски) помітно вірніші.
- Скановані PDF спершу потребують OCR (наприклад, `ocrmypdf`); про них повідомляється як про «без текстового шару».
- EPUB/DOCX не мають номерів сторінок, тож їхні цитування не містять сторінки. Розділи EPUB читаються в порядку spine самої книги.
- Фрагменти — це вікна приблизно по 200 слів (перекриття 40), розрізані на межах речень, без урахування розділів. Таблиці та рівняння в PDF відновлюються лише евристично (див. вище).
- Якість пошуку — це стеля: якщо `search` не виводить потрібний уривок, `ask` не може його використати.

- **Flashcards** залишають картку, лише якщо її відповідь цитує наявний уривок; решта відкидаються та підраховуються.
  `.tsv` має рядки заголовка `#separator:tab` / `#html:false` і дві колонки (лицьова сторона, зворот + джерело); я не міг
  перевірити імпорт у самому Anki.
- **Види чернеток** змінюють завдання на писання, а не правила: кожен вид і далі цитує уривки, а `introduction`
  залишає ваші власні цілі як заповнювач `[AUTHOR: …]`, замість того щоб вигадувати їх.

## Звідки взялися ідеї

Розглянуто: AnythingLLM, GPT4All LocalDocs, Kotaemon, Khoj, NotebookLM, PrivateGPT, помічники на основі Zotero та
(тепер занедбаний) дистрибутив Linux для студентів UberStudent. З UberStudent: меню, організоване за академічними навичками
(читати / досліджувати / писати / вчитися — розкладка `/help`), навчальні засоби навколо Anki, шаблони для академічних робіт
(`draft --kind`) і посібник першого запуску (`doctor`, підказка «наступний крок»). UberStudent також запускався наживо з USB-накопичувача,
для чого й призначена портативна структура.

## CI

- `.github/workflows/ci.yml` — після кожного push/PR: збірка, `cargo test`, збірка всіх плагінів і запуск усього інтеграційного набору (`variants/tests/run-all.sh`, з установленими poppler і pdflatex, щоб тести PDF виконувалися); також збирає й тестує на Windows і macOS.
- `.github/workflows/release.yml` — вручну або за тегом `v*`: CLI (3 ОС), .deb, .rpm, Electron, Tauri, інсталятор Windows, розширення, Obsidian/VS Code/Office, Capacitor APK та кожен плагін/інтеграція (`variants/build-plugins.sh`); за тегом завершальне завдання додає всі артефакти та `SHA256SUMS.txt` до випуску на GitHub.
- `portable.yml`, `android.yml`, `docker.yml`, `pages.yml` — тека Windows PortableApps, Android, образ Docker, PWA на GitHub Pages.

**Жоден із цих робочих процесів ще не запускався на GitHub** (лише їхні кроки виконувалися локально на Linux); очікуйте, що під час першого запуску доведеться виправляти шлях або відсутній пакет, особливо для Windows, macOS, Electron, Tauri, iOS та Android.

## Свідомо не створено

- **Збереження відповідей моделі назад у бібліотеку як джерел**: наступна відповідь тоді могла б цитувати власний
  попередній текст моделі як доказ. Зберігайте чернетки через `-o` і приймайте їх у індекс, лише якщо погоджуєтеся на це.
- **Хмарні сервіси ембедингів / переранжування**: суперечить меті локального інструмента. Локальний переранжувач — можливе
  майбутнє доповнення.

## Тести

`cargo test` (61 тест, зокрема вектори SHA-256/HMAC і логіка audit/receipt) та `variants/tests/run-all.sh` — токенізатор/діакритика, BM25, злиття рангів, фільтр документів, розбиття на фрагменти, читання DOCX/EPUB, розбір
і зіставлення BibTeX, розбір цитувань і переписування сторінок, розбір REPL, портативна структура та клієнт моделі
для обох протоколів (Ollama NDJSON, OpenAI SSE) проти фіктивних серверів у тому ж процесі.

## Ліцензія

MIT © 2026 Alexio (https://trom.tf) — див. [LICENSE](LICENSE).

## Еталонний тест аудиту цитат і перевірка посилань

`python3 variants/tests/audit_bench.py target/release/tezaur --check` вимірює механічний `audit` на 24 вигаданих уривках x 7 видах тверджень = 168 перевірок (дослівно, переказ, число, записане інакше, змінене число чи слово, заперечення, хибне джерело, непов'язане). Він **синтетичний і побудований за шаблонами**: показує, що лексична перевірка може й не може побачити, а не точність на реальних дисертаціях. Останній запуск:

| Вид твердження | Очікувано | Правильно | Частка |
|---|---|---|---|
| verbatim | має бути прийнято | 24/24 | 100 % |
| paraphrase | передається людині (не оцінюється) | 24/24 | 100 % |
| figure-form | має бути прийнято | 22/24 | 92 % |
| figure-swap | має бути позначено | 19/19 | 100 % |
| negation | має бути позначено | 1/24 | 4 % |
| wrong-source | має бути позначено | 24/24 | 100 % |
| unrelated | має бути позначено | 24/24 | 100 % |
| word-swap | має бути позначено | 2/5 | 40 % |

Загалом: повнота позначення там, де треба, 73 % (70/96); точність 97 % (70/72); хибні тривоги на правильних твердженнях 2/48.

Як це читати: хибні джерела, непов'язані речення та змінені числа виявляються; заперечення та окремі замінені слова **не** виявляються (використовуйте `audit --semantic` з локальною моделлю, якість якої з реальною моделлю не перевірена); переказ за задумом передається людині.

`tezaur audit draft.md --online [--fail]` додатково перевіряє, що кожне цитоване джерело існує і не відкликане (OpenAlex/Crossref). Це вмикається за бажанням, виводить у stderr, що надсилає, і надсилає лише DOI/назву цитованих записів `.bib`. Перевірено на імітованих сервісах; реальні сервіси були недоступні з пісочниці розробки.

## Використання мережі та зовнішні інструменти

pdf.js 3.11.174 (Apache-2.0) вбудовано локально в PWA (`pwa/vendor/pdfjs`, кешується його service worker), у розширення для браузера (`variants/build-extension.sh` копіює його, а `build-web.py --local-pdfjs` вказує на нього сторінці) і у варіант для YunoHost; одно-файловий `tezaur.html` та інші оболонки, зібрані за допомогою `build-web.py`, завантажують його з jsDelivr із хешем Subresource Integrity (робочий процес PDF не перевіряється на цілісність). transformers.js (jsDelivr, динамічний імпорт, SRI неможливий) і модель Whisper tiny (Hugging Face) усе ще завантажуються з інтернету; боти пересилають повідомлення через сторонні сервіси. Тому «локально» стосується ваших документів та індексу пошуку, а не кожного варіанта в будь-який момент. Функції PDF та OCR потребують установлених `pdftotext`, `pdftoppm` і `tesseract`. Рекомендовані моделі (`llama3.1:8b`, `bge-m3`) не входять до складу і мають власні ліцензії (Llama 3.1 має власну ліцензію спільноти з обмеженнями використання). Походження: `docs/clean-room/PROVENANCE.md`.

## Підтримка

Trade-free: без стеження, без реклами. Якщо це корисно вам, ви можете підтримати автора: https://buymeacoffee.com/echo.of.the.strings

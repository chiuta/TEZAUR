# TEZAUR

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · **Русский** · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

Версия: 0.6.0 · Последнее обновление: 2026-11-22

Локальный исследовательский помощник для написания диссертации, опирающийся на цитаты. Один исполняемый файл на Rust.
Ваши книги и статьи остаются на вашем компьютере: ничего никуда не отправляется, пока вы не запустите одну из онлайн-команд, включаемых по желанию (см. «Использование сети»).

```
PDF / EPUB / DOCX / txt ──► chunk (page-tagged) ──► index (BM25 + optional embeddings)
   question or section title ──► retrieve ──► local model writes ONLY from the excerpts, with [n] citations
                                             └─► post-check flags invented citations, builds the reference list
```

## Почему поиск, а не «обучение на книгах»

Ноутбук не способен дообучить модель на целой библиотеке, а дообученная модель всё равно выдумывала бы
источники. Поиск даёт обратную гарантию: каждое утверждение указывает на фрагмент (файл + страница), который вы
можете открыть и проверить, а модель вынуждена сказать, чего в библиотеке *нет*.

## Установка из репозиториев пакетов (собираются и публикуются CI при каждом push)

При каждом push эти репозитории пересобираются на GitHub Pages, и перед публикацией из них выполняется установка в чистых контейнерах (см. `.github/workflows/pages.yml`).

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
Подпись: репозитории подписываются GPG только после того, как сопровождающий добавит секрет `GPG_PRIVATE_KEY` (см. `deploy/signing/README.md`); до тех пор они не подписаны. Механизм проверяется в CI с одноразовым ключом. Архивы релизов и файлы `.deb` содержат безключевые аттестации происхождения сборки Sigstore: `gh attestation verify FILE -R chiuta/TEZAUR`. Индекс F-Droid подписывается одноразовым ключом, создаваемым при каждой сборке, поэтому при его смене Android попросит переустановить приложение.

## Видеоуроки

13 коротких видеоуроков (веб-приложение, CLI, таблицы/уравнения в PDF, аудит, MCP, серверный API, Mesh, установка) с субтитрами на английском, румынском, французском, итальянском, испанском, португальском, немецком и венгерском языках создаются скриптом `scripts/tutorials/make.py` (см. `scripts/tutorials/README.md`). Сами видео находятся в `assets/tutorials/` (один `.mp4` с 8 выбираемыми дорожками субтитров + по 8 `.vtt`) и воспроизводятся на странице презентации tezaur.chiuta.ro (устанавливаемое веб-приложение находится в `/app/`). Вывод терминала настоящий; модель в демонстрациях — имитация, а переводы являются непроверенными машинными переводами.

## Серверы моделей

TEZAUR нужен локальный сервер модели для ответов (но не для `search`, `sources`, `ingest`).

| `--api`  | Сервер | Адрес по умолчанию |
|----------|--------|--------------------|
| `ollama` | Ollama | `http://localhost:11434` |
| `jan`    | [Jan](https://jan.ai) — Settings → Local API Server → Start Server | `http://127.0.0.1:1337/v1` |
| `openai` | LM Studio, llama.cpp `llama-server`, vLLM… (укажите `--host`) | `http://127.0.0.1:8080/v1` |

```bash
tezaur --api jan models            # lists the model ids Jan serves; use one as --model
tezaur --api jan --model <id> ask "…"
```
Либо укажите `api = jan` и `model = <id>` в `Data/settings/tezaur.conf` (портативная версия), и флаги не понадобятся.
В Jan/LM Studio размер контекстного окна — это настройка самой модели там, а не то, что TEZAUR может запросить.
Эмбеддинги (`--embed-model`) работают, только если сервер предоставляет эндпоинт эмбеддингов; если нет, ingest сохраняет
ваши документы и поиск по ключевым словам и сообщает об этом.

## Настройка (пример с Ollama)

```bash
cargo build --release                      # binary: target/release/tezaur
ollama pull llama3.1:8b                    # generation; bigger model = better and slower
ollama pull bge-m3                         # optional: multilingual embeddings (Romanian/English/French)
tezaur ingest ~/thesis/library --embed-model bge-m3
```

Входные форматы: **pdf, docx, epub, txt, md, html, tex**. Повторный запуск `ingest` обрабатывает только новые или изменённые файлы;
после обновления TEZAUR выполните `ingest --force` один раз, чтобы заново прочитать всё с новым разбиением на фрагменты и новыми средствами чтения.
Фрагменты по возможности обрезаются на границах предложений; EPUB читаются в собственном порядке чтения книги.

## Команды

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

- `--only smith` (в интерактивном режиме: `/only smith`) ограничивает всё документами, у которых название, путь или
  цитата совпадают, — источники одной главы за раз, как рабочее пространство.
- **BibTeX**: положите экспорт Zotero / Better BibTeX в формате `.bib` рядом с индексом (в портативной версии: в любое место в `Data/`).
  Файл сопоставляется по ключу цитирования = имени файла или по полю `file` записи. После этого цитаты выглядят
  как «Smith & Doe (2019), p. 3», а список литературы содержит полные данные. Повторная индексация не нужна.
- **Предупреждение о слабом совпадении**: в режиме только по ключевым словам TEZAUR предупреждает, если лучший фрагмент покрывает менее 40 %
  слов запроса, вместо того чтобы позволять модели импровизировать на пустом месте.

Настройки (флаги / переменные окружения / `tezaur.conf`): `--api/TEZAUR_API`, `--host/TEZAUR_HOST` (для Ollama также `OLLAMA_HOST`),
`--api-key/TEZAUR_API_KEY`, `--model/TEZAUR_MODEL`, `--embed-model/TEZAUR_EMBED_MODEL`,
`--num-ctx/TEZAUR_NUM_CTX` (Ollama), `--index/TEZAUR_INDEX`, `--only`, `--bib`.

Библиографические данные и запросы (всё работает офлайн, если не указано иное):

- **Форматы**: помимо `.bib`, загружаются также файлы с расширениями `.ris` и `.csl.json` в папке библиографии
  (`--bib file.json` явно загружает любой файл CSL JSON). Типы источников сопоставляются через CSL JSON;
  читаются `@string` BibTeX, конкатенация через `#` и наследование через `crossref`. DOI, ISBN, ISSN и идентификаторы ORCID iD
  извлекаются, а их контрольные цифры проверяются; `--unify-duplicates` позволяет записям с одинаковым DOI/ISBN
  откликаться на ключи цитирования друг друга.
- **Фразы и близость** (по желанию): с `--phrases` (или `TEZAUR_PHRASES=1`) `"exact phrase"` в `search`, `ask` и
  API ищет слова в заданном порядке, а `"a b"~5` — в пределах 5 слов друг от друга; фрагменты без этой фразы
  отбрасываются, а неверно составленный `~k` останавливает запрос с ошибкой. Без этого флага кавычки — обычные
  знаки препинания, как и прежде, поэтому вопросы на естественном языке с кавычками сохраняют частичные совпадения.
  Сопоставление не зависит от диакритики, регистра и формы Unicode (кэш BM25 один раз перестраивается после обновления).
- **Локаторы** в `audit`: `[@key, p. 3]`, `pp. 3-5`, `p. 12 ff.`, римские цифры, метки `ch.`/`sec.`; диапазон
  проверяется по каждой названной в нём странице (`page-out-of-range`, `bad-range`).
- **EPUB**: печатные номера страниц (page-list / `epub:type="pagebreak"`) используются как номера страниц, если они есть в книге.
- **Квитанции**: `ask --receipt` записывает `tezaur-receipt/1`, как и раньше. Задайте `TEZAUR_RECEIPT_FORMAT=2`, чтобы записывать
  `tezaur-receipt/2` (одинаково в CLI, HTTP API и MCP): тогда контрольная сумма и необязательный HMAC (`TEZAUR_RECEIPT_KEY`)
  вычисляются по канонической форме RFC 8785, так что переформатирование файла не имеет значения. Документы именуются по SHA-256
  (записывается при ингестии в новый файл `<index>.sha256` рядом с индексом; сам файл индекса побайтово идентичен
  прежнему, а дополнительный файл записывается только при записи индекса, но не командами только для чтения). Документы, уже
  находящиеся в индексе, построенном без него, помечаются как «weak identity» («слабая идентичность») до повторного ингеста с `--force`; обычный `ingest` неизменённых
  файлов его не добавляет. `PUT`/`GET /api/index` копируют только файл индекса, поэтому синхронизированная копия не содержит идентификаторов SHA-256.
  Обе версии квитанций проверяются независимо от того, какой формат выбран в данный момент.
- **Вежливость к Crossref** (`refs --online`, `lit`): `--mailto you@example.org` (или `TEZAUR_MAILTO`) помещает ваш адрес
  в User-Agent для «вежливого пула» Crossref; запросы следуют заголовкам ограничения частоты сервера, отступают при 429, прекращаются при 403,
  а ответы кэшируются на диске (30 дней для найденных, 1 день для ненайденных); `--refresh-online` обходит кэш.

## Цепочка источников (конверты FFF, офлайн)

TEZAUR — второй шаг цепочки, которая без сети превращает отсканированный документ в цитируемую ссылку:
`legatorocr scan.png --ocr --author "Name, Given" --fff-year 1999 --fff-out doc.fff.json` -> `tezaur ingest --fff-in doc.fff.json` -> `tezaur bib --fff-out bib.fff.json` -> `veriga --fff-in bib.fff.json --fff-out checked.fff.json` -> AcademiSearch (Library -> Receive).

- `ingest --fff-in FILE` (можно повторять) принимает конверт типа `document/ocr` (текст по страницам, автор, год, SHA-256 скана), `text/plain` или `text/markdown`. Конверт копируется в `fff-inbox/` рядом с индексом, рядом с индексом записывается запись BibTeX `fff-<key>.bib` (автор, год, название, `note = sha256:…`), а страницы индексируются, так что цитаты `[@key, p. N]` работают и `tezaur audit` может их проверить. Обычные файлы `.fff.json` в папке, переданной в `ingest`, тоже индексируются.
- `bib --fff-out FILE` (или `--to fff`) записывает библиографию как конверт `citation/csl` для VERIGA или AcademiSearch.
- Ограничения: ошибки OCR в тексте индексируются как есть; автор/год записи — то, что было передано предыдущему шагу, они не проверяются; формат конверта описан в `docs/FFF-ENVELOPE.md` в github.com/chiuta/chiuta.github.io.

## Портативная версия (формат PortableApps.com)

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

Запуск `tezaur.exe` без команды открывает интерактивный режим. Документы внутри `Data/` хранятся по
относительному пути, поэтому папку можно переносить между дисками и компьютерами. Ничего не записывается в реестр,
`%APPDATA%` или профиль пользователя. Если вы используете Jan вместо Ollama, Jan хранит собственную папку данных (её можно
переместить в настройках Jan); портативна только часть TEZAUR.

## Версия в одном HTML-файле

`tezaur.html` — та же идея в одном офлайн-файле: откройте его в браузере, добавьте свои файлы, укажите Ollama / Jan /
LM Studio. Поиск BM25 (без эмбеддингов), ask / compare / gaps / summarize / outline / draft / flashcards, BibTeX,
проверка цитат, экспорт в Anki. Индекс хранится в браузере (IndexedDB). Для PDF нужен pdf.js, который один раз загружается из CDN.
Сервер модели должен разрешать доступ из браузера (CORS): для Ollama `OLLAMA_ORIGINS=*`, для Jan → Local API Server → CORS.

### Другие способы запуска

См. `variants/README.md`: сервер MCP, расширение для браузера (Chrome/Firefox), настольные приложения на Electron и Tauri, `.deb`, Docker,
YunoHost, плагины для DokuWiki / WordPress / MediaWiki / Vim / Neovim / Emacs / Sublime / Notepad++ / Obsidian / VS Code / Joplin / Logseq /
Zotero / LibreOffice / Google Docs / Calibre, боты для Slack / Discord / WhatsApp / Telegram / Matrix / электронной почты, клиенты PyPI + npm, рецепты для systemd / Helm /
Raspberry Pi / Termux / NixOS и **Mesh** (прямой обмен между исследователями, `variants/MESH.md`) — с честным указанием состояния каждого варианта.

### Android / телефон

- **`pwa/`**: та же страница как устанавливаемое веб-приложение (манифест + service worker). Разместите папку на любом хосте с HTTPS
  (например, на своём YunoHost) и выберите в Chrome → «Установить приложение». После первого посещения работает офлайн (страница и чтение PDF; сервер модели отдельный, а голосовой ввод в браузере при использовании загружает свою модель из интернета).
- **`android/`**: небольшой проект WebView, который упаковывает `tezaur.html` в APK. Локальные инструменты сборки не нужны:
  GitHub → Actions → *android-apk* → Run workflow → скачайте `Tezaur-apk` (подписан отладочным ключом, устанавливается). Либо откройте
  `android/` в Android Studio. **Ещё не собирался и не запускался** (SDK нельзя скачать в моей песочнице).
  Сервер модели должен быть доступен с телефона (Ollama / Jan на вашем ПК, та же сеть Wi-Fi) при включённом CORS.

## Проверки, которых нет ни в одном другом инструменте (и их ограничения)

- **`audit`** читает ваш черновик, находит каждую ссылку в стиле pandoc `[@key, p. 3]`, ищет *эту страницу* *этого источника* и сообщает о предложениях, которые
  страница не подтверждает (`unsupported`, `weak`), о более вероятной странице (`wrong-page`), о ключах, не соответствующих ни одному документу, о страницах за пределами длины документа,
  о длинных утверждениях без цитаты и о кавычках, текст в которых не совпадает с источником слово в слово. Это проверка по пересечению терминов: пересказ,
  использующий другие слова, получит низкую оценку, а предложение с теми же словами, но с неверным смыслом, получит высокую. Она подсказывает, где открыть книгу.
- **`audit --semantic`** (v0.3) спрашивает вашу локальную модель для каждого процитированного предложения, говорит ли фрагмент то же самое (SUPPORTS / PARTIAL / CONTRADICTS / UNRELATED).
  Она может спасти верный пересказ и поймать отрицание, которое пропускает совпадение слов; каждый изменённый ею вердикт помечается `[model]` в примечании.
  Она настолько хороша, насколько хороша используемая вами модель, и здесь проверялась только на заранее написанной имитации (см. REVIEW.md).
- **`refs`** — это учёт: ключи цитат, которых нет ни в `.bib`, ни в библиотеке, записи `.bib` и проиндексированные документы, которые ваш текст ни разу не цитирует.
  `refs --online`, `lit` и `oai` (сбор по OAI-PMH с указанного вами URL репозитория) — **единственные** команды, обращающиеся к интернету (OpenAlex, Crossref; `TEZAUR_MAILTO` для их «вежливого пула»;
  `TEZAUR_OPENALEX` / `TEZAUR_CROSSREF` для указания зеркала). Они никогда не запускаются неявно и перед отправкой чего-либо выводят уведомление.
- **Таблицы и уравнения в PDF** (v0.4): `ingest` сохраняет таблицу целиком как один фрагмент Markdown (сначала подпись, заголовок повторяется, если таблицу нужно разделить) и записывает
  выключные уравнения как `[equation] $$ LaTeX $$ (eq. N)`; `tezaur tables FILE [--csv|--json|-o DIR]` и `tezaur equations FILE` экспортируют их. Двухколоночные страницы читаются по колонкам.
  Это **эвристика поверх текстового слоя poppler** (нужен `pdftotext`; без него ingest переходит на обычный текст): колонки восстанавливаются по промежуткам из 2 и более пробелов,
  поэтому очень плотные таблицы, объединённые/многострочные ячейки, таблицы-изображения, многоэтажные дроби, матрицы и верхние/нижние индексы (сплющиваются: `pi ti`) не восстанавливаются. Это не заменяет модель OCR, такую как Nougat или MinerU.
- **`eval`** превращает «поиск вроде бы работает нормально» в числа на ваших собственных вопросах.
- Индекс поиска хранит кэш BM25 рядом с файлом индекса (`<index>.bm25`, автоматически перестраивается при изменении библиотеки): поиск через CLI по 6 млн слов ускорился с ~4,5 с до ~0,2 с (повторно измерено 2026-10-30 на 6 млн синтетических слов, в этой песочнице; первый поиск после ingest оплачивает построение кэша ~4,5 с).
- **`coverage`** и **`novelty`** сравнивают план или новый текст с тем, что действительно содержит ваша библиотека.
- **Квитанции** (`ask --receipt`): SHA-256 от вопроса, модели, ответа и каждого фрагмента; `receipt` позже проверяет его, а также что эти фрагменты по-прежнему существуют без изменений
  в индексе. Если задан `TEZAUR_RECEIPT_KEY`, они также содержат HMAC. Это защита от подделки, а не подпись личности и не доказательство истинности ответа.
  `declare` превращает квитанции в простое заявление об использовании ИИ (на румынском или английском) со строкой, которую вы должны подтвердить сами.
- **Блокноты**: `%load_ext tezaur_client.magics` в Jupyter даёт `%tezaur_ask`, `%%tezaur_audit`, `%%tezaur_coverage`; `python -m tezaur_client.notebook thesis.ipynb` проверяет текст блокнота.

О сравнении с современными инструментами см. [COMPETITION.md](COMPETITION.md), а об измеренной, нелицеприятной оценке того, что доказано и что нет (точность аудита, масштаб, результаты проверки безопасности), — [REVIEW.md](REVIEW.md).

## Честные ограничения

- **Это не автор диссертации.** Он составляет черновики по вашим источникам; аргументация, структура и проверка остаются за вами.
- Проверка цитат механическая: она обнаруживает несуществующие номера фрагментов и длинные абзацы без цитат,
  но не может определить, действительно ли процитированный фрагмент подтверждает предложение. **Откройте страницу.**
- `summarize` переносит ссылки на страницы через несколько вызовов модели; TEZAUR проверяет, что они существуют в документе,
  но не что каждая привязана к нужному предложению. Проверяйте выборочно.
- `gaps` видит только извлечённые фрагменты: он сообщает, что эти фрагменты оставляют открытым, а не всё, чего не хватает.
- Небольшие модели пересказывают неточно. Более крупные модели (и более медленная работа) заметно точнее.
- Отсканированные PDF сначала требуют OCR (например, `ocrmypdf`); о них сообщается как о «no text layer».
- В EPUB/DOCX нет номеров страниц, поэтому их цитаты не содержат страницы. Главы EPUB читаются в собственном порядке spine книги.
- Фрагменты — это окна по ~200 слов (перекрытие 40), обрезанные на концах предложений, без учёта глав. Таблицы и уравнения в PDF восстанавливаются только эвристически (см. выше).
- Качество поиска — потолок: если `search` не выводит нужный фрагмент, `ask` не сможет его использовать.

- **Карточки** сохраняют карточку, только если её ответ ссылается на существующий фрагмент; остальные отбрасываются и подсчитываются.
  В `.tsv` есть строки заголовка `#separator:tab` / `#html:false` и два столбца (лицевая сторона, оборот + источник); я не мог
  проверить импорт в самом Anki.
- **Виды черновиков** меняют задание на написание, но не правила: каждый вид по-прежнему цитирует фрагменты, а `introduction`
  оставляет ваши собственные цели в виде заполнителя `[AUTHOR: …]`, а не выдумывает их.

## Откуда взялись идеи

Изучены: AnythingLLM, GPT4All LocalDocs, Kotaemon, Khoj, NotebookLM, PrivateGPT, помощники на основе Zotero и
(ныне заброшенный) дистрибутив Linux для студентов UberStudent. От UberStudent взяты: меню, организованное по академическим навыкам
(читать / исследовать / писать / учиться — структура `/help`), учебные средства на основе Anki, шаблоны для академических работ
(`draft --kind`) и руководство первого запуска (`doctor`, подсказка «следующий шаг»). UberStudent также запускался напрямую с USB-накопителя,
для чего и предназначена портативная структура.

## CI

- `.github/workflows/ci.yml` — при каждом push/PR: сборка, `cargo test`, сборка всех плагинов и запуск всего набора интеграционных тестов (`variants/tests/run-all.sh`, с установленными poppler и pdflatex, чтобы выполнялись тесты PDF); также сборка и тесты на Windows и macOS.
- `.github/workflows/release.yml` — вручную или по тегу `v*`: CLI (3 ОС), .deb, .rpm, Electron, Tauri, установщик Windows, расширения, Obsidian/VS Code/Office, Capacitor APK и все плагины/интеграции (`variants/build-plugins.sh`); по тегу завершающая задача прикрепляет все артефакты и `SHA256SUMS.txt` к релизу GitHub.
- `portable.yml`, `android.yml`, `docker.yml`, `pages.yml` — папка Windows PortableApps, Android, образ Docker, PWA на GitHub Pages.

**Ни один из этих рабочих процессов ещё не запускался на GitHub** (локально на Linux проверялись только их шаги); при первом запуске ожидайте необходимости поправить путь или недостающий пакет, особенно для Windows, macOS, Electron, Tauri, iOS и Android.

## Намеренно не реализовано

- **Сохранение ответов модели обратно в библиотеку как источников**: тогда следующий ответ мог бы цитировать
  прежний текст самой модели как доказательство. Сохраняйте черновики с `-o` и индексируйте их, только если вы принимаете этот риск.
- **Облачные сервисы эмбеддингов / переранжирования**: противоречат смыслу локального инструмента. Локальный переранжировщик — возможное
  будущее дополнение.

## Тесты

`cargo test` (61 тест, включая векторы SHA-256/HMAC и логику audit/receipt) и `variants/tests/run-all.sh` — токенизатор/диакритика, BM25, слияние рангов, фильтр документов, разбиение на фрагменты, чтение DOCX/EPUB, разбор и сопоставление
BibTeX, разбор цитат и переписывание страниц, разбор REPL, портативная структура и клиент модели
для обоих протоколов (Ollama NDJSON, OpenAI SSE) на фиктивных серверах внутри процесса.

## Лицензия

MIT © 2026 Alexio (https://trom.tf) — см. [LICENSE](LICENSE).

## Тест аудита цитат и проверка ссылок

`python3 variants/tests/audit_bench.py target/release/tezaur --check` измеряет механический `audit` на 24 выдуманных фрагментах x 7 видов утверждений = 168 проверок (дословное, пересказ, число, записанное иначе, изменённое число или слово, неверный источник, не связанное). Он **синтетический и построен по шаблонам**: показывает, что лексическая проверка может и не может увидеть, но не точность на реальных диссертациях. Последний запуск:

| Вид утверждения | Ожидается | Верно | Доля |
|---|---|---|---|
| verbatim | должно приниматься | 24/24 | 100 % |
| paraphrase | передаётся человеку (не оценивается) | 24/24 | 100 % |
| figure-form | должно приниматься | 22/24 | 92 % |
| figure-swap | должно помечаться | 19/19 | 100 % |
| negation | должно помечаться | 1/24 | 4 % |
| wrong-source | должно помечаться | 24/24 | 100 % |
| unrelated | должно помечаться | 24/24 | 100 % |
| word-swap | должно помечаться | 2/5 | 40 % |

Итого: полнота пометки того, что должно быть помечено, 73 % (70/96); точность 97 % (70/72); ложные тревоги на верных утверждениях 2/48.

Как читать: неверные источники, не связанные предложения и изменённые числа обнаруживаются; отрицания и одиночные подменённые слова **не** обнаруживаются (используйте `audit --semantic` с локальной моделью, качество которой с реальной моделью не проверялось); пересказы по замыслу передаются человеку.

`tezaur audit draft.md --online [--fail]` дополнительно проверяет, что каждая процитированная ссылка существует и не отозвана (OpenAlex/Crossref). Это включается по желанию, выводит в stderr то, что отправляет, и отправляет только DOI/название процитированных записей `.bib`. Проверено на имитационных сервисах; реальные сервисы были недоступны из песочницы разработки.

## Использование сети и внешние инструменты

pdf.js 3.11.174 (Apache-2.0) локально включён в PWA (`pwa/vendor/pdfjs`, кэшируется его service worker), в расширение для браузера (`variants/build-extension.sh` копирует его, а `build-web.py --local-pdfjs` направляет страницу на него) и в вариант для YunoHost; одиночный файл `tezaur.html` и другие обёртки, собираемые с помощью `build-web.py`, загружают его из jsDelivr с хешем Subresource Integrity (рабочий процесс PDF не проверяется на целостность). transformers.js (jsDelivr, динамический импорт, SRI невозможен) и модель Whisper tiny (Hugging Face) по-прежнему загружаются из интернета; боты пересылают сообщения через сторонние сервисы. Поэтому «локально» относится к вашим документам и индексу поиска, а не ко всем вариантам в любой момент. Для функций PDF и OCR нужны установленные `pdftotext`, `pdftoppm` и `tesseract`. Рекомендуемые модели (`llama3.1:8b`, `bge-m3`) не входят в поставку и имеют собственные лицензии (у Llama 3.1 собственная лицензия сообщества с ограничениями на использование). Происхождение: `docs/clean-room/PROVENANCE.md`.

## Поддержка

Без торговли: без отслеживания, без рекламы. Если это вам полезно, вы можете поддержать автора: https://buymeacoffee.com/echo.of.the.strings

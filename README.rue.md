# TEZAUR

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · **Русиньскый язык** · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

Верзия: 0.6.0 · Остатнє актуализованя: 2026-11-22

Локални дослідницькый асистент на писанє дипломовей роботы, основаный на цитованю жридел. Єден бинарный субор у Rust.
Вашы книжкы и статї остануть на вашім компјутеру: ниц ся нияк не шлё, поки не започнете єдну з опцийных онлајн командох (позерьте „Хаснованє мрежі“).

```
PDF / EPUB / DOCX / txt ──► chunk (page-tagged) ──► index (BM25 + optional embeddings)
   question or section title ──► retrieve ──► local model writes ONLY from the excerpts, with [n] citations
                                             └─► post-check flags invented citations, builds the reference list
```

## Чому пошуковане, а не „тренованє на книжкох“

Лаптоп не може дотунговати модел на цілій библиотеки, а дотунгованый модел бы і так выдумовав
жридла. Пошуковане дає протилежну ґаранцію: кажде твердзеня указує на уривок (субор + сторінка), котрый
можете отворити и проверити, а модел є змушеный повісти, чого библиотека *не* містит.

## Інсталація з репозиторийох пакетох (будованых и публикованых CI при каждім push-у)

Кажде push-ованє переберат тоты репозиторийы на GitHub Pages и перед публикаціёв з них інсталує у чістых контејнерох (позерьте `.github/workflows/pages.yml`).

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
Подписованє: репозиторийы ся подписують GPG-ом лем коли ґазда додасть тайну `GPG_PRIVATE_KEY` (позерьте `deploy/signing/README.md`); до того часу суть неподписаны. Механизм ся тестує у CI з єднораз хаснованым ключом. Архивы выданя и суборы `.deb` носять безключові Sigstore атестації походжіня build-у: `gh attestation verify FILE -R chiuta/TEZAUR`. Індекс F-Droid ся подписує єднораз хаснованым ключом, котрый ся ґенерує при каждім build-у, тому Android попросит нову інсталацію, коли ся зміни.

## Відео туторіалы

13 коротких туторіалох (веб-апликація, CLI, табулькы/рівнованя у PDF, аудит, MCP, API сервера, Mesh, інсталація) з титлами по анґлицки, румунски, французски, талијански, шпаньолски, португальски, нимецки и мадярски ґенеруює `scripts/tutorials/make.py` (позерьте `scripts/tutorials/README.md`). Самы відеа суть у `assets/tutorials/` (єден `.mp4` з 8 выбераными стопами титлох + 8 `.vtt`) и грают ся на презентачній сторінці, tezaur.chiuta.ro (інсталовательна веб-апликація є під `/app/`). Выступ терміналу є правдивый; модел у демонстраціях є імітація (mock), а переклады суть неперевірены машинны переклады.

## Бекенды моделох

TEZAUR потребує локалный сервер моделя на одповіди (не на `search`, `sources`, `ingest`).

| `--api`  | Сервер | Стандардна адреса |
|----------|--------|-----------------|
| `ollama` | Ollama | `http://localhost:11434` |
| `jan`    | [Jan](https://jan.ai) — Settings → Local API Server → Start Server | `http://127.0.0.1:1337/v1` |
| `openai` | LM Studio, llama.cpp `llama-server`, vLLM… (дайте `--host`) | `http://127.0.0.1:8080/v1` |

```bash
tezaur --api jan models            # lists the model ids Jan serves; use one as --model
tezaur --api jan --model <id> ask "…"
```
Або впишьте `api = jan` и `model = <id>` до `Data/settings/tezaur.conf` (портабилна верзия), жебы прапорцї не были потребны.
У Jan/LM Studio є контекстне окно наставлїньом моделя там, а не чимось, о цо TEZAUR може просити.
Embeddings (`--embed-model`) роблячі лем кеды сервер понукат ендпоінт на embeddings; кеды не, ingest задержи
ваши документы и пошуковане по ключовых словах и повість о тім.

## Наставліня (примір з Ollama)

```bash
cargo build --release                      # binary: target/release/tezaur
ollama pull llama3.1:8b                    # generation; bigger model = better and slower
ollama pull bge-m3                         # optional: multilingual embeddings (Romanian/English/French)
tezaur ingest ~/thesis/library --embed-model bge-m3
```

Входы: **pdf, docx, epub, txt, md, html, tex**. Повторне запущаня `ingest` обробя лем нові або змінены суборы;
по актуализації TEZAUR запустьте єднораз `ingest --force`, жебы ся вшытко наново чітало з новшым діленём на уривкы и новшыма чітачами.
Уривкы ся по можливости режу на границях речінь; EPUB ся чітають у властнім порядку чітаня книжкы.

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

- `--only smith` (у интерактивнім режимі: `/only smith`) обмедзує вшытко на документы, чий наслов, шлях або
  цитація пасує — жридла єдного розділу наєдно, як робочій простор.
- **BibTeX**: ложьте експорт `.bib` з Zotero / Better BibTeX коло індексу (у портабилній верзії: дзе-коли у `Data/`).
  Субор ся пріподобнює по ключу цитованя = назві субору, або по полю `file` записа. Цитаціі потім выглядають так:
  „Smith & Doe (2019), с. 3“, а список літератури має повны дата. Нове індексованє не є потребне.
- **Выстерїганя о слабім пасованю**: у режимі лем з ключовыма словами TEZAUR выстерігат, кеды найлїпшый уривок покрывать меней як 40%
  терминох запиту, замісць жебы дозволив моделю імпровізовати коло нічого.

Наставліня (прапорцї / променливы середовіска / `tezaur.conf`): `--api/TEZAUR_API`, `--host/TEZAUR_HOST` (Ollama тыж `OLLAMA_HOST`),
`--api-key/TEZAUR_API_KEY`, `--model/TEZAUR_MODEL`, `--embed-model/TEZAUR_EMBED_MODEL`,
`--num-ctx/TEZAUR_NUM_CTX` (Ollama), `--index/TEZAUR_INDEX`, `--only`, `--bib`.

Вход бібліоґрафії и запиты (вшытко офлајн, кеды не є повідане інакше):

- **Формати**: окрем `.bib` ся заладовують тыж суборы з закінченём `.ris` и `.csl.json` у теці бібліоґрафії
  (`--bib file.json` явно заладує будь-якый субор CSL JSON). Типы жридел ся мапують через CSL JSON;
  чітають ся BibTeX `@string`, спойованя `#` и наслідованя `crossref`. DOI, ISBN, ISSN и ORCID iD
  ся выберають и їх контролны цифры ся перевіряють; `--unify-duplicates` дозволят записам з тым самым DOI/ISBN
  одповідати на ключі цитованя єден одного.
- **Фразы и близкость** (опционално): з `--phrases` (або `TEZAUR_PHRASES=1`) `"exact phrase"` у `search`, `ask` и
  API пасує словам у порядку, а `"a b"~5` у розмедзи 5 слов єдно од другого; уривкы без фразы
  ся отпадують, а похыбне `~k` запре запит з похыбком. Без прапорца ся наводзовкы чують як звычайна
  интерпункция, достоту як передтым, так же запиты у природнім языку з наводзовками задержуют свої частичны пасованя.
  Пасованє не розликує акценты, велькость літер ани форму Unicode (кеш BM25 ся по актуализації єднораз пребудує).
- **Локаторы** у `audit`: `[@key, p. 3]`, `pp. 3-5`, `p. 12 ff.`, римскы чісла, означеня `ch.`/`sec.`; розмеж
  ся перевіряє проти каждой сторінкы, котру называ (`page-out-of-range`, `bad-range`).
- **EPUB**: друковані чісла сторінок (page-list / `epub:type="pagebreak"`) ся хаснують як чісла сторінок, кеды їх книжка має.
- **Квитанції**: `ask --receipt` пише `tezaur-receipt/1`, як передтым. Наставте `TEZAUR_RECEIPT_FORMAT=2`, жебы ся писало
  `tezaur-receipt/2` (CLI, HTTP API и MCP достоту так): дайджест и опционалный HMAC (`TEZAUR_RECEIPT_KEY`)
  ся тоды ликують з каноничной форми RFC 8785, так же переформатованє субору не мать значіня. Документы ся называ через SHA-256
  (записує ся при ingest-у до нового субору `<index>.sha256` коло індексу; самый субор індексу є байт у байт такый як
  передтым, а допомочный субор ся пише лем кеды ся пише індекс, николи командами лем на чітанє). Документы, котры уж суть у
  індексі збудованім без нёго, ся означують як „weak identity“ поки ся наново не за-ingest-ують з `--force`; звычайный `ingest` незмінёных
  суборы его не додає. `PUT`/`GET /api/index` копирують лем субор індексу, так же синхронизована копія не має SHA-256 идентичности.
  Обидві верзії квитанції ся верифікують, без огляду на теперь выбраный формат.
- **Ґречность ку Crossref** (`refs --online`, `lit`): `--mailto you@example.org` (або `TEZAUR_MAILTO`) дає вашу адресу
  до User-Agent за „polite pool“ Crossref-а; запиты ся придержуют заголовкох ліміту сервера, при 429 ся одстуПуют, при 403 ся запирают,
  а одповіди ся кешують на дискові (30 дньох за влучаня, 1 день за промашкы); `--refresh-online` обходит кеш.

## Ланцуг жридел (конверты FFF, офлајн)

TEZAUR є другый крок ланцуґа, котрый веде од скенованого документа до цитовательной референції без мрежі:
`legatorocr scan.png --ocr --author "Name, Given" --fff-year 1999 --fff-out doc.fff.json` -> `tezaur ingest --fff-in doc.fff.json` -> `tezaur bib --fff-out bib.fff.json` -> `veriga --fff-in bib.fff.json --fff-out checked.fff.json` -> AcademiSearch (Library -> Receive).

- `ingest --fff-in FILE` (повторлїве) приймат конверт типу `document/ocr` (текст на сторінку, автор, рік, SHA-256 скену), `text/plain` або `text/markdown`. Конверт ся копирує до `fff-inbox/` коло індексу, коло індексу ся пише запис BibTeX `fff-<key>.bib` (автор, рік, наслов, `note = sha256:…`), а сторінкы ся індексують, так же цитаціі `[@key, p. N]` роблять и `tezaur audit` их може перевіряти. Звычайны суборы `.fff.json` у теці даній `ingest`-у ся тыж індексують.
- `bib --fff-out FILE` (або `--to fff`) пише бібліоґрафію як конверт `citation/csl`, за VERIGA або AcademiSearch.
- Обмеженя: похыбкы OCR у текстї ся індексують так як суть; автор/рік у записі суть тото, цо достал попередній крок, не перевірене; формат конверта є `docs/FFF-ENVELOPE.md` у github.com/chiuta/chiuta.github.io.

## Портабилна верзия (формат PortableApps.com)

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

Запущаня `tezaur.exe` без команды отворит интерактивный режим. Документы внутры `Data/` ся зохранюють по
релативнім шляху, так же тека ся може преношовати меджі дисками и компјутерами. Ниц ся не пише до реґістра,
до `%APPDATA%` ани до профілу хаснователя. Кеды хаснуєте Jan замісць Ollama, Jan задержує свою властну теку даных (она ся може
пресунути у наставліньох Jan); портабилна є лем страна TEZAUR.

## Верзия HTML у єднім субору

`tezaur.html` є тота сама ідея у єднім офлајн субору: отворте го у переглядачу, додайте свої суборы, укажте на Ollama / Jan /
LM Studio. Пошуковане BM25 (без embeddings), ask / compare / gaps / summarize / outline / draft / flashcards, BibTeX,
перевіряня цитацій, експорт до Anki. Індекс жіє у переглядачу (IndexedDB). PDF потребують pdf.js, котрый ся єднораз тягне з CDN.
Сервер моделя мусить дозволити приступ з переглядача (CORS): Ollama `OLLAMA_ORIGINS=*`, Jan → Local API Server → CORS.

### Іншы способы запущаня

Позерьте `variants/README.md`: MCP сервер, розшырїня за переглядач (Chrome/Firefox), десктопны апликації Electron и Tauri, `.deb`, Docker,
YunoHost, плаґіны за DokuWiki / WordPress / MediaWiki / Vim / Neovim / Emacs / Sublime / Notepad++ / Obsidian / VS Code / Joplin / Logseq /
Zotero / LibreOffice / Google Docs / Calibre, боты за Slack / Discord / WhatsApp / Telegram / Matrix / е-пошту, клієнты PyPI + npm, рецепты за systemd / Helm /
Raspberry Pi / Termux / NixOS и **Mesh** (peer-to-peer обмін меджі дослідниками, `variants/MESH.md`) — з щирым статусом за кажде.

### Android / телефон

- **`pwa/`**: тота сама сторінка як інсталовательна веб-апликація (manifest + service worker). Положьте теку на будь-якый HTTPS хост
  (напр. на ваш YunoHost) и хаснуйте Chrome → „Install app“. Робить офлајн по першій навщіві (сторінка и чітаня PDF; сервер моделя є окремо, а диктованє у переглядачу тягне свій модел з інтернету, коли ся хасную).
- **`android/`**: малый проєкт WebView, котрый пакує `tezaur.html` до APK. Не є потребный локалный набор інструментох:
  GitHub → Actions → *android-apk* → Run workflow → стягніте `Tezaur-apk` (debug-подписаный, інсталовательный). Або отворте
  `android/` у Android Studio. **Єще не збудованый ани не запущеный** (SDK ся не дасть стянути у моїм sandbox-у).
  Сервер моделя мусить быти досяжный з телефону (Ollama / Jan на вашім компјутеру, тота сама Wi-Fi) з уключеным CORS.

## Перевірки, котры не дасть жадный іншый інструмент (и їх обмеженя)

- **`audit`** чіта ваш чорновик, находит каждый `[@key, p. 3]` у стилю pandoc, глядат *тоту сторінку* *того жридла* и звіщує речіня, котры
  сторінка не покрывать (`unsupported`, `weak`), веріднішу сторінку (`wrong-page`), ключі, котры не пасують ни до єдного документа, сторінкы за довжінёв документа,
  довгы твердзеня без цитації и наводзовкы, чий текст не є слово у слово у жридлі. Є то тест перекрываня терминох: парафраза, котра
  хасная іншы слова, достане низку оцінку, а речіня, котре повторя правилны слова з зляв значінём, достане высоку. Каже вам, дзе отворити книжку.
- **`audit --semantic`** (v0.3) пытат ваш локалный модел, за каждым цитованым речінём, чі уривок повіда тото саме (SUPPORTS / PARTIAL / CONTRADICTS / UNRELATED).
  Може зачарувати правилну парафразу и зловити негацию, котру перекрыванє слов приймат; каждый вердикт, котрый зміни, є означеный `[model]` у приміткі.
  Є так добрый як модел, котрый запущате, и тут быв тестованый лем проти скриптованой замены (позерьте REVIEW.md).
- **`refs`** є бухгалтерія: цитованы ключі, котры не суть ани у `.bib`, ани у библиотеці, записы `.bib` и індексованы документы, котры ваш текст николи не цитує.
  `refs --online`, `lit` и `oai` (збераня OAI-PMH з URL репозиторія, котрый дасте) суть **едины** команды, котры ся звязують з інтернетом (OpenAlex, Crossref; `TEZAUR_MAILTO` за їх „polite pool“;
  `TEZAUR_OPENALEX` / `TEZAUR_CROSSREF` жебы указати на дзеркало). Николи ся не запущают неявно и пред посланём чогокольвек выпишуть оповіщіня.
- **Табулькы и рівнованя у PDF** (v0.4): `ingest` задержує табульку разом як єден уривок Markdown (напредок підпис, заголовок ся повторя, кеды ся мусить діліти) и пише
  выставлены рівнованя як `[equation] $$ LaTeX $$ (eq. N)`; `tezaur tables FILE [--csv|--json|-o DIR]` и `tezaur equations FILE` їх експортують. Двоколонны сторінкы ся чітають колону по колоні.
  Є то **евристика над текстовым слоём poppler-а** (потребує `pdftotext`; без нёго ingest ся верне на чістый текст): колоны ся одтворюють з проміжкох 2+ пробілох, так же барз тїсны табулькы,
  спойены/вецірядковы клітины, табулькы як образы, складены дробы, матрицы и ниж/вышшы індексы (сплощены: `pi ti`) ся не реконструюють. Не заміняє OCR модел як Nougat або MinerU.
- **`eval`** переміня „пошуковане ся видить добре“ на чісла на ваших властных питанях.
- Індекс пошуку задержує кеш BM25 коло субору індексу (`<index>.bm25`, автоматично ся пребудує кеды ся зміни библиотека): CLI пошук по 6 M слов зышов з ~4,5 с на ~0,2 с (знову змеране 2026-10-30 на 6 M синтетичных слов, у тім sandbox-у; першый пошук по ingest-у платит ~4,5 с на збудованє кеша).
- **`coverage`** и **`novelty`** порівнюють осную або новый текст з тым, цо ваша библиотека справды містит.
- **Квитанції** (`ask --receipt`): SHA-256 з питаня, модела, одповіди и каждого уривка; `receipt` потім верифікує його и же тоты уривкы єще існують незмінены
  у індексі. Кеды є наставленый `TEZAUR_RECEIPT_KEY`, носять тыж HMAC. Є то доказ о маніпуляції, а не подпис идентичности и не доказ, же одповідь є правдива.
  `declare` переміня квитанції на простое освідчіня о хаснованю AI (по румунски або анґлицки) з рядком, котрый мусите потвердзити самы.
- **Ноутбукы**: `%load_ext tezaur_client.magics` у Jupyter дає `%tezaur_ask`, `%%tezaur_audit`, `%%tezaur_coverage`; `python -m tezaur_client.notebook thesis.ipynb` аудитує прозу ноутбука.

Позерьте [COMPETITION.md](COMPETITION.md), як ся порівнює з днешніма інструментами, и [REVIEW.md](REVIEW.md) за змеране, нелестиве оцінёваня того, цо є и не є доказане (чісла точности аудиту, шкала, находы о безпеці).

## Щіры обмеженя

- **Не є писач дипломовей роботы.** Пише чорновикы з ваших жридел; аргумент, структуру и верифікацию маєте вы.
- Перевіряня цитацій є механічне: ловит неіснуючі чісла уривкох и нецитованы довгы абзацы,
  але не може повісти, чі цитованый уривок справды підпераєт речіня. **Отворте сторінку.**
- `summarize` переносит одкази на сторінкы через кілько кликаньох модела; TEZAUR перевіряє, же існують у документі,
  а не чі каждый є прив'язаный до правилного речіня. Перевірте выборово.
- `gaps` видить лем здобыты уривкы: звіщує, цо тоты уривкы лишають отвореным, а не вшытко, цо хыбує.
- Малы моделі парафразують вольно. Векшы моделі (и поволнішы запуски) суть значно вірнішы.
- Скеновані PDF потребують найперше OCR (напр. `ocrmypdf`); звіщують ся як „no text layer“.
- EPUB/DOCX не мають чісла сторінок, так же їх цитаціі не носять сторінку. Розділы EPUB ся чітають у властнім порядку книжкы (spine).
- Уривкы суть окна ~200 слов (40 перекрываня) резаны на концях речінь, без огляду на розділы. Табулькы и рівнованя у PDF ся одтворюють лем евристично (позерьте вышше).
- Якість пошуку є стеля: кеды `search` не выдобуде правилный уривок, `ask` го не може хасновати.

- **Флешкарткы** задержують карту лем кеды єй одповідь цитує існуючій уривок; остатнї ся отпадують и считують.
  `.tsv` має рядкы заголовка `#separator:tab` / `#html:false` и два колонкы (передня, задня + жридло); не міг єм
  протестовати імпорт у самім Anki.
- **Типы чорновикох** змінюють припис писаня, а не правила: каждый тип все цитує уривкы, а `introduction`
  лишат ваши властны цілі як замісник `[AUTHOR: …]`, замісць жебы їх выдумовав.

## Одкы ся взяли ідеї

Огляднуты: AnythingLLM, GPT4All LocalDocs, Kotaemon, Khoj, NotebookLM, PrivateGPT, асистенты на основі Zotero и
(уж покинута) дистрибуція Linux за студентох UberStudent. З UberStudent: меню зорґанизоване по академічных способностях
(чітати / дослідити / писати / учіти ся — розкладаня `/help`), помочі на учіня збудованы коло Anki, шаблоны за академічны роботы
(`draft --kind`) и путеводитель першого запуску (`doctor`, порада „наступный крок“). UberStudent тыж ішов наживо з USB-стіка,
за цо є портабилный розклад.

## CI

- `.github/workflows/ci.yml` — при каждім push/PR: build, `cargo test`, будова вшыткых плаґінох и запуск цілого интеґрачного набору (`variants/tests/run-all.sh`, з інсталованыма poppler и pdflatex, жебы ся PDF тесты выконали); тыж будує и тестує на Windows и macOS.
- `.github/workflows/release.yml` — руками або по теґу `v*`: CLI (3 ОС), .deb, .rpm, Electron, Tauri, інсталатор Windows, розшырїня, Obsidian/VS Code/Office, Capacitor APK и каждый плаґін/интеґрація (`variants/build-plugins.sh`); по теґу заключна задача додає вшытки артефакты и `SHA256SUMS.txt` до выданя на GitHub.
- `portable.yml`, `android.yml`, `docker.yml`, `pages.yml` — тека PortableApps за Windows, Android, образ Docker, PWA на GitHub Pages.

**Жадный з тых workflow ся єще не запущав на GitHub** (лем їх кроки ся пробовали локално на Linux); чекайте, же при першім запуску треба буде справити шлях або хыблячій пакет, особливо за Windows, macOS, Electron, Tauri, iOS и Android.

## Свідомо не збудоване

- **Зберіганя одповідей модела назад до библиотекы як жридел**: наступна одповідь бы тоды могла цитовати властный
  попередній текст модела як доказ. Зберайте чорновикы з `-o` и ingest-уйте їх лем кеды то приймате.
- **Хмарны сервісы embeddings / rerank-у**: проти ідеї локалного інструмента. Локалный reranker є можливе
  будуче додатя.

## Тесты

`cargo test` (61 тест, включно з векторами SHA-256/HMAC и логіков audit/receipt) и `variants/tests/run-all.sh` — токенайзер/діакритикы, BM25, зліч ранґох, фільтер документох, діліня на уривкы, чітаня DOCX/EPUB, парсованє
и пасованє BibTeX, парсованє цитацій и переписованє сторінок, парсованє REPL, портабилный розклад и клієнт модела
за оба протоколы (Ollama NDJSON, OpenAI SSE) проти фейкових серверох у проґрамі.

## Ліцензія

MIT © 2026 Alexio (https://trom.tf) — позерьте [LICENSE](LICENSE).

## Бенчмарк аудиту цитацій и перевіряня референцій

`python3 variants/tests/audit_bench.py target/release/tezaur --check` мерат механічный `audit` на 24 выдуманых уривках x 7 родах твердзеня = 168 перевірок (дословне, парафраза, чісло написане інакше, змінене чісло або слово, негація, зле жридло, неповязане). Є **синтетічный и збудованый з шаблонох**: указує, цо лексікална перевірка видить и не видить, а не точность на справдешніх дипломовых роботах. Остатній прогон:

| Род твердзеня | Очекуване | Правилно | Частка |
|---|---|---|---|
| verbatim | мало бы ся приняти | 24/24 | 100 % |
| paraphrase | посылає ся чоловікові (не оцінёвано) | 24/24 | 100 % |
| figure-form | мало бы ся приняти | 22/24 | 92 % |
| figure-swap | мало бы ся означити | 19/19 | 100 % |
| negation | мало бы ся означити | 1/24 | 4 % |
| wrong-source | мало бы ся означити | 24/24 | 100 % |
| unrelated | мало бы ся означити | 24/24 | 100 % |
| word-swap | мало бы ся означити | 2/5 | 40 % |

Вкупі: повнота означеня кеды мало быти означене 73 % (70/96); точность 97 % (70/72); фалшывы алармы на правилных твердзеньох 2/48.

Як то чітати: зли жридла, неповязаны речіня и змінены чісла ся ловлять; негаціі и єдиночні заміненны слова **не** (хаснуйте `audit --semantic` з локалным моделём, чия якість з справдешнім моделём не была тестована); парафразы ся посылають чоловікови за дизайном.

`tezaur audit draft.md --online [--fail]` додатково перевіряє, чі кажда цитована референція існує и не є одкликана (OpenAlex/Crossref). Є опционално, выписує на stderr цо шле и шле лем DOI/наслов цитованых записох `.bib`. Тестоване проти імітованых сервісох; справдешні сервісы не были досяжны з розвойового sandbox-у.

## Хаснованє мрежі и зовнішні інструменты

pdf.js 3.11.174 (Apache-2.0) є локално зазначеный у PWA (`pwa/vendor/pdfjs`, кешуєся его service worker-ом), у розшырїню переглядача (`variants/build-extension.sh` го копирує, а `build-web.py --local-pdfjs` на нёго направляє страну) и у варіанті YunoHost; єдносубровый `tezaur.html` и другы обгортки збудованы з `build-web.py` го ладують з jsDelivr з хешом Subresource Integrity (PDF worker не має перевіркы цілости). transformers.js (jsDelivr, динамічный імпорт, SRI не є можливый) и модел Whisper tiny (Hugging Face) ся єще тягнуть з интернету; боты переказують повідомліня через сервісы третіх страны. „Локално“ тому значит ваші документы и індекс пошуку, а не каждый варіант в каждім часі. Функції PDF и OCR потребують інсталованых `pdftotext`, `pdftoppm` и `tesseract`. Рекомендованы моделі (`llama3.1:8b`, `bge-m3`) не суть в пакеті и мають свої ліцензії (Llama 3.1 має властну ліцензію спільноты з обмеженями хаснованя). Походжіня: `docs/clean-room/PROVENANCE.md`.

## Підпора

Trade-free: без слідованя, без реклам. Кеды вам є то хасновите, можете підпрети автора: https://buymeacoffee.com/echo.of.the.strings

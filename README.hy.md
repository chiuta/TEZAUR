# TEZAUR

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · **Հայերեն** · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

Տարբերակ՝ 0.6.0 · Վերջին թարմացում՝ 2026-11-22

Տեղային, մեջբերումների վրա հիմնված հետազոտական օգնական ատենախոսություն գրելու համար։ Մեկ Rust երկուական ֆայլ։
Ձեր գրքերն ու հոդվածները մնում են ձեր համակարգչում. ոչինչ ոչ մի տեղ չի ուղարկվում, քանի դեռ չեք գործարկել առցանց կամընտիր հրամաններից որևէ մեկը (տե՛ս «Ցանցի օգտագործում»)։

```
PDF / EPUB / DOCX / txt ──► chunk (page-tagged) ──► index (BM25 + optional embeddings)
   question or section title ──► retrieve ──► local model writes ONLY from the excerpts, with [n] citations
                                             └─► post-check flags invented citations, builds the reference list
```

## Ինչո՞ւ որոնում, այլ ոչ թե «գրքերի վրա վարժեցում»

Նոութբուքը չի կարող մոդելը ճշգրտել մի ամբողջ գրադարանի վրա, իսկ ճշգրտված մոդելը,
միևնույն է, աղբյուրներ կհորինի։ Որոնումը տալիս է հակառակ երաշխիքը. յուրաքանչյուր պնդում մատնանշում է հատված (ֆայլ + էջ),
որը կարող եք բացել և ստուգել, իսկ մոդելը ստիպված է ասել, թե ինչ *չի* պարունակում գրադարանը։

## Տեղադրում փաթեթների պահոցներից (կառուցվում և հրապարակվում են CI-ի կողմից յուրաքանչյուր push-ի ժամանակ)

Յուրաքանչյուր push վերակառուցում է այս պահոցները GitHub Pages-ում և հրապարակելուց առաջ տեղադրում դրանցից մաքուր կոնտեյներներում (տե՛ս `.github/workflows/pages.yml`)։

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
Ստորագրում. պահոցները GPG-ով ստորագրվում են միայն այն բանից հետո, երբ պահպանողը ավելացնի `GPG_PRIVATE_KEY` գաղտնիքը (տե՛ս `deploy/signing/README.md`). մինչ այդ դրանք չստորագրված են։ Մեխանիզմը CI-ում փորձարկվում է մեկանգամյա բանալիով։ Թողարկման արխիվներն ու `.deb` ֆայլերը կրում են առանց բանալու Sigstore կառուցման ծագման հավաստագրեր. `gh attestation verify FILE -R chiuta/TEZAUR`։ F-Droid ինդեքսը ստորագրվում է յուրաքանչյուր կառուցման ժամանակ ստեղծվող մեկանգամյա բանալիով, ուստի այն փոխվելիս Android-ը կխնդրի նորից տեղադրել։

## Տեսադասեր

13 կարճ տեսադաս (վեբ հավելված, CLI, PDF աղյուսակներ/հավասարումներ, աուդիտ, MCP, սերվերի API, Mesh, տեղադրում)՝ անգլերեն, ռումիներեն, ֆրանսերեն, իտալերեն, իսպաներեն, պորտուգալերեն, գերմաներեն և հունգարերեն ենթագրերով, ստեղծվում են `scripts/tutorials/make.py`-ով (տե՛ս `scripts/tutorials/README.md`)։ Տեսանյութերն իրենք գտնվում են `assets/tutorials/`-ում (մեկ `.mp4` 8 ընտրովի ենթագրային հետքով + 8 `.vtt`) և նվագարկվում են ներկայացման էջում՝ tezaur.chiuta.ro (տեղադրվող վեբ հավելվածը `/app/`-ում է)։ Տերմինալի ելքը իրական է. ցուցադրություններում մոդելը կեղծ է (mock), իսկ թարգմանությունները չստուգված մեքենայական թարգմանություններ են։

## Մոդելների հետնամասեր

TEZAUR-ին պատասխանների համար անհրաժեշտ է տեղային մոդելային սերվեր (`search`, `sources`, `ingest`-ի համար՝ ոչ)։

| `--api`  | Սերվեր | Լռելյայն հասցե |
|----------|--------|-----------------|
| `ollama` | Ollama | `http://localhost:11434` |
| `jan`    | [Jan](https://jan.ai) — Settings → Local API Server → Start Server | `http://127.0.0.1:1337/v1` |
| `openai` | LM Studio, llama.cpp `llama-server`, vLLM… (տվեք `--host`) | `http://127.0.0.1:8080/v1` |

```bash
tezaur --api jan models            # lists the model ids Jan serves; use one as --model
tezaur --api jan --model <id> ask "…"
```
Կամ `Data/settings/tezaur.conf`-ում (շարժական տարբերակում) գրեք `api = jan` և `model = <id>`, որպեսզի դրոշակներ պետք չլինեն։
Jan/LM Studio-ի դեպքում համատեքստի պատուհանը այդ ծրագրերում մոդելի կարգավորում է, այլ ոչ թե այն, ինչ TEZAUR-ը կարող է պահանջել։
Ներդրումները (`--embed-model`) աշխատում են միայն եթե սերվերն առաջարկում է ներդրումների վերջնակետ. եթե ոչ, ingest-ը պահպանում է
ձեր փաստաթղթերն ու հիմնաբառային որոնումը և այդ մասին հայտնում է։

## Կարգավորում (Ollama-ի օրինակ)

```bash
cargo build --release                      # binary: target/release/tezaur
ollama pull llama3.1:8b                    # generation; bigger model = better and slower
ollama pull bge-m3                         # optional: multilingual embeddings (Romanian/English/French)
tezaur ingest ~/thesis/library --embed-model bge-m3
```

Մուտքեր՝ **pdf, docx, epub, txt, md, html, tex**։ `ingest`-ի կրկնակի գործարկումը մշակում է միայն նոր կամ փոփոխված ֆայլերը.
TEZAUR-ը թարմացնելուց հետո մեկ անգամ գործարկեք `ingest --force`, որպեսզի ամեն ինչ նորից կարդացվի նոր մասնատմամբ և ընթերցիչներով։
Հատվածները հնարավորության դեպքում կտրվում են նախադասությունների սահմաններում. EPUB-ները կարդացվում են գրքի սեփական ընթերցման կարգով։

## Հրամաններ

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

- `--only smith` (ինտերակտիվ ռեժիմում՝ `/only smith`) սահմանափակում է ամեն ինչ այն փաստաթղթերով, որոնց վերնագիրը, ուղին կամ
  մեջբերումը համընկնում է — միանգամից մեկ գլխի աղբյուրներ, ինչպես աշխատանքային տարածք։
- **BibTeX**. Zotero / Better BibTeX `.bib` արտահանումը դրեք ինդեքսի կողքին (շարժական տարբերակում՝ `Data/`-ի ցանկացած տեղ)։
  Ֆայլը համապատասխանեցվում է մեջբերման բանալիով = ֆայլի անունով, կամ գրառման `file` դաշտով։ Այդ դեպքում մեջբերումները կարդացվում են
  «Smith & Doe (2019), էջ 3», իսկ աղբյուրների ցանկը պարունակում է լրիվ տվյալները։ Վերաինդեքսավորում պետք չէ։
- **Թույլ համընկնման նախազգուշացում**. միայն հիմնաբառային ռեժիմում TEZAUR-ը զգուշացնում է, երբ լավագույն հատվածը ծածկում է հարցման տերմինների
  40%-ից պակասը, այլ ոչ թե թույլ տալիս, որ մոդելը ոչնչի շուրջ իմպրովիզացիա անի։

Կարգավորումներ (դրոշակներ / միջավայրի փոփոխականներ / `tezaur.conf`)՝ `--api/TEZAUR_API`, `--host/TEZAUR_HOST` (Ollama-ի համար նաև `OLLAMA_HOST`),
`--api-key/TEZAUR_API_KEY`, `--model/TEZAUR_MODEL`, `--embed-model/TEZAUR_EMBED_MODEL`,
`--num-ctx/TEZAUR_NUM_CTX` (Ollama), `--index/TEZAUR_INDEX`, `--only`, `--bib`։

Մատենագիտության մուտքագրում և հարցումներ (բոլորը անցանց, եթե այլ բան նշված չէ)՝

- **Ձևաչափեր**. `.bib`-ից բացի, մատենագիտության պանակում բեռնվում են նաև `.ris` և `.csl.json` ավարտվող ֆայլերը
  (`--bib file.json`-ը բացահայտորեն բեռնում է ցանկացած CSL JSON ֆայլ)։ Աղբյուրների տեսակները համապատասխանեցվում են CSL JSON-ի միջոցով.
  կարդացվում են BibTeX-ի `@string`-ը, `#` կցումը և `crossref` ժառանգումը։ DOI-ները, ISBN-ները, ISSN-ները և ORCID iD-ները
  արտահանվում են, և դրանց ստուգիչ թվանշանները ստուգվում են. `--unify-duplicates`-ը թույլ է տալիս նույն DOI/ISBN ունեցող գրառումներին
  պատասխանել միմյանց մեջբերման բանալիներին։
- **Արտահայտություններ և մոտիկություն** (կամընտիր)՝ `--phrases`-ով (կամ `TEZAUR_PHRASES=1`) `search`-ում, `ask`-ում և
  API-ում `"exact phrase"`-ը համընկնում է բառերի հերթականությամբ, իսկ `"a b"~5`-ը՝ միմյանցից 5 բառի սահմաններում. առանց արտահայտության հատվածները
  դեն են նետվում, իսկ սխալ `~k`-ը կանգնեցնում է հարցումը սխալով։ Առանց դրոշակի չակերտները սովորական
  կետադրական նշաններ են, ճիշտ ինչպես նախկինում, ուստի չակերտներ պարունակող բնական լեզվով հարցերը պահպանում են իրենց մասնակի համընկնումները։
  Համընկնումը անզգայուն է շեշտերի, մեծատառության և Unicode ձևի նկատմամբ (BM25 քեշը թարմացումից հետո մեկ անգամ վերակառուցվում է)։
- **Տեղորոշիչներ** `audit`-ում՝ `[@key, p. 3]`, `pp. 3-5`, `p. 12 ff.`, հռոմեական թվեր, `ch.`/`sec.` պիտակներ. միջակայքը
  ստուգվում է իր նշած յուրաքանչյուր էջի նկատմամբ (`page-out-of-range`, `bad-range`)։
- **EPUB**. տպագիր էջերի համարները (page-list / `epub:type="pagebreak"`) օգտագործվում են որպես էջերի համարներ, երբ գիրքն ունի դրանք։
- **Անդորրագրեր**. `ask --receipt`-ը գրում է `tezaur-receipt/1`, ինչպես նախկինում։ Սահմանեք `TEZAUR_RECEIPT_FORMAT=2`, որպեսզի փոխարենը գրվի
  `tezaur-receipt/2` (CLI, HTTP API և MCP՝ նույն կերպ). ամփոփումը և կամընտիր HMAC-ը (`TEZAUR_RECEIPT_KEY`)
  այդ դեպքում հաշվարկվում են RFC 8785 կանոնական ձևի վրա, ուստի ֆայլի վերաձևավորումը նշանակություն չունի։ Փաստաթղթերը անվանվում են SHA-256-ով
  (գրանցվում է ingest-ի ժամանակ ինդեքսի կողքին գտնվող նոր `<index>.sha256` ֆայլում. ինդեքսի ֆայլն ինքնին բայթ առ բայթ նույնն է, ինչ
  նախկինում, իսկ կողմնակի ֆայլը գրվում է միայն ինդեքսը գրելիս, երբեք՝ միայն կարդացող հրամաններով)։ Առանց դրա կառուցված ինդեքսում արդեն գտնվող փաստաթղթերը
  նշվում են որպես «weak identity», մինչև `--force`-ով վերաingest արվի. չփոփոխված ֆայլերի սովորական `ingest`-ը այն չի ավելացնում։
  `PUT`/`GET /api/index`-ը պատճենում են միայն ինդեքսի ֆայլը, ուստի համաժամեցված օրինակը SHA-256 նույնականացումներ չունի։
  Անդորրագրի երկու տարբերակներն էլ ստուգվում են՝ անկախ ընթացիկ ընտրված ձևաչափից։
- **Crossref-ի նկատմամբ քաղաքավարություն** (`refs --online`, `lit`)՝ `--mailto you@example.org` (կամ `TEZAUR_MAILTO`) ձեր հասցեն դնում է
  User-Agent-ի մեջ՝ Crossref-ի քաղաքավարի շտեմարանի (polite pool) համար. հարցումները հետևում են սերվերի արագության վերնագրերին, 429-ի դեպքում հետ են քաշվում, 403-ի դեպքում դադարում,
  իսկ պատասխանները քեշավորվում են սկավառակի վրա (հաջողությունների համար 30 օր, բացթողումների համար 1 օր). `--refresh-online`-ը շրջանցում է քեշը։

## Աղբյուրների շղթա (FFF ծրարներ, անցանց)

TEZAUR-ը շղթայի երկրորդ քայլն է, որը սկանավորված փաստաթղթից հասնում է մեջբերվող հղման՝ առանց ցանցի.
`legatorocr scan.png --ocr --author "Name, Given" --fff-year 1999 --fff-out doc.fff.json` -> `tezaur ingest --fff-in doc.fff.json` -> `tezaur bib --fff-out bib.fff.json` -> `veriga --fff-in bib.fff.json --fff-out checked.fff.json` -> AcademiSearch (Library -> Receive)։

- `ingest --fff-in FILE` (կրկնվող) ընդունում է `document/ocr` տիպի ծրար (տեքստ ըստ էջի, հեղինակ, տարի, սկանի SHA-256), `text/plain` կամ `text/markdown`։ Ծրարը պատճենվում է ինդեքսի կողքին գտնվող `fff-inbox/`-ում, ինդեքսի կողքին գրվում է BibTeX գրառում `fff-<key>.bib` (հեղինակ, տարի, վերնագիր, `note = sha256:…`), և էջերն ինդեքսավորվում են, ուստի `[@key, p. N]` մեջբերումները աշխատում են, և `tezaur audit`-ը կարող է դրանք ստուգել։ `ingest`-ին տրված պանակում գտնվող սովորական `.fff.json` ֆայլերը նույնպես ինդեքսավորվում են։
- `bib --fff-out FILE` (կամ `--to fff`) մատենագիտությունը գրում է որպես `citation/csl` ծրար՝ VERIGA-ի կամ AcademiSearch-ի համար։
- Սահմանափակումներ. տեքստի OCR սխալները ինդեքսավորվում են այնպես, ինչպես կան. գրառման հեղինակը/տարին այն է, ինչ տրվել է նախորդ քայլին, և չի ստուգվում. ծրարի ձևաչափը `docs/FFF-ENVELOPE.md` է՝ github.com/chiuta/chiuta.github.io-ում։

## Շարժական (PortableApps.com ձևաչափ)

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

`tezaur.exe`-ը առանց հրամանի գործարկելը բացում է ինտերակտիվ ռեժիմը։ `Data/`-ի ներսի փաստաթղթերը պահվում են
հարաբերական ուղիով, ուստի պանակը կարելի է տեղափոխել սկավառակների և մեքենաների միջև։ Ոչինչ չի գրվում ռեեստրում,
`%APPDATA%`-ում կամ օգտատիրոջ պրոֆիլում։ Եթե Ollama-ի փոխարեն օգտագործում եք Jan, Jan-ը պահում է իր սեփական տվյալների պանակը (այն կարելի է
տեղափոխել Jan-ի կարգավորումներում). շարժական է միայն TEZAUR-ի կողմը։

## Մեկ ֆայլով HTML տարբերակ

`tezaur.html`-ը նույն գաղափարն է մեկ անցանց ֆայլով. բացեք այն դիտարկիչում, ավելացրեք ձեր ֆայլերը, ցույց տվեք Ollama / Jan /
LM Studio։ BM25 որոնում (առանց ներդրումների), ask / compare / gaps / summarize / outline / draft / flashcards, BibTeX,
մեջբերումների ստուգում, Anki արտահանում։ Ինդեքսը ապրում է դիտարկիչում (IndexedDB)։ PDF-ների համար պետք է pdf.js, որը մեկ անգամ բեռնվում է CDN-ից։
Մոդելային սերվերը պետք է թույլ տա դիտարկչային մուտք (CORS). Ollama՝ `OLLAMA_ORIGINS=*`, Jan → Local API Server → CORS։

### Գործարկման այլ եղանակներ

Տե՛ս `variants/README.md`. MCP սերվեր, դիտարկչի ընդլայնում (Chrome/Firefox), Electron և Tauri աշխատասեղանի հավելվածներ, `.deb`, Docker,
YunoHost, պլագիններ DokuWiki / WordPress / MediaWiki / Vim / Neovim / Emacs / Sublime / Notepad++ / Obsidian / VS Code / Joplin / Logseq /
Zotero / LibreOffice / Google Docs / Calibre-ի համար, Slack / Discord / WhatsApp / Telegram / Matrix / էլ. փոստի բոտեր, PyPI + npm կլիենտներ, systemd / Helm /
Raspberry Pi / Termux / NixOS բաղադրատոմսեր և **Mesh** (հետազոտողների միջև peer-to-peer փոխանակում, `variants/MESH.md`) — յուրաքանչյուրի համար ազնիվ կարգավիճակով։

### Android / հեռախոս

- **`pwa/`**. նույն էջը՝ որպես տեղադրվող վեբ հավելված (manifest + service worker)։ Պանակը դրեք ցանկացած HTTPS հոսթի վրա
  (օր.՝ ձեր YunoHost-ում) և օգտագործեք Chrome → «Install app»։ Աշխատում է անցանց առաջին այցից հետո (էջը և PDF-ի ընթերցումը. մոդելային սերվերը առանձին է, իսկ դիտարկչի թելադրումը օգտագործելիս իր մոդելը բեռնում է համացանցից)։
- **`android/`**. փոքր WebView նախագիծ, որը `tezaur.html`-ը փաթեթավորում է APK-ի մեջ։ Տեղային գործիքակազմ պետք չէ.
  GitHub → Actions → *android-apk* → Run workflow → ներբեռնեք `Tezaur-apk` (debug-ստորագրված, տեղադրելի)։ Կամ բացեք
  `android/`-ը Android Studio-ում։ **Դեռ չի կառուցվել և չի գործարկվել** (SDK-ն չի կարող ներբեռնվել իմ ավազարկղում)։
  Մոդելային սերվերը պետք է հասանելի լինի հեռախոսից (Ollama / Jan ձեր համակարգչում, նույն Wi-Fi-ը) միացված CORS-ով։

## Ստուգումներ, որոնք ոչ մի այլ գործիք չի տալիս (և դրանց սահմանները)

- **`audit`**-ը կարդում է ձեր սևագիրը, գտնում է յուրաքանչյուր pandoc ոճի `[@key, p. 3]`, փնտրում է *այդ աղբյուրի* *այդ էջը* և հայտնում է նախադասություններ, որոնք
  էջը չի ծածկում (`unsupported`, `weak`), ավելի հավանական էջ (`wrong-page`), բանալիներ, որոնք համապատասխանում են ոչ մի փաստաթղթի, փաստաթղթի երկարությունից դուրս էջեր,
  մեջբերում չունեցող երկար պնդումներ և չակերտներ, որոնց տեքստը աղբյուրում բառ առ բառ չէ։ Սա տերմինների համընկնման թեստ է. մեկ այլ բառերով
  պարաֆրազը ցածր միավոր կստանա, իսկ ճիշտ բառերը սխալ իմաստով կրկնող նախադասությունը՝ բարձր։ Այն ասում է, թե որտեղ բացել գիրքը։
- **`audit --semantic`**-ը (v0.3) յուրաքանչյուր մեջբերված նախադասության համար հարցնում է ձեր տեղային մոդելին, արդյոք հատվածը նույնն է ասում (SUPPORTS / PARTIAL / CONTRADICTS / UNRELATED)։
  Այն կարող է փրկել ճիշտ պարաֆրազը և բռնել մի ժխտում, որը բառային համընկնումն ընդունում է. նրա փոխած յուրաքանչյուր դատավճիռ նշվում է `[model]` նշումով։
  Այն նույնքան լավն է, որքան ձեր գործարկած մոդելը, և այստեղ փորձարկվել է միայն սցենարային փոխարինողի վրա (տե՛ս REVIEW.md)։
- **`refs`**-ը հաշվապահություն է. մեջբերված բանալիներ, որոնք չկան ո՛չ `.bib`-ում, ո՛չ գրադարանում, `.bib` գրառումներ և ինդեքսավորված փաստաթղթեր, որոնք ձեր տեքստը երբեք չի մեջբերում։
  `refs --online`, `lit` և `oai` (OAI-PMH հավաքում ձեր տված պահոցի URL-ից) **միակ** հրամաններն են, որոնք կապվում են համացանցին (OpenAlex, Crossref. `TEZAUR_MAILTO`՝ նրանց քաղաքավարի շտեմարանի համար.
  `TEZAUR_OPENALEX` / `TEZAUR_CROSSREF`՝ հայելի ցույց տալու համար)։ Դրանք երբեք չեն գործարկվում անուղղակիորեն և ինչ-որ բան ուղարկելուց առաջ տպում են ծանուցում։
- **Աղյուսակներ և հավասարումներ PDF-ներում** (v0.4). `ingest`-ը աղյուսակը պահում է միասին որպես մեկ Markdown հատված (նախ ենթագրությունը, վերնագրային տողը կրկնվում է, եթե պետք է բաժանել) և գրում է
  ցուցադրվող հավասարումները որպես `[equation] $$ LaTeX $$ (eq. N)`. `tezaur tables FILE [--csv|--json|-o DIR]` և `tezaur equations FILE` դրանք արտահանում են։ Երկսյունակ էջերը կարդացվում են սյունակ առ սյունակ։
  Սա **հեուրիստիկա է poppler-ի տեքստային շերտի վրա** (պետք է `pdftotext`. առանց դրա ingest-ը վերադառնում է պարզ տեքստի). սյուները վերականգնվում են 2+ բացատ ունեցող բացերից, ուստի շատ խիտ աղյուսակները,
  միավորված/բազմատող բջիջները, պատկեր հանդիսացող աղյուսակները, դարսված կոտորակները, մատրիցները և ստորին/վերին ինդեքսները (հարթեցված. `pi ti`) չեն վերականգնվում։ Այն չի փոխարինում OCR մոդելին, ինչպիսին Nougat-ը կամ MinerU-ն են։
- **`eval`**-ը «որոնումը լավ է թվում»-ը վերածում է թվերի ձեր սեփական հարցերի վրա։
- Որոնման ինդեքսը BM25 քեշ է պահում ինդեքսի ֆայլի կողքին (`<index>.bm25`, ավտոմատ վերակառուցվում է գրադարանի փոփոխվելիս). 6 M բառի վրա CLI որոնումը ~4,5 վրկ-ից իջավ ~0,2 վրկ-ի (նորից չափվել է 2026-10-30-ին՝ 6 M սինթետիկ բառի վրա, այս ավազարկղում. ingest-ից հետո առաջին որոնումը վճարում է քեշի ~4,5 վրկ կառուցման համար)։
- **`coverage`**-ը և **`novelty`**-ն համեմատում են ուրվագիծը կամ նոր տեքստը այն բանի հետ, ինչ ձեր գրադարանը իրականում պարունակում է։
- **Անդորրագրեր** (`ask --receipt`)՝ SHA-256 հարցի, մոդելի, պատասխանի և յուրաքանչյուր հատվածի վրա. `receipt`-ը հետագայում ստուգում է այն և որ այդ հատվածները դեռ գոյություն ունեն անփոփոխ
  ինդեքսում։ `TEZAUR_RECEIPT_KEY`-ը սահմանված լինելու դեպքում դրանք կրում են նաև HMAC։ Սա խարդախության հետքի հայտնաբերում է, այլ ոչ թե ինքնության ստորագրություն, և ոչ թե ապացույց, որ պատասխանը ճշմարիտ է։
  `declare`-ը անդորրագրերը վերածում է պարզ արհեստական բանականության օգտագործման հայտարարության (ռումիներեն կամ անգլերեն)՝ մի տողով, որը պետք է հաստատեք ինքներդ։
- **Նոթբուքեր**. Jupyter-ում `%load_ext tezaur_client.magics`-ը տալիս է `%tezaur_ask`, `%%tezaur_audit`, `%%tezaur_coverage`. `python -m tezaur_client.notebook thesis.ipynb`-ը աուդիտի է ենթարկում նոթբուքի արձակ տեքստը։

Տե՛ս [COMPETITION.md](COMPETITION.md)՝ այսօրվա գործիքների հետ համեմատության համար, և [REVIEW.md](REVIEW.md)՝ ապացուցվածի և չապացուցվածի չափված, ոչ շողոքորթ գնահատականի համար (աուդիտի ճշգրտության թվեր, մասշտաբ, անվտանգության բացահայտումներ)։

## Ազնիվ սահմանափակումներ

- **Ատենախոսություն գրող չէ։** Այն սևագրեր է գրում ձեր աղբյուրներից. փաստարկը, կառուցվածքը և ստուգումը ձերն են։
- Մեջբերումների ստուգումը մեխանիկական է. այն բռնում է գոյություն չունեցող հատվածների համարները և չմեջբերված երկար պարբերությունները,
  բայց չի կարող ասել, թե մեջբերված հատվածը իրո՞ք հաստատում է նախադասությունը։ **Բացեք էջը։**
- `summarize`-ը էջերի հղումները տեղափոխում է մոդելի մի քանի կանչերի միջով. TEZAUR-ը ստուգում է, որ դրանք փաստաթղթում կան,
  այլ ոչ թե որ յուրաքանչյուրը կապված է ճիշտ նախադասության հետ։ Ստուգեք ընտրովի։
- `gaps`-ը տեսնում է միայն առբերված հատվածները. այն հայտնում է, թե ինչ են այդ հատվածները թողնում բաց, այլ ոչ թե այն ամենը, ինչ պակասում է։
- Փոքր մոդելները ազատ են պարաֆրազ անում։ Ավելի մեծ մոդելները (և ավելի դանդաղ գործարկումները) նկատելիորեն ավելի հավատարիմ են։
- Սկանավորված PDF-ները նախ OCR են պահանջում (օր.՝ `ocrmypdf`). դրանք հայտնվում են որպես «no text layer»։
- EPUB/DOCX-ը էջերի համարներ չունեն, ուստի դրանց մեջբերումները էջ չեն կրում։ EPUB-ի գլուխները կարդացվում են գրքի սեփական spine կարգով։
- Հատվածները ~200 բառանոց պատուհաններ են (40 համընկնումով), կտրված նախադասությունների վերջում, առանց գլուխները հաշվի առնելու։ PDF-ներում աղյուսակներն ու հավասարումները վերականգնվում են միայն հեուրիստիկորեն (տե՛ս վերևում)։
- Որոնման որակը առաստաղն է. եթե `search`-ը ճիշտ հատվածը չի բերում, `ask`-ը չի կարող այն օգտագործել։

- **Քարտեր (Flashcards)**. քարտը պահվում է միայն եթե նրա պատասխանը մեջբերում է գոյություն ունեցող հատված. մնացածը դեն են նետվում և հաշվվում։
  `.tsv`-ն ունի `#separator:tab` / `#html:false` վերնագրային տողեր և երկու սյունակ (դիմերես, հետևի կողմ + աղբյուր). ես չկարողացա
  փորձարկել ներմուծումը հենց Anki-ում։
- **Սևագրի տեսակները** փոխում են գրելու առաջադրանքը, այլ ոչ թե կանոնները. յուրաքանչյուր տեսակ դեռ մեջբերում է հատվածներ, իսկ `introduction`-ը
  ձեր սեփական նպատակները թողնում է `[AUTHOR: …]` տեղապահով՝ դրանք հորինելու փոխարեն։

## Որտեղից են եկել գաղափարները

Դիտարկվել են՝ AnythingLLM, GPT4All LocalDocs, Kotaemon, Khoj, NotebookLM, PrivateGPT, Zotero-ի վրա հիմնված օգնականներ և
(արդեն լքված) UberStudent Linux տարածումը ուսանողների համար։ UberStudent-ից՝ ակադեմիական հմտությամբ կազմակերպված մենյու
(կարդալ / հետազոտել / գրել / սովորել — `/help`-ի դասավորությունը), Anki-ի շուրջ կառուցված ուսումնական միջոցներ, ակադեմիական աշխատանքի ձևանմուշներ
(`draft --kind`) և առաջին գործարկման ուղեցույց (`doctor`, «հաջորդ քայլ» հուշումը)։ UberStudent-ը նաև ուղիղ աշխատում էր USB կրիչից,
ինչի համար էլ նախատեսված է շարժական դասավորությունը։

## CI

- `.github/workflows/ci.yml` — յուրաքանչյուր push/PR-ի ժամանակ՝ build, `cargo test`, բոլոր պլագինների կառուցում և ամբողջ ինտեգրացիոն փաթեթի գործարկում (`variants/tests/run-all.sh`, poppler-ով և pdflatex-ով տեղադրված, որպեսզի PDF թեստերը աշխատեն). կառուցում և փորձարկում է նաև Windows-ում և macOS-ում։
- `.github/workflows/release.yml` — ձեռքով կամ `v*` թեգով՝ CLI (3 ՕՀ), .deb, .rpm, Electron, Tauri, Windows տեղադրիչ, ընդլայնումներ, Obsidian/VS Code/Office, Capacitor APK և յուրաքանչյուր պլագին/ինտեգրացիա (`variants/build-plugins.sh`). թեգի դեպքում վերջնական առաջադրանքը բոլոր արտեֆակտներն ու `SHA256SUMS.txt`-ը կցում է GitHub-ի թողարկմանը։
- `portable.yml`, `android.yml`, `docker.yml`, `pages.yml` — Windows PortableApps պանակ, Android, Docker պատկեր, PWA GitHub Pages-ում։

**Այս աշխատանքային հոսքերից ոչ մեկը դեռ չի աշխատել GitHub-ում** (միայն դրանց քայլերն են փորձարկվել տեղում՝ Linux-ում). առաջին գործարկման ժամանակ սպասեք ուղու կամ բացակայող փաթեթի ուղղման, հատկապես Windows-ի, macOS-ի, Electron-ի, Tauri-ի, iOS-ի և Android-ի համար։

## Դիտավորյալ չկառուցված

- **Մոդելի պատասխանների պահպանում գրադարանում որպես աղբյուրներ**. այդ դեպքում հաջորդ պատասխանը կարող էր մեջբերել մոդելի սեփական
  նախորդ տեքստը՝ որպես ապացույց։ Սևագրերը պահեք `-o`-ով և ingest արեք միայն եթե ընդունում եք դա։
- **Ամպային ներդրումների / վերադասակարգման (reranking) ծառայություններ**. հակասում են տեղային գործիքի իմաստին։ Տեղային reranker-ը հնարավոր
  ապագա հավելում է։

## Թեստեր

`cargo test` (61 թեստ, ներառյալ SHA-256/HMAC վեկտորներ և audit/receipt տրամաբանությունը) և `variants/tests/run-all.sh` — տոկենայզեր/դիակրիտիկներ, BM25, դասակարգումների միաձուլում, փաստաթղթերի զտիչ, մասնատում, DOCX/EPUB ընթերցում, BibTeX
վերլուծում և համապատասխանեցում, մեջբերումների վերլուծում և էջերի վերագրում, REPL վերլուծում, շարժական դասավորություն և մոդելի կլիենտը
երկու արձանագրությունների համար (Ollama NDJSON, OpenAI SSE) գործընթացի ներսի կեղծ սերվերների դեմ։

## Արտոնագիր

MIT © 2026 Alexio (https://trom.tf) — տե՛ս [LICENSE](LICENSE)։

## Մեջբերումների աուդիտի չափանիշային թեստ և հղումների ստուգում

`python3 variants/tests/audit_bench.py target/release/tezaur --check`-ը չափում է մեխանիկական `audit`-ը 24 հորինված հատվածի x 7 տեսակի պնդման = 168 ստուգումների վրա (բառացի, պարաֆրազ, թիվը այլ կերպ գրված, փոխված թիվ կամ բառ, ժխտում, սխալ աղբյուր, չկապված)։ Այն **սինթետիկ է և կառուցված է ձևանմուշներով**. այն ցույց է տալիս, թե ինչ կարող է և ինչ չի կարող տեսնել բառային ստուգումը, այլ ոչ թե ճշգրտությունը իրական ատենախոսությունների վրա։ Վերջին գործարկում՝

| Պնդման տեսակ | Ակնկալվող | Ճիշտ | Մասնաբաժին |
|---|---|---|---|
| verbatim | պետք է ընդունվի | 24/24 | 100 % |
| paraphrase | ուղարկվում է մարդու (չի գնահատվում) | 24/24 | 100 % |
| figure-form | պետք է ընդունվի | 22/24 | 92 % |
| figure-swap | պետք է նշվի | 19/19 | 100 % |
| negation | պետք է նշվի | 1/24 | 4 % |
| wrong-source | պետք է նշվի | 24/24 | 100 % |
| unrelated | պետք է նշվի | 24/24 | 100 % |
| word-swap | պետք է նշվի | 2/5 | 40 % |

Ընդհանուր՝ նշվելու դեպքում նշելու լրիվություն (recall) 73 % (70/96); ճշգրտություն (precision) 97 % (70/72); ճիշտ պնդումների վրա կեղծ տագնապներ՝ 2/48։

Ինչպես կարդալ. սխալ աղբյուրները, չկապված նախադասությունները և փոխված թվերը բռնվում են. ժխտումները և առանձին փոխարինված բառերը **չեն** բռնվում (օգտագործեք `audit --semantic` տեղային մոդելով, որի որակը իրական մոդելով չի փորձարկվել). պարաֆրազները ըստ նախագծի ուղարկվում են մարդու։

`tezaur audit draft.md --online [--fail]`-ը լրացուցիչ ստուգում է, որ յուրաքանչյուր մեջբերված հղում գոյություն ունի և հետ չի կանչվել (OpenAlex/Crossref)։ Այն կամընտիր է, ուղարկվածը տպում է stderr-ում և ուղարկում է միայն մեջբերված `.bib` գրառումների DOI/վերնագիրը։ Փորձարկվել է կեղծ ծառայությունների դեմ. իրական ծառայությունները հասանելի չէին մշակման ավազարկղից։

## Ցանցի օգտագործում և արտաքին գործիքներ

pdf.js 3.11.174-ը (Apache-2.0) փաթեթավորված է տեղային PWA-ում (`pwa/vendor/pdfjs`, քեշավորվում է նրա service worker-ով), դիտարկչի ընդլայնման մեջ (`variants/build-extension.sh`-ը պատճենում է այն, իսկ `build-web.py --local-pdfjs`-ը էջը ուղղում է դեպի այն) և YunoHost տարբերակում. մեկ ֆայլով `tezaur.html`-ը և `build-web.py`-ով կառուցված մյուս փաթաթիչները այն բեռնում են jsDelivr-ից Subresource Integrity հեշով (PDF worker-ի ամբողջականությունը չի ստուգվում)։ transformers.js-ը (jsDelivr, դինամիկ ներմուծում, SRI հնարավոր չէ) և Whisper tiny մոդելը (Hugging Face) դեռ բեռնվում են համացանցից. բոտերը հաղորդագրությունները փոխանցում են երրորդ կողմի ծառայություններով։ Այսպիսով, «տեղային»-ը վերաբերում է ձեր փաստաթղթերին և որոնման ինդեքսին, այլ ոչ թե յուրաքանչյուր տարբերակին՝ ամեն պահի։ PDF և OCR հնարավորությունները պահանջում են տեղադրված `pdftotext`, `pdftoppm` և `tesseract`։ Առաջարկվող մոդելները (`llama3.1:8b`, `bge-m3`) փաթեթավորված չեն և ունեն իրենց լիցենզիաները (Llama 3.1-ն ունի սեփական համայնքային լիցենզիա՝ օգտագործման սահմանափակումներով)։ Ծագում՝ `docs/clean-room/PROVENANCE.md`։

## Աջակցություն

Trade-free. առանց հետևման, առանց գովազդի։ Եթե օգտակար է ձեզ, կարող եք աջակցել հեղինակին՝ https://buymeacoffee.com/echo.of.the.strings

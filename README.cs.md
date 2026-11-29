# TEZAUR

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · **Čeština** · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

Verze: 0.6.0 · Poslední aktualizace: 2026-11-22

Místní výzkumný asistent pro psaní disertační práce, založený na citacích. Jediný binární soubor v Rustu.
Vaše knihy a články zůstávají ve vašem počítači: nic se nikam neodesílá, pokud nespustíte některý z dobrovolných online příkazů (viz „Network use“).

```
PDF / EPUB / DOCX / txt ──► chunk (page-tagged) ──► index (BM25 + optional embeddings)
   question or section title ──► retrieve ──► local model writes ONLY from the excerpts, with [n] citations
                                             └─► post-check flags invented citations, builds the reference list
```

## Proč vyhledávání místo „trénování na knihách“

Notebook nedokáže doladit model na celé knihovně a doladěný model by stejně vymýšlel
zdroje. Vyhledávání dává opačnou záruku: každé tvrzení odkazuje na pasáž (soubor + strana), kterou
můžete otevřít a ověřit, a model je nucen říci, co knihovna *neobsahuje*.

## Instalace z balíčkových repozitářů (sestavuje a zveřejňuje je CI při každém pushi)

Každý push tyto repozitáře znovu sestaví na GitHub Pages a před zveřejněním je nainstaluje v čistých kontejnerech (viz `.github/workflows/pages.yml`).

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
Podepisování: repozitáře jsou podepsány GPG až poté, co správce přidá tajný klíč `GPG_PRIVATE_KEY` (viz `deploy/signing/README.md`); do té doby jsou nepodepsané. Mechanismus se v CI testuje jednorázovým klíčem. Archivy vydání a soubory `.deb` nesou bezklíčová potvrzení původu sestavení Sigstore: `gh attestation verify FILE -R chiuta/TEZAUR`. Index F-Droidu je podepsán jednorázovým klíčem generovaným při každém sestavení, takže Android při jeho změně požádá o novou instalaci.

## Videonávody

13 krátkých návodů (webová aplikace, CLI, tabulky/rovnice v PDF, audit, MCP, API serveru, Mesh, instalace) s titulky v angličtině, rumunštině, francouzštině, italštině, španělštině, portugalštině, němčině a maďarštině generuje `scripts/tutorials/make.py` (viz `scripts/tutorials/README.md`). Samotná videa jsou v `assets/tutorials/` (jeden `.mp4` s 8 volitelnými stopami titulků + 8 `.vtt`) a přehrávají se na prezentační stránce tezaur.chiuta.ro (instalovatelná webová aplikace je pod `/app/`). Výstup terminálu je skutečný; model v ukázkách je atrapa (mock) a překlady jsou nerecenzované strojové překlady.

## Modelové backendy

TEZAUR potřebuje pro odpovědi místní server modelu (ne pro `search`, `sources`, `ingest`).

| `--api`  | Server | Výchozí adresa |
|----------|--------|-----------------|
| `ollama` | Ollama | `http://localhost:11434` |
| `jan`    | [Jan](https://jan.ai) — Settings → Local API Server → Start Server | `http://127.0.0.1:1337/v1` |
| `openai` | LM Studio, llama.cpp `llama-server`, vLLM… (zadejte `--host`) | `http://127.0.0.1:8080/v1` |

```bash
tezaur --api jan models            # lists the model ids Jan serves; use one as --model
tezaur --api jan --model <id> ask "…"
```
Nebo dejte `api = jan` a `model = <id>` do `Data/settings/tezaur.conf` (přenosné), aby nebyly potřeba přepínače.
U Janu/LM Studia je velikost kontextového okna nastavením tamního modelu, nikoli něco, o co může TEZAUR požádat.
Embeddingy (`--embed-model`) fungují, jen pokud server nabízí koncový bod pro embeddingy; pokud ne, ingest zachová
vaše dokumenty a vyhledávání podle klíčových slov a řekne to.

## Nastavení (příklad s Ollamou)

```bash
cargo build --release                      # binary: target/release/tezaur
ollama pull llama3.1:8b                    # generation; bigger model = better and slower
ollama pull bge-m3                         # optional: multilingual embeddings (Romanian/English/French)
tezaur ingest ~/thesis/library --embed-model bge-m3
```

Vstupy: **pdf, docx, epub, txt, md, html, tex**. Opětovné spuštění `ingest` zpracuje jen nové nebo změněné soubory;
po aktualizaci TEZAURu spusťte jednou `ingest --force`, aby se vše znovu přečetlo novějším dělením na úseky a novějšími čtečkami.
Pasáže se pokud možno dělí na hranicích vět; EPUB se čtou ve vlastním pořadí čtení knihy.

## Příkazy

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

- `--only smith` (interaktivně: `/only smith`) omezí vše na dokumenty, jejichž název, cesta nebo
  citace odpovídá — zdroje jedné kapitoly najednou, jako pracovní prostor.
- **BibTeX**: vložte export `.bib` ze Zotera / Better BibTeXu vedle indexu (přenosně: kdekoli v `Data/`).
  Soubor se přiřadí podle citačního klíče = název souboru, nebo podle pole `file` záznamu. Citace pak vypadají
  „Smith & Doe (2019), p. 3“ a seznam literatury nese úplné údaje. Není třeba znovu indexovat.
- **Varování před slabou shodou**: v režimu pouze s klíčovými slovy TEZAUR varuje, když nejlepší pasáž pokrývá méně než 40 %
  výrazů dotazu, místo aby nechal model improvizovat kolem ničeho.

Nastavení (přepínače / env / `tezaur.conf`): `--api/TEZAUR_API`, `--host/TEZAUR_HOST` (Ollama také `OLLAMA_HOST`),
`--api-key/TEZAUR_API_KEY`, `--model/TEZAUR_MODEL`, `--embed-model/TEZAUR_EMBED_MODEL`,
`--num-ctx/TEZAUR_NUM_CTX` (Ollama), `--index/TEZAUR_INDEX`, `--only`, `--bib`.

Bibliografický vstup a dotazy (vše offline, pokud není uvedeno jinak):

- **Formáty**: vedle `.bib` se načítají i soubory s příponou `.ris` a `.csl.json` ve složce bibliografie
  (`--bib file.json` načte výslovně libovolný soubor CSL JSON). Typy referencí se mapují přes CSL JSON;
  čtou se BibTeX `@string`, zřetězení pomocí `#` a dědičnost `crossref`. DOI, ISBN, ISSN a ORCID iD
  se vyextrahují a ověří se jejich kontrolní číslice; `--unify-duplicates` umožní záznamům se stejným DOI/ISBN
  odpovídat na citační klíče toho druhého.
- **Fráze a blízkost** (dobrovolné): s `--phrases` (nebo `TEZAUR_PHRASES=1`) `"exact phrase"` v `search`, `ask` a
  API hledá slova v daném pořadí a `"a b"~5` do vzdálenosti 5 slov od sebe; pasáže bez fráze
  se vyřadí a chybně zapsané `~k` zastaví dotaz s chybou. Bez přepínače jsou uvozovky běžnou
  interpunkcí, přesně jako dříve, takže dotazy v přirozeném jazyce obsahující uvozovky zachovají částečné shody.
  Porovnávání nerozlišuje diakritiku, velikost písmen ani formu Unicode (cache BM25 se po aktualizaci jednou znovu sestaví).
- **Lokátory** v `audit`: `[@key, p. 3]`, `pp. 3-5`, `p. 12 ff.`, římské číslice, štítky `ch.`/`sec.`; rozsah
  se kontroluje proti každé straně, kterou jmenuje (`page-out-of-range`, `bad-range`).
- **EPUB**: tištěná čísla stran (page-list / `epub:type="pagebreak"`) se používají jako čísla stran, pokud je kniha má.
- **Stvrzenky (receipts)**: `ask --receipt` zapisuje `tezaur-receipt/1`, jako dříve. Nastavte `TEZAUR_RECEIPT_FORMAT=2`, aby se místo toho zapisovalo
  `tezaur-receipt/2` (CLI, HTTP API i MCP stejně): otisk a volitelný HMAC (`TEZAUR_RECEIPT_KEY`)
  se pak počítají z kanonického tvaru podle RFC 8785, takže na přeformátování souboru nezáleží. Dokumenty se pojmenovávají podle SHA-256
  (zaznamenává se při ingestu do nového souboru `<index>.sha256` vedle indexu; samotný soubor indexu je bajt po bajtu shodný
  s dřívějším a pomocný soubor se zapisuje jen při zápisu indexu, nikdy příkazy pouze pro čtení). Dokumenty, které již jsou v
  indexu sestaveném bez něj, jsou označeny „weak identity“, dokud se znovu neingestují s `--force`; prostý `ingest` nezměněných
  souborů ho nepřidá. `PUT`/`GET /api/index` kopírují jen soubor indexu, takže synchronizovaná kopie nemá identity SHA-256.
  Obě verze stvrzenek se ověřují, ať je aktuálně zvolen jakýkoli formát.
- **Zdvořilost vůči Crossrefu** (`refs --online`, `lit`): `--mailto you@example.org` (nebo `TEZAUR_MAILTO`) vloží vaši adresu
  do User-Agent pro „polite pool“ Crossrefu; požadavky dodržují hlavičky o rychlosti ze serveru, při 429 ustoupí, při 403 se zastaví
  a odpovědi se ukládají na disk do cache (30 dní pro nálezy, 1 den pro nenalezené); `--refresh-online` cache obejde.

## Řetězec zdrojů (obálky FFF, offline)

TEZAUR je druhým krokem řetězce, který bez sítě převede naskenovaný dokument na citovatelnou referenci:
`legatorocr scan.png --ocr --author "Name, Given" --fff-year 1999 --fff-out doc.fff.json` -> `tezaur ingest --fff-in doc.fff.json` -> `tezaur bib --fff-out bib.fff.json` -> `veriga --fff-in bib.fff.json --fff-out checked.fff.json` -> AcademiSearch (Library -> Receive).

- `ingest --fff-in FILE` (opakovatelné) přijímá obálku typu `document/ocr` (text po stranách, autor, rok, SHA-256 skenu), `text/plain` nebo `text/markdown`. Obálka se zkopíruje do `fff-inbox/` vedle indexu, vedle indexu se zapíše záznam BibTeX `fff-<key>.bib` (autor, rok, název, `note = sha256:…`) a strany se indexují, takže citace `[@key, p. N]` fungují a `tezaur audit` je může kontrolovat. Prosté soubory `.fff.json` ve složce zadané příkazu `ingest` se indexují také.
- `bib --fff-out FILE` (nebo `--to fff`) zapíše bibliografii jako obálku `citation/csl` pro VERIGA nebo AcademiSearch.
- Omezení: chyby OCR v textu se indexují tak, jak jsou; autor/rok záznamu jsou to, co dostal předchozí krok, nekontrolují se; formát obálky je `docs/FFF-ENVELOPE.md` v github.com/chiuta/chiuta.github.io.

## Přenosná verze (formát PortableApps.com)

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

Spuštění `tezaur.exe` bez příkazu otevře interaktivní režim. Dokumenty uvnitř `Data/` se ukládají podle
relativní cesty, takže složku lze přesouvat mezi disky a počítači. Nic se nezapisuje do registru,
`%APPDATA%` ani do uživatelského profilu. Pokud místo Ollamy používáte Jan, Jan si ponechává vlastní datovou složku (lze ji
přesunout v nastavení Janu); přenosná je jen strana TEZAURu.

## Verze v jediném souboru HTML

`tezaur.html` je tatáž myšlenka v jednom offline souboru: otevřete ho v prohlížeči, přidejte své soubory, nasměrujte ho na Ollamu / Jan /
LM Studio. Vyhledávání BM25 (bez embeddingů), ask / compare / gaps / summarize / outline / draft / flashcards, BibTeX,
kontrola citací, export pro Anki. Index žije v prohlížeči (IndexedDB). PDF potřebují pdf.js, který se jednou stáhne z CDN.
Server modelu musí povolit přístup z prohlížeče (CORS): Ollama `OLLAMA_ORIGINS=*`, Jan → Local API Server → CORS.

### Další způsoby spuštění

Viz `variants/README.md`: server MCP, rozšíření prohlížeče (Chrome/Firefox), desktopové aplikace Electron a Tauri, `.deb`, Docker,
YunoHost, zásuvné moduly pro DokuWiki / WordPress / MediaWiki / Vim / Neovim / Emacs / Sublime / Notepad++ / Obsidian / VS Code / Joplin / Logseq /
Zotero / LibreOffice / Google Docs / Calibre, boty pro Slack / Discord / WhatsApp / Telegram / Matrix / e-mail, klienty PyPI + npm, receptury pro systemd / Helm /
Raspberry Pi / Termux / NixOS a **Mesh** (výměna mezi výzkumníky peer-to-peer, `variants/MESH.md`) — s poctivým stavem každého z nich.

### Android / telefon

- **`pwa/`**: tatáž stránka jako instalovatelná webová aplikace (manifest + service worker). Dejte složku na libovolný HTTPS hosting
  (např. svůj YunoHost) a použijte Chrome → „Install app“. Po první návštěvě funguje offline (stránka a čtení PDF; server modelu je samostatný a diktování v prohlížeči stahuje svůj model z internetu, když se použije).
- **`android/`**: malý projekt WebView, který zabalí `tezaur.html` do APK. Není potřeba žádná místní sada nástrojů:
  GitHub → Actions → *android-apk* → Run workflow → stáhněte `Tezaur-apk` (podepsáno ladicím klíčem, instalovatelné). Nebo otevřete
  `android/` v Android Studiu. **Zatím nesestaveno ani nespuštěno** (SDK nelze stáhnout v mém sandboxu).
  Server modelu musí být z telefonu dosažitelný (Ollama / Jan na vašem PC, stejná Wi-Fi) se zapnutým CORS.

## Kontroly, které vám žádný jiný nástroj nedá (a jejich meze)

- **`audit`** přečte váš koncept, najde každé `[@key, p. 3]` ve stylu pandocu, vyhledá *tu stranu* *toho zdroje* a hlásí věty, které
  strana nepokrývá (`unsupported`, `weak`), pravděpodobnější stranu (`wrong-page`), klíče, které neodpovídají žádnému dokumentu, strany za délkou dokumentu,
  dlouhá tvrzení bez citace a uvozovky, jejichž text není ve zdroji doslovně. Je to test překryvu výrazů: parafráze, která
  použije jiná slova, dostane nízké skóre a věta, která opakuje správná slova se špatným významem, dostane vysoké. Říká vám, kde otevřít knihu.
- **`audit --semantic`** (v0.3) se u každé citované věty ptá vašeho místního modelu, zda pasáž říká totéž (SUPPORTS / PARTIAL / CONTRADICTS / UNRELATED).
  Může zachránit správnou parafrázi a zachytit negaci, kterou překryv slov přijme; každý verdikt, který změní, je v poznámce označen `[model]`.
  Je jen tak dobrý, jako model, který spouštíte, a zde byl testován jen proti skriptované náhradě (viz REVIEW.md).
- **`refs`** je účetnictví: citované klíče, které neexistují ani v `.bib`, ani v knihovně, a záznamy `.bib` a indexované dokumenty, které váš text nikdy necituje.
  `refs --online`, `lit` a `oai` (sklizeň OAI-PMH z URL repozitáře, které zadáte) jsou **jediné příkazy**, které kontaktují internet (OpenAlex, Crossref; `TEZAUR_MAILTO` pro jejich polite pool;
  `TEZAUR_OPENALEX` / `TEZAUR_CROSSREF` pro nasměrování na zrcadlo). Nikdy se nespouštějí implicitně a před odesláním čehokoli vypíší oznámení.
- **Tabulky a rovnice v PDF** (v0.4): `ingest` drží tabulku pohromadě jako jednu pasáž Markdownu (nejdřív popisek, hlavička se opakuje, musí-li se dělit) a zapisuje
  zobrazené rovnice jako `[equation] $$ LaTeX $$ (eq. N)`; `tezaur tables FILE [--csv|--json|-o DIR]` a `tezaur equations FILE` je exportují. Dvousloupcové strany se čtou sloupec po sloupci.
  Jde o **heuristiku nad textovou vrstvou popleru** (potřebuje `pdftotext`; bez něj ingest přejde na prostý text): sloupce se rekonstruují z mezer o 2+ mezerách, takže velmi těsné tabulky,
  sloučené/víceřádkové buňky, tabulky, které jsou obrázky, skládané zlomky, matice a dolní/horní indexy (zploštěné: `pi ti`) se nerekonstruují. Nenahrazuje OCR model, jako je Nougat nebo MinerU.
- **`eval`** mění „vyhledávání vypadá dobře“ v čísla na vašich vlastních otázkách.
- Vyhledávací index drží vedle souboru indexu cache BM25 (`<index>.bm25`, automaticky se znovu sestaví, když se knihovna změní): vyhledávání v CLI nad 6 M slov kleslo z ~4,5 s na ~0,2 s (znovu změřeno 2026-10-30 na 6 M syntetických slov, v tomto sandboxu; první vyhledávání po ingestu zaplatí ~4,5 s za sestavení cache).
- **`coverage`** a **`novelty`** porovnávají osnovu nebo nový text s tím, co vaše knihovna skutečně obsahuje.
- **Stvrzenky** (`ask --receipt`): SHA-256 přes otázku, model, odpověď a každý úryvek; `receipt` později ověří ji i to, že tyto úryvky stále existují beze změny
  v indexu. S nastaveným `TEZAUR_RECEIPT_KEY` nesou také HMAC. To je doklad o neporušenosti, nikoli podpis identity a ne důkaz, že je odpověď pravdivá.
  `declare` mění stvrzenky na prosté prohlášení o použití AI (rumunsky nebo anglicky) s řádkem, který musíte potvrdit sami.
- **Notebooky**: `%load_ext tezaur_client.magics` v Jupyteru dává `%tezaur_ask`, `%%tezaur_audit`, `%%tezaur_coverage`; `python -m tezaur_client.notebook thesis.ipynb` zkontroluje prózu notebooku.

Viz [COMPETITION.md](COMPETITION.md), jak se srovnává s dnešními nástroji, a [REVIEW.md](REVIEW.md) pro změřené, nelichotivé zhodnocení toho, co je a co není prokázáno (čísla přesnosti auditu, měřítko, bezpečnostní nálezy).

## Poctivá omezení

- **Není to pisatel disertace.** Píše koncepty z vašich zdrojů; argument, strukturu a ověření vlastníte vy.
- Kontrola citací je mechanická: zachytí neexistující čísla úryvků a necitované dlouhé odstavce,
  ale nedokáže říci, zda citovaná pasáž větu skutečně podporuje. **Otevřete stranu.**
- `summarize` přenáší odkazy na strany přes několik volání modelu; TEZAUR kontroluje, že v dokumentu existují,
  ne že je každý připojen ke správné větě. Ověřte namátkou.
- `gaps` vidí jen vyhledané úryvky: hlásí, co tyto pasáže nechávají otevřené, ne vše, co chybí.
- Malé modely parafrázují volně. Větší modely (a pomalejší běhy) jsou znatelně věrnější.
- Naskenovaná PDF potřebují nejdřív OCR (např. `ocrmypdf`); hlásí se jako „no text layer“.
- EPUB/DOCX nemají čísla stran, takže jejich citace žádnou stranu nenesou. Kapitoly EPUB se čtou ve vlastním pořadí knihy (spine).
- Úseky (chunks) jsou okna po ~200 slovech (40 překryv) dělená na koncích vět, bez znalosti kapitol. Tabulky a rovnice v PDF se obnovují jen heuristicky (viz výše).
- Kvalita vyhledávání je strop: pokud `search` nevynese správnou pasáž, `ask` ji nemůže použít.

- **Flashcards** ponechají kartu, jen pokud její odpověď cituje existující úryvek; ostatní se zahodí a spočítají.
  `.tsv` má hlavičkové řádky `#separator:tab` / `#html:false` a dva sloupce (přední strana, zadní strana + zdroj); import
  v samotném Anki jsem nemohl otestovat.
- **Druhy konceptů (draft kinds)** mění zadání psaní, ne pravidla: každý druh stále cituje úryvky a `introduction`
  nechává vaše vlastní cíle jako zástupný symbol `[AUTHOR: …]`, místo aby je vymýšlel.

## Odkud se vzaly nápady

Prozkoumáno: AnythingLLM, GPT4All LocalDocs, Kotaemon, Khoj, NotebookLM, PrivateGPT, asistenti založení na Zoteru a
(dnes opuštěná) linuxová distribuce pro studenty UberStudent. Z UberStudentu: nabídka uspořádaná podle akademické dovednosti
(číst / zkoumat / psát / studovat — rozvržení `/help`), studijní pomůcky postavené kolem Anki, šablony pro akademickou práci
(`draft --kind`) a průvodce prvním spuštěním (`doctor`, nápověda „další krok“). UberStudent se také spouštěl živě z USB disku,
k čemuž slouží přenosné rozvržení.

## CI

- `.github/workflows/ci.yml` — při každém pushi/PR: sestavení, `cargo test`, sestavení všech zásuvných modulů a spuštění celé integrační sady (`variants/tests/run-all.sh`, s nainstalovaným poppler a pdflatex, aby se spustily testy PDF); také sestavuje a testuje na Windows a macOS.
- `.github/workflows/release.yml` — ručně nebo při značce `v*`: CLI (3 OS), .deb, .rpm, Electron, Tauri, instalátor pro Windows, rozšíření, Obsidian/VS Code/Office, Capacitor APK a každý zásuvný modul/integrace (`variants/build-plugins.sh`); při značce závěrečná úloha připojí všechny artefakty a `SHA256SUMS.txt` k vydání na GitHubu.
- `portable.yml`, `android.yml`, `docker.yml`, `pages.yml` — složka Windows PortableApps, Android, obraz Dockeru, PWA na GitHub Pages.

**Žádný z těchto workflow zatím na GitHubu neběžel** (lokálně na Linuxu byly vyzkoušeny jen jejich kroky); počítejte s tím, že při prvním spuštění bude třeba opravit cestu nebo chybějící balíček, zejména u Windows, macOS, Electronu, Tauri, iOS a Androidu.

## Záměrně nevytvořeno

- **Ukládání odpovědí modelu zpět do knihovny jako zdrojů**: další odpověď by pak mohla citovat dřívější
  text modelu, jako by šlo o důkaz. Ukládejte koncepty pomocí `-o` a ingestujte je, jen pokud to akceptujete.
- **Cloudové služby embeddingů / přeřazování**: je to proti smyslu místního nástroje. Místní přeřazovač (reranker) je možným
  budoucím přírůstkem.

## Testy

`cargo test` (61 testů, včetně vektorů SHA-256/HMAC a logiky auditu/stvrzenek) a `variants/tests/run-all.sh` — tokenizér/diakritika, BM25, slučování pořadí, filtr dokumentů, dělení na úseky, čtení DOCX/EPUB, parsování
a párování BibTeXu, parsování citací a přepisování stran, parsování REPL, přenosné rozvržení a klient modelu
pro oba protokoly (Ollama NDJSON, OpenAI SSE) proti falešným serverům v témže procesu.

## Licence

MIT © 2026 Alexio (https://trom.tf) — viz [LICENSE](LICENSE).

## Benchmark auditu citací a kontrola referencí

`python3 variants/tests/audit_bench.py target/release/tezaur --check` měří mechanický `audit` na 24 vymyšlených pasážích x 7 druzích tvrzení = 168 kontrol (doslovně, parafráze, číslo zapsané jinak, změněné číslo nebo slovo, negace, špatný zdroj, nesouvisející). Je **syntetický a vytvořený ze šablon**: ukazuje, co lexikální kontrola dokáže a nedokáže vidět, nikoli přesnost na skutečných disertacích. Poslední běh:

| Druh tvrzení | Očekáváno | Správně | Podíl |
|---|---|---|---|
| verbatim | má být přijato | 24/24 | 100 % |
| paraphrase | posláno člověku (nehodnoceno) | 24/24 | 100 % |
| figure-form | má být přijato | 22/24 | 92 % |
| figure-swap | má být označeno | 19/19 | 100 % |
| negation | má být označeno | 1/24 | 4 % |
| wrong-source | má být označeno | 24/24 | 100 % |
| unrelated | má být označeno | 24/24 | 100 % |
| word-swap | má být označeno | 2/5 | 40 % |

Celkem: úplnost označení tam, kde mělo být, 73 % (70/96); přesnost 97 % (70/72); falešné poplachy u správných tvrzení 2/48.

Jak to číst: špatné zdroje, nesouvisející věty a změněná čísla se zachytí; negace a jednotlivá vyměněná slova **ne** (použijte `audit --semantic` s místním modelem, jehož kvalita se skutečným modelem nebyla testována); parafráze se podle návrhu posílají člověku.

`tezaur audit draft.md --online [--fail]` navíc kontroluje, že každá citovaná reference existuje a nebyla stažena (OpenAlex/Crossref). Je dobrovolné, vypisuje na stderr, co odesílá, a odesílá jen DOI/název citovaných záznamů `.bib`. Testováno proti falešným službám; skutečné služby nebyly z vývojového sandboxu dosažitelné.

## Využití sítě a externí nástroje

pdf.js 3.11.174 (Apache-2.0) je lokálně přibalen v PWA (`pwa/vendor/pdfjs`, cachovaný jeho service workerem), v rozšíření prohlížeče (`variants/build-extension.sh` ho zkopíruje a `build-web.py --local-pdfjs` na něj nasměruje stránku) a ve variantě pro YunoHost; jednosouborové `tezaur.html` a další obaly sestavené pomocí `build-web.py` ho načítají z jsDelivr s hashem Subresource Integrity (worker PDF se integritou nekontroluje). transformers.js (jsDelivr, dynamický import, SRI není možné) a model Whisper tiny (Hugging Face) se stále stahují z internetu; boty předávají zprávy přes služby třetích stran. „Místní“ se proto vztahuje na vaše dokumenty a vyhledávací index, nikoli na každou variantu v každém okamžiku. Funkce PDF a OCR potřebují nainstalované `pdftotext`, `pdftoppm` a `tesseract`. Doporučené modely (`llama3.1:8b`, `bge-m3`) nejsou přibaleny a nesou vlastní licence (Llama 3.1 má vlastní komunitní licenci s omezeními použití). Původ: `docs/clean-room/PROVENANCE.md`.

## Podpora

Trade-free: bez sledování, bez reklam. Pokud vám to je užitečné, můžete autora podpořit: https://buymeacoffee.com/echo.of.the.strings

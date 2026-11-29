# TEZAUR

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · **Slovenčina** · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

Verzia: 0.6.0 · Posledná aktualizácia: 2026-11-22

Lokálny výskumný asistent na písanie práce, založený na citáciách. Jeden binárny súbor v jazyku Rust.
Vaše knihy a články zostávajú vo vašom počítači: nič sa nikam neodosiela, pokiaľ nespustíte jeden z online príkazov, ktoré sa zapínajú dobrovoľne (pozri „Používanie siete“).

```
PDF / EPUB / DOCX / txt ──► chunk (page-tagged) ──► index (BM25 + optional embeddings)
   question or section title ──► retrieve ──► local model writes ONLY from the excerpts, with [n] citations
                                             └─► post-check flags invented citations, builds the reference list
```

## Prečo vyhľadávanie namiesto „trénovania na knihách“

Notebook nedokáže dotrénovať model na celej knižnici a dotrénovaný model by aj tak vymýšľal
zdroje. Vyhľadávanie dáva opačnú záruku: každé tvrdenie odkazuje na pasáž (súbor + strana), ktorú môžete
otvoriť a overiť, a model je nútený povedať, čo knižnica *neobsahuje*.

## Inštalácia z repozitárov balíkov (zostavuje a zverejňuje ich CI pri každom pushi)

Pri každom pushi sa tieto repozitáre znova zostavia na GitHub Pages a pred zverejnením sa z nich vykoná inštalácia v čistých kontajneroch (pozri `.github/workflows/pages.yml`).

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
Podpisovanie: repozitáre sa podpisujú GPG až vtedy, keď správca pridá tajný kľúč `GPG_PRIVATE_KEY` (pozri `deploy/signing/README.md`); dovtedy sú nepodpísané. Mechanizmus sa v CI testuje jednorazovým kľúčom. Archívy vydaní a súbory `.deb` nesú bezkľúčové atestácie pôvodu zostavenia Sigstore: `gh attestation verify FILE -R chiuta/TEZAUR`. Index F-Droid je podpísaný jednorazovým kľúčom generovaným pri každom zostavení, takže Android bude pri jeho zmene žiadať o opätovnú inštaláciu.

## Videonávody

13 krátkych návodov (webová aplikácia, CLI, tabuľky/rovnice v PDF, audit, MCP, serverové API, Mesh, inštalácia) s titulkami v angličtine, rumunčine, francúzštine, taliančine, španielčine, portugalčine, nemčine a maďarčine generuje skript `scripts/tutorials/make.py` (pozri `scripts/tutorials/README.md`). Samotné videá sú v `assets/tutorials/` (jeden `.mp4` s 8 voliteľnými stopami titulkov + 8 súborov `.vtt`) a prehrávajú sa na prezentačnej stránke tezaur.chiuta.ro (inštalovateľná webová aplikácia je pod `/app/`). Výstup terminálu je skutočný; model v ukážkach je atrapa a preklady sú nerecenzované strojové preklady.

## Backendy modelov

TEZAUR potrebuje na odpovede lokálny server modelu (nie na `search`, `sources`, `ingest`).

| `--api`  | Server | Predvolená adresa |
|----------|--------|-------------------|
| `ollama` | Ollama | `http://localhost:11434` |
| `jan`    | [Jan](https://jan.ai) — Settings → Local API Server → Start Server | `http://127.0.0.1:1337/v1` |
| `openai` | LM Studio, llama.cpp `llama-server`, vLLM… (zadajte `--host`) | `http://127.0.0.1:8080/v1` |

```bash
tezaur --api jan models            # lists the model ids Jan serves; use one as --model
tezaur --api jan --model <id> ask "…"
```
Alebo uveďte `api = jan` a `model = <id>` v `Data/settings/tezaur.conf` (prenosná verzia), aby ste prepínače nepotrebovali.
V Jan/LM Studio je veľkosť kontextového okna nastavením samotného modelu tam, nie niečím, čo môže TEZAUR vyžiadať.
Embeddingy (`--embed-model`) fungujú, iba ak server ponúka koncový bod pre embeddingy; ak nie, ingest zachová
vaše dokumenty a vyhľadávanie podľa kľúčových slov a oznámi to.

## Nastavenie (príklad s Ollamou)

```bash
cargo build --release                      # binary: target/release/tezaur
ollama pull llama3.1:8b                    # generation; bigger model = better and slower
ollama pull bge-m3                         # optional: multilingual embeddings (Romanian/English/French)
tezaur ingest ~/thesis/library --embed-model bge-m3
```

Vstupy: **pdf, docx, epub, txt, md, html, tex**. Opätovné spustenie `ingest` spracuje iba nové alebo zmenené súbory;
po aktualizácii TEZAUR spustite raz `ingest --force`, aby sa všetko znova prečítalo s novším delením na úseky a novšími čítačkami.
Pasáže sa podľa možnosti režú na hraniciach viet; EPUB sa číta v poradí čítania samotnej knihy.

## Príkazy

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

- `--only smith` (v interaktívnom režime: `/only smith`) obmedzí všetko na dokumenty, ktorých názov, cesta alebo
  citácia sa zhodujú — zdroje jednej kapitoly naraz, ako pracovný priestor.
- **BibTeX**: umiestnite export zo Zotero / Better BibTeX vo formáte `.bib` vedľa indexu (v prenosnej verzii: kdekoľvek v `Data/`).
  Súbor sa páruje podľa citačného kľúča = názvu súboru alebo podľa poľa `file` záznamu. Citácie potom znejú
  „Smith & Doe (2019), p. 3“ a zoznam literatúry obsahuje úplné údaje. Nové indexovanie nie je potrebné.
- **Upozornenie na slabú zhodu**: v režime iba s kľúčovými slovami TEZAUR upozorní, keď najlepšia pasáž pokrýva menej než 40 %
  slov dotazu, namiesto toho, aby nechal model improvizovať z ničoho.

Nastavenia (prepínače / premenné prostredia / `tezaur.conf`): `--api/TEZAUR_API`, `--host/TEZAUR_HOST` (pre Ollamu aj `OLLAMA_HOST`),
`--api-key/TEZAUR_API_KEY`, `--model/TEZAUR_MODEL`, `--embed-model/TEZAUR_EMBED_MODEL`,
`--num-ctx/TEZAUR_NUM_CTX` (Ollama), `--index/TEZAUR_INDEX`, `--only`, `--bib`.

Bibliografický vstup a dotazy (všetko offline, ak nie je uvedené inak):

- **Formáty**: okrem `.bib` sa načítavajú aj súbory s príponami `.ris` a `.csl.json` v priečinku bibliografie
  (`--bib file.json` načíta explicitne ľubovoľný súbor CSL JSON). Typy zdrojov sa mapujú cez CSL JSON;
  čítajú sa BibTeX `@string`, zreťazenie pomocou `#` a dedenie cez `crossref`. DOI, ISBN, ISSN a identifikátory ORCID iD
  sa extrahujú a ich kontrolné číslice sa overujú; `--unify-duplicates` umožní záznamom s rovnakým DOI/ISBN
  odpovedať na citačné kľúče toho druhého.
- **Frázy a blízkosť** (dobrovoľné): s `--phrases` (alebo `TEZAUR_PHRASES=1`) `"exact phrase"` v `search`, `ask` a
  API hľadá slová v danom poradí a `"a b"~5` do vzdialenosti 5 slov od seba; pasáže bez frázy
  sa vyradia a chybne zapísané `~k` zastaví dotaz s chybou. Bez prepínača sú úvodzovky obyčajné
  interpunkčné znamienka, presne ako predtým, takže dotazy v prirodzenom jazyku s úvodzovkami si zachovajú čiastočné zhody.
  Zhoda nezávisí od diakritiky, veľkosti písmen ani od formy Unicode (cache BM25 sa po aktualizácii raz znova zostaví).
- **Lokátory** v `audit`: `[@key, p. 3]`, `pp. 3-5`, `p. 12 ff.`, rímske číslice, označenia `ch.`/`sec.`; rozsah
  sa kontroluje voči každej strane, ktorú uvádza (`page-out-of-range`, `bad-range`).
- **EPUB**: tlačené čísla strán (page-list / `epub:type="pagebreak"`) sa používajú ako čísla strán, ak ich kniha má.
- **Potvrdenky**: `ask --receipt` zapisuje `tezaur-receipt/1`, ako doteraz. Nastavením `TEZAUR_RECEIPT_FORMAT=2` sa namiesto toho zapisuje
  `tezaur-receipt/2` (rovnako v CLI, HTTP API aj MCP): odtlačok a voliteľný HMAC (`TEZAUR_RECEIPT_KEY`)
  sa potom počítajú nad kanonickou formou RFC 8785, takže preformátovanie súboru nevadí. Dokumenty sa pomenúvajú podľa SHA-256
  (zaznamenáva sa pri ingeste do nového súboru `<index>.sha256` vedľa indexu; samotný súbor indexu je bajt po bajte identický
  s predchádzajúcim a pomocný súbor sa zapisuje iba pri zápise indexu, nikdy príkazmi len na čítanie). Dokumenty, ktoré už sú
  v indexe vytvorenom bez neho, sa označia ako „weak identity“ („slabá identita“), kým sa znova neingestujú s `--force`; obyčajný `ingest` nezmenených
  súborov ho nepridá. `PUT`/`GET /api/index` kopírujú iba súbor indexu, takže synchronizovaná kópia nemá identity SHA-256.
  Obe verzie potvrdeniek sa overujú bez ohľadu na to, ktorý formát je práve zvolený.
- **Slušnosť voči Crossref** (`refs --online`, `lit`): `--mailto you@example.org` (alebo `TEZAUR_MAILTO`) vloží vašu adresu
  do User-Agent pre „slušný fond“ Crossref; požiadavky dodržiavajú hlavičky serveru o limitoch rýchlosti, pri 429 ustúpia, pri 403 sa zastavia
  a odpovede sa ukladajú na disk (30 dní pre nálezy, 1 deň pre nenájdené); `--refresh-online` obíde cache.

## Reťazec zdrojov (obálky FFF, offline)

TEZAUR je druhým krokom reťazca, ktorý bez siete premení naskenovaný dokument na citovateľnú referenciu:
`legatorocr scan.png --ocr --author "Name, Given" --fff-year 1999 --fff-out doc.fff.json` -> `tezaur ingest --fff-in doc.fff.json` -> `tezaur bib --fff-out bib.fff.json` -> `veriga --fff-in bib.fff.json --fff-out checked.fff.json` -> AcademiSearch (Library -> Receive).

- `ingest --fff-in FILE` (opakovateľné) prijíma obálku typu `document/ocr` (text po stranách, autor, rok, SHA-256 skenu), `text/plain` alebo `text/markdown`. Obálka sa skopíruje do `fff-inbox/` vedľa indexu, vedľa indexu sa zapíše záznam BibTeX `fff-<key>.bib` (autor, rok, názov, `note = sha256:…`) a strany sa zaindexujú, takže citácie `[@key, p. N]` fungujú a `tezaur audit` ich dokáže skontrolovať. Obyčajné súbory `.fff.json` v priečinku zadanom v `ingest` sa tiež indexujú.
- `bib --fff-out FILE` (alebo `--to fff`) zapíše bibliografiu ako obálku `citation/csl` pre VERIGA alebo AcademiSearch.
- Obmedzenia: chyby OCR v texte sa indexujú tak, ako sú; autor/rok záznamu sú to, čo dostal predchádzajúci krok, neoverujú sa; formát obálky je `docs/FFF-ENVELOPE.md` v github.com/chiuta/chiuta.github.io.

## Prenosná verzia (formát PortableApps.com)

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

Spustenie `tezaur.exe` bez príkazu otvorí interaktívny režim. Dokumenty vnútri `Data/` sa ukladajú podľa
relatívnej cesty, takže priečinok sa dá presúvať medzi diskami a strojmi. Nič sa nezapisuje do registra,
`%APPDATA%` ani do používateľského profilu. Ak namiesto Ollamy používate Jan, Jan si ponecháva vlastný dátový priečinok (dá sa
presunúť v nastaveniach Janu); prenosná je iba strana TEZAUR.

## Verzia v jedinom súbore HTML

`tezaur.html` je tá istá myšlienka v jedinom offline súbore: otvorte ho v prehliadači, pridajte svoje súbory, nasmerujte ho na Ollamu / Jan /
LM Studio. Vyhľadávanie BM25 (bez embeddingov), ask / compare / gaps / summarize / outline / draft / flashcards, BibTeX,
kontrola citácií, export do Anki. Index žije v prehliadači (IndexedDB). PDF potrebujú pdf.js, ktorý sa raz stiahne z CDN.
Server modelu musí povoliť prístup z prehliadača (CORS): pre Ollamu `OLLAMA_ORIGINS=*`, pre Jan → Local API Server → CORS.

### Ďalšie spôsoby spustenia

Pozri `variants/README.md`: server MCP, rozšírenie prehliadača (Chrome/Firefox), desktopové aplikácie Electron a Tauri, `.deb`, Docker,
YunoHost, pluginy pre DokuWiki / WordPress / MediaWiki / Vim / Neovim / Emacs / Sublime / Notepad++ / Obsidian / VS Code / Joplin / Logseq /
Zotero / LibreOffice / Google Docs / Calibre, boty pre Slack / Discord / WhatsApp / Telegram / Matrix / e-mail, klienty PyPI + npm, recepty pre systemd / Helm /
Raspberry Pi / Termux / NixOS a **Mesh** (výmena medzi výskumníkmi peer-to-peer, `variants/MESH.md`) — s úprimným stavom každého z nich.

### Android / telefón

- **`pwa/`**: tá istá stránka ako inštalovateľná webová aplikácia (manifest + service worker). Umiestnite priečinok na ľubovoľný hostiteľ s HTTPS
  (napr. váš YunoHost) a použite Chrome → „Inštalovať aplikáciu“. Po prvej návšteve funguje offline (stránka a čítanie PDF; server modelu je samostatný a diktovanie v prehliadači pri použití sťahuje svoj model z internetu).
- **`android/`**: malý projekt WebView, ktorý zabalí `tezaur.html` do APK. Nie je potrebný žiadny lokálny nástroj na zostavenie:
  GitHub → Actions → *android-apk* → Run workflow → stiahnite `Tezaur-apk` (podpísaný ladiacim kľúčom, inštalovateľný). Alebo otvorte
  `android/` v Android Studiu. **Zatiaľ nezostavené ani nespustené** (SDK sa nedá stiahnuť v mojom sandboxe).
  Server modelu musí byť z telefónu dostupný (Ollama / Jan na vašom PC, tá istá sieť Wi-Fi) so zapnutým CORS.

## Kontroly, ktoré nedáva žiadny iný nástroj (a ich limity)

- **`audit`** číta váš návrh, nájde každé `[@key, p. 3]` v štýle pandoc, vyhľadá *tú stranu* *toho zdroja* a hlási vety, ktoré
  strana nepokrýva (`unsupported`, `weak`), pravdepodobnejšiu stranu (`wrong-page`), kľúče, ktoré nezodpovedajú žiadnemu dokumentu, strany za dĺžkou dokumentu,
  dlhé tvrdenia bez citácie a úvodzovky, ktorých text nie je v zdroji doslovný. Je to test prekrývania termínov: parafráza, ktorá
  používa iné slová, dostane nízke skóre a veta, ktorá opakuje správne slová s nesprávnym významom, dostane vysoké. Povie vám, kde otvoriť knihu.
- **`audit --semantic`** (v0.3) sa pre každú citovanú vetu pýta vášho lokálneho modelu, či pasáž hovorí to isté (SUPPORTS / PARTIAL / CONTRADICTS / UNRELATED).
  Dokáže zachrániť správnu parafrázu a zachytiť negáciu, ktorú prekrývanie slov prijme; každý verdikt, ktorý zmení, je v poznámke označený `[model]`.
  Je taký dobrý, aký je model, ktorý spúšťate, a tu bol testovaný iba proti skriptovanej náhrade (pozri REVIEW.md).
- **`refs`** je účtovníctvo: citované kľúče, ktoré neexistujú ani v `.bib`, ani v knižnici, záznamy `.bib` a indexované dokumenty, ktoré váš text nikdy necituje.
  `refs --online`, `lit` a `oai` (zber OAI-PMH z URL repozitára, ktorú zadáte) sú **jediné** príkazy, ktoré kontaktujú internet (OpenAlex, Crossref; `TEZAUR_MAILTO` pre ich „slušný fond“;
  `TEZAUR_OPENALEX` / `TEZAUR_CROSSREF` na nasmerovanie na zrkadlo). Nikdy sa nespúšťajú implicitne a pred odoslaním čohokoľvek vypíšu upozornenie.
- **Tabuľky a rovnice v PDF** (v0.4): `ingest` drží tabuľku pokope ako jednu pasáž Markdown (najprv popis, hlavička sa opakuje, ak sa musí rozdeliť) a zapisuje
  samostatné rovnice ako `[equation] $$ LaTeX $$ (eq. N)`; `tezaur tables FILE [--csv|--json|-o DIR]` a `tezaur equations FILE` ich exportujú. Dvojstĺpcové strany sa čítajú stĺpec po stĺpci.
  Ide o **heuristiku nad textovou vrstvou poppleru** (vyžaduje `pdftotext`; bez neho ingest prejde na obyčajný text): stĺpce sa obnovujú z medzier 2 a viac medzier,
  takže veľmi husté tabuľky, zlúčené/viacriadkové bunky, tabuľky ako obrázky, poschodové zlomky, matice a dolné/horné indexy (sploštené: `pi ti`) sa nerekonštruujú. Nenahrádza model OCR, ako je Nougat alebo MinerU.
- **`eval`** mení „vyhľadávanie sa zdá v poriadku“ na čísla na vašich vlastných otázkach.
- Index vyhľadávania drží cache BM25 vedľa súboru indexu (`<index>.bm25`, automaticky sa znova zostaví pri zmene knižnice): vyhľadávanie v CLI nad 6 M slovami sa zrýchlilo zo ~4,5 s na ~0,2 s (znova zmerané 2026-10-30 na 6 M syntetických slov, v tomto sandboxe; prvé vyhľadávanie po ingeste zaplatí ~4,5 s za zostavenie cache).
- **`coverage`** a **`novelty`** porovnávajú osnovu alebo nový text s tým, čo vaša knižnica skutočne obsahuje.
- **Potvrdenky** (`ask --receipt`): SHA-256 nad otázkou, modelom, odpoveďou a každou pasážou; `receipt` neskôr overí ju aj to, že tieto pasáže v indexe stále existujú nezmenené.
  S nastaveným `TEZAUR_RECEIPT_KEY` nesú aj HMAC. Je to dôkaz o neoprávnenej zmene, nie podpis identity a nie dôkaz, že odpoveď je pravdivá.
  `declare` premení potvrdenky na jednoduché vyhlásenie o použití AI (rumunsky alebo anglicky) s riadkom, ktorý musíte potvrdiť sami.
- **Notebooky**: `%load_ext tezaur_client.magics` v Jupyteri poskytuje `%tezaur_ask`, `%%tezaur_audit`, `%%tezaur_coverage`; `python -m tezaur_client.notebook thesis.ipynb` audituje text notebooku.

Pozri [COMPETITION.md](COMPETITION.md), ako sa porovnáva so súčasnými nástrojmi, a [REVIEW.md](REVIEW.md) pre odmeraný, nelichotivý prehľad o tom, čo je a čo nie je preukázané (čísla presnosti auditu, škálovanie, bezpečnostné zistenia).

## Úprimné limity

- **Nie je to pisateľ práce.** Pripravuje návrhy z vašich zdrojov; argumentácia, štruktúra a overovanie zostávajú na vás.
- Kontrola citácií je mechanická: zachytí neexistujúce čísla úryvkov a dlhé odseky bez citácie,
  ale nedokáže povedať, či citovaná pasáž vetu skutočne podporuje. **Otvorte stranu.**
- `summarize` prenáša odkazy na strany cez niekoľko volaní modelu; TEZAUR kontroluje, či v dokumente existujú,
  nie či je každý priradený k správnej vete. Kontrolujte výberovo.
- `gaps` vidí iba získané úryvky: hlási, čo tieto pasáže ponechávajú otvorené, nie všetko, čo chýba.
- Malé modely parafrázujú voľne. Väčšie modely (a pomalšie behy) sú citeľne vernejšie.
- Naskenované PDF najprv potrebujú OCR (napr. `ocrmypdf`); hlásia sa ako „no text layer“.
- EPUB/DOCX nemajú čísla strán, takže ich citácie strany neobsahujú. Kapitoly EPUB sa čítajú v poradí spine samotnej knihy.
- Úseky sú okná po ~200 slovách (40 sa prekrýva) rezané na koncoch viet, bez ohľadu na kapitoly. Tabuľky a rovnice v PDF sa obnovujú iba heuristicky (pozri vyššie).
- Kvalita vyhľadávania je strop: ak `search` nevynesie správnu pasáž, `ask` ju nemôže použiť.

- **Kartičky** si ponechajú kartičku, iba ak jej odpoveď cituje existujúci úryvok; ostatné sa vyradia a spočítajú.
  `.tsv` má hlavičkové riadky `#separator:tab` / `#html:false` a dva stĺpce (predná strana, zadná strana + zdroj); import
  do samotného Anki som nemohol otestovať.
- **Druhy návrhov** menia zadanie písania, nie pravidlá: každý druh stále cituje úryvky a `introduction`
  nechá vaše vlastné ciele ako zástupný text `[AUTHOR: …]`, namiesto toho, aby ich vymýšľal.

## Odkiaľ prišli nápady

Preskúmané: AnythingLLM, GPT4All LocalDocs, Kotaemon, Khoj, NotebookLM, PrivateGPT, asistenti založení na Zotero a
(dnes opustená) distribúcia Linuxu pre študentov UberStudent. Z UberStudent: ponuka usporiadaná podľa akademických zručností
(čítať / skúmať / písať / študovať — rozloženie `/help`), študijné pomôcky postavené okolo Anki, šablóny pre akademické práce
(`draft --kind`) a sprievodca prvým spustením (`doctor`, tip „ďalší krok“). UberStudent sa tiež spúšťal priamo z USB kľúča,
na čo slúži prenosné rozloženie.

## CI

- `.github/workflows/ci.yml` — pri každom pushi/PR: zostavenie, `cargo test`, zostavenie všetkých pluginov a spustenie celej integračnej sady (`variants/tests/run-all.sh`, s nainštalovaným poppler a pdflatex, aby sa spustili testy PDF); zostavuje a testuje aj na Windows a macOS.
- `.github/workflows/release.yml` — ručne alebo pri značke `v*`: CLI (3 OS), .deb, .rpm, Electron, Tauri, inštalátor Windows, rozšírenia, Obsidian/VS Code/Office, Capacitor APK a každý plugin/integrácia (`variants/build-plugins.sh`); pri značke záverečná úloha pripojí všetky artefakty a `SHA256SUMS.txt` k vydaniu na GitHube.
- `portable.yml`, `android.yml`, `docker.yml`, `pages.yml` — priečinok Windows PortableApps, Android, obraz Dockeru, PWA na GitHub Pages.

**Žiadny z týchto pracovných postupov ešte na GitHube nebežal** (lokálne na Linuxe sa vyskúšali iba ich kroky); pri prvom spustení očakávajte nutnosť opraviť cestu alebo chýbajúci balík, najmä pre Windows, macOS, Electron, Tauri, iOS a Android.

## Zámerne nevytvorené

- **Ukladanie odpovedí modelu späť do knižnice ako zdrojov**: ďalšia odpoveď by potom mohla citovať
  vlastný skorší text modelu ako dôkaz. Návrhy ukladajte s `-o` a ingestujte ich, iba ak to akceptujete.
- **Cloudové služby embeddingov / prehodnocovania poradia**: v rozpore so zmyslom lokálneho nástroja. Lokálny reranker je možným
  budúcim doplnkom.

## Testy

`cargo test` (61 testov vrátane vektorov SHA-256/HMAC a logiky audit/receipt) a `variants/tests/run-all.sh` — tokenizér/diakritika, BM25, zlučovanie poradí, filter dokumentov, delenie na úseky, čítanie DOCX/EPUB, parsovanie a párovanie
BibTeX, parsovanie citácií a prepisovanie strán, parsovanie REPL, prenosné rozloženie a klient modelu
pre oba protokoly (Ollama NDJSON, OpenAI SSE) voči falošným serverom v rámci procesu.

## Licencia

MIT © 2026 Alexio (https://trom.tf) — pozri [LICENSE](LICENSE).

## Benchmark auditu citácií a kontrola referencií

`python3 variants/tests/audit_bench.py target/release/tezaur --check` meria mechanický `audit` na 24 vymyslených pasážach x 7 druhoch tvrdení = 168 kontrol (doslovné, parafráza, číslo zapísané inak, zmenené číslo alebo slovo, negácia, nesprávny zdroj, nesúvisiace). Je **syntetický a vytvorený zo šablón**: ukazuje, čo lexikálna kontrola dokáže a nedokáže vidieť, nie presnosť na skutočných prácach. Posledný beh:

| Druh tvrdenia | Očakáva sa | Správne | Podiel |
|---|---|---|---|
| verbatim | má byť prijaté | 24/24 | 100 % |
| paraphrase | odoslané človeku (neboduje sa) | 24/24 | 100 % |
| figure-form | má byť prijaté | 22/24 | 92 % |
| figure-swap | má byť označené | 19/19 | 100 % |
| negation | má byť označené | 1/24 | 4 % |
| wrong-source | má byť označené | 24/24 | 100 % |
| unrelated | má byť označené | 24/24 | 100 % |
| word-swap | má byť označené | 2/5 | 40 % |

Spolu: úplnosť označenia toho, čo má byť označené, 73 % (70/96); presnosť 97 % (70/72); falošné poplachy pri správnych tvrdeniach 2/48.

Ako to čítať: nesprávne zdroje, nesúvisiace vety a zmenené čísla sa zachytia; negácie a jednotlivé zamenené slová **nie** (použite `audit --semantic` s lokálnym modelom, ktorého kvalita so skutočným modelom nebola testovaná); parafrázy sa podľa návrhu odosielajú človeku.

`tezaur audit draft.md --online [--fail]` navyše kontroluje, či každá citovaná referencia existuje a nie je stiahnutá (OpenAlex/Crossref). Zapína sa dobrovoľne, na stderr vypíše, čo odosiela, a odosiela iba DOI/názov citovaných záznamov `.bib`. Testované proti falošným službám; skutočné služby neboli z vývojového sandboxu dostupné.

## Používanie siete a externé nástroje

pdf.js 3.11.174 (Apache-2.0) je lokálne súčasťou PWA (`pwa/vendor/pdfjs`, cachuje ho jeho service worker), rozšírenia prehliadača (`variants/build-extension.sh` ho skopíruje a `build-web.py --local-pdfjs` naň nasmeruje stránku) a variantu pre YunoHost; jednosúborový `tezaur.html` a ostatné obaly zostavené pomocou `build-web.py` ho načítavajú z jsDelivr s hašom Subresource Integrity (PDF worker sa na integritu nekontroluje). transformers.js (jsDelivr, dynamický import, SRI nie je možné) a model Whisper tiny (Hugging Face) sa stále sťahujú z internetu; boty preposielajú správy cez služby tretích strán. „Lokálne“ sa preto vzťahuje na vaše dokumenty a vyhľadávací index, nie na každý variant v každom okamihu. Funkcie PDF a OCR potrebujú nainštalované `pdftotext`, `pdftoppm` a `tesseract`. Odporúčané modely (`llama3.1:8b`, `bge-m3`) nie sú súčasťou balíka a majú vlastné licencie (Llama 3.1 má vlastnú komunitnú licenciu s obmedzeniami použitia). Pôvod: `docs/clean-room/PROVENANCE.md`.

## Podpora

Trade-free: bez sledovania, bez reklám. Ak vám to je užitočné, môžete autora podporiť: https://buymeacoffee.com/echo.of.the.strings

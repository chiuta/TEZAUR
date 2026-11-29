# TEZAUR

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · **Hrvatski** · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

Verzija: 0.6.0 · Posljednje ažuriranje: 2026-11-22

Lokalni istraživački asistent za pisanje disertacije, utemeljen na citatima. Jedna Rust izvršna datoteka.
Vaše knjige i članci ostaju na vašem računalu: ništa se nikamo ne šalje osim ako ne pokrenete jednu od neobveznih mrežnih naredbi (vidi „Network use”).

```
PDF / EPUB / DOCX / txt ──► chunk (page-tagged) ──► index (BM25 + optional embeddings)
   question or section title ──► retrieve ──► local model writes ONLY from the excerpts, with [n] citations
                                             └─► post-check flags invented citations, builds the reference list
```

## Zašto dohvaćanje umjesto „treniranja na knjigama”

Prijenosno računalo ne može fino podesiti model na cijeloj knjižnici, a fino podešeni model i dalje bi izmišljao
izvore. Dohvaćanje daje suprotno jamstvo: svaka tvrdnja upućuje na odlomak (datoteka + stranica) koji
možete otvoriti i provjeriti, a model je prisiljen reći što knjižnica *ne* sadrži.

## Instalacija iz repozitorija paketa (CI ih gradi i objavljuje pri svakom pushu)

Svaki push ponovno gradi ove repozitorije na GitHub Pages i prije objave ih instalira u čistim spremnicima (vidi `.github/workflows/pages.yml`).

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
Potpisivanje: repozitoriji se potpisuju GPG-om tek kada održavatelj doda tajnu `GPG_PRIVATE_KEY` (vidi `deploy/signing/README.md`); do tada su nepotpisani. Postupak se u CI-ju testira privremenim ključem. Arhive izdanja i datoteke `.deb` nose Sigstore potvrde o podrijetlu gradnje bez ključa: `gh attestation verify FILE -R chiuta/TEZAUR`. F-Droid indeks potpisuje se privremenim ključem generiranim pri svakoj gradnji, pa će Android tražiti ponovnu instalaciju kad se on promijeni.

## Video upute

13 kratkih uputa (web aplikacija, CLI, PDF tablice/jednadžbe, audit, MCP, API poslužitelja, Mesh, instalacija) s titlovima na engleskom, rumunjskom, francuskom, talijanskom, španjolskom, portugalskom, njemačkom i mađarskom generira `scripts/tutorials/make.py` (vidi `scripts/tutorials/README.md`). Sami videozapisi nalaze se u `assets/tutorials/` (jedan `.mp4` s 8 titlova koji se mogu birati + 8 `.vtt`) i reproduciraju se na stranici predstavljanja, tezaur.chiuta.ro (web aplikacija koja se može instalirati nalazi se pod `/app/`). Izlaz terminala je stvaran; model u demonstracijama je lažan (mock), a prijevodi su nerecenzirani strojni prijevodi.

## Pozadinski modeli

TEZAUR treba lokalni poslužitelj modela za odgovore (ne za `search`, `sources`, `ingest`).

| `--api`  | Poslužitelj | Zadana adresa |
|----------|--------|-----------------|
| `ollama` | Ollama | `http://localhost:11434` |
| `jan`    | [Jan](https://jan.ai) — Settings → Local API Server → Start Server | `http://127.0.0.1:1337/v1` |
| `openai` | LM Studio, llama.cpp `llama-server`, vLLM… (zadajte `--host`) | `http://127.0.0.1:8080/v1` |

```bash
tezaur --api jan models            # lists the model ids Jan serves; use one as --model
tezaur --api jan --model <id> ask "…"
```
Ili stavite `api = jan` i `model = <id>` u `Data/settings/tezaur.conf` (prijenosno) pa zastavice nisu potrebne.
Kod Jana/LM Studija veličina kontekstnog prozora postavka je tamošnjeg modela, a ne nešto što TEZAUR može zatražiti.
Ugradnje (`--embed-model`) rade samo ako poslužitelj nudi krajnju točku za ugradnje; ako ne, ingest zadržava
vaše dokumente i pretraživanje po ključnim riječima, i to javlja.

## Postavljanje (primjer s Ollamom)

```bash
cargo build --release                      # binary: target/release/tezaur
ollama pull llama3.1:8b                    # generation; bigger model = better and slower
ollama pull bge-m3                         # optional: multilingual embeddings (Romanian/English/French)
tezaur ingest ~/thesis/library --embed-model bge-m3
```

Ulazni formati: **pdf, docx, epub, txt, md, html, tex**. Ponovno pokretanje `ingest` obrađuje samo nove ili promijenjene datoteke;
nakon nadogradnje TEZAUR-a jednom pokrenite `ingest --force` kako bi se sve ponovno pročitalo novijim dijeljenjem na odlomke i čitačima.
Odlomci se, kad je moguće, režu na granicama rečenica; EPUB-ovi se čitaju redoslijedom čitanja same knjige.

## Naredbe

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

- `--only smith` (interaktivno: `/only smith`) ograničava sve na dokumente čiji naslov, putanja ili
  citat odgovaraju — izvori jednog poglavlja odjednom, poput radnog prostora.
- **BibTeX**: ubacite izvoz `.bib` iz Zotera / Better BibTeXa pokraj indeksa (prijenosno: bilo gdje u `Data/`).
  Datoteka se povezuje po ključu citata = naziv datoteke, ili po polju `file` u unosu. Citati se tada čitaju
  „Smith & Doe (2019), p. 3”, a popis literature nosi pune podatke. Ponovno indeksiranje nije potrebno.
- **Upozorenje o slabom podudaranju**: u načinu samo s ključnim riječima TEZAUR upozorava kad najbolji odlomak pokriva manje od 40 %
  pojmova upita, umjesto da dopusti modelu improvizaciju oko ničega.

Postavke (zastavice / env / `tezaur.conf`): `--api/TEZAUR_API`, `--host/TEZAUR_HOST` (Ollama također `OLLAMA_HOST`),
`--api-key/TEZAUR_API_KEY`, `--model/TEZAUR_MODEL`, `--embed-model/TEZAUR_EMBED_MODEL`,
`--num-ctx/TEZAUR_NUM_CTX` (Ollama), `--index/TEZAUR_INDEX`, `--only`, `--bib`.

Bibliografski ulaz i upiti (sve izvan mreže osim ako je navedeno drugačije):

- **Formati**: uz `.bib` učitavaju se i datoteke koje završavaju na `.ris` i `.csl.json` u mapi bibliografije
  (`--bib file.json` izričito učitava bilo koju CSL JSON datoteku). Vrste referenci preslikavaju se kroz CSL JSON;
  čitaju se BibTeX `@string`, spajanje znakom `#` i nasljeđivanje `crossref`. DOI-ji, ISBN-ovi, ISSN-ovi i ORCID iD-ovi
  izdvajaju se i provjeravaju im se kontrolne znamenke; `--unify-duplicates` omogućuje da unosi s istim DOI-jem/ISBN-om
  odgovaraju na ključeve citata jedni drugih.
- **Fraze i blizina** (neobvezno): uz `--phrases` (ili `TEZAUR_PHRASES=1`), `"exact phrase"` u `search`, `ask` i
  API-ju podudara riječi redom, a `"a b"~5` unutar 5 riječi jedne od druge; odlomci bez fraze
  odbacuju se, a neispravan `~k` zaustavlja upit s pogreškom. Bez zastavice navodnici su obični
  interpunkcijski znakovi, točno kao prije, pa pitanja na prirodnom jeziku s navodnicima zadržavaju djelomična podudaranja.
  Podudaranje ne razlikuje naglaske, velika i mala slova niti oblike Unicodea (BM25 predmemorija nakon nadogradnje se jednom ponovno gradi).
- **Lokatori** u `audit`: `[@key, p. 3]`, `pp. 3-5`, `p. 12 ff.`, rimski brojevi, oznake `ch.`/`sec.`; raspon
  se provjerava prema svakoj stranici koju navodi (`page-out-of-range`, `bad-range`).
- **EPUB**: tiskani brojevi stranica (page-list / `epub:type="pagebreak"`) koriste se kao brojevi stranica kad ih knjiga ima.
- **Potvrde (receipts)**: `ask --receipt` piše `tezaur-receipt/1`, kao i prije. Postavite `TEZAUR_RECEIPT_FORMAT=2` da se umjesto toga piše
  `tezaur-receipt/2` (CLI, HTTP API i MCP jednako): sažetak i neobvezni HMAC (`TEZAUR_RECEIPT_KEY`)
  tada se računaju nad kanonskim oblikom prema RFC 8785, pa preoblikovanje datoteke nije važno. Dokumenti se imenuju prema SHA-256
  (bilježi se pri ingestiji u novoj datoteci `<index>.sha256` pokraj indeksa; sama datoteka indeksa bajt-po-bajt je jednaka
  prijašnjoj, a pomoćna datoteka piše se samo kad se piše indeks, nikad naredbama samo za čitanje). Dokumenti koji su već u
  indeksu izgrađenom bez nje označeni su kao „weak identity” dok se ne ponovno unesu s `--force`; običan `ingest` nepromijenjenih
  datoteka ne dodaje je. `PUT`/`GET /api/index` kopiraju samo datoteku indeksa, pa sinkronizirana kopija nema SHA-256 identitete.
  Obje verzije potvrda provjeravaju se, bez obzira na to koji je format trenutačno odabran.
- **Pristojnost prema Crossrefu** (`refs --online`, `lit`): `--mailto you@example.org` (ili `TEZAUR_MAILTO`) stavlja vašu adresu
  u User-Agent za Crossrefov „polite pool”; zahtjevi slijede zaglavlja ograničenja brzine poslužitelja, usporavaju kod 429, staju kod 403,
  a odgovori se spremaju na disk (30 dana za pogotke, 1 dan za promašaje); `--refresh-online` zaobilazi predmemoriju.

## Lanac izvora (FFF omotnice, izvan mreže)

TEZAUR je drugi korak lanca koji skenirani dokument pretvara u citabilnu referencu bez mreže:
`legatorocr scan.png --ocr --author "Name, Given" --fff-year 1999 --fff-out doc.fff.json` -> `tezaur ingest --fff-in doc.fff.json` -> `tezaur bib --fff-out bib.fff.json` -> `veriga --fff-in bib.fff.json --fff-out checked.fff.json` -> AcademiSearch (Library -> Receive).

- `ingest --fff-in FILE` (ponovljivo) prihvaća omotnicu tipa `document/ocr` (tekst po stranici, autor, godina, SHA-256 skena), `text/plain` ili `text/markdown`. Omotnica se kopira u `fff-inbox/` pokraj indeksa, BibTeX unos `fff-<key>.bib` zapisuje se uz indeks (autor, godina, naslov, `note = sha256:…`), a stranice se indeksiraju, pa citati `[@key, p. N]` rade i `tezaur audit` ih može provjeriti. Obične datoteke `.fff.json` u mapi zadanoj naredbi `ingest` također se indeksiraju.
- `bib --fff-out FILE` (ili `--to fff`) zapisuje bibliografiju kao omotnicu `citation/csl`, za VERIGA ili AcademiSearch.
- Ograničenja: OCR pogreške u tekstu indeksiraju se onakve kakve jesu; autor/godina unosa onakvi su kakvi su zadani prethodnom koraku, nisu provjereni; format omotnice je `docs/FFF-ENVELOPE.md` u github.com/chiuta/chiuta.github.io.

## Prijenosna inačica (format PortableApps.com)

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

Pokretanje `tezaur.exe` bez naredbe otvara interaktivni način. Dokumenti unutar `Data/` pohranjuju se
relativnom putanjom, pa se mapa može premještati između diskova i računala. Ništa se ne zapisuje u registar,
`%APPDATA%` ili korisnički profil. Ako umjesto Ollame koristite Jan, Jan čuva vlastitu mapu s podacima (može se
premjestiti u postavkama Jana); prijenosna je samo strana TEZAUR-a.

## Inačica u jednoj HTML datoteci

`tezaur.html` je ista zamisao u jednoj datoteci koja radi izvan mreže: otvorite je u pregledniku, dodajte svoje datoteke, usmjerite je na Ollamu / Jan /
LM Studio. BM25 pretraživanje (bez ugradnji), ask / compare / gaps / summarize / outline / draft / flashcards, BibTeX,
provjera citata, izvoz za Anki. Indeks živi u pregledniku (IndexedDB). PDF-ovi trebaju pdf.js, koji se jednom dohvaća s CDN-a.
Poslužitelj modela mora dopuštati pristup iz preglednika (CORS): Ollama `OLLAMA_ORIGINS=*`, Jan → Local API Server → CORS.

### Drugi načini pokretanja

Vidi `variants/README.md`: MCP poslužitelj, proširenje za preglednik (Chrome/Firefox), desktop aplikacije Electron i Tauri, `.deb`, Docker,
YunoHost, dodaci za DokuWiki / WordPress / MediaWiki / Vim / Neovim / Emacs / Sublime / Notepad++ / Obsidian / VS Code / Joplin / Logseq /
Zotero / LibreOffice / Google Docs / Calibre, botovi za Slack / Discord / WhatsApp / Telegram / Matrix / e-poštu, PyPI + npm klijenti, recepti za systemd / Helm /
Raspberry Pi / Termux / NixOS, i **Mesh** (peer-to-peer razmjena među istraživačima, `variants/MESH.md`) — uz iskren status za svaku od njih.

### Android / mobitel

- **`pwa/`**: ista stranica kao web aplikacija koja se može instalirati (manifest + service worker). Stavite mapu na bilo koji HTTPS poslužitelj
  (npr. svoj YunoHost) i koristite Chrome → „Install app”. Radi izvan mreže nakon prvog posjeta (stranica i čitanje PDF-a; poslužitelj modela je zaseban, a diktiranje u pregledniku dohvaća svoj model s interneta kad se koristi).
- **`android/`**: mali WebView projekt koji `tezaur.html` ugrađuje u APK. Lokalni alati nisu potrebni:
  GitHub → Actions → *android-apk* → Run workflow → preuzmite `Tezaur-apk` (potpisan debug ključem, može se instalirati). Ili otvorite
  `android/` u Android Studiju. **Još nije izgrađeno ni pokrenuto** (SDK se ne može preuzeti u mom sandboxu).
  Poslužitelj modela mora biti dostupan s telefona (Ollama / Jan na vašem računalu, ista Wi-Fi mreža) s uključenim CORS-om.

## Provjere koje nijedan drugi alat ne daje (i njihova ograničenja)

- **`audit`** čita vaš nacrt, pronalazi svaki `[@key, p. 3]` u stilu pandoca, traži *tu stranicu* *tog izvora* i javlja rečenice koje
  stranica ne pokriva (`unsupported`, `weak`), vjerojatniju stranicu (`wrong-page`), ključeve koji ne odgovaraju nijednom dokumentu, stranice izvan duljine dokumenta,
  duge izjave bez citata te navodnike čiji tekst nije doslovno u izvoru. To je test preklapanja pojmova: parafraza koja
  koristi druge riječi dobit će nizak rezultat, a rečenica koja ponavlja prave riječi s pogrešnim značenjem dobit će visok. Govori vam gdje otvoriti knjigu.
- **`audit --semantic`** (v0.3) pita vaš lokalni model, za svaku citiranu rečenicu, kaže li odlomak isto (SUPPORTS / PARTIAL / CONTRADICTS / UNRELATED).
  Može spasiti ispravnu parafrazu i uhvatiti negaciju koju preklapanje riječi prihvaća; svaka presuda koju promijeni označena je s `[model]` u bilješci.
  Samo je onoliko dobar koliko je dobar model koji pokrećete, a ovdje je testiran samo na skriptiranoj zamjeni (vidi REVIEW.md).
- **`refs`** je knjigovodstvo: citirani ključevi koji ne postoje ni u `.bib` ni u knjižnici, unosi `.bib` i indeksirani dokumenti koje vaš tekst nikad ne citira.
  `refs --online`, `lit` i `oai` (OAI-PMH žetva s URL-a repozitorija koji zadate) **jedine su naredbe** koje kontaktiraju internet (OpenAlex, Crossref; `TEZAUR_MAILTO` za njihov „polite pool”;
  `TEZAUR_OPENALEX` / `TEZAUR_CROSSREF` za usmjeravanje na zrcalo). Nikad se ne pokreću implicitno i ispisuju obavijest prije slanja bilo čega.
- **Tablice i jednadžbe u PDF-ovima** (v0.4): `ingest` drži tablicu na okupu kao jedan Markdown odlomak (prvo naslov, zaglavlje se ponavlja ako se mora dijeliti) i piše
  istaknute jednadžbe kao `[equation] $$ LaTeX $$ (eq. N)`; `tezaur tables FILE [--csv|--json|-o DIR]` i `tezaur equations FILE` ih izvoze. Stranice u dva stupca čitaju se stupac po stupac.
  To je **heuristika nad tekstnim slojem popplera** (treba `pdftotext`; bez njega ingest se vraća na običan tekst): stupci se rekonstruiraju iz razmaka od 2+ razmaka, pa vrlo guste tablice,
  spojene/višeretčane ćelije, tablice koje su slike, naslagani razlomci, matrice i donji/gornji indeksi (spljošteni: `pi ti`) nisu rekonstruirani. Ne zamjenjuje OCR model poput Nougata ili MinerU-a.
- **`eval`** pretvara „pretraga se čini dobrom” u brojke na vašim vlastitim pitanjima.
- Indeks pretraživanja drži BM25 predmemoriju pokraj datoteke indeksa (`<index>.bm25`, automatski se ponovno gradi kad se knjižnica promijeni): CLI pretraga nad 6 M riječi pala je s ~4,5 s na ~0,2 s (ponovno izmjereno 2026-10-30 na 6 M sintetičkih riječi, u ovom sandboxu; prva pretraga nakon ingesta plaća izgradnju predmemorije od ~4,5 s).
- **`coverage`** i **`novelty`** uspoređuju nacrt ili novi tekst s onim što vaša knjižnica doista sadrži.
- **Potvrde** (`ask --receipt`): SHA-256 nad pitanjem, modelom, odgovorom i svakim odlomkom; `receipt` kasnije provjerava njega i da ti odlomci i dalje postoje nepromijenjeni
  u indeksu. S postavljenim `TEZAUR_RECEIPT_KEY` nose i HMAC. To je dokaz neovlaštene izmjene, a ne potpis identiteta, niti dokaz da je odgovor istinit.
  `declare` pretvara potvrde u običnu izjavu o uporabi umjetne inteligencije (rumunjski ili engleski) s retkom koji morate sami potvrditi.
- **Bilježnice**: `%load_ext tezaur_client.magics` u Jupyteru daje `%tezaur_ask`, `%%tezaur_audit`, `%%tezaur_coverage`; `python -m tezaur_client.notebook thesis.ipynb` provjerava prozu u bilježnici.

Vidi [COMPETITION.md](COMPETITION.md) za usporedbu s današnjim alatima i [REVIEW.md](REVIEW.md) za izmjeren, nelaskav pregled onoga što jest i nije dokazano (brojke točnosti audita, mjerilo, sigurnosni nalazi).

## Iskrena ograničenja

- **Nije pisac disertacije.** Piše nacrte iz vaših izvora; argument, strukturu i provjeru posjedujete vi.
- Provjera citata je mehanička: hvata nepostojeće brojeve izvadaka i necitirane duge odlomke,
  ali ne može reći podupire li citirani odlomak doista rečenicu. **Otvorite stranicu.**
- `summarize` prenosi reference na stranice kroz nekoliko poziva modela; TEZAUR provjerava da postoje u dokumentu,
  a ne da je svaka vezana uz pravu rečenicu. Provjerite nasumično.
- `gaps` vidi samo dohvaćene izvatke: javlja što ti odlomci ostavljaju otvorenim, a ne sve što nedostaje.
- Mali modeli parafraziraju olabavljeno. Veći modeli (i sporija izvođenja) osjetno su vjerniji.
- Skenirani PDF-ovi najprije trebaju OCR (npr. `ocrmypdf`); prijavljuju se kao „no text layer”.
- EPUB/DOCX nemaju brojeve stranica, pa njihovi citati ne nose stranicu. EPUB poglavlja čitaju se redoslijedom same knjige (spine).
- Odlomci su prozori od ~200 riječi (40 preklapanja) rezani na krajevima rečenica, bez prepoznavanja poglavlja. Tablice i jednadžbe u PDF-ovima obnavljaju se samo heuristički (vidi gore).
- Kvaliteta dohvaćanja je gornja granica: ako `search` ne izvuče pravi odlomak, `ask` ga ne može upotrijebiti.

- **Flashcards** zadržavaju karticu samo ako njezin odgovor citira izvadak koji postoji; ostale odbacuje i broji.
  `.tsv` ima zaglavne retke `#separator:tab` / `#html:false` i dva stupca (prednja strana, stražnja strana + izvor); uvoz
  u samom Anki-ju nisam mogao testirati.
- **Vrste nacrta** mijenjaju zadatak pisanja, a ne pravila: svaka vrsta i dalje citira izvatke, a `introduction`
  vaše vlastite ciljeve ostavlja kao rezervirano mjesto `[AUTHOR: …]` umjesto da ih izmišlja.

## Odakle su došle ideje

Pregledani su: AnythingLLM, GPT4All LocalDocs, Kotaemon, Khoj, NotebookLM, PrivateGPT, asistenti temeljeni na Zoteru i
(sada napuštena) Linux distribucija UberStudent za studente. Od UberStudenta: izbornik organiziran prema akademskoj vještini
(čitati / istraživati / pisati / učiti — raspored `/help`), pomagala za učenje izgrađena oko Anki-ja, predlošci za akademski rad
(`draft --kind`) i vodič za prvo pokretanje (`doctor`, savjet „sljedeći korak”). UberStudent se također pokretao uživo s USB stika,
čemu služi prijenosni raspored.

## CI

- `.github/workflows/ci.yml` — pri svakom pushu/PR-u: gradnja, `cargo test`, gradnja svih dodataka i pokretanje cijelog integracijskog paketa (`variants/tests/run-all.sh`, s instaliranim poppler i pdflatex kako bi se PDF testovi pokrenuli); također gradi i testira na Windowsu i macOS-u.
- `.github/workflows/release.yml` — ručno ili na oznaku `v*`: CLI (3 OS-a), .deb, .rpm, Electron, Tauri, Windows instalacijski program, proširenja, Obsidian/VS Code/Office, Capacitor APK i svaki dodatak/integracija (`variants/build-plugins.sh`); na oznaku, završni posao prilaže sve artefakte i `SHA256SUMS.txt` izdanju na GitHubu.
- `portable.yml`, `android.yml`, `docker.yml`, `pages.yml` — Windows PortableApps mapa, Android, Docker slika, PWA na GitHub Pages.

**Nijedan od ovih tijekova rada još nije pokrenut na GitHubu** (samo su im koraci isprobani lokalno na Linuxu); očekujte da ćete pri prvom pokretanju morati popraviti putanju ili paket koji nedostaje, osobito za Windows, macOS, Electron, Tauri, iOS i Android.

## Namjerno neizgrađeno

- **Spremanje odgovora modela natrag u knjižnicu kao izvora**: sljedeći bi odgovor tada mogao citirati vlastiti raniji
  tekst modela kao da je dokaz. Spremajte nacrte s `-o`, a unosite ih samo ako to prihvaćate.
- **Oblačne usluge ugradnji / ponovnog rangiranja**: suprotno smislu lokalnog alata. Lokalni reranker mogući je
  budući dodatak.

## Testovi

`cargo test` (61 test, uklj. SHA-256/HMAC vektore i logiku audita/potvrda) i `variants/tests/run-all.sh` — tokenizator/dijakritici, BM25, spajanje rangiranja, filtar dokumenata, dijeljenje na odlomke, čitanje DOCX/EPUB, parsiranje
i podudaranje BibTeXa, parsiranje citata i prepisivanje stranica, parsiranje REPL-a, prijenosni raspored i klijent modela
za oba protokola (Ollama NDJSON, OpenAI SSE) naspram lažnih poslužitelja u istom procesu.

## Licenca

MIT © 2026 Alexio (https://trom.tf) — vidi [LICENSE](LICENSE).

## Mjerilo audita citata i provjera referenci

`python3 variants/tests/audit_bench.py target/release/tezaur --check` mjeri mehanički `audit` na 24 izmišljena odlomka x 7 vrsta tvrdnji = 168 provjera (doslovno, parafraza, broj napisan na drugi način, promijenjen broj ili riječ, negacija, pogrešan izvor, nepovezano). **Sintetično je i izgrađeno iz predložaka**: pokazuje što leksička provjera može i ne može vidjeti, a ne točnost na stvarnim disertacijama. Posljednje izvođenje:

| Vrsta tvrdnje | Očekivano | Točno | Stopa |
|---|---|---|---|
| verbatim | treba biti prihvaćeno | 24/24 | 100 % |
| paraphrase | šalje se čovjeku (ne boduje se) | 24/24 | 100 % |
| figure-form | treba biti prihvaćeno | 22/24 | 92 % |
| figure-swap | treba biti označeno | 19/19 | 100 % |
| negation | treba biti označeno | 1/24 | 4 % |
| wrong-source | treba biti označeno | 24/24 | 100 % |
| unrelated | treba biti označeno | 24/24 | 100 % |
| word-swap | treba biti označeno | 2/5 | 40 % |

Ukupno: odziv označavanja kad je trebalo 73 % (70/96); preciznost 97 % (70/72); lažni alarmi na ispravnim tvrdnjama 2/48.

Kako to čitati: pogrešni izvori, nepovezane rečenice i promijenjeni brojevi se hvataju; negacije i pojedinačno zamijenjene riječi **ne** (koristite `audit --semantic` s lokalnim modelom, čija je kvaliteta s pravim modelom netestirana); parafraze se po dizajnu šalju čovjeku.

`tezaur audit draft.md --online [--fail]` dodatno provjerava da svaka citirana referenca postoji i nije povučena (OpenAlex/Crossref). Neobvezno je, ispisuje što šalje na stderr i šalje samo DOI/naslov citiranih unosa `.bib`. Testirano naspram lažnih usluga; prave usluge nisu bile dostupne iz razvojnog sandboxa.

## Korištenje mreže i vanjski alati

pdf.js 3.11.174 (Apache-2.0) lokalno je uključen u PWA (`pwa/vendor/pdfjs`, u predmemoriji njegovog service workera), u proširenju za preglednik (`variants/build-extension.sh` ga kopira, a `build-web.py --local-pdfjs` usmjerava stranicu na njega) i u YunoHost inačicu; `tezaur.html` u jednoj datoteci i ostali omotači izgrađeni s `build-web.py` učitavaju ga s jsDelivra uz hash Subresource Integrity (PDF worker se ne provjerava integritetom). transformers.js (jsDelivr, dinamički import, SRI nije moguć) i model Whisper tiny (Hugging Face) i dalje se dohvaćaju s interneta; botovi prosljeđuju poruke preko usluga trećih strana. „Lokalno” se stoga odnosi na vaše dokumente i indeks dohvaćanja, a ne na svaku inačicu u svakom trenutku. PDF i OCR značajke trebaju instalirane `pdftotext`, `pdftoppm` i `tesseract`. Preporučeni modeli (`llama3.1:8b`, `bge-m3`) nisu priloženi i nose vlastite licence (Llama 3.1 ima vlastitu licencu zajednice s ograničenjima uporabe). Podrijetlo: `docs/clean-room/PROVENANCE.md`.

## Podrška

Trade-free: bez praćenja, bez oglasa. Ako vam je korisno, možete podržati autora: https://buymeacoffee.com/echo.of.the.strings

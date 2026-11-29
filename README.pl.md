# TEZAUR

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · **Polski** · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

Wersja: 0.6.0 · Ostatnia aktualizacja: 2026-11-22

Lokalny asystent badawczy do pisania pracy dyplomowej, oparty na cytowaniu źródeł. Jeden plik binarny w Rust.
Twoje książki i artykuły pozostają na Twoim komputerze: nic nie jest nigdzie wysyłane, dopóki nie uruchomisz jednego z opcjonalnych poleceń online (zob. „Użycie sieci”).

```
PDF / EPUB / DOCX / txt ──► chunk (page-tagged) ──► index (BM25 + optional embeddings)
   question or section title ──► retrieve ──► local model writes ONLY from the excerpts, with [n] citations
                                             └─► post-check flags invented citations, builds the reference list
```

## Dlaczego wyszukiwanie zamiast „trenowania na książkach”

Laptop nie może dostroić modelu na całej bibliotece, a dostrojony model i tak zmyślałby
źródła. Wyszukiwanie daje odwrotną gwarancję: każde twierdzenie wskazuje fragment (plik + strona), który
możesz otworzyć i sprawdzić, a model jest zmuszony powiedzieć, czego biblioteka *nie* zawiera.

## Instalacja z repozytoriów pakietów (budowanych i publikowanych przez CI przy każdym pushu)

Każdy push przebudowuje te repozytoria na GitHub Pages i instaluje z nich pakiety w czystych kontenerach przed publikacją (zob. `.github/workflows/pages.yml`).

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
Podpisywanie: repozytoria są podpisywane kluczem GPG dopiero wtedy, gdy opiekun doda sekret `GPG_PRIVATE_KEY` (zob. `deploy/signing/README.md`); do tego czasu są niepodpisane. Mechanizm jest testowany w CI za pomocą jednorazowego klucza. Archiwa wydań i pliki `.deb` zawierają bezkluczowe poświadczenia pochodzenia kompilacji Sigstore: `gh attestation verify FILE -R chiuta/TEZAUR`. Indeks F-Droid jest podpisywany jednorazowym kluczem generowanym przy każdej kompilacji, więc Android poprosi o ponowną instalację, gdy ten klucz się zmieni.

## Samouczki wideo

13 krótkich samouczków (aplikacja webowa, CLI, tabele/równania w PDF, audyt, MCP, API serwera, Mesh, instalacja) z napisami po angielsku, rumuńsku, francusku, włosku, hiszpańsku, portugalsku, niemiecku i węgiersku jest generowanych przez `scripts/tutorials/make.py` (zob. `scripts/tutorials/README.md`). Same filmy znajdują się w `assets/tutorials/` (jeden plik `.mp4` z 8 wybieralnymi ścieżkami napisów + 8 plików `.vtt`) i są odtwarzane na stronie prezentacji, tezaur.chiuta.ro (instalowalna aplikacja webowa znajduje się pod `/app/`). Wyjście terminala jest prawdziwe; model w demonstracjach jest atrapą, a tłumaczenia to niezweryfikowane tłumaczenia maszynowe.

## Backendy modeli

TEZAUR potrzebuje lokalnego serwera modeli do generowania odpowiedzi (nie do `search`, `sources`, `ingest`).

| `--api`  | Serwer | Adres domyślny |
|----------|--------|-----------------|
| `ollama` | Ollama | `http://localhost:11434` |
| `jan`    | [Jan](https://jan.ai) — Settings → Local API Server → Start Server | `http://127.0.0.1:1337/v1` |
| `openai` | LM Studio, llama.cpp `llama-server`, vLLM… (podaj `--host`) | `http://127.0.0.1:8080/v1` |

```bash
tezaur --api jan models            # lists the model ids Jan serves; use one as --model
tezaur --api jan --model <id> ask "…"
```
Albo wpisz `api = jan` i `model = <id>` w `Data/settings/tezaur.conf` (wersja przenośna), aby nie musieć podawać flag.
W Jan/LM Studio okno kontekstu jest ustawieniem modelu w tych programach, a nie czymś, o co TEZAUR może poprosić.
Embeddingi (`--embed-model`) działają tylko wtedy, gdy serwer udostępnia punkt końcowy embeddingów; jeśli nie, ingest zachowuje
Twoje dokumenty i wyszukiwanie po słowach kluczowych i informuje o tym.

## Konfiguracja (przykład z Ollama)

```bash
cargo build --release                      # binary: target/release/tezaur
ollama pull llama3.1:8b                    # generation; bigger model = better and slower
ollama pull bge-m3                         # optional: multilingual embeddings (Romanian/English/French)
tezaur ingest ~/thesis/library --embed-model bge-m3
```

Dane wejściowe: **pdf, docx, epub, txt, md, html, tex**. Ponowne uruchomienie `ingest` przetwarza tylko nowe lub zmienione pliki;
po aktualizacji TEZAUR uruchom raz `ingest --force`, aby ponownie wczytać wszystko za pomocą nowszego dzielenia na fragmenty i nowszych czytników.
Fragmenty są w miarę możliwości cięte na granicach zdań; pliki EPUB są czytane w kolejności czytania właściwej danej książce.

## Polecenia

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

- `--only smith` (w trybie interaktywnym: `/only smith`) ogranicza wszystko do dokumentów, których tytuł, ścieżka lub
  cytowanie pasuje — źródła jednego rozdziału naraz, jak przestrzeń robocza.
- **BibTeX**: umieść eksport `.bib` z Zotero / Better BibTeX obok indeksu (w wersji przenośnej: gdziekolwiek w `Data/`).
  Plik jest dopasowywany po kluczu cytowania = nazwie pliku albo po polu `file` wpisu. Cytowania mają wtedy postać
  „Smith & Doe (2019), s. 3”, a lista referencji zawiera pełne dane. Nie jest potrzebne ponowne indeksowanie.
- **Ostrzeżenie o słabym dopasowaniu**: w trybie wyłącznie słów kluczowych TEZAUR ostrzega, gdy najlepszy fragment pokrywa mniej niż 40% terminów
  zapytania, zamiast pozwolić modelowi improwizować wokół niczego.

Ustawienia (flagi / zmienne środowiskowe / `tezaur.conf`): `--api/TEZAUR_API`, `--host/TEZAUR_HOST` (Ollama także `OLLAMA_HOST`),
`--api-key/TEZAUR_API_KEY`, `--model/TEZAUR_MODEL`, `--embed-model/TEZAUR_EMBED_MODEL`,
`--num-ctx/TEZAUR_NUM_CTX` (Ollama), `--index/TEZAUR_INDEX`, `--only`, `--bib`.

Dane bibliograficzne i zapytania (wszystko offline, o ile nie zaznaczono inaczej):

- **Formaty**: oprócz `.bib` ładowane są także pliki z rozszerzeniem `.ris` i `.csl.json` w folderze bibliografii
  (`--bib file.json` jawnie ładuje dowolny plik CSL JSON). Typy źródeł są mapowane przez CSL JSON;
  odczytywane są BibTeX `@string`, konkatenacja `#` i dziedziczenie `crossref`. Numery DOI, ISBN, ISSN i identyfikatory ORCID iD
  są wyodrębniane, a ich cyfry kontrolne weryfikowane; `--unify-duplicates` sprawia, że wpisy z tym samym DOI/ISBN
  odpowiadają na swoje wzajemne klucze cytowań.
- **Frazy i bliskość** (opcjonalnie): z `--phrases` (lub `TEZAUR_PHRASES=1`) `"exact phrase"` w `search`, `ask` i
  API dopasowuje słowa w podanej kolejności, a `"a b"~5` w odległości do 5 słów od siebie; fragmenty bez tej frazy są
  odrzucane, a błędne `~k` przerywa zapytanie z komunikatem o błędzie. Bez tej flagi cudzysłowy są zwykłą
  interpunkcją, dokładnie jak dotąd, więc pytania w języku naturalnym zawierające cudzysłowy zachowują swoje częściowe dopasowania.
  Dopasowanie nie rozróżnia akcentów, wielkości liter ani postaci Unicode (pamięć podręczna BM25 jest po aktualizacji przebudowywana jednorazowo).
- **Lokalizatory** w `audit`: `[@key, p. 3]`, `pp. 3-5`, `p. 12 ff.`, cyfry rzymskie, etykiety `ch.`/`sec.`; zakres
  jest sprawdzany względem każdej wymienionej w nim strony (`page-out-of-range`, `bad-range`).
- **EPUB**: drukowane numery stron (page-list / `epub:type="pagebreak"`) są używane jako numery stron, jeśli książka je zawiera.
- **Paragony**: `ask --receipt` zapisuje `tezaur-receipt/1`, jak dotychczas. Ustaw `TEZAUR_RECEIPT_FORMAT=2`, aby zapisywać
  `tezaur-receipt/2` (CLI, HTTP API i MCP jednakowo): skrót oraz opcjonalny HMAC (`TEZAUR_RECEIPT_KEY`)
  są wtedy liczone z postaci kanonicznej RFC 8785, więc zmiana formatowania pliku nie ma znaczenia. Dokumenty są nazywane przez SHA-256
  (zapisywany przy ingestii w nowym pliku `<index>.sha256` obok indeksu; sam plik indeksu jest bajt w bajt taki sam jak
  wcześniej, a plik pomocniczy jest zapisywany tylko wtedy, gdy zapisywany jest indeks, nigdy przez polecenia tylko do odczytu). Dokumenty już obecne w
  indeksie zbudowanym bez niego są oznaczane jako „weak identity” do czasu ponownego ingestu z `--force`; zwykły `ingest` niezmienionych
  plików go nie dodaje. `PUT`/`GET /api/index` kopiują tylko plik indeksu, więc zsynchronizowana kopia nie ma tożsamości SHA-256.
  Obie wersje paragonów są weryfikowane, niezależnie od aktualnie wybranego formatu.
- **Uprzejmość wobec Crossref** (`refs --online`, `lit`): `--mailto you@example.org` (lub `TEZAUR_MAILTO`) umieszcza Twój adres
  w User-Agent dla „polite pool” Crossref; żądania stosują się do nagłówków limitów serwera, wycofują się po 429, zatrzymują po 403,
  a odpowiedzi są buforowane na dysku (30 dni dla trafień, 1 dzień dla chybień); `--refresh-online` omija pamięć podręczną.

## Łańcuch źródeł (koperty FFF, offline)

TEZAUR jest drugim krokiem łańcucha, który prowadzi od zeskanowanego dokumentu do cytowalnego odniesienia bez sieci:
`legatorocr scan.png --ocr --author "Name, Given" --fff-year 1999 --fff-out doc.fff.json` -> `tezaur ingest --fff-in doc.fff.json` -> `tezaur bib --fff-out bib.fff.json` -> `veriga --fff-in bib.fff.json --fff-out checked.fff.json` -> AcademiSearch (Library -> Receive).

- `ingest --fff-in FILE` (powtarzalne) przyjmuje kopertę typu `document/ocr` (tekst na stronę, autor, rok, SHA-256 skanu), `text/plain` lub `text/markdown`. Koperta jest kopiowana do `fff-inbox/` obok indeksu, obok indeksu zapisywany jest wpis BibTeX `fff-<key>.bib` (autor, rok, tytuł, `note = sha256:…`), a strony są indeksowane, więc cytowania `[@key, p. N]` działają i `tezaur audit` może je sprawdzać. Zwykłe pliki `.fff.json` w folderze podanym do `ingest` są także indeksowane.
- `bib --fff-out FILE` (lub `--to fff`) zapisuje bibliografię jako kopertę `citation/csl`, dla VERIGA lub AcademiSearch.
- Ograniczenia: błędy OCR w tekście są indeksowane w niezmienionej postaci; autor/rok wpisu to to, co podano w poprzednim kroku, bez sprawdzania; format koperty opisuje `docs/FFF-ENVELOPE.md` w github.com/chiuta/chiuta.github.io.

## Wersja przenośna (format PortableApps.com)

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

Uruchomienie `tezaur.exe` bez polecenia otwiera tryb interaktywny. Dokumenty wewnątrz `Data/` są przechowywane pod
ścieżką względną, więc folder można przenosić między dyskami i komputerami. Nic nie jest zapisywane w rejestrze,
w `%APPDATA%` ani w profilu użytkownika. Jeśli używasz Jan zamiast Ollama, Jan trzyma własny folder danych (można go
przenieść w ustawieniach Jan); przenośna jest tylko strona TEZAUR.

## Wersja HTML w jednym pliku

`tezaur.html` to ta sama idea w jednym pliku offline: otwórz go w przeglądarce, dodaj swoje pliki, wskaż Ollama / Jan /
LM Studio. Wyszukiwanie BM25 (bez embeddingów), ask / compare / gaps / summarize / outline / draft / flashcards, BibTeX,
sprawdzanie cytowań, eksport do Anki. Indeks żyje w przeglądarce (IndexedDB). Pliki PDF wymagają pdf.js, pobieranego raz z CDN.
Serwer modeli musi zezwalać na dostęp z przeglądarki (CORS): Ollama `OLLAMA_ORIGINS=*`, Jan → Local API Server → CORS.

### Inne sposoby uruchamiania

Zob. `variants/README.md`: serwer MCP, rozszerzenie do przeglądarki (Chrome/Firefox), aplikacje desktopowe Electron i Tauri, `.deb`, Docker,
YunoHost, wtyczki do DokuWiki / WordPress / MediaWiki / Vim / Neovim / Emacs / Sublime / Notepad++ / Obsidian / VS Code / Joplin / Logseq /
Zotero / LibreOffice / Google Docs / Calibre, boty Slack / Discord / WhatsApp / Telegram / Matrix / e-mail, klienty PyPI + npm, przepisy dla systemd / Helm /
Raspberry Pi / Termux / NixOS oraz **Mesh** (wymiana peer-to-peer między badaczami, `variants/MESH.md`) — z rzetelnym opisem stanu każdego z nich.

### Android / telefon

- **`pwa/`**: ta sama strona jako instalowalna aplikacja webowa (manifest + service worker). Umieść folder na dowolnym hoście HTTPS
  (np. na swoim YunoHost) i użyj Chrome → „Zainstaluj aplikację”. Działa offline po pierwszej wizycie (strona i czytanie PDF; serwer modeli jest osobny, a dyktowanie w przeglądarce pobiera swój model z internetu, gdy jest używane).
- **`android/`**: mały projekt WebView, który pakuje `tezaur.html` do APK. Nie jest potrzebny lokalny zestaw narzędzi:
  GitHub → Actions → *android-apk* → Run workflow → pobierz `Tezaur-apk` (podpisany kluczem debug, możliwy do zainstalowania). Albo otwórz
  `android/` w Android Studio. **Jeszcze nie zbudowano ani nie uruchomiono** (SDK nie da się pobrać w mojej piaskownicy).
  Serwer modeli musi być osiągalny z telefonu (Ollama / Jan na Twoim komputerze, ta sama sieć Wi-Fi) z włączonym CORS.

## Kontrole, których nie daje żadne inne narzędzie (i ich ograniczenia)

- **`audit`** czyta Twój szkic, znajduje każde `[@key, p. 3]` w stylu pandoc, sprawdza *tę stronę* *tego źródła* i zgłasza zdania, których
  strona nie obejmuje (`unsupported`, `weak`), bardziej prawdopodobną stronę (`wrong-page`), klucze niepasujące do żadnego dokumentu, strony poza długością dokumentu,
  długie stwierdzenia bez cytowania oraz cudzysłowy, których tekst nie jest słowo w słowo w źródle. To test nakładania się terminów: parafraza, która
  używa innych słów, otrzyma niski wynik, a zdanie, które powtarza właściwe słowa z błędnym znaczeniem, otrzyma wysoki. Mówi Ci, gdzie otworzyć książkę.
- **`audit --semantic`** (v0.3) pyta Twój lokalny model, dla każdego cytowanego zdania, czy fragment mówi to samo (SUPPORTS / PARTIAL / CONTRADICTS / UNRELATED).
  Może uratować poprawną parafrazę i wychwycić negację, którą akceptuje nakładanie się słów; każdy werdykt, który zmienia, jest oznaczony w notatce jako `[model]`.
  Jest tak dobry, jak model, który uruchamiasz, i był tu testowany wyłącznie na skryptowym zastępniku (zob. REVIEW.md).
- **`refs`** to księgowość: cytowane klucze, które nie istnieją ani w `.bib`, ani w bibliotece, wpisy `.bib` i zaindeksowane dokumenty, których Twój tekst nigdy nie cytuje.
  `refs --online`, `lit` i `oai` (zbieranie OAI-PMH z podanego przez Ciebie adresu URL repozytorium) są **jedynymi** poleceniami, które łączą się z internetem (OpenAlex, Crossref; `TEZAUR_MAILTO` dla ich „polite pool”;
  `TEZAUR_OPENALEX` / `TEZAUR_CROSSREF`, aby wskazać mirror). Nigdy nie uruchamiają się domyślnie i przed wysłaniem czegokolwiek wypisują komunikat.
- **Tabele i równania w PDF** (v0.4): `ingest` utrzymuje tabelę razem jako jeden fragment Markdown (najpierw podpis, nagłówek powtórzony, jeśli trzeba ją podzielić) i zapisuje
  równania wyświetlane jako `[equation] $$ LaTeX $$ (eq. N)`; `tezaur tables FILE [--csv|--json|-o DIR]` i `tezaur equations FILE` je eksportują. Strony dwukolumnowe są czytane kolumna po kolumnie.
  To **heurystyka oparta na warstwie tekstowej poppler** (wymaga `pdftotext`; bez niego ingest wraca do zwykłego tekstu): kolumny są odtwarzane z odstępów o szerokości 2+ spacji, więc bardzo ciasne tabele,
  scalone komórki / komórki wieloliniowe, tabele będące obrazami, ułamki piętrowe, macierze i indeksy dolne/górne (spłaszczone: `pi ti`) nie są odtwarzane. Nie zastępuje modelu OCR, takiego jak Nougat czy MinerU.
- **`eval`** zamienia „wyszukiwanie wydaje się dobre” w liczby na Twoich własnych pytaniach.
- Indeks wyszukiwania trzyma pamięć podręczną BM25 obok pliku indeksu (`<index>.bm25`, przebudowywaną automatycznie, gdy zmienia się biblioteka): wyszukiwanie w CLI w 6 M słów spadło z ~4,5 s do ~0,2 s (zmierzone ponownie 2026-10-30 na 6 M syntetycznych słów, w tej piaskownicy; pierwsze wyszukiwanie po ingeście płaci za ~4,5 s budowy pamięci podręcznej).
- **`coverage`** i **`novelty`** porównują konspekt lub nowy tekst z tym, co faktycznie zawiera Twoja biblioteka.
- **Paragony** (`ask --receipt`): SHA-256 z pytania, modelu, odpowiedzi i każdego fragmentu; `receipt` weryfikuje go później oraz to, że te fragmenty nadal istnieją w niezmienionej postaci
  w indeksie. Gdy ustawiono `TEZAUR_RECEIPT_KEY`, niosą także HMAC. To dowód manipulacji, a nie podpis tożsamości i nie dowód, że odpowiedź jest prawdziwa.
  `declare` zamienia paragony w proste oświadczenie o użyciu AI (po rumuńsku lub angielsku) z linią, którą musisz potwierdzić samodzielnie.
- **Notatniki**: `%load_ext tezaur_client.magics` w Jupyter daje `%tezaur_ask`, `%%tezaur_audit`, `%%tezaur_coverage`; `python -m tezaur_client.notebook thesis.ipynb` audytuje prozę notatnika.

Zob. [COMPETITION.md](COMPETITION.md), jak wypada na tle dzisiejszych narzędzi, oraz [REVIEW.md](REVIEW.md), gdzie znajduje się zmierzona, niepochlebna ocena tego, co jest i czego nie jest udowodnione (liczby dokładności audytu, skala, ustalenia dotyczące bezpieczeństwa).

## Uczciwe ograniczenia

- **To nie jest autor pracy dyplomowej.** Pisze szkice na podstawie Twoich źródeł; to Ty odpowiadasz za argumentację, strukturę i weryfikację.
- Sprawdzanie cytowań jest mechaniczne: wychwytuje nieistniejące numery fragmentów i niecytowane długie akapity,
  ale nie potrafi stwierdzić, czy cytowany fragment rzeczywiście wspiera zdanie. **Otwórz stronę.**
- `summarize` przenosi odwołania do stron przez kilka wywołań modelu; TEZAUR sprawdza, czy istnieją w dokumencie,
  a nie czy każde jest przypisane do właściwego zdania. Sprawdzaj wyrywkowo.
- `gaps` widzi tylko pobrane fragmenty: zgłasza to, co te fragmenty pozostawiają otwarte, a nie wszystko, czego brakuje.
- Małe modele parafrazują swobodnie. Większe modele (i wolniejsze uruchomienia) są wyraźnie wierniejsze.
- Zeskanowane pliki PDF wymagają najpierw OCR (np. `ocrmypdf`); są zgłaszane jako „no text layer”.
- EPUB/DOCX nie mają numerów stron, więc ich cytowania nie zawierają strony. Rozdziały EPUB są czytane w kolejności właściwej danej książce (spine).
- Fragmenty to okna po ~200 słów (40 nakładających się) cięte na końcach zdań, bez uwzględniania rozdziałów. Tabele i równania w PDF są odtwarzane tylko heurystycznie (zob. wyżej).
- Jakość wyszukiwania jest sufitem: jeśli `search` nie wydobędzie właściwego fragmentu, `ask` nie może go użyć.

- **Fiszki** zachowują kartę tylko wtedy, gdy jej odpowiedź cytuje istniejący fragment; pozostałe są odrzucane i liczone.
  Plik `.tsv` ma linie nagłówka `#separator:tab` / `#html:false` i dwie kolumny (przód, tył + źródło); nie mogłem
  przetestować importu w samym Anki.
- **Rodzaje szkiców** zmieniają wytyczne pisania, a nie reguły: każdy rodzaj nadal cytuje fragmenty, a `introduction`
  zostawia Twoje własne cele jako symbol zastępczy `[AUTHOR: …]` zamiast je wymyślać.

## Skąd wzięły się pomysły

Przejrzano: AnythingLLM, GPT4All LocalDocs, Kotaemon, Khoj, NotebookLM, PrivateGPT, asystentów opartych na Zotero oraz
(porzuconą już) dystrybucję Linuksa dla studentów UberStudent. Z UberStudent: menu zorganizowane według umiejętności akademickich
(czytanie / badanie / pisanie / nauka — układ `/help`), pomoce do nauki zbudowane wokół Anki, szablony prac akademickich
(`draft --kind`) i przewodnik pierwszego uruchomienia (`doctor`, podpowiedź „następny krok”). UberStudent działał też na żywo z pamięci USB,
i właśnie temu służy układ przenośny.

## CI

- `.github/workflows/ci.yml` — przy każdym pushu/PR: build, `cargo test`, budowanie wszystkich wtyczek i uruchomienie całego zestawu testów integracyjnych (`variants/tests/run-all.sh`, z zainstalowanymi poppler i pdflatex, aby testy PDF się wykonywały); buduje i testuje także na Windows i macOS.
- `.github/workflows/release.yml` — ręcznie lub po tagu `v*`: CLI (3 systemy), .deb, .rpm, Electron, Tauri, instalator Windows, rozszerzenia, Obsidian/VS Code/Office, Capacitor APK i każda wtyczka/integracja (`variants/build-plugins.sh`); po tagu końcowe zadanie dołącza wszystkie artefakty i `SHA256SUMS.txt` do wydania na GitHub.
- `portable.yml`, `android.yml`, `docker.yml`, `pages.yml` — folder PortableApps dla Windows, Android, obraz Docker, PWA na GitHub Pages.

**Żaden z tych przepływów pracy nie został jeszcze uruchomiony na GitHub** (lokalnie na Linuksie wypróbowano tylko ich kroki); spodziewaj się konieczności poprawienia ścieżki lub brakującego pakietu przy pierwszym uruchomieniu, zwłaszcza dla Windows, macOS, Electron, Tauri, iOS i Android.

## Celowo niezbudowane

- **Zapisywanie odpowiedzi modelu z powrotem w bibliotece jako źródeł**: następna odpowiedź mogłaby wtedy cytować własny
  wcześniejszy tekst modelu jak dowód. Zapisuj szkice przez `-o` i ingestuj je tylko wtedy, gdy to akceptujesz.
- **Chmurowe usługi embeddingów / rerankingu**: sprzeczne z ideą narzędzia lokalnego. Lokalny reranker to możliwy
  przyszły dodatek.

## Testy

`cargo test` (61 testów, w tym wektory SHA-256/HMAC oraz logika audit/receipt) i `variants/tests/run-all.sh` — tokenizer/znaki diakrytyczne, BM25, fuzja rankingów, filtr dokumentów, dzielenie na fragmenty, odczyt DOCX/EPUB, parsowanie
i dopasowywanie BibTeX, parsowanie cytowań i przepisywanie stron, parsowanie REPL, układ przenośny oraz klient modeli
dla obu protokołów (Ollama NDJSON, OpenAI SSE) względem serwerów atrap działających w tym samym procesie.

## Licencja

MIT © 2026 Alexio (https://trom.tf) — zob. [LICENSE](LICENSE).

## Benchmark audytu cytowań i sprawdzanie referencji

`python3 variants/tests/audit_bench.py target/release/tezaur --check` mierzy mechaniczny `audit` na 24 zmyślonych fragmentach x 7 rodzajach twierdzeń = 168 sprawdzeń (dosłowne, parafraza, liczba zapisana inaczej, zmieniona liczba lub słowo, negacja, złe źródło, niepowiązane). Jest **syntetyczny i zbudowany z szablonów**: pokazuje, co sprawdzanie leksykalne potrafi i czego nie potrafi dostrzec, a nie dokładność na prawdziwych pracach dyplomowych. Ostatni przebieg:

| Rodzaj twierdzenia | Oczekiwane | Poprawnie | Odsetek |
|---|---|---|---|
| verbatim | powinno być zaakceptowane | 24/24 | 100 % |
| paraphrase | kierowane do człowieka (nie punktowane) | 24/24 | 100 % |
| figure-form | powinno być zaakceptowane | 22/24 | 92 % |
| figure-swap | powinno być oflagowane | 19/19 | 100 % |
| negation | powinno być oflagowane | 1/24 | 4 % |
| wrong-source | powinno być oflagowane | 24/24 | 100 % |
| unrelated | powinno być oflagowane | 24/24 | 100 % |
| word-swap | powinno być oflagowane | 2/5 | 40 % |

Ogółem: czułość oflagowania tam, gdzie powinno nastąpić, 73 % (70/96); precyzja 97 % (70/72); fałszywe alarmy dla poprawnych twierdzeń 2/48.

Jak to czytać: złe źródła, niepowiązane zdania i zmienione liczby są wychwytywane; negacje i pojedyncze zamienione słowa **nie** są (użyj `audit --semantic` z lokalnym modelem, którego jakość z prawdziwym modelem nie była testowana); parafrazy są z założenia kierowane do człowieka.

`tezaur audit draft.md --online [--fail]` dodatkowo sprawdza, czy każda cytowana referencja istnieje i nie została wycofana (OpenAlex/Crossref). Jest opcjonalne, wypisuje na stderr to, co wysyła, i wysyła wyłącznie DOI/tytuł cytowanych wpisów `.bib`. Przetestowane na usługach-atrapach; prawdziwe usługi były nieosiągalne z piaskownicy deweloperskiej.

## Użycie sieci i narzędzia zewnętrzne

pdf.js 3.11.174 (Apache-2.0) jest dołączony lokalnie w PWA (`pwa/vendor/pdfjs`, buforowany przez jego service worker), w rozszerzeniu przeglądarki (`variants/build-extension.sh` kopiuje go, a `build-web.py --local-pdfjs` kieruje do niego stronę) i w wariancie YunoHost; jednoplikowy `tezaur.html` oraz pozostałe nakładki budowane za pomocą `build-web.py` ładują go z jsDelivr z hashem Subresource Integrity (worker PDF nie ma sprawdzania integralności). transformers.js (jsDelivr, dynamiczny import, SRI niemożliwe) i model Whisper tiny (Hugging Face) są nadal pobierane z internetu; boty przekazują wiadomości przez usługi stron trzecich. „Lokalne” odnosi się więc do Twoich dokumentów i indeksu wyszukiwania, a nie do każdego wariantu w każdej chwili. Funkcje PDF i OCR wymagają zainstalowanych `pdftotext`, `pdftoppm` i `tesseract`. Zalecane modele (`llama3.1:8b`, `bge-m3`) nie są dołączone i mają własne licencje (Llama 3.1 ma własną licencję społeczności z ograniczeniami użycia). Pochodzenie: `docs/clean-room/PROVENANCE.md`.

## Wsparcie

Trade-free: bez śledzenia, bez reklam. Jeśli jest dla Ciebie przydatny, możesz wesprzeć autora: https://buymeacoffee.com/echo.of.the.strings

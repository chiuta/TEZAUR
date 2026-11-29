# TEZAUR

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · **Qırımtatarca** · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

Versiya: 0.6.0 · Soñki yañartma: 2026-11-22

Tez yazmaq içün yerli, alıntığa dayanğan bir araştırma yardımcısı. Bir Rust ikili dosyası.
Kitaplarıñız ve makalelerñiz kompyuteriñizde qala: ihtiyariy onlayn komandalardan birini çalıştırmağanıñızğa qadar, hiç bir şey hiç yerge yollanmay ("Ağ qullanuvı" bölümine baqıñız).

```
PDF / EPUB / DOCX / txt ──► chunk (page-tagged) ──► index (BM25 + optional embeddings)
   question or section title ──► retrieve ──► local model writes ONLY from the excerpts, with [n] citations
                                             └─► post-check flags invented citations, builds the reference list
```

## Niçün "kitaplarda oqutmaq" deñil, qaytarıp almaq (retrieval)

Bir dizüstü kompyuter bir modelni kitaphanede ince ayarlay almaz, ve ince ayarlanğan model
yine de menba tapar. Qaytarıp almaq buña zıt bir temin bere: er bir iddia, açıp tekşerip olğanıñız
bir parçağa (dosya + sayfa) işaret ete, ve model, kitaphananıñ neni *ihtiva etmegenini* aytmağa mecbur etile.

## Paket depolarından qurulış (er pushta CI tarafından yığıla ve neşir etile)

Er pushta bu depolar GitHub Pages'te yañıdan yığıla ve neşirden evel temiz konteynerlerde olardan qurulış yapıla (baqıñız `.github/workflows/pages.yml`).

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
İmzalama: depolar, ancaq saqlayıcı `GPG_PRIVATE_KEY` sırını qoşqanından soñ GPG ile imzalana (baqıñız `deploy/signing/README.md`); o vaqıtqa qadar imzasızdır. Mexanizma CI'de bir kereli açar ile sınala. Neşir arxivleri ve `.deb` dosyaları açarsız Sigstore yığma menbası (build-provenance) tasdiqlarını taşıy: `gh attestation verify FILE -R chiuta/TEZAUR`. F-Droid indeksi er yığmada yaratılğan bir kereli açar ile imzalana, bunıñ içün açar deñişkende Android qayta qurmanı soray.

## Video dersler

Web ilovesi, CLI, PDF cedveller/denklemleri, denetleme, MCP, server API'si, Mesh ve qurulışnı añlatqan 13 qısqa ders; İngiliz, Rumın, Fransuz, İtaliyan, İspan, Portugal, Alman ve Macar tillerinde altyazılarnen `scripts/tutorials/make.py` tarafından yaratıla (baqıñız `scripts/tutorials/README.md`). Videolarnıñ özü `assets/tutorials/` içindedir (8 saylanıp olğan altyazı yolu olğan bir `.mp4` + 8 `.vtt`) ve tanıtım sayfasında, tezaur.chiuta.ro adresinde oynata (qurulıp olğan web ilovesi `/app/` altındadır). Terminal çıqtısı çınlıdır; demonstrasiyalardağı model bir taqlitdir (mock) ve tercümeler közden keçirilmegen maşina tercümeleridir.

## Model arqa uçları

TEZAUR'nıñ cevaplar içün yerli bir model serverine ihtiyacı bar (`search`, `sources`, `ingest` içün kerek deñil).

| `--api`  | Server | Kelişken adres |
|----------|--------|-----------------|
| `ollama` | Ollama | `http://localhost:11434` |
| `jan`    | [Jan](https://jan.ai) — Settings → Local API Server → Start Server | `http://127.0.0.1:1337/v1` |
| `openai` | LM Studio, llama.cpp `llama-server`, vLLM… (`--host` beriñiz) | `http://127.0.0.1:8080/v1` |

```bash
tezaur --api jan models            # lists the model ids Jan serves; use one as --model
tezaur --api jan --model <id> ask "…"
```
Yaki bayraqlarğa ihtiyaç qalmasın dep `Data/settings/tezaur.conf` dosyasına (taşınıp olğan) `api = jan` ve `model = <id>` yazıñız.
Jan/LM Studio ile bağlam penceresi orada modelniñ bir ayarıdır, TEZAUR'nıñ isteyip olğan bir şey deñil.
Ğömmeler (embeddings, `--embed-model`) ancaq server bir ğömme uç noqtasını teklif etse çalışa; etmese, ingest
vesiqalarıñıznı ve açar söz izlevini saqlay ve bunı ayta.

## Qurulış (Ollama misali)

```bash
cargo build --release                      # binary: target/release/tezaur
ollama pull llama3.1:8b                    # generation; bigger model = better and slower
ollama pull bge-m3                         # optional: multilingual embeddings (Romanian/English/French)
tezaur ingest ~/thesis/library --embed-model bge-m3
```

Kirişler: **pdf, docx, epub, txt, md, html, tex**. `ingest` qayta çalıştırılğanda ancaq yañı yaki deñişken dosyalar işlenile;
TEZAUR'nı yañartqannı soñ er şeyni yañı bölüştirme ve oquvcılarnen qayta oqumaq içün bir kere `ingest --force` çalıştırıñız.
Parçalar mümkün olğanda cümle sıñırlarından kesile; EPUB'lar kitapnıñ öz oquv tertibinde oqula.

## Komandalar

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

- `--only smith` (interaktiv rejimde: `/only smith`) er şeyni başlığı, yolı yaki alıntısı uyğun kelgen vesiqalarnen sıñırlay —
  bir çalışma yeri kibi, er sefer bir babnıñ menbaları.
- **BibTeX**: bir Zotero / Better BibTeX `.bib` ihracatını indeksniñ yanına qoyuñız (taşınıp olğan nusıhada: `Data/` içinde er yerde).
  Bir dosya alıntı açarı = dosya adı ile yaki kirişniñ `file` sahası ile eşleştirile. Alıntılar o vaqıt
  "Smith & Doe (2019), p. 3" kibi körüne ve kaynakça tam tafsilâtnı taşıy. Qayta indekslemek kerek deñil.
- **Zayıf eşleşme haberi**: ancaq açar söz rejiminde, eñ yahşı parça soruv şartlarınıñ %40'ından azını qaplağanda TEZAUR,
  modelniñ hiç bir şey etrafında uydurmasına izin bermek yerine haber bere.

Ayarlar (bayraqlar / muhit deñişkenleri / `tezaur.conf`): `--api/TEZAUR_API`, `--host/TEZAUR_HOST` (Ollama içün ayrıca `OLLAMA_HOST`),
`--api-key/TEZAUR_API_KEY`, `--model/TEZAUR_MODEL`, `--embed-model/TEZAUR_EMBED_MODEL`,
`--num-ctx/TEZAUR_NUM_CTX` (Ollama), `--index/TEZAUR_INDEX`, `--only`, `--bib`.

Bibliografiya kirişi ve soruvlar (başqa türlü aytılmağanca er şey oflayn):

- **Formatlar**: `.bib` yanı sıra bibliografiya cildindeki `.ris` ve `.csl.json` ile biten dosyalar da yüklenile
  (`--bib file.json` er hangi CSL JSON dosyasını açıq yükley). Menba türleri CSL JSON vastasınen eşleştirile;
  BibTeX `@string`, `#` bağlama ve `crossref` mirası oqula. DOI, ISBN, ISSN ve ORCID iD'ler
  çıqarıla ve kontrol raqamları tekşerile; `--unify-duplicates` aynı DOI/ISBN'li kirişlerniñ
  bir-birleriniñ alıntı açarlarına cevap bermesini temin etey.
- **İfadeler ve yaqınlıq** (ihtiyariy): `--phrases` ile (yaki `TEZAUR_PHRASES=1`), `search`, `ask` ve
  API içinde `"exact phrase"` sözlerni tertipnen eşleştire, `"a b"~5` ise biri-birinden eñ çoqu 5 söz ırağlıqtaki sözlerni; ifadesiz parçalar
  taşlana ve yañlış formalı bir `~k` soruvnı hata ile toqtata. Bayraqsız tırnaq işaretleri, evelki kibi, adiy
  noqta qoyuv işaretleridir; bunıñ içün tırnaqlı tabiiy til suallerinde qısmen eşleşmeler saqlana.
  Eşleştirme aksent, büyük/kiçik arif ve Unicode formasından bağımsızdır (BM25 keşi yañartuvdan soñ bir kere yañıdan yaratıla).
- **Yer işaretleri (locators)** `audit` içinde: `[@key, p. 3]`, `pp. 3-5`, `p. 12 ff.`, Rim raqamları, `ch.`/`sec.` etiketleri; bir aralıq,
  adı keçken er sayfağa qarşı tekşerile (`page-out-of-range`, `bad-range`).
- **EPUB**: basılğan sayfa raqamları (page-list / `epub:type="pagebreak"`), kitapta olsa sayfa raqamı olaraq qullanıla.
- **Makbuzlar (receipts)**: `ask --receipt` evelki kibi `tezaur-receipt/1` yaza. Onıñ yerine `tezaur-receipt/2` yazmaq içün
  `TEZAUR_RECEIPT_FORMAT=2` qoyuñız (CLI, HTTP API ve MCP içün aynı): hülâsa (digest) ve ihtiyariy HMAC (`TEZAUR_RECEIPT_KEY`)
  o vaqıt RFC 8785 kanonik formasından hesaplana, bunıñ içün dosyanıñ yañıdan formatlanması ehemiyetli deñil. Vesiqalar SHA-256 ile adlandırıla
  (qabul etüv vaqtında indeksniñ yanındaki yañı bir `<index>.sha256` dosyasına yazıla; indeks dosyasınıñ özü evelkisinen bayt-bayt aynıdır
  ve yan dosya ancaq bir indeks yazılğanda yazıla, ancaq oqumaq içün olğan komandalar tarafından asla). Onsuz yaratılğan bir indeksteki vesiqalar,
  `--force` ile yañıdan qabul etilgenge qadar "zayıf kimlik" (weak identity) olaraq işaretlene; deñişmegen dosyalarda adiy bir `ingest` onı
  qoşmay. `PUT`/`GET /api/index` ancaq indeks dosyasını köçüre, bunıñ içün senkronizasiya etilgen nusıhada SHA-256 kimlikleri yoqtır.
  Er eki makbuz nusıhası da şimdi qaysı format saylanğanına baqmadan tekşerile.
- **Crossref nezaketi** (`refs --online`, `lit`): `--mailto you@example.org` (yaki `TEZAUR_MAILTO`) adresiñizni
  Crossref'niñ nezaket havuzı (polite pool) içün User-Agent içine qoya; soruvlar serverniñ sür'et başlıqlarını ta'qip ete, 429'da çekile, 403'te toqtay
  ve cevaplar diskte keşke alına (isabetler içün 30 kün, ıskalar içün 1 kün); `--refresh-online` keşni aylandıra.

## Menba zinciri (FFF zarfları, oflayn)

TEZAUR, taralğan bir vesiqanı ağsız alıntı yapılıp olğan bir menbağa alıp barğan zincirniñ ekinci adımıdır:
`legatorocr scan.png --ocr --author "Name, Given" --fff-year 1999 --fff-out doc.fff.json` -> `tezaur ingest --fff-in doc.fff.json` -> `tezaur bib --fff-out bib.fff.json` -> `veriga --fff-in bib.fff.json --fff-out checked.fff.json` -> AcademiSearch (Library -> Receive).

- `ingest --fff-in FILE` (tekrarlanıp olğan) `document/ocr` (sayfa başına metin, müellif, yıl, taramanıñ SHA-256'sı), `text/plain` yaki `text/markdown` türünde bir zarfnı qabul ete. Zarf, indeksniñ yanındaki `fff-inbox/` içine köçürile, indeksniñ yanına bir BibTeX kirişi `fff-<key>.bib` yazıla (müellif, yıl, başlıq, `note = sha256:…`) ve sayfalar indekslene; bunıñ içün `[@key, p. N]` alıntıları çalışa ve `tezaur audit` olarnı tekşerip ola. `ingest`'ke berilgen bir cildtegi adiy `.fff.json` dosyaları da indekslene.
- `bib --fff-out FILE` (yaki `--to fff`) bibliografiyanı VERIGA yaki AcademiSearch içün bir `citation/csl` zarfı olaraq yaza.
- Sıñırlar: metindeki OCR yañlışlıqları olğanı kibi indekslene; kirişniñ müellifi/yılı evelki adımğa berilgenlerdir, tekşerilmey; zarf formatı github.com/chiuta/chiuta.github.io içindeki `docs/FFF-ENVELOPE.md` dosyasındadır.

## Taşınıp olğan (PortableApps.com formatı)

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

`tezaur.exe` komandasız çalıştırılğanda interaktiv rejim açıla. `Data/` içindeki vesiqalar nisbiy yolnen
saqlana, bunıñ içün cild disklerniñ ve maşinalarnıñ arasında köçe bile. Registr'ge,
`%APPDATA%`'ga yaki qullanıcı profilige hiç bir şey yazılmay. Ollama yerine Jan qullansañız, Jan öz malümat cildini saqlay (Jan'nıñ ayarlarında
köçürilip ola); ancaq TEZAUR tarafı taşınıp olğandır.

## Bir dosyalı HTML nusıhası

`tezaur.html` aynı fikirniñ bir oflayn dosyadaki halıdır: brauzerde açıñız, dosyalarıñıznı qoşuñız, Ollama / Jan /
LM Studio'ğa yönelteñiz. BM25 izlevi (ğömme yoq), ask / compare / gaps / summarize / outline / draft / flashcards, BibTeX,
alıntı tekşerüvi, Anki'ge ihracat. İndeks brauzerde (IndexedDB) tura. PDF'ler içün bir CDN'den bir kere alınğan pdf.js kerek.
Model serveri brauzer erişimine (CORS) izin bermelidir: Ollama `OLLAMA_ORIGINS=*`, Jan → Local API Server → CORS.

### Çalıştırmaqnıñ başqa yolları

Baqıñız `variants/README.md`: MCP serveri, brauzer eklentisi (Chrome/Firefox), Electron ve Tauri masaüstü ilovelerı, `.deb`, Docker,
YunoHost, DokuWiki / WordPress / MediaWiki / Vim / Neovim / Emacs / Sublime / Notepad++ / Obsidian / VS Code / Joplin / Logseq /
Zotero / LibreOffice / Google Docs / Calibre eklentileri, Slack / Discord / WhatsApp / Telegram / Matrix / e-poçta botları, PyPI + npm müşterileri, systemd / Helm /
Raspberry Pi / Termux / NixOS tarifleri ve **Mesh** (araştırıcılar arasında tengdeşten tengdeşke (peer-to-peer) alış-beriş, `variants/MESH.md`) — er biri içün dürüst bir vaziyet bilgisinen.

### Android / telefon

- **`pwa/`**: aynı sayfa, qurulıp olğan bir web ilovesi olaraq (manifest + service worker). Cildni er hangi HTTPS hostuña qoyuñız
  (meselâ YunoHost'uñıznıñ) ve Chrome → "İlovenı quruñız" qullanıñız. İlk ziyaretten soñ oflayn çalışa (sayfa ve PDF oquv; model serveri ayrıdır ve brauzerde diktovka qullanılğanda modelini internetten ala).
- **`android/`**: `tezaur.html` dosyasını bir APK içine yerleştirgen kiçik bir WebView projesi. Yerli qurallar zinciri kerek deñil:
  GitHub → Actions → *android-apk* → Run workflow → `Tezaur-apk` dosyasını endiriñiz (ayıqlama-imzalı, qurulıp olğan). Yaki
  `android/` cildini Android Studio'da açıñız. **Daa yığılmadı yaki çalıştırılmadı** (SDK, mında qum quticığımda endirilip olmay).
  Model serverine telefondan erişilip olmalı (kompyuteriñizde Ollama / Jan, aynı Wi-Fi) ve CORS açıq olmalı.

## Başqa hiç bir qural bermegen tekşerüvler (ve olarnıñ sıñırları)

- **`audit`** taslağıñıznı oquy, er pandoc üslübindeki `[@key, p. 3]` ifadesini tapa, *o menbanıñ* *o sayfasına* baqa ve sayfanıñ
  qaplamağan cümlelerini (`unsupported`, `weak`), daa ihtimallı bir sayfanı (`wrong-page`), hiç bir vesiqağa uymağan açarlarnı, vesiqanıñ uzunlığından ziyade sayfalarnı,
  alıntısız uzun cümlelerni ve metni menbada söz-sözge bulunmağan tırnaq işaretlerini bildire. Bu bir şart toqunuv testidir: başqa sözlerni
  qullanğan bir başqa sözlerle ifade etilgen (paraphrase) cümle aşağı bal ala, doğru sözlerni yañlış mana ile tekrarlağan cümle ise yuqarı bal ala. Kitapnı nerede açmaq kerekligini ayta.
- **`audit --semantic`** (v0.3), alıntı yapılğan er cümle içün yerli modeliñizden parçanıñ aynı şeyni ayttığını ayrıtmasını soray (SUPPORTS / PARTIAL / CONTRADICTS / UNRELATED).
  Doğru bir başqa sözlerle ifadeni qurtarıp ola ve söz toqunuvınıñ qabul etken bir inkârını tuta bile; deñiştirgen er hükümi notada `[model]` ile işaretlene.
  Ancaq çalıştırğan modeliñiz qadar yahşıdır ve mında ancaq senariolı bir vekil (stand-in) üzerinde sınalğandır (baqıñız REVIEW.md).
- **`refs`** muhasebedir: ne `.bib`'te, ne de kitaphanede olğan alıntı açarları, metniñizniñ hiç alıntı yapmağan `.bib` kirişleri ve indekslengen vesiqalar.
  `refs --online`, `lit` ve `oai` (bergen depo URL'siniñ OAI-PMH hasadı) internetke bağlanğan **yalıñız** komandalardır (OpenAlex, Crossref; nezaket havuzları içün `TEZAUR_MAILTO`;
  bir aynanı kösterüv içün `TEZAUR_OPENALEX` / `TEZAUR_CROSSREF`). Olar asla zımnen çalışmaylar ve bir şey yollamazdan evel bir haber basalar.
- **PDF'lerdeki cedveller ve denklemler** (v0.4): `ingest` bir cedvelni bir Markdown parçası olaraq bir arada tuta (evelinde başlıq, bölünmesi kerek olsa üst satır tekrarlana) ve
  kösterüv denklemlerini `[equation] $$ LaTeX $$ (eq. N)` olaraq yaza; `tezaur tables FILE [--csv|--json|-o DIR]` ve `tezaur equations FILE` olarnı ihraç ete. Eki sütunlı sayfalar sütun-sütun oqula.
  Bu, **poppler'niñ metin qatlamı üzerinde bir sezgisel yolıdır** (`pdftotext` kerek; yoqsa ingest adiy metinge qayta): sütunlar 2+ boşluqlı aralıqlardan tiklene,
  bunıñ içün pek sıqışıq cedveller, birleştirilgen/çoq satırlı hücreler, resim olğan cedveller, qat-qat qırıqlar, matrisler ve alt/üst işaretler (yasılanıla: `pi ti`) yañıdan quruluvmay. Nougat yaki MinerU kibi bir OCR modelniñ yerini tutmay.
- **`eval`** "izlev yahşı körüne" sözüni öz soruvlarıñızda raqamlarğa çevire.
- İzlev indeksi, indeks dosyasınıñ yanında bir BM25 keşi saqlay (`<index>.bm25`, kitaphana deñişkende avtomatik yañıdan yaratıla): 6 M söz üzerinde bir CLI izlevi ~4,5 san.'den ~0,2 san.'ge endi (2026-10-30'da 6 M sentetik söz üzerinde, bu qum quticığında qayta ölçüldi; ingest'ten soñki ilk izlev ~4,5 san.'lik keş qurulışı haqını töley).
- **`coverage`** ve **`novelty`** bir plan yaki yañı bir metnini kitaphananıñ hakıykaten ihtiva etkenleri ile qıyas ete.
- **Makbuzlar (receipts)** (`ask --receipt`): suval, model, cevap ve er alıntı üzerinde SHA-256; `receipt` bunı ve o alıntılarnıñ indeksta daa deñişmegen halda bar olğanını soñra tekşere.
  `TEZAUR_RECEIPT_KEY` qoyulsa, olarda ayrıca bir HMAC de bar. Bu, qurcalamağa dair isbattır; bir kimlik imzası deñil ve bir cevapnıñ doğru olğanınıñ isbatı deñil.
  `declare`, makbuzlarnı özüñiz tasdiqlamaq kerek olğan bir satırnen birlikte adiy bir yapay zekâ qullanuvı beyanatına (Rumınca yaki İngilizce) çevire.
- **Defterler (notebooks)**: Jupyter'de `%load_ext tezaur_client.magics` size `%tezaur_ask`, `%%tezaur_audit`, `%%tezaur_coverage` bere; `python -m tezaur_client.notebook thesis.ipynb` bir defterniñ nesir metnini tekşere.

Bügünki qurallarnen qıyasını körmek içün [COMPETITION.md](COMPETITION.md), nenüñ isbat etilgenini ve etilmegenini ölçülgen, mağtamaz bir közden keçirüv içün [REVIEW.md](REVIEW.md) dosyasına baqıñız (audit doğruluq sayıları, ölçek, emniyet tapuvları).

## Dürüst sıñırlar

- **Tez yazıcı deñil.** Menbalarıñızdan taslaq yaza; dalil, qurulış ve tekşerüv saibi sizsiñiz.
- Alıntı tekşerüvi mexanikidir: yoq olğan alıntı raqamlarını ve alıntısız uzun abzatslarnı tuta,
  lâkin alıntı yapılğan bir parçanıñ bir cümleni hakıykaten destekleyip desteklemegenini ayta almay. **Sayfanı açıñız.**
- `summarize` sayfa işaretlerini birkaç model çağırıvı boyunca taşıy; TEZAUR olarnıñ vesiqada bar olğanını tekşere,
  er birisiniñ doğru cümlege bağlı olğanını deñil. Nümüneleyip kontrol etiñiz.
- `gaps` ancaq alınğan alıntılarnı kören: o parçalarnıñ açıq qaldırğanını bildire, yoq olğan er şeyni deñil.
- Kiçik modeller gevşek başqa sözlerle ifade ete. Büyük modeller (ve yavaş çalıştırmalar) añlatılı derecede daa sadıqtır.
- Taralğan PDF'ler evelinde OCR kerek ete (meselâ `ocrmypdf`); "metin qatlamı yoq" olaraq bildirile.
- EPUB/DOCX'te sayfa raqamı yoq, bunıñ içün alıntılarında sayfa yoq. EPUB babları kitapnıñ öz spine tertibinde oqula.
- Parçalar (chunks) ~200 sözlük pencerelerdir (40 üst-üste), cümle soñlarından kesile, bab-bilgili deñil. PDF'lerdeki cedveller ve denklemler ancaq sezgisel olaraq tiklene (yuqarıda baqıñız).
- Qaytarıp almaq keyfiyeti tavandır: `search` doğru parçanı çıqarmasa, `ask` onı qullanıp olmay.

- **Flashcards** (bilgi kartları) bir kartnı ancaq cevabı bar olğan bir alıntığa atıf yapsa saqlay; qalğanları taşlana ve sayıla.
  `.tsv` dosyasında `#separator:tab` / `#html:false` başlıq satırları ve eki sütun bar (ön, arqa + menba); Anki'niñ özünde
  ayzıqlamanı sınap olmadım.
- **Taslaq türleri (draft kinds)** yazuv talimatını deñiştire, qaideleri deñil: er tür yine alıntılarğa atıf yapa ve `introduction`
  öz maqsatlarıñıznı uydurmaq yerine bir `[AUTHOR: …]` yer tutucısı olaraq qaldıra.

## Fikirler neredan keldi

Közden keçirilgenler: AnythingLLM, GPT4All LocalDocs, Kotaemon, Khoj, NotebookLM, PrivateGPT, Zotero esaslı yardımcılar ve
talebeler içün (şimdi taşlanğan) UberStudent Linux dağıtımı. UberStudent'ten: akademik maharetke köre tertiplengen bir menü
(oqu / araştır / yaz / öğren — `/help` tertibi), Anki etrafında qurulğan öğrenüv yardımcıları, akademik işler içün şablonlar
(`draft --kind`) ve ilk çalıştırma rehberi (`doctor`, "soñraki adım" işareti). UberStudent ayrıca bir USB çubuqtan canlı çalışa edi;
taşınıp olğan tertipniñ maqsadı budur.

## CI

- `.github/workflows/ci.yml` — er push/PR'da: yığma, `cargo test`, bütün eklentilerni yığma ve bütün entegrasyon paketini çalıştırma (`variants/tests/run-all.sh`, PDF testleri çalışsın dep poppler ve pdflatex qurulğan halda); ayrıca Windows ve macOS'ta yığa ve sına.
- `.github/workflows/release.yml` — qol ile yaki bir `v*` etiketinde: CLI (3 işletim sistemi), .deb, .rpm, Electron, Tauri, Windows quruvcısı, eklentiler (extensions), Obsidian/VS Code/Office, Capacitor APK ve er eklenti/entegrasyon (`variants/build-plugins.sh`); bir etiketde, soñki bir iş bütün artefaktlarnı ve bir `SHA256SUMS.txt` dosyasını GitHub neşrine qoşa.
- `portable.yml`, `android.yml`, `docker.yml`, `pages.yml` — Windows PortableApps cildi, Android, Docker obrazı, GitHub Pages'te PWA.

**Bu iş akışlarından hiç biri daa GitHub'ta çalışmadı** (ancaq adımları yerlide Linux'ta sınaldı); bilhassa Windows, macOS, Electron, Tauri, iOS ve Android içün ilk çalıştırmada bir yolnı yaki yoq olğan bir paketni tüzetmek kerek olabilir.

## Qastan yapılmağanlar

- **Model cevaplarını menba olaraq kitaphanege qaytıp saqlamaq**: o vaqıt soñraki cevap, modelniñ öz
  evelki metnine delil kibi alıntı yapa bilir. Taslaqlarnı `-o` ile saqlañız ve ancaq bunı qabul etseñiz indeksleñiz.
- **Bulut ğömme / yañıdan tertipleme (reranking) hızmetleri**: yerli bir qural maqsadına zıttır. Yerli bir yañıdan tertipleyici mümkün
  bir kelecek eklemedir.

## Testler

`cargo test` (SHA-256/HMAC vektorları ve audit/receipt mantığı dahil 61 test) ve `variants/tests/run-all.sh` — tokenizator/diakritikler, BM25, rütbe birleştirüvi (rank fusion), vesiqa süzgeci, parçalama, DOCX/EPUB oquv, BibTeX
añlatma ve eşleştirme, alıntı añlatması ve sayfa yañıdan yazuvı, REPL añlatması, taşınıp olğan tertip ve er eki protokol içün
(Ollama NDJSON, OpenAI SSE) bir süreç içindeki yalan serverlerge qarşı model müşterisi.

## Lisenziya

MIT © 2026 Alexio (https://trom.tf) — baqıñız [LICENSE](LICENSE).

## Alıntı denetlemesi mukayesesi ve menba tekşerüvi

`python3 variants/tests/audit_bench.py target/release/tezaur --check` mexanik `audit`'ni 24 uydurma parça x 7 iddia türü = 168 tekşerüv üzerinde ölçe (söz-sözge, başqa sözlerle ifade, raqamnıñ başqa türlü yazılması, deñiştirilgen raqam yaki söz, inkâr, yañlış menba, alâqasız). **Sentetikdir ve şablon ile yaratılğandır**: lüğat tekşerüvniñ neni kördigini ve körmegenini kösteré, aqiqiy tezlerdeki doğruluqnı deñil. Soñki çalıştırma:

| İddia türü | Közlengen | Doğru | Nisbet |
|---|---|---|---|
| verbatim | qabul etilmeli | 24/24 | 100 % |
| paraphrase | insanğa yollana (baallanmay) | 24/24 | 100 % |
| figure-form | qabul etilmeli | 22/24 | 92 % |
| figure-swap | işaretlenmeli | 19/19 | 100 % |
| negation | işaretlenmeli | 1/24 | 4 % |
| wrong-source | işaretlenmeli | 24/24 | 100 % |
| unrelated | işaretlenmeli | 24/24 | 100 % |
| word-swap | işaretlenmeli | 2/5 | 40 % |

Umumiy: işaretlenmesi kerek olğanlarnı işaretlemek tolulığı (recall) %73 (70/96); anıqlıq (precision) %97 (70/72); doğru iddialarda yañlış alarm 2/48.

Oqulış: yañlış menbalar, alâqasız cümleler ve deñiştirilgen raqamlar tutıla; inkârlar ve tek-tek deñiştirilgen sözler **tutılmay** (aqiqiy bir modelnen keyfiyeti sınalmağan yerli bir modelnen `audit --semantic` qullanıñız); başqa sözlerle ifadeler layiha boyunca insanğa yollana.

`tezaur audit draft.md --online [--fail]` ayrıca alıntı yapılğan er menbanıñ bar olğanını ve keri alınmağanını tekşere (OpenAlex/Crossref). İhtiyariydir, neni yollağanını stderr'ge basa ve ancaq alıntı yapılğan `.bib` kirişleriniñ DOI'sini/başlığını yolla. Yalan (mock) hızmetlerge qarşı sınalğandır; aqiqiy hızmetlerge ösüv qum quticığından erişilip olmadı.

## Ağ qullanuvı ve haricî qurallar

pdf.js 3.11.174 (Apache-2.0) PWA'da (`pwa/vendor/pdfjs`, service worker'ı tarafından keşke alına), brauzer eklentisinde (`variants/build-extension.sh` onı köçüre ve `build-web.py --local-pdfjs` sayfanı oña yönelte) ve YunoHost varyantında yerli olaraq paketlengendir; bir dosyalı `tezaur.html` ve `build-web.py` ile yaratılğan diger sarmalayıcılar onı jsDelivr'den Subresource Integrity hashi ile yükley (PDF işçisiniñ (worker) bütünligi tekşerilmey). transformers.js (jsDelivr, dinamik ayzıqlama, SRI mümkün deñil) ve Whisper tiny modeli (Hugging Face) daa da internetten alına; botlar haberlerni üçünci taraf hızmetler vastasınen yollay. Bunıñ içün "yerli", vesiqalarıñız ve alıp qaytarıv indeksi içün geçerlidir, er varyant içün er vaqıt deñil. PDF ve OCR hasiyetleri qurulıp olğan `pdftotext`, `pdftoppm` ve `tesseract` kerek ete. Tevsiye etilgen modeller (`llama3.1:8b`, `bge-m3`) paketke kirmey ve öz lisenziyalarını taşıy (Llama 3.1'niñ qullanuv sıñırlamaları olğan öz cemaat lisenziyası bar). Menba: `docs/clean-room/PROVENANCE.md`.

## Destek

Trade-free: ta'qip yoq, reklâma yoq. Sizge faydalı olsa, müellifni destekley bilesiñiz: https://buymeacoffee.com/echo.of.the.strings

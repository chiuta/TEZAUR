# TEZAUR

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · **Türkçe** · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

Sürüm: 0.6.0 · Son güncelleme: 2026-11-22

Tez yazmak için yerel, alıntıya dayalı bir araştırma asistanı. Tek bir Rust ikili dosyası.
Kitaplarınız ve makaleleriniz makinenizde kalır: isteğe bağlı çevrimiçi komutlardan birini çalıştırmadığınız sürece hiçbir şey hiçbir yere gönderilmez ("Ağ kullanımı" bölümüne bakın).

```
PDF / EPUB / DOCX / txt ──► chunk (page-tagged) ──► index (BM25 + optional embeddings)
   question or section title ──► retrieve ──► local model writes ONLY from the excerpts, with [n] citations
                                             └─► post-check flags invented citations, builds the reference list
```

## Neden "kitaplar üzerinde eğitim" yerine getirme (retrieval)

Bir dizüstü bilgisayar bir modeli bir kütüphane üzerinde ince ayarlayamaz ve ince ayarlı bir model
yine de kaynak uydurur. Getirme (retrieval) bunun tersi bir güvence verir: her iddia, açıp doğrulayabileceğiniz
bir pasaja (dosya + sayfa) işaret eder ve model, kütüphanenin neyi *içermediğini* söylemeye zorlanır.

## Paket depolarından kurulum (her push'ta CI tarafından derlenir ve yayımlanır)

Her push'ta bu depolar GitHub Pages üzerinde yeniden oluşturulur ve yayımlanmadan önce temiz konteynerlerde bunlardan kurulum yapılır (bkz. `.github/workflows/pages.yml`).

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
İmzalama: depolar, ancak bakımcı `GPG_PRIVATE_KEY` gizli anahtarını ekledikten sonra GPG ile imzalanır (bkz. `deploy/signing/README.md`); o zamana kadar imzasızdır. Mekanizma CI'da tek kullanımlık bir anahtarla test edilir. Sürüm arşivleri ve `.deb` dosyaları anahtarsız Sigstore derleme kaynağı (build-provenance) kanıtları taşır: `gh attestation verify FILE -R chiuta/TEZAUR`. F-Droid dizini her derlemede üretilen tek kullanımlık bir anahtarla imzalanır; bu yüzden anahtar değiştiğinde Android yeniden kurulum isteyecektir.

## Video eğitimleri

Web uygulaması, CLI, PDF tabloları/denklemleri, denetim, MCP, sunucu API'si, Mesh ve kurulumu anlatan 13 kısa eğitim; İngilizce, Rumence, Fransızca, İtalyanca, İspanyolca, Portekizce, Almanca ve Macarca altyazılarla `scripts/tutorials/make.py` tarafından üretilir (bkz. `scripts/tutorials/README.md`). Videoların kendisi `assets/tutorials/` içindedir (8 seçilebilir altyazı kanallı bir `.mp4` + 8 `.vtt`) ve tanıtım sayfasında, tezaur.chiuta.ro adresinde oynatılır (kurulabilir web uygulaması `/app/` altındadır). Terminal çıktısı gerçektir; gösterimlerdeki model bir taklittir (mock) ve çeviriler gözden geçirilmemiş makine çevirileridir.

## Model arka uçları

TEZAUR'un yanıtlar için yerel bir model sunucusuna ihtiyacı vardır (`search`, `sources`, `ingest` için gerekmez).

| `--api`  | Sunucu | Varsayılan adres |
|----------|--------|-----------------|
| `ollama` | Ollama | `http://localhost:11434` |
| `jan`    | [Jan](https://jan.ai) — Settings → Local API Server → Start Server | `http://127.0.0.1:1337/v1` |
| `openai` | LM Studio, llama.cpp `llama-server`, vLLM… (`--host` verin) | `http://127.0.0.1:8080/v1` |

```bash
tezaur --api jan models            # lists the model ids Jan serves; use one as --model
tezaur --api jan --model <id> ask "…"
```
Ya da bayraklara gerek kalmasın diye `Data/settings/tezaur.conf` dosyasına (taşınabilir) `api = jan` ve `model = <id>` yazın.
Jan/LM Studio ile bağlam penceresi orada modelin bir ayarıdır, TEZAUR'un isteyebileceği bir şey değildir.
Gömmeler (embeddings, `--embed-model`) yalnızca sunucu bir gömme uç noktası sunuyorsa çalışır; sunmuyorsa ingest
belgelerinizi ve anahtar sözcük aramasını korur ve bunu söyler.

## Kurulum (Ollama örneği)

```bash
cargo build --release                      # binary: target/release/tezaur
ollama pull llama3.1:8b                    # generation; bigger model = better and slower
ollama pull bge-m3                         # optional: multilingual embeddings (Romanian/English/French)
tezaur ingest ~/thesis/library --embed-model bge-m3
```

Girdiler: **pdf, docx, epub, txt, md, html, tex**. `ingest` yeniden çalıştırıldığında yalnızca yeni veya değişmiş dosyalar işlenir;
TEZAUR'u yükselttikten sonra her şeyi daha yeni parçalama ve okuyucularla yeniden okumak için bir kez `ingest --force` çalıştırın.
Pasajlar mümkün olduğunda cümle sınırlarından kesilir; EPUB'lar kitabın kendi okuma sırasıyla okunur.

## Komutlar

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

- `--only smith` (etkileşimli modda: `/only smith`) her şeyi başlığı, yolu veya atıfı eşleşen belgelerle sınırlar —
  bir çalışma alanı gibi, her seferinde tek bir bölümün kaynakları.
- **BibTeX**: bir Zotero / Better BibTeX `.bib` dışa aktarımını dizinin yanına bırakın (taşınabilir sürümde: `Data/` içinde herhangi bir yere).
  Bir dosya, atıf anahtarı = dosya adı ile ya da girdinin `file` alanıyla eşleştirilir. Atıflar o zaman
  "Smith & Doe (2019), p. 3" biçiminde görünür ve kaynakça tam ayrıntıları taşır. Yeniden dizinleme gerekmez.
- **Zayıf eşleşme uyarısı**: yalnızca anahtar sözcük modunda, en iyi pasaj sorgu terimlerinin %40'ından azını kapsadığında TEZAUR,
  modelin hiçbir şey etrafında uydurmasına izin vermek yerine uyarır.

Ayarlar (bayraklar / ortam değişkenleri / `tezaur.conf`): `--api/TEZAUR_API`, `--host/TEZAUR_HOST` (Ollama için ayrıca `OLLAMA_HOST`),
`--api-key/TEZAUR_API_KEY`, `--model/TEZAUR_MODEL`, `--embed-model/TEZAUR_EMBED_MODEL`,
`--num-ctx/TEZAUR_NUM_CTX` (Ollama), `--index/TEZAUR_INDEX`, `--only`, `--bib`.

Kaynakça girdisi ve sorgular (aksi belirtilmedikçe hepsi çevrimdışı):

- **Biçimler**: `.bib` dosyalarının yanı sıra kaynakça klasöründeki `.ris` ve `.csl.json` ile biten dosyalar da yüklenir
  (`--bib file.json` herhangi bir CSL JSON dosyasını açıkça yükler). Kaynak türleri CSL JSON üzerinden eşlenir;
  BibTeX `@string`, `#` birleştirme ve `crossref` kalıtımı okunur. DOI, ISBN, ISSN ve ORCID iD'leri
  çıkarılır ve sağlama basamakları doğrulanır; `--unify-duplicates` aynı DOI/ISBN'ye sahip girdilerin
  birbirlerinin atıf anahtarlarına yanıt vermesini sağlar.
- **İfadeler ve yakınlık** (isteğe bağlı): `--phrases` ile (veya `TEZAUR_PHRASES=1`), `search`, `ask` ve
  API içinde `"exact phrase"` sözcükleri sırayla eşleştirir, `"a b"~5` ise birbirine en çok 5 sözcük uzaklıktaki sözcükleri; ifadeyi içermeyen pasajlar
  elenir ve hatalı biçimli bir `~k` sorguyu hatayla durdurur. Bayrak olmadan tırnak işaretleri, eskisi gibi, sıradan
  noktalama işaretidir; böylece tırnak içeren doğal dil soruları kısmi eşleşmelerini korur.
  Eşleştirme aksan, büyük/küçük harf ve Unicode biçiminden bağımsızdır (BM25 önbelleği yükseltmeden sonra bir kez yeniden oluşturulur).
- **Konum belirteçleri (locators)** `audit` içinde: `[@key, p. 3]`, `pp. 3-5`, `p. 12 ff.`, Romen rakamları, `ch.`/`sec.` etiketleri; bir aralık,
  adı geçen her sayfaya karşı denetlenir (`page-out-of-range`, `bad-range`).
- **EPUB**: basılı sayfa numaraları (page-list / `epub:type="pagebreak"`), kitapta varsa sayfa numarası olarak kullanılır.
- **Makbuzlar (receipts)**: `ask --receipt` eskisi gibi `tezaur-receipt/1` yazar. Bunun yerine `tezaur-receipt/2` yazmak için
  `TEZAUR_RECEIPT_FORMAT=2` ayarlayın (CLI, HTTP API ve MCP için aynı şekilde): özet (digest) ve isteğe bağlı HMAC (`TEZAUR_RECEIPT_KEY`)
  o zaman RFC 8785 kanonik biçimi üzerinden hesaplanır, dolayısıyla dosyanın yeniden biçimlendirilmesi önemli değildir. Belgeler SHA-256 ile adlandırılır
  (alım sırasında dizinin yanındaki yeni bir `<index>.sha256` dosyasına kaydedilir; dizin dosyasının kendisi öncekiyle bayt bayt aynıdır
  ve yan dosya yalnızca bir dizin yazıldığında yazılır, salt okunur komutlarca asla). Onsuz oluşturulmuş bir dizindeki belgeler,
  `--force` ile yeniden alınana kadar "zayıf kimlik" (weak identity) olarak işaretlenir; değişmemiş dosyalar üzerinde sade bir `ingest` onu
  eklemez. `PUT`/`GET /api/index` yalnızca dizin dosyasını kopyalar, dolayısıyla eşitlenmiş bir kopyada SHA-256 kimlikleri bulunmaz.
  Şu anda hangi biçim seçili olursa olsun her iki makbuz sürümü de doğrulanır.
- **Crossref nezaketi** (`refs --online`, `lit`): `--mailto you@example.org` (veya `TEZAUR_MAILTO`) adresinizi
  Crossref'in nazik havuzu (polite pool) için User-Agent içine koyar; istekler sunucunun hız başlıklarını izler, 429'da geri çekilir, 403'te durur
  ve yanıtlar diskte önbelleğe alınır (isabetler için 30 gün, ıskalar için 1 gün); `--refresh-online` önbelleği atlar.

## Kaynak zinciri (FFF zarfları, çevrimdışı)

TEZAUR, taranmış bir belgeyi ağ olmadan alıntılanabilir bir kaynağa götüren zincirin ikinci adımıdır:
`legatorocr scan.png --ocr --author "Name, Given" --fff-year 1999 --fff-out doc.fff.json` -> `tezaur ingest --fff-in doc.fff.json` -> `tezaur bib --fff-out bib.fff.json` -> `veriga --fff-in bib.fff.json --fff-out checked.fff.json` -> AcademiSearch (Library -> Receive).

- `ingest --fff-in FILE` (tekrarlanabilir) `document/ocr` (sayfa başına metin, yazar, yıl, taramanın SHA-256'sı), `text/plain` veya `text/markdown` türünde bir zarf kabul eder. Zarf, dizinin yanındaki `fff-inbox/` içine kopyalanır, dizinin yanına bir BibTeX girdisi `fff-<key>.bib` yazılır (yazar, yıl, başlık, `note = sha256:…`) ve sayfalar dizinlenir; böylece `[@key, p. N]` atıfları çalışır ve `tezaur audit` bunları denetleyebilir. `ingest`'e verilen bir klasördeki düz `.fff.json` dosyaları da dizinlenir.
- `bib --fff-out FILE` (veya `--to fff`) kaynakçayı VERIGA veya AcademiSearch için bir `citation/csl` zarfı olarak yazar.
- Sınırlar: metindeki OCR hataları olduğu gibi dizinlenir; girdinin yazarı/yılı önceki adıma verilenlerdir, denetlenmez; zarf biçimi github.com/chiuta/chiuta.github.io içindeki `docs/FFF-ENVELOPE.md` dosyasındadır.

## Taşınabilir (PortableApps.com biçimi)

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

`tezaur.exe` komutsuz çalıştırıldığında etkileşimli mod açılır. `Data/` içindeki belgeler göreli yolla
saklanır, bu yüzden klasör sürücüler ve makineler arasında taşınabilir. Kayıt defterine,
`%APPDATA%`'ya veya kullanıcı profiline hiçbir şey yazılmaz. Ollama yerine Jan kullanırsanız Jan kendi veri klasörünü tutar (Jan'ın ayarlarından
taşınabilir); yalnızca TEZAUR tarafı taşınabilirdir.

## Tek dosyalık HTML sürümü

`tezaur.html` aynı fikrin tek bir çevrimdışı dosyadaki hâlidir: bir tarayıcıda açın, dosyalarınızı ekleyin, Ollama / Jan /
LM Studio'ya yönlendirin. BM25 araması (gömme yok), ask / compare / gaps / summarize / outline / draft / flashcards, BibTeX,
atıf denetimi, Anki dışa aktarımı. Dizin tarayıcıda (IndexedDB) durur. PDF'ler için bir CDN'den bir kez getirilen pdf.js gerekir.
Model sunucusu tarayıcı erişimine (CORS) izin vermelidir: Ollama `OLLAMA_ORIGINS=*`, Jan → Local API Server → CORS.

### Çalıştırmanın diğer yolları

Bkz. `variants/README.md`: MCP sunucusu, tarayıcı eklentisi (Chrome/Firefox), Electron ve Tauri masaüstü uygulamaları, `.deb`, Docker,
YunoHost, DokuWiki / WordPress / MediaWiki / Vim / Neovim / Emacs / Sublime / Notepad++ / Obsidian / VS Code / Joplin / Logseq /
Zotero / LibreOffice / Google Docs / Calibre eklentileri, Slack / Discord / WhatsApp / Telegram / Matrix / e-posta botları, PyPI + npm istemcileri, systemd / Helm /
Raspberry Pi / Termux / NixOS tarifleri ve **Mesh** (araştırmacılar arasında eşler arası (peer-to-peer) değişim, `variants/MESH.md`) — her biri için dürüst bir durum bilgisiyle.

### Android / telefon

- **`pwa/`**: aynı sayfa, kurulabilir bir web uygulaması olarak (manifest + service worker). Klasörü herhangi bir HTTPS sunucusuna koyun
  (ör. YunoHost'unuza) ve Chrome → "Uygulamayı yükle"yi kullanın. İlk ziyaretten sonra çevrimdışı çalışır (sayfa ve PDF okuma; model sunucusu ayrıdır ve tarayıcıda dikte kullanıldığında modelini internetten alır).
- **`android/`**: `tezaur.html` dosyasını bir APK içine gömen küçük bir WebView projesi. Yerel araç zinciri gerekmez:
  GitHub → Actions → *android-apk* → Run workflow → `Tezaur-apk` dosyasını indirin (hata ayıklama imzalı, kurulabilir). Ya da
  `android/` klasörünü Android Studio'da açın. **Henüz derlenmedi veya çalıştırılmadı** (SDK, kum havuzumda indirilemiyor).
  Model sunucusuna telefondan erişilebilmelidir (bilgisayarınızda Ollama / Jan, aynı Wi-Fi) ve CORS etkin olmalıdır.

## Başka hiçbir aracın vermediği denetimler (ve sınırları)

- **`audit`** taslağınızı okur, her pandoc tarzı `[@key, p. 3]` ifadesini bulur, *o kaynağın* *o sayfasına* bakar ve sayfanın
  kapsamadığı cümleleri (`unsupported`, `weak`), daha olası bir sayfayı (`wrong-page`), hiçbir belgeyle eşleşmeyen anahtarları, belgenin uzunluğunu aşan sayfaları,
  atıfsız uzun ifadeleri ve metni kaynakta kelimesi kelimesine bulunmayan tırnak işaretlerini bildirir. Bu bir terim örtüşmesi testidir: başka sözcükler
  kullanan bir başka ifadeyle yazılmış (paraphrase) cümle düşük puan alır, doğru sözcükleri yanlış anlamla tekrarlayan bir cümle ise yüksek puan alır. Kitabı nerede açmanız gerektiğini söyler.
- **`audit --semantic`** (v0.3), atıf yapılan her cümle için yerel modelinize pasajın aynı şeyi söyleyip söylemediğini sorar (SUPPORTS / PARTIAL / CONTRADICTS / UNRELATED).
  Doğru bir başka ifadeyle yazımı kurtarabilir ve sözcük örtüşmesinin kabul ettiği bir olumsuzlamayı yakalayabilir; değiştirdiği her karar notta `[model]` ile işaretlenir.
  Yalnızca çalıştırdığınız model kadar iyidir ve burada yalnızca senaryolu bir vekil (stand-in) üzerinde sınanmıştır (bkz. REVIEW.md).
- **`refs`** muhasebedir: ne `.bib` ne de kütüphanede bulunan atıf anahtarları, metninizin hiç atıf yapmadığı `.bib` girdileri ve dizinlenmiş belgeler.
  `refs --online`, `lit` ve `oai` (verdiğiniz depo URL'sinin OAI-PMH hasadı) internete bağlanan **tek** komutlardır (OpenAlex, Crossref; nazik havuzları için `TEZAUR_MAILTO`;
  bir yansıyı göstermek için `TEZAUR_OPENALEX` / `TEZAUR_CROSSREF`). Asla örtük olarak çalışmazlar ve bir şey göndermeden önce bir bildirim yazdırırlar.
- **PDF'lerdeki tablolar ve denklemler** (v0.4): `ingest` bir tabloyu tek bir Markdown pasajı olarak bir arada tutar (önce başlık, bölünmesi gerekirse üst satır tekrarlanır) ve
  gösterim denklemlerini `[equation] $$ LaTeX $$ (eq. N)` olarak yazar; `tezaur tables FILE [--csv|--json|-o DIR]` ve `tezaur equations FILE` bunları dışa aktarır. İki sütunlu sayfalar sütun sütun okunur.
  Bu, **poppler'ın metin katmanı üzerinde bir sezgiseldir** (`pdftotext` gerekir; yoksa ingest düz metne döner): sütunlar 2+ boşluklu aralıklardan kurtarılır,
  dolayısıyla çok sıkışık tablolar, birleştirilmiş/çok satırlı hücreler, görüntü olan tablolar, yığılmış kesirler, matrisler ve alt/üst simgeler (düzleştirilir: `pi ti`) yeniden oluşturulmaz. Nougat veya MinerU gibi bir OCR modelinin yerini tutmaz.
- **`eval`** "arama iyi görünüyor" sözünü kendi sorularınız üzerinde sayılara çevirir.
- Arama dizini, dizin dosyasının yanında bir BM25 önbelleği tutar (`<index>.bm25`, kütüphane değiştiğinde otomatik yeniden oluşturulur): 6 M sözcük üzerinde bir CLI araması ~4,5 s'den ~0,2 s'ye düştü (2026-10-30'da 6 M sentetik sözcük üzerinde, bu kum havuzunda yeniden ölçüldü; bir ingest'ten sonraki ilk arama ~4,5 sn'lik önbellek oluşturma bedelini öder).
- **`coverage`** ve **`novelty`** bir ana hat veya yeni bir metni kütüphanenizin gerçekte içerdikleriyle karşılaştırır.
- **Makbuzlar (receipts)** (`ask --receipt`): soru, model, yanıt ve her alıntı üzerinde SHA-256; `receipt` bunu ve bu alıntıların dizinde hâlâ değişmeden var olduğunu sonradan doğrular.
  `TEZAUR_RECEIPT_KEY` ayarlıysa ayrıca bir HMAC taşırlar. Bu, kurcalamanın kanıtıdır; bir kimlik imzası değildir ve bir yanıtın doğru olduğunun kanıtı değildir.
  `declare`, makbukları kendiniz onaylamanız gereken bir satırla birlikte düz bir yapay zekâ kullanımı beyanına (Rumence veya İngilizce) dönüştürür.
- **Not defterleri**: Jupyter'de `%load_ext tezaur_client.magics` size `%tezaur_ask`, `%%tezaur_audit`, `%%tezaur_coverage` verir; `python -m tezaur_client.notebook thesis.ipynb` bir not defterinin düz yazısını denetler.

Günümüzün araçlarıyla nasıl karşılaştırıldığı için [COMPETITION.md](COMPETITION.md), neyin kanıtlanıp neyin kanıtlanmadığına dair ölçülmüş, pohpohlamayan bir değerlendirme için [REVIEW.md](REVIEW.md) dosyasına bakın (denetim doğruluk sayıları, ölçek, güvenlik bulguları).

## Dürüst sınırlar

- **Bir tez yazarı değildir.** Kaynaklarınızdan taslak üretir; argümanın, yapının ve doğrulamanın sahibi sizsiniz.
- Atıf denetimi mekaniktir: var olmayan alıntı numaralarını ve atıfsız uzun paragrafları yakalar,
  ancak atıf yapılan bir pasajın bir cümleyi gerçekten destekleyip desteklemediğini söyleyemez. **Sayfayı açın.**
- `summarize` sayfa referanslarını birkaç model çağrısı boyunca taşır; TEZAUR bunların belgede var olduğunu denetler,
  her birinin doğru cümleye bağlı olduğunu değil. Örnekleyerek kontrol edin.
- `gaps` yalnızca getirilen alıntıları görür: bu pasajların açık bıraktığını bildirir, eksik olan her şeyi değil.
- Küçük modeller gevşek başka sözcüklerle ifade eder. Daha büyük modeller (ve daha yavaş çalıştırmalar) belirgin biçimde daha sadıktır.
- Taranmış PDF'ler önce OCR gerektirir (ör. `ocrmypdf`); "metin katmanı yok" olarak bildirilirler.
- EPUB/DOCX'in sayfa numarası yoktur, bu yüzden atıfları sayfa taşımaz. EPUB bölümleri kitabın kendi spine sırasıyla okunur.
- Parçalar (chunks) ~200 sözcüklük pencerelerdir (40 örtüşme), cümle sonlarından kesilir, bölüme duyarlı değildir. PDF'lerdeki tablolar ve denklemler yalnızca sezgisel olarak kurtarılır (yukarıya bakın).
- Getirme kalitesi tavandır: `search` doğru pasajı çıkarmazsa `ask` onu kullanamaz.

- **Flashcards** (bilgi kartları) bir kartı yalnızca yanıtı var olan bir alıntıya atıf yapıyorsa tutar; gerisi atılır ve sayılır.
  `.tsv` dosyasında `#separator:tab` / `#html:false` başlık satırları ve iki sütun (ön yüz, arka yüz + kaynak) vardır; Anki'nin kendisinde
  içe aktarmayı test edemedim.
- **Taslak türleri (draft kinds)** yazım yönergesini değiştirir, kuralları değil: her tür yine alıntılara atıf yapar ve `introduction`
  kendi amaçlarınızı uydurmak yerine bir `[AUTHOR: …]` yer tutucusu olarak bırakır.

## Fikirler nereden geldi

İncelenenler: AnythingLLM, GPT4All LocalDocs, Kotaemon, Khoj, NotebookLM, PrivateGPT, Zotero tabanlı asistanlar ve
öğrenciler için (artık terk edilmiş) UberStudent Linux dağıtımı. UberStudent'ten: akademik beceriye göre düzenlenmiş bir menü
(oku / araştır / yaz / çalış — `/help` düzeni), Anki etrafında kurulmuş çalışma yardımcıları, akademik çalışmalar için şablonlar
(`draft --kind`) ve ilk çalıştırma kılavuzu (`doctor`, "sonraki adım" ipucu). UberStudent ayrıca bir USB bellekten canlı çalışırdı;
taşınabilir düzenin amacı budur.

## CI

- `.github/workflows/ci.yml` — her push/PR'da: derleme, `cargo test`, tüm eklentileri derleme ve tüm entegrasyon paketini çalıştırma (`variants/tests/run-all.sh`, PDF testlerinin çalışması için poppler ve pdflatex kurulu olarak); ayrıca Windows ve macOS'ta derler ve test eder.
- `.github/workflows/release.yml` — elle veya bir `v*` etiketinde: CLI (3 işletim sistemi), .deb, .rpm, Electron, Tauri, Windows yükleyicisi, eklentiler (extensions), Obsidian/VS Code/Office, Capacitor APK ve her eklenti/entegrasyon (`variants/build-plugins.sh`); bir etikette, son bir iş tüm yapıtları ve bir `SHA256SUMS.txt` dosyasını GitHub sürümüne ekler.
- `portable.yml`, `android.yml`, `docker.yml`, `pages.yml` — Windows PortableApps klasörü, Android, Docker imajı, GitHub Pages üzerinde PWA.

**Bu iş akışlarından hiçbiri henüz GitHub üzerinde çalışmadı** (yalnızca adımları yerelde Linux üzerinde denendi); özellikle Windows, macOS, Electron, Tauri, iOS ve Android için ilk çalıştırmada bir yolu veya eksik bir paketi düzeltmeniz gerekebilir.

## Bilerek yapılmayanlar

- **Model yanıtlarını kaynak olarak kütüphaneye geri kaydetmek**: o zaman bir sonraki yanıt, modelin kendi
  önceki metnine kanıtmış gibi atıf yapabilir. Taslakları `-o` ile kaydedin ve yalnızca bunu kabul ediyorsanız dizine alın.
- **Bulut gömme / yeniden sıralama (reranking) hizmetleri**: yerel bir aracın amacına aykırı. Yerel bir yeniden sıralayıcı olası
  bir gelecek eklemedir.

## Testler

`cargo test` (SHA-256/HMAC vektörleri ve audit/receipt mantığı dâhil 61 test) ve `variants/tests/run-all.sh` — belirteçleyici/aksanlar, BM25, sıra birleştirme (rank fusion), belge süzgeci, parçalama, DOCX/EPUB okuma, BibTeX
ayrıştırma ve eşleştirme, atıf ayrıştırma ve sayfa yeniden yazma, REPL ayrıştırma, taşınabilir düzen ve her iki protokol için
(Ollama NDJSON, OpenAI SSE) süreç içi sahte sunuculara karşı model istemcisi.

## Lisans

MIT © 2026 Alexio (https://trom.tf) — bkz. [LICENSE](LICENSE).

## Atıf denetimi kıyaslaması ve kaynak denetimi

`python3 variants/tests/audit_bench.py target/release/tezaur --check` mekanik `audit`'i 24 uydurma pasaj x 7 iddia türü = 168 denetim üzerinde ölçer (kelimesi kelimesine, başka sözcüklerle ifade, rakamın başka biçimde yazılması, değiştirilmiş rakam veya sözcük, olumsuzlama, yanlış kaynak, ilgisiz). **Sentetiktir ve şablonla oluşturulmuştur**: sözcüksel denetimin neyi görebildiğini ve göremediğini gösterir, gerçek tezlerdeki doğruluğu değil. Son çalıştırma:

| İddia türü | Beklenen | Doğru | Oran |
|---|---|---|---|
| verbatim | kabul edilmeli | 24/24 | 100 % |
| paraphrase | bir insana gönderilir (puanlanmaz) | 24/24 | 100 % |
| figure-form | kabul edilmeli | 22/24 | 92 % |
| figure-swap | işaretlenmeli | 19/19 | 100 % |
| negation | işaretlenmeli | 1/24 | 4 % |
| wrong-source | işaretlenmeli | 24/24 | 100 % |
| unrelated | işaretlenmeli | 24/24 | 100 % |
| word-swap | işaretlenmeli | 2/5 | 40 % |

Genel: işaretlenmesi gerekenleri işaretleme duyarlılığı (recall) %73 (70/96); kesinlik (precision) %97 (70/72); doğru iddialarda yanlış alarm 2/48.

Okunuşu: yanlış kaynaklar, ilgisiz cümleler ve değiştirilmiş rakamlar yakalanır; olumsuzlamalar ve tek tek değiştirilmiş sözcükler **yakalanmaz** (gerçek bir modelle kalitesi sınanmamış yerel bir modelle `audit --semantic` kullanın); başka sözcüklerle ifadeler tasarım gereği bir insana gönderilir.

`tezaur audit draft.md --online [--fail]` ayrıca atıf yapılan her kaynağın var olduğunu ve geri çekilmediğini denetler (OpenAlex/Crossref). İsteğe bağlıdır, ne gönderdiğini stderr'e yazdırır ve yalnızca atıf yapılan `.bib` girdilerinin DOI'sini/başlığını gönderir. Sahte (mock) hizmetlere karşı sınanmıştır; gerçek hizmetlere geliştirme kum havuzundan erişilemedi.

## Ağ kullanımı ve harici araçlar

pdf.js 3.11.174 (Apache-2.0) PWA'da (`pwa/vendor/pdfjs`, service worker'ı tarafından önbelleğe alınır), tarayıcı eklentisinde (`variants/build-extension.sh` onu kopyalar ve `build-web.py --local-pdfjs` sayfayı ona yönlendirir) ve YunoHost varyantında yerel olarak paketlenmiştir; tek dosyalık `tezaur.html` ve `build-web.py` ile oluşturulan diğer sarmalayıcılar onu jsDelivr'den Subresource Integrity karmasıyla yükler (PDF çalışanının (worker) bütünlüğü denetlenmez). transformers.js (jsDelivr, dinamik içe aktarma, SRI mümkün değil) ve Whisper tiny modeli (Hugging Face) hâlâ internetten getirilir; botlar iletileri üçüncü taraf hizmetler üzerinden iletir. Dolayısıyla "yerel", belgeleriniz ve getirme dizini için geçerlidir, her varyant için her zaman değil. PDF ve OCR özellikleri kurulu `pdftotext`, `pdftoppm` ve `tesseract` gerektirir. Önerilen modeller (`llama3.1:8b`, `bge-m3`) pakete dâhil değildir ve kendi lisanslarını taşır (Llama 3.1'in kullanım kısıtlamaları içeren kendi topluluk lisansı vardır). Kaynak/köken: `docs/clean-room/PROVENANCE.md`.

## Destek

Trade-free: izleme yok, reklam yok. Size yararlıysa yazara destek olabilirsiniz: https://buymeacoffee.com/echo.of.the.strings

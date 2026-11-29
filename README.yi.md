# TEZAUR

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · **ייִדיש** · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

ווערסיע: 0.6.0 · לעצטע דערנײַערונג: 2026-11-22

אַ לאָקאַלער פֿאָרשונג־העלפֿער פֿאַרן שרײַבן אַ דיסערטאַציע, געגרונטעוועט אויף ציטאַטן. איין Rust־בינאַרע טעקע.
אײַערע ביכער און אַרטיקלען בלײַבן אויף אײַער קאָמפּיוטער: גאָרנישט ווערט ערגעץ געשיקט, סײַדן איר שטעלט אָן איינעם פֿון די פֿרײַוויליקע אָנליין־קאָמאַנדעס (זעט „Network use“).

```
PDF / EPUB / DOCX / txt ──► chunk (page-tagged) ──► index (BM25 + optional embeddings)
   question or section title ──► retrieve ──► local model writes ONLY from the excerpts, with [n] citations
                                             └─► post-check flags invented citations, builds the reference list
```

## פֿאַרוואָס אָפּזוכן אַנשטאָט „טרענירן אויף די ביכער“

אַ לעפּטאַפּ קען נישט פֿײַן־אײַנשטעלן אַ מאָדעל אויף אַ ביבליאָטעק, און אַ פֿײַן־אײַנגעשטעלטער מאָדעל וואָלט נאָך אַלץ
אויסגעטראַכט קוועלן. אָפּזוכן גיט די פֿאַרקערטע גאַראַנטיע: יעדע טענה ווײַזט אויף אַ אָפּשניט (טעקע + זײַט) וואָס איר
קענט עפֿענען און אָפּשטעלן, און דער מאָדעל ווערט געצוווּנגען צו זאָגן וואָס די ביבליאָטעק האַלט *נישט*.

## אינסטאַלירן פֿון די פּאַקעט־ריפּאָזיטאָריעס (געבויט און פֿאַרעפֿנטלעכט דורך CI בײַ יעדן push)

יעדער push בויט נאָך אַ מאָל די ריפּאָזיטאָריעס אויף GitHub Pages און אינסטאַלירט זיי אין ריינע קאָנטײנערס איידער מען פֿאַרעפֿנטלעכט (זעט `.github/workflows/pages.yml`).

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
אונטערשריפֿט: די ריפּאָזיטאָריעס ווערן געחתמעט מיט GPG נאָר ווען דער אויפֿפּאַסער לייגט צו דעם סוד `GPG_PRIVATE_KEY` (זעט `deploy/signing/README.md`); ביז דאַן זענען זיי אומגעחתמעט. דער מעכאַניזם ווערט געטעסט אין CI מיט אַ איין־מאָליקן שליסל. אַרכיוון פֿון ווערסיעס און `.deb`־טעקעס טראָגן שליסל־לאָזע Sigstore־באַשטעטיקונגען פֿון דער אָפּשטאַמונג פֿון דער בויונג: `gh attestation verify FILE -R chiuta/TEZAUR`. דער F-Droid־אינדעקס ווערט געחתמעט מיט אַ איין־מאָליקן שליסל וואָס ווערט דערצייגט בײַ יעדער בויונג, אַזוי אַז Android וועט בעטן אַ נײַע אינסטאַלאַציע ווען ער ענדערט זיך.

## ווידעאָ־אָנווײַזונגען

13 קורצע אָנווײַזונגען (וועב־אַפּליקאַציע, CLI, PDF־טאַבעלן/גלײַכונגען, audit, MCP, סערווער־API, Mesh, אינסטאַלאַציע) מיט אונטערטיטלען אויף ענגליש, רומעניש, פֿראַנצויזיש, איטאַליעניש, שפּאַניש, פּאָרטוגעזיש, דײַטש און אונגעריש ווערן דערצייגט דורך `scripts/tutorials/make.py` (זעט `scripts/tutorials/README.md`). די ווידעאָס אַלײן געפֿינען זיך אין `assets/tutorials/` (איין `.mp4` מיט 8 אויסוויילבאַרע אונטערטיטל־שפּורן + 8 `.vtt`) און שפּילן זיך אויפֿן פּרעזענטאַציע־בלאַט, tezaur.chiuta.ro (די אינסטאַלירבאַרע וועב־אַפּליקאַציע איז אונטער `/app/`). די טערמינאַל־אויסגאַבע איז עכט; דער מאָדעל אין די דעמאָס איז אַן אָפּלייג (mock), און די איבערזעצונגען זענען אומרעצענזירטע מאַשין־איבערזעצונגען.

## מאָדעל־באַקענדס

TEZAUR דאַרף אַ לאָקאַלן מאָדעל־סערווער פֿאַר ענטפֿערס (נישט פֿאַר `search`, `sources`, `ingest`).

| `--api`  | סערווער | פֿאַרמעגלעכע אַדרעס |
|----------|--------|-----------------|
| `ollama` | Ollama | `http://localhost:11434` |
| `jan`    | [Jan](https://jan.ai) — Settings → Local API Server → Start Server | `http://127.0.0.1:1337/v1` |
| `openai` | LM Studio, llama.cpp `llama-server`, vLLM… (גיט `--host`) | `http://127.0.0.1:8080/v1` |

```bash
tezaur --api jan models            # lists the model ids Jan serves; use one as --model
tezaur --api jan --model <id> ask "…"
```
אָדער שטעלט אַרײַן `api = jan` און `model = <id>` אין `Data/settings/tezaur.conf` (טראָגבאַר) כּדי די פֿאָנען זאָלן נישט זײַן נייטיק.
בײַ Jan/LM Studio איז די גרײס פֿונעם קאָנטעקסט־פֿענצטער אַן אײַנשטעלונג פֿונעם מאָדעל דאָרטן, נישט עפּעס וואָס TEZAUR קען פֿאַרלאַנגען.
אײַנבעטונגען (embeddings, `--embed-model`) אַרבעטן נאָר אויב דער סערווער האָט אַן עפּעס־פּונקט פֿאַר אײַנבעטונגען; אויב נישט, האַלט ingest
אײַערע דאָקומענטן און די זוך לויט שליסל־ווערטער, און זאָגט עס.

## אײַנשטעלן (בײַשפּיל מיט Ollama)

```bash
cargo build --release                      # binary: target/release/tezaur
ollama pull llama3.1:8b                    # generation; bigger model = better and slower
ollama pull bge-m3                         # optional: multilingual embeddings (Romanian/English/French)
tezaur ingest ~/thesis/library --embed-model bge-m3
```

אײַנגאַבן: **pdf, docx, epub, txt, md, html, tex**. אַ נײַע אויספֿירונג פֿון `ingest` פּראָצעסירט נאָר נײַע אָדער געביטענע טעקעס;
נאָך אַ דערהײַבונג פֿון TEZAUR, שטעלט אָן איין מאָל `ingest --force` כּדי איבערלייענען אַלץ מיט דער נײַערער צעטיילונג אין שטיקלעך און מיט נײַערע לייענער.
אָפּשניטן ווערן, ווען מעגלעך, געשניטן בײַ די גרענעצן פֿון זעצער; EPUBs ווערן געלייענט אין דער אייגענער לייען־סדרה פֿון דעם בוך.

## קאָמאַנדעס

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

- `--only smith` (אינטעראַקטיוו: `/only smith`) באַגרענעצט אַלץ אויף דאָקומענטן וועמענס טיטל, וועג אָדער
  ציטאַט שטימט — די קוועלן פֿון איין קאַפּיטל אויף אַ מאָל, ווי אַן אַרבעטס־פּלאַץ.
- **BibTeX**: לייגט אַרײַן אַן אַרויסנעם `.bib` פֿון Zotero / Better BibTeX לעבן דעם אינדעקס (טראָגבאַר: ערגעץ אין `Data/`).
  אַ טעקע ווערט צוגעפּאַסט לויט דעם ציטאַט־שליסל = טעקע־נאָמען, אָדער לויט דעם `file`־פֿעלד פֿון דער אײַנטראָג. ציטאַטן לייענען זיך דעמאָלט
  „Smith & Doe (2019), p. 3“ און די ליטעראַטור־רשימה טראָגט פֿולע פּרטים. מען דאַרף נישט נאָך אַ מאָל אינדעקסירן.
- **וואָרענונג פֿון שוואַכער צופּאַסונג**: אין אַ מאָדע נאָר מיט שליסל־ווערטער וואָרנט TEZAUR ווען דער בעסטער אָפּשניט דעקט אונטער 40 % פֿון די
  טערמינען פֿון דער פֿראַגע, אַנשטאָט לאָזן דעם מאָדעל אימפּראָוויזירן אַרום גאָרנישט.

אײַנשטעלונגען (פֿאָנען / env / `tezaur.conf`): `--api/TEZAUR_API`, `--host/TEZAUR_HOST` (Ollama אויך `OLLAMA_HOST`),
`--api-key/TEZAUR_API_KEY`, `--model/TEZAUR_MODEL`, `--embed-model/TEZAUR_EMBED_MODEL`,
`--num-ctx/TEZAUR_NUM_CTX` (Ollama), `--index/TEZAUR_INDEX`, `--only`, `--bib`.

ביבליאָגראַפֿישע אײַנגאַבע און פֿראַגעס (אַלץ אָפֿלײַן סײַדן עס שטײט אַנדערש):

- **פֿאָרמאַטן**: באַזונדער פֿון `.bib` ווערן אויך געלאָדן טעקעס וואָס ענדיקן זיך אויף `.ris` און `.csl.json` אין דער ביבליאָגראַפֿיע־פּאַפּקע
  (`--bib file.json` לאָדט אויסדריקלעך יעדע CSL JSON־טעקע). רעפֿערענץ־סאָרטן ווערן אָפּגעמאַפּט דורך CSL JSON;
  מען לייענט BibTeX `@string`, צוזאַמענשטעלן מיט `#` און `crossref`־ירושה. DOIs, ISBNs, ISSNs און ORCID iDs
  ווערן אַרויסגעצויגן און זייערע קאָנטראָל־ציפֿערן ווערן אָפּגעשטעלט; `--unify-duplicates` לאָזט אײַנטראָגן מיטן זעלבן DOI/ISBN
  ענטפֿערן אויף יענעמס ציטאַט־שליסלען.
- **פֿראַזעס און נאָענטקייט** (פֿרײַוויליק): מיט `--phrases` (אָדער `TEZAUR_PHRASES=1`) שטימט `"exact phrase"` אין `search`, `ask` און
  דער API די ווערטער אין סדר, און `"a b"~5` אין 5 ווערטער איינס פֿונעם אַנדערן; אָפּשניטן אָן דער פֿראַזע
  ווערן אַוועקגעוואָרפֿן, און אַ פֿאַרדרייטע `~k` שטעלט אָפּ די פֿראַגע מיט אַ טעות. אָן דער פֿאָן זענען ציטירן־צייכנס פּשוטע
  אינטערפּונקציע, פּונקט ווי פֿריִער, אַזוי אַז פֿראַגעס אין נאַטירלעכער שפּראַך מיט ציטירן־צייכנס האַלטן זייערע טיילווײַזע צופּאַסונגען.
  די צופּאַסונג איז אומאָפּהענגיק פֿון אַקצענטן, גרויס־/קליין־אותיות און Unicode־פֿאָרעם (דער BM25־קעש בויט זיך איין מאָל נאָך אַ דערהײַבונג).
- **לאָקאַטאָרן** אין `audit`: `[@key, p. 3]`, `pp. 3-5`, `p. 12 ff.`, רוימישע ציפֿערן, `ch.`/`sec.`־צעטלעך; אַ ראַנג
  ווערט אָפּגעשטעלט קעגן יעדער זײַט וואָס ער נעמט (`page-out-of-range`, `bad-range`).
- **EPUB**: געדרוקטע זײַט־נומערן (page-list / `epub:type="pagebreak"`) ווערן גענוצט ווי זײַט־נומערן ווען דאָס בוך האָט זיי.
- **קוויטלעך (receipts)**: `ask --receipt` שרײַבט `tezaur-receipt/1`, ווי פֿריִער. שטעלט `TEZAUR_RECEIPT_FORMAT=2` כּדי עס זאָל שרײַבן
  `tezaur-receipt/2` אַנשטאָט (CLI, HTTP API און MCP גלײַך): דער פֿינגערפּרינט און דער פֿרײַוויליקער HMAC (`TEZAUR_RECEIPT_KEY`)
  זענען דעמאָלט איבער דער קאַנאָנישער פֿאָרעם לויט RFC 8785, אַזוי אַז אומפֿאָרמירן די טעקע שפּילט נישט קיין ראָלע. דאָקומענטן ווערן גערופֿן מיט SHA-256
  (פֿאַרצייכנט בײַם אײַנלייענען אין אַ נײַער טעקע `<index>.sha256` לעבן דעם אינדעקס; די אינדעקס־טעקע אַלײן איז בייט־בײַ־בייט גלײַך
  צו פֿריִער, און די זײַט־טעקע ווערט געשריבן נאָר ווען מען שרײַבט אַן אינדעקס, קיין מאָל דורך קאָמאַנדעס נאָר פֿאַרן לייענען). דאָקומענטן וואָס זענען שוין אין
  אַן אינדעקס געבויט אָן איר ווערן אָנגעצייכנט ווי „weak identity“ ביז מען לייענט זיי נאָך אַ מאָל אײַן מיט `--force`; אַ פּשוטער `ingest` פֿון אומגעביטענע
  טעקעס לייגט עס נישט צו. `PUT`/`GET /api/index` קאָפּירן נאָר די אינדעקס־טעקע, אַזוי אַז אַ סינכראָניזירטע קאָפּיע האָט נישט קיין SHA-256־אידענטיטעטן.
  ביידע ווערסיעס פֿון קוויטלעך ווערן פֿאַרשריבן, וועלכער פֿאָרמאַט עס איז אַצינד אויסגעקליבן.
- **העפֿלעכקייט צו Crossref** (`refs --online`, `lit`): `--mailto you@example.org` (אָדער `TEZAUR_MAILTO`) לייגט אײַער אַדרעס
  אין דעם User-Agent פֿאַרן „polite pool“ פֿון Crossref; בקשות פֿאָלגן די קאָפּ־שורות פֿון דער גיכקייט פֿונעם סערווער, ווײַכן צוריק בײַ 429, האַלטן אָפּ בײַ 403,
  און ענטפֿערס ווערן געקעשט אויף דער דיסק (30 טעג פֿאַר טרעפֿערס, 1 טאָג פֿאַר מישלאָגן); `--refresh-online` גײט פֿאַרבײַ דעם קעש.

## קוואַל־קייט (FFF־קאָנווערטן, אָפֿלײַן)

TEZAUR איז דער צווייטער שריט פֿון אַ קייט וואָס פֿאַרוואַנדלט אַ געסקאַנירטן דאָקומענט אין אַ ציטירבאַרע רעפֿערענץ אָן אַ נעץ:
`legatorocr scan.png --ocr --author "Name, Given" --fff-year 1999 --fff-out doc.fff.json` -> `tezaur ingest --fff-in doc.fff.json` -> `tezaur bib --fff-out bib.fff.json` -> `veriga --fff-in bib.fff.json --fff-out checked.fff.json` -> AcademiSearch (Library -> Receive).

- `ingest --fff-in FILE` (איבערחזרבאַר) נעמט אָן אַ קאָנווערט פֿון טיפּ `document/ocr` (טעקסט לויט זײַט, מחבר, יאָר, SHA-256 פֿונעם סקאַן), `text/plain` אָדער `text/markdown`. דער קאָנווערט ווערט קאָפּירט אין `fff-inbox/` לעבן דעם אינדעקס, אַן BibTeX־אײַנטראָג `fff-<key>.bib` ווערט געשריבן לעבן דעם אינדעקס (מחבר, יאָר, טיטל, `note = sha256:…`), און די זײַטן ווערן אינדעקסירט, אַזוי אַז ציטאַטן `[@key, p. N]` אַרבעטן און `tezaur audit` קען זיי אָפּשטעלן. פּשוטע `.fff.json`־טעקעס אין אַ פּאַפּקע וואָס מען גיט צו `ingest` ווערן אויך אינדעקסירט.
- `bib --fff-out FILE` (אָדער `--to fff`) שרײַבט די ביבליאָגראַפֿיע ווי אַ `citation/csl`־קאָנווערט, פֿאַר VERIGA אָדער AcademiSearch.
- באַגרענעצונגען: OCR־טעותים אין דעם טעקסט ווערן אינדעקסירט ווי זיי זענען; דער מחבר/יאָר פֿון דער אײַנטראָג זענען וואָס מען האָט געגעבן דעם פֿריִערדיקן שריט, מען פֿאַרשריבט זיי נישט; דער פֿאָרמאַט פֿונעם קאָנווערט איז `docs/FFF-ENVELOPE.md` אין github.com/chiuta/chiuta.github.io.

## טראָגבאַר (PortableApps.com־פֿאָרמאַט)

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

אויב מען שטעלט אָן `tezaur.exe` אָן קאָמאַנדע עפֿנט זיך די אינטעראַקטיווע מאָדע. דאָקומענטן אין `Data/` ווערן אָפּגעשפּייכערט לויט
רעלאַטיוון וועג, אַזוי אַז די פּאַפּקע קען זיך באַוועגן צווישן דיסקן און מאַשינען. גאָרנישט ווערט געשריבן אין דער רעגיסטרי,
`%APPDATA%` אָדער אין דעם באַניצער־פּראָפֿיל. אויב איר נוצט Jan אַנשטאָט Ollama, האַלט Jan זײַן אייגענע דאַטן־פּאַפּקע (מען קען זי
אַריבערפֿירן אין Jan׳ס אײַנשטעלונגען); טראָגבאַר איז נאָר די זײַט פֿון TEZAUR.

## ווערסיע אין איין HTML־טעקע

`tezaur.html` איז די זעלבע אידעע אין איין אָפֿלײַן־טעקע: עפֿנט זי אין אַ בלעטערער, לייגט צו אײַערע טעקעס, ווײַזט זי אויף Ollama / Jan /
LM Studio. BM25־זוך (אָן אײַנבעטונגען), ask / compare / gaps / summarize / outline / draft / flashcards, BibTeX,
ציטאַט־קאָנטראָל, Anki־אַרויסנעם. דער אינדעקס לעבט אין דעם בלעטערער (IndexedDB). PDFs דאַרפֿן pdf.js, וואָס ווערט איין מאָל אַראָפּגעלאָדן פֿון אַ CDN.
דער מאָדעל־סערווער מוז דערלויבן צוטריט פֿון אַ בלעטערער (CORS): Ollama `OLLAMA_ORIGINS=*`, Jan → Local API Server → CORS.

### אַנדערע וועגן צו לויפֿן עס

זעט `variants/README.md`: MCP־סערווער, בלעטערער־פֿאַרברייטערונג (Chrome/Firefox), Electron־ און Tauri־דעסקטאַפּ־אַפּליקאַציעס, `.deb`, Docker,
YunoHost, צוגאַבן פֿאַר DokuWiki / WordPress / MediaWiki / Vim / Neovim / Emacs / Sublime / Notepad++ / Obsidian / VS Code / Joplin / Logseq /
Zotero / LibreOffice / Google Docs / Calibre, באָטן פֿאַר Slack / Discord / WhatsApp / Telegram / Matrix / E-mail, PyPI + npm־קליענטן, רעצעפּטן פֿאַר systemd / Helm /
Raspberry Pi / Termux / NixOS, און **Mesh** (peer-to-peer־אויסטויש צווישן פֿאָרשער, `variants/MESH.md`) — מיט אַן ערלעכן סטאַטוס פֿאַר יעדן.

### Android / טעלעפֿאָן

- **`pwa/`**: דער זעלבער בלאַט ווי אַן אינסטאַלירבאַרע וועב־אַפּליקאַציע (manifest + service worker). לייגט די פּאַפּקע אויף יעדן HTTPS־האָסט
  (למשל אײַער YunoHost) און נוצט Chrome → „Install app“. אַרבעט אָפֿלײַן נאָך דעם ערשטן באַזוך (דער בלאַט און PDF־לייענען; דער מאָדעל־סערווער איז באַזונדער, און דיקטירן אין דעם בלעטערער לאָדט אַראָפּ זײַן מאָדעל פֿונעם אינטערנעץ ווען מען נוצט עס).
- **`android/`**: אַ קליין WebView־פּראָיעקט וואָס פּאַקט אײַן `tezaur.html` אין אַן APK. קיין לאָקאַלע געצייג־קייט איז נישט נייטיק:
  GitHub → Actions → *android-apk* → Run workflow → לאָדט אַראָפּ `Tezaur-apk` (געחתמעט מיט אַ דיבאַג־שליסל, אינסטאַלירבאַר). אָדער עפֿנט
  `android/` אין Android Studio. **נאָך נישט געבויט און נישט געלאָפֿן** (דער SDK קען נישט אַראָפּגעלאָדן ווערן אין מײַן סאַנדבאָקס).
  דער מאָדעל־סערווער מוז זײַן דערגרייכלעך פֿון טעלעפֿאָן (Ollama / Jan אויף אײַער PC, דער זעלבער Wi-Fi) מיט אײַנגעשלאָסענעם CORS.

## קאָנטראָלן וואָס קיין אַנדער געצייג גיט נישט (און זייערע גרענעצן)

- **`audit`** לייענט אײַער פּראָיעקט, געפֿינט יעדן pandoc־סטײל `[@key, p. 3]`, זוכט אויס *יענע זײַט* פֿון *יענעם קוואַל* און מעלדט זעצער וואָס די
  זײַט דעקט נישט אונטער (`unsupported`, `weak`), אַ מסתּמא־בעסערע זײַט (`wrong-page`), שליסלען וואָס שטימען מיט קיין דאָקומענט, זײַטן הינטער דער לענג פֿונעם דאָקומענט,
  לאַנגע טענות אָן ציטאַט, און ציטירן־צייכנס וואָס זייער טעקסט איז נישט וואָרט־בײַ־וואָרט אין דעם קוואַל. עס איז אַ טעסט פֿון איבערדעק פֿון טערמינען: אַ פּאַראַפֿראַזע וואָס
  נוצט אַנדערע ווערטער וועט באַקומען אַ נידעריקן סקאָר, און אַ זאַץ וואָס חזרט איבער די ריכטיקע ווערטער מיט אַ פֿאַלשער באַטײַט וועט באַקומען אַ הויכן. עס זאָגט אײַך וווּ צו עפֿענען דאָס בוך.
- **`audit --semantic`** (v0.3) פֿרעגט אײַער לאָקאַלן מאָדעל, פֿאַר יעדן ציטירטן זאַץ, צי דער אָפּשניט זאָגט דאָס זעלבע (SUPPORTS / PARTIAL / CONTRADICTS / UNRELATED).
  עס קען ראַטעווען אַ ריכטיקע פּאַראַפֿראַזע און כאַפּן אַן אָפּלייקענונג וואָס די איבערדעק פֿון ווערטער נעמט אָן; יעדער אורטייל וואָס עס ענדערט ווערט אָנגעצייכנט `[model]` אין דער הערה.
  עס איז נאָר אַזוי גוט ווי דער מאָדעל וואָס איר לאָזט לויפֿן, און עס איז דאָ געטעסט געוואָרן נאָר קעגן אַ סקריפּטירטן פֿאַרטרעטער (זעט REVIEW.md).
- **`refs`** איז פֿירן חשבונות: ציטירטע שליסלען וואָס עקזיסטירן נישט נישט אין `.bib` און נישט אין דער ביבליאָטעק, `.bib`־אײַנטראָגן און אינדעקסירטע דאָקומענטן וואָס אײַער טעקסט ציטירט קיין מאָל נישט.
  `refs --online`, `lit` און `oai` (OAI-PMH־שניט פֿונעם ריפּאָזיטאָריע־URL וואָס איר גיט) זענען די **איינציקע קאָמאַנדעס** וואָס קאָנטאַקטירן דעם אינטערנעץ (OpenAlex, Crossref; `TEZAUR_MAILTO` פֿאַר זייער polite pool;
  `TEZAUR_OPENALEX` / `TEZAUR_CROSSREF` צו ווײַזן אויף אַ שפּיגל). זיי לויפֿן קיין מאָל נישט שטילשווײַגנדיק און דרוקן אויס אַ מעלדונג איידער זיי שיקן עפּעס.
- **טאַבעלן און גלײַכונגען אין PDF** (v0.4): `ingest` האַלט אַ טאַבעלע צוזאַמען ווי איין Markdown־אָפּשניט (די אונטערשריפֿט פֿריִער, די קאָפּ־שורה ווערט איבערגעחזרט אויב מען מוז צעטיילן) און שרײַבט
  אויסגעשטעלטע גלײַכונגען ווי `[equation] $$ LaTeX $$ (eq. N)`; `tezaur tables FILE [--csv|--json|-o DIR]` און `tezaur equations FILE` עקספּאָרטירן זיי. צוויי־קאָלאָנען־זײַטן ווערן געלייענט קאָלאָנע בײַ קאָלאָנע.
  עס איז אַ **היוריסטיק איבער דער טעקסט־שיכטע פֿון poppler** (דאַרף `pdftotext`; אָן אים פֿאַלט ingest צוריק אויף פּשוטן טעקסט): קאָלאָנען ווערן צוריקגעשטעלט פֿון ליקן פֿון 2+ שפּאַציעס, דעריבער ווערן זייער ענגע טאַבעלן,
  צונויפֿגעגאָסענע/מערערשורהדיקע צעלן, טאַבעלן וואָס זענען בילדער, געשטאַפּלטע ברוכצאָלן, מאַטריצן און אונטער־/אויבער־אינדעקסן (פֿלאַכגעמאַכט: `pi ti`) נישט צוריקגעשטעלט. עס פֿאַרבײַט נישט קיין OCR־מאָדעל ווי Nougat אָדער MinerU.
- **`eval`** פֿאַרוואַנדלט „די זוך זעט אויס גוט“ אין צאָלן אויף אײַערע אייגענע פֿראַגעס.
- דער זוך־אינדעקס האַלט אַ BM25־קעש לעבן דער אינדעקס־טעקע (`<index>.bm25`, בויט זיך אויטאָמאַטיש נאָך אַ מאָל ווען די ביבליאָטעק ענדערט זיך): אַ CLI־זוך איבער 6 M ווערטער איז אַראָפּ פֿון ~4.5 s אויף ~0.2 s (נאָך אַ מאָל געמאָסטן 2026-10-30 אויף 6 M סינטעטישע ווערטער, אין דעם דאָזיקן סאַנדבאָקס; די ערשטע זוך נאָך אַן ingest באַצאָלט דעם ~4.5 s בוי פֿונעם קעש).
- **`coverage`** און **`novelty`** פֿאַרגלײַכן אַן אָפּריס אָדער אַ נײַעם טעקסט מיט וואָס אײַער ביבליאָטעק האַלט טאַקע.
- **קוויטלעך** (`ask --receipt`): SHA-256 איבער דער פֿראַגע, דעם מאָדעל, דעם ענטפֿער און יעדן אָפּשניט; `receipt` פֿאַרשריבט שפּעטער עס און אַז יענע אָפּשניטן עקסיסטירן נאָך אומגעביטן
  אין דעם אינדעקס. מיט `TEZAUR_RECEIPT_KEY` אײַנגעשטעלט טראָגן זיי אויך אַ HMAC. דאָס איז אַ באַווײַז פֿון אײַנמישונג, נישט קיין אונטערשריפֿט פֿון אידענטיטעט, און נישט קיין באַווײַז אַז אַן ענטפֿער איז אמת.
  `declare` פֿאַרוואַנדלט קוויטלעך אין אַ פּשוטער דערקלערונג פֿון נוצן פֿון AI (רומעניש אָדער ענגליש) מיט אַ שורה וואָס איר מוזט אַלײן באַשטעטיקן.
- **נאָטיצבײַכער**: `%load_ext tezaur_client.magics` אין Jupyter גיט `%tezaur_ask`, `%%tezaur_audit`, `%%tezaur_coverage`; `python -m tezaur_client.notebook thesis.ipynb` פֿאַרשריבט דעם פּראָזע פֿון אַ נאָטיצבוך.

זעט [COMPETITION.md](COMPETITION.md) ווי עס פֿאַרגלײַכט זיך מיט הײַנטיקע געצייג, און [REVIEW.md](REVIEW.md) פֿאַר אַ געמאָסטן, נישט־שמייכלדיקן אָפּשאַצונג פֿון וואָס איז און וואָס איז נישט באַוויזן (גענויקייט־צאָלן פֿון audit, סקאַלע, זיכערהייט־געפֿינענישן).

## ערלעכע גרענעצן

- **נישט קיין דיסערטאַציע־שרײַבער.** עס שרײַבט פּראָיעקטן פֿון אײַערע קוועלן; דאָס טענה, די סטרוקטור און די פֿאַרשריבונג געהערן צו אײַך.
- דער ציטאַט־קאָנטראָל איז מעכאַניש: ער כאַפּט נישט־עקסיסטירנדיקע אָפּשניט־נומערן און אומציטירטע לאַנגע אָפּזאַצן,
  אָבער ער קען נישט זאָגן צי אַ ציטירטער אָפּשניט שטיצט טאַקע אַ זאַץ. **עפֿנט די זײַט.**
- `summarize` טראָגט זײַט־רעפֿערענצן דורך עטלעכע רופֿן פֿונעם מאָדעל; TEZAUR פֿאַרשריבט אַז זיי עקסיסטירן אין דעם דאָקומענט,
  נישט אַז יעדע איז צוגעבונדן צום ריכטיקן זאַץ. קאָנטראָלירט שטיקווײַז.
- `gaps` זעט נאָר די אָפּגעזוכטע אָפּשניטן: עס מעלדט וואָס יענע אָפּשניטן לאָזן אָפֿן, נישט אַלץ וואָס פֿעלט.
- קליינע מאָדעלן פּאַראַפֿראַזירן לאָקער. גרעסערע מאָדעלן (און סלאָוערע לויפֿונגען) זענען שפּירעוודיק מער געטרײַ.
- געסקאַנירטע PDFs דאַרפֿן פֿריִער OCR (למשל `ocrmypdf`); זיי ווערן געמאָלדן ווי „no text layer“.
- EPUB/DOCX האָבן נישט קיין זײַט־נומערן, דעריבער טראָגן זייערע ציטאַטן קיין זײַט נישט. EPUB־קאַפּיטלען ווערן געלייענט אין דעם בוך׳ס אייגענער סדרה (spine).
- שטיקלעך (chunks) זענען פֿענצטערס פֿון ~200 ווערטער (40 איבערדעק) געשניטן בײַ די עקן פֿון זעצער, נישט באַוווּסט פֿון קאַפּיטלען. טאַבעלן און גלײַכונגען אין PDFs ווערן צוריקגעשטעלט נאָר היוריסטיש (זעט אויבן).
- די קוואַליטעט פֿון אָפּזוכן איז דער פּלאַפֿאָנד: אויב `search` ברענגט נישט אַרויף דעם ריכטיקן אָפּשניט, קען `ask` אים נישט נוצן.

- **Flashcards** האַלטן אַ קאַרטל נאָר אויב איר ענטפֿער ציטירט אַן אָפּשניט וואָס עקסיסטירט; די איבעריקע ווערן אַוועקגעוואָרפֿן און געציילט.
  די `.tsv` האָט קאָפּ־שורות `#separator:tab` / `#html:false` און צוויי קאָלאָנען (פֿאָרנט, הינטן + קוואַל); איך האָב נישט געקענט
  טעסטן דעם אַרײַנבראַנג אין Anki אַלײן.
- **סאָרטן פּראָיעקטן (draft kinds)** ענדערן די שרײַב־אינסטרוקציע, נישט די כּללים: יעדער סאָרט ציטירט נאָך אַלץ אָפּשניטן, און `introduction`
  לאָזט אײַערע אייגענע צילן ווי אַ פּלאַץ־האַלטער `[AUTHOR: …]` אַנשטאָט זיי אויסצוטראַכטן.

## פֿון וואַנען די אידעען זענען געקומען

איבערגעקוקט: AnythingLLM, GPT4All LocalDocs, Kotaemon, Khoj, NotebookLM, PrivateGPT, העלפֿער באַזירט אויף Zotero, און די
(איצט פֿאַרלאָזטע) Linux־דיסטריבוציע פֿאַר סטודענטן UberStudent. פֿון UberStudent: אַ מעניו אָרגאַניזירט לויט אַקאַדעמישער פֿעיִקייט
(לייענען / פֿאָרשן / שרײַבן / לערנען — די אָרדענונג פֿון `/help`), לערן־הילף געבויט אַרום Anki, שאַבלאָנען פֿאַר אַקאַדעמישע אַרבעט
(`draft --kind`), און אַ גיד פֿאַרן ערשטן לויפֿן (`doctor`, דער „next step“־רמז). UberStudent האָט אויך געלאָפֿן לעבעדיק פֿון אַ USB־שטעקן,
פֿאַר וואָס די טראָגבאַרע אָרדענונג איז דאָ.

## CI

- `.github/workflows/ci.yml` — בײַ יעדן push/PR: בויען, `cargo test`, בויען אַלע צוגאַבן און לויפֿן די גאַנצע אינטעגראַציע־סוויטע (`variants/tests/run-all.sh`, מיט אינסטאַלירטע poppler און pdflatex כּדי די PDF־טעסטן זאָלן לויפֿן); בויט און טעסט אויך אויף Windows און macOS.
- `.github/workflows/release.yml` — מיט דער האַנט אָדער אויף אַ צעטל `v*`: CLI (3 אָפּערירן־סיסטעמען), .deb, .rpm, Electron, Tauri, Windows־אינסטאַלירער, פֿאַרברייטערונגען, Obsidian/VS Code/Office, Capacitor APK, און יעדער צוגאַב/אינטעגראַציע (`variants/build-plugins.sh`); אויף אַ צעטל פֿאַרבינדט אַן ענדגילטיקע אַרבעט אַלע אַרטיפֿאַקטן און אַ `SHA256SUMS.txt` צו דער GitHub־ווערסיע.
- `portable.yml`, `android.yml`, `docker.yml`, `pages.yml` — Windows PortableApps־פּאַפּקע, Android, Docker־בילד, PWA אויף GitHub Pages.

**קיינע פֿון די אַרבעט־לויפֿן זענען נאָך נישט געלאָפֿן אויף GitHub** (נאָר זייערע טריט זענען געפּרוּווט געוואָרן לאָקאַל אויף Linux); דערוואַרט אַז איר וועט דאַרפֿן פֿאַרריכטן אַ וועג אָדער אַ פֿעלנדיקן פּאַקעט בײַם ערשטן לויפֿן, ספּעציעל פֿאַר Windows, macOS, Electron, Tauri, iOS און Android.

## בכּיוון נישט געבויט

- **אָפּשפּייכערן ענטפֿערס פֿונעם מאָדעל צוריק אין דער ביבליאָטעק ווי קוועלן**: דער קומענדיקער ענטפֿער קען דעמאָלט ציטירן דעם מאָדעלס אייגענעם פֿריִערדיקן
  טעקסט ווי עס װאָלט געווען באַווײַז. שפּייכערט פּראָיעקטן מיט `-o`, און לייענט זיי אײַן נאָר אויב איר נעמט עס אָן.
- **וואָלקן־סערוויסן פֿאַר אײַנבעטונגען / איבערסאָרטירן**: קעגן דעם ציל פֿון אַ לאָקאַלן געצייג. אַן לאָקאַלער רערענקער (reranker) איז אַ מעגלעכע
  צוקונפֿטיקע צוגאַב.

## טעסטן

`cargo test` (61 טעסטן, אַרײַנגערעכנט SHA-256/HMAC־וועקטאָרן און די לאָגיק פֿון audit/קוויטלעך) און `variants/tests/run-all.sh` — טאָקענייזער/דיאַקריטיקס, BM25, צונויפֿגיסן פֿון ראַנגען, דאָקומענט־פֿילטער, צעטיילן אין שטיקלעך, לייענען DOCX/EPUB, פּאַרסן
און צוּפּאַסן BibTeX, פּאַרסן ציטאַטן און איבערשרײַבן זײַטן, פּאַרסן REPL, טראָגבאַרע אָרדענונג, און דער מאָדעל־קליענט
פֿאַר ביידע פּראָטאָקאָלן (Ollama NDJSON, OpenAI SSE) קעגן פֿאַלשע סערווערס אין דעם זעלבן פּראָצעס.

## ליצענץ

MIT © 2026 Alexio (https://trom.tf) — זעט [LICENSE](LICENSE).

## בענטשמאַרק פֿון ציטאַט־audit און רעפֿערענץ־קאָנטראָל

`python3 variants/tests/audit_bench.py target/release/tezaur --check` מעסט דעם מעכאַנישן `audit` אויף 24 אויסגעטראַכטע אָפּשניטן x 7 סאָרטן טענות = 168 קאָנטראָלן (וואָרט־בײַ־וואָרט, פּאַראַפֿראַזע, צאָל אָנגעשריבן אויף אַן אַנדער אופֿן, געביטענע צאָל אָדער וואָרט, אָפּלייקענונג, פֿאַלשער קוואַל, אומפֿאַרבונדן). עס איז **סינטעטיש און געבויט פֿון שאַבלאָנען**: עס ווײַזט וואָס דער לעקסיקאַלישער קאָנטראָל קען און קען נישט זען, נישט די גענויקייט אויף ווירקלעכע דיסערטאַציעס. לעצטע לויפֿונג:

| סאָרט טענה | דערוואַרט | ריכטיק | פּראָצענט |
|---|---|---|---|
| verbatim | זאָל אָנגענומען ווערן | 24/24 | 100 % |
| paraphrase | געשיקט צו אַ מענטשן (נישט באַנאָטעט) | 24/24 | 100 % |
| figure-form | זאָל אָנגענומען ווערן | 22/24 | 92 % |
| figure-swap | זאָל אָנגעצייכנט ווערן | 19/19 | 100 % |
| negation | זאָל אָנגעצייכנט ווערן | 1/24 | 4 % |
| wrong-source | זאָל אָנגעצייכנט ווערן | 24/24 | 100 % |
| unrelated | זאָל אָנגעצייכנט ווערן | 24/24 | 100 % |
| word-swap | זאָל אָנגעצייכנט ווערן | 2/5 | 40 % |

אין גאַנצן: ריקאָל פֿון אָנצייכענען ווען עס האָט געדאַרפֿט 73 % (70/96); פּרעציזיע 97 % (70/72); פֿאַלשע אַלאַרמס אויף ריכטיקע טענות 2/48.

ווי אַזוי צו לייענען עס: פֿאַלשע קוועלן, אומפֿאַרבונדענע זעצער און געביטענע צאָלן ווערן געכאַפּט; אָפּלייקענונגען און איינצלנע פֿאַרביטענע ווערטער **נישט** (נוצט `audit --semantic` מיט אַ לאָקאַלן מאָדעל, וועמענס קוואַליטעט מיט אַ ווירקלעכן מאָדעל איז נישט געטעסט); פּאַראַפֿראַזעס ווערן לויט פּלאַן געשיקט צו אַ מענטשן.

`tezaur audit draft.md --online [--fail]` פֿאַרשריבט דערצו אַז יעדע ציטירטע רעפֿערענץ עקסיסטירט און איז נישט צוריקגעצויגן (OpenAlex/Crossref). עס איז פֿרײַוויליק, דרוקט אויף stderr וואָס עס שיקט, און שיקט נאָר דעם DOI/טיטל פֿון ציטירטע `.bib`־אײַנטראָגן. געטעסט קעגן פֿאַלשע סערוויסן; די ווירקלעכע סערוויסן זענען נישט געווען דערגרייכלעך פֿונעם אַנטוויקלונג־סאַנדבאָקס.

## נוצן פֿון נעץ און אויסערלעכע געצייג

pdf.js 3.11.174 (Apache-2.0) איז לאָקאַל אײַנגעשלאָסן אין דער PWA (`pwa/vendor/pdfjs`, געקעשט דורך איר service worker), אין דער בלעטערער־פֿאַרברייטערונג (`variants/build-extension.sh` קאָפּירט עס און `build-web.py --local-pdfjs` ווײַזט דעם בלאַט אויף עס) און אין דער YunoHost־ווערסיע; דאָס איין־טעקע־`tezaur.html`, און די אַנדערע אײַנוויקלונגען געבויט מיט `build-web.py`, לאָדן עס פֿון jsDelivr מיט אַ Subresource Integrity־האַש (דער PDF־worker ווערט נישט פֿאַרשריבן אויף אומבאַשעדיקטקייט). transformers.js (jsDelivr, דינאַמישער אימפּאָרט, קיין SRI איז נישט מעגלעך) און דער Whisper tiny־מאָדעל (Hugging Face) ווערן נאָך אַלץ אַראָפּגעלאָדן פֿונעם אינטערנעץ; באָטן שיקן ווײַטער מעלדונגען דורך דריטע־צדדים־סערוויסן. „לאָקאַל“ באַציט זיך דעריבער אויף אײַערע דאָקומענטן און דעם אָפּזוך־אינדעקס, נישט אויף יעדע ווערסיע יעדן מאָמענט. PDF־ און OCR־פֿעיִקייטן דאַרפֿן אינסטאַלירטע `pdftotext`, `pdftoppm` און `tesseract`. די רעקאָמענדירטע מאָדעלן (`llama3.1:8b`, `bge-m3`) זענען נישט אײַנגעשלאָסן און טראָגן זייערע אייגענע ליצענצן (Llama 3.1 האָט אַן אייגענע קהילה־ליצענץ מיט באַגרענעצונגען אויפֿן נוצן). אָפּשטאַמונג: `docs/clean-room/PROVENANCE.md`.

## שטיצע

Trade-free: אָן אָפּשפּירן, אָן רעקלאַמעס. אויב עס איז אײַך נוציק, קענט איר שטיצן דעם מחבר: https://buymeacoffee.com/echo.of.the.strings

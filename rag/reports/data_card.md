# Data card: ParlaMint-TR 5.0 for Kürsü research (RAG)

Source: ParlaMint-TR 5.0, http://hdl.handle.net/11356/2004, **CC BY 4.0**. Real names are kept (public parliamentary record, needed for citations). Not anonymised.

## Format (verified on all 1,335 sittings by `scripts/00_check_data.py`)

- `.txt`: one row per paragraph, `ID<TAB>text`. No empty lines, no tabs inside text.
- `-meta-en.tsv` and `-meta.tsv`: same 24 columns, same row count and same ID order as the `.txt`. Join on `ID`, which can also be done by position.
- ID = `tbmm-<date>sit<NN>spe<NNNN>par<NNNN>`. A speech is (`Text_ID`, `sit`, `spe`). Paragraph numbers are not contiguous within a file, and rows of one speech are interleaved with other speeches (290,673 returns), so group by key.
- `Sitting` and `Agenda` are always `-`.
- Columns that differ between `-meta.tsv` (Turkish) and `-meta-en.tsv`: `Title, Body, Lang, Speaker_role, Topic` (all rows), `Speaker_party_name, Party_orientation` (all rows with a party), `Subcorpus` (most rows). Take the display names (`Speaker_party_name`, `Topic`) from `-meta.tsv`. Everything else, including `Speaker_name` and `Party_status`, is the same in both files.
- `Speaker_name` is `Surname, Given names`. For display, convert to `Given names Surname`.
- `Speaker_party` can hold several values joined by `;` (`BDP;DBP`, 189 rows).

## Values (all rows)

- `Speaker_role`: Regular 486,197 · Chairperson 194,642 · Guest 213
- `Party_status`: Opposition 371,821 · Coalition 286,045 · `-` 23,186
- `Coalition` is **AKP only** (all years). **MHP is `Opposition` until 2017 and `-` from 2018** (Cumhur İttifakı, not formally in government).
- `Topic` (CAP, English): Other 432,663 · Law and Crime 39,525 · Mix 39,494 · Civil Rights 36,493 · Macroeconomics 19,859 · … · Foreign Trade 1,178
- Date range: **2011-06-28 to 2022-11-17**

## Cleaning facts carried over from the fine-tune experiment (`finetune/reports/01_findings.md`)

- `[[...]]` holds 65,479 non-speech notes: signatories' provinces (`[[İstanbul]]`), table headings (`[[Devam]]`, `[[TL]]`), vote separators (`[[x]]`) and microphone, applause and roll-call notes. All are removed.
- Parenthesised notes such as `(CHP sıralarından alkışlar)` are stage directions, not speech, and are removed too.

## Step 1: processed data (`scripts/01_ingest.py`, full tables in `reports/01_ingest.md`)

- `speeches.parquet`: **256,320** speeches that are not by the chair (256,144 Regular, 176 Guest), 37.6 M words after cleaning. No speech mixes speakers, parties or statuses across its rows, and none ends up empty.
- Text is cleaned (`[[...]]` and stage notes removed, NFC, whitespace and quotes normalised) but **not anonymised and not otherwise edited** (salutations are kept), so quotes can be checked against it word for word.
- `para_ids` keeps the original paragraph IDs in reading order for citations.
- `topic` is the CAP topic with the most words in the speech, ignoring `Other`/`Mix` unless nothing else is present. 20,504 speeches have more than one specific topic. `topic_tr` comes from `-meta.tsv`, with `Sosyal refah` changed to `Sosyal Refah`.
- **`side`** (Step 0 decision a): `government` = Coalition (AKP), MHP with status `-` (2018+), and ministers; `opposition` = status Opposition (including MHP up to 2017); `other` = the rest (EMEP, Memleket, DBP alone, independents; 969 speeches). `party_status` is kept unchanged next to it.
- **Imbalance:** among speeches of ≥ 80 words, opposition 60.2k vs government 24.0k (about 2.5 : 1). Balanced selection in Step 5 has to take this into account; the raw top-k will lean opposition.
- `votes.parquet`: **44,950** vote outcomes from the chair (35,993 accepted, 8,957 rejected). Detected only as a short sentence (≤ 15 words) that ends with "kabul edilmiştir / kabul edilmemiştir / reddedilmiştir / kabul edildi / reddedildi". A first version also matched "kabul edildiğinde" inside motions the chair read out; this was fixed.
- Word counts: median **13**, p75 119, p90 496, p99 1,515, max 12,367. 59% of speeches are under 30 words (interjections); 84.8k (33%) are ≥ 80 words and hold most of the text.

## Step 2: chunks (`scripts/02_chunk.py`, details in `reports/02_chunk.md`)

- Only Regular speeches of **≥ 30 words** are chunked (decision a). This drops 152,515 interjections, which hold 3.0% of regular-speech words.
- **200,609 chunks** from 103,629 speeches. Word count: p5 53, median 234, p95 296, max 349. 65,359 speeches are one chunk.
- Sentence-aware windows of about 250 words, whole-sentence overlap with a median of 42 words. Every chunk is an exact substring of its cleaned speech.
- Chunks by side: government 56,378 · opposition 143,145 · other 1,086.
- Embedding text = `date · speaker (party) · topic_tr` + newline + chunk text.

# Data provenance and status — 2026-12-14

## Acquired snapshots

- **Tanzil Uthmani 1.1**: https://tanzil.net/download/ (publisher); retrieved through https://github.com/iptvchecker/content-tanzil/blob/main/tanzil-uthmani-1.1.txt. Source Git blob 6ea429ecfe7fc75a5d6717f1b092bb2895617a3a. Computed SHA-256 ac0724796cbbda0f4801470fbbd11d0f3c5802067bae0493466d0128b0c667af matches the mirror's SOURCE.json. Publisher notice retained in the raw file. The mirror reports matching a publisher download on 2026-10-08; this lab did not independently access the publisher bytes.
- **Tanzil metadata 1.0**: https://tanzil.net/docs/quran_metadata (publisher); retrieved through https://github.com/myquranapp/quran-data/blob/master/quran-data.xml. Source Git blob ef53c5df61d52b565e5a952316209971e67bb191. Computed SHA-256 8867c1d88191472adec9db694b3cd9f135b1a2ef580574d32cf888dcb22c5c7a matches the hash reported independently at https://github.com/mohamed-soubhi/quran-graph/blob/main/docs/sources.md (not an independently downloaded copy). XML retains publisher attribution. Both blobs recreated in the destination repository with identical Git blob identifiers.

## Scope

Uthmani 1.1 is the initial reference edition, not the sole or original historical text. The metadata's surah order is a source-specific traditional chronology, not an independently established chronology of individual verses. Text records are unnumbered; association uses chapter counts and offsets. This does not independently validate every verse's content or segmentation. Preserve all publisher marks, spaces, and embedded basmala conventions; do not strip or normalize text in raw files.

## Outstanding layers

- Text: acquire numbered Tanzil export and Simple-Clean from publisher; cross-check verse-by-verse, document basmala and marks. No other qira'at text acquired yet.
- Linguistics: QAC 0.4 (official download requests contact email; no email submitted), MASAQ v6 (DOI above); preserve notices and compare annotation coverage independently.
- History: Corpus Coranicum manuscripts, variant readings, and chronology; use official TEI export, check rights per asset and pin revision. Collect independent chronological reconstructions with uncertainty and citation granularity. No exact verse chronology assumed.
- Exegesis: OpenITI editions of al-Tabari, Ibn Kathir, al-Zamakhshari, al-Qurtubi and other traditions; select edition IDs and record passage mapping, editorial provenance and reuse rights before acquisition. Do not equate commentary with textual facts.
- Reference texts: OpenITI primary release; stratify by genre, date uncertainty, author, transmission, length and language. Classical poems, early prose, hadith, and later Arabic as distinct strata. Avoid Quran quotation leakage, duplicate editions and post-hoc comparator selection. No reference corpus has been acquired.

Do not commit material with unresolved reuse conditions. Source catalog is not evidence of acquisition for pending rows.

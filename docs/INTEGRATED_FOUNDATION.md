# Integrated foundation v0.5.0

The verse foundation index joins all 6,236 stable verse IDs, traditional surah rank, Nöldeke/Palmer surah rank, and QAC word/segment/root/lemma coverage counts. It is a data index, not a hypothesis test. Chronology ranks are chapter-level metadata, not verse-level dates. QAC counts are source-specific and may differ from MASAQ segmentation.

Rebuild from a checkout:
1. python tools/reassemble_archives.py
2. python tools/validate_extended.py
3. python tools/build_foundation_index.py

To retrieve external sources where network access is available:
- python tools/acquire_pinned.py cc-tei tabari bukhari hassan
- MASAQ: obtain official version 6 at its DOI, preserve license, archive bytes and checksums, inspect schema before ingestion.
- To validate the TEI tree, use the upstream RNG and an installed Relax NG validator; record actual failures and separate well-formedness from schema validity.

Pilot corpus: the Hassan ibn Thabit edition is a single transmitted collection, not an adequate control population. Tabari and Bukhari have pinned paths and source headers, but their full texts are not acquired. Corpus Coranicum variant module is archived; two additional pilot files are archived, not complete modules. Full manuscript/other TEI inventory, verse-level mapping, primary publisher byte comparison and MASAQ remain pending. Python commands are documented but have not been run in an actual checkout; the integrated CSV was built and checked through connector-returned source data.

No study registered. Do not use pilot coverage as evidence of uniqueness. Restricted noncommercial data are not licensed by the project itself; observe each source's attribution, noncommercial and share-alike conditions.

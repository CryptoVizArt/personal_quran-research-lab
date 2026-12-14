# Changelog

## 2026-12-14 — v0.6.0
- Independently reread all 17 QAC fragments and recomputed integrated index statistics for every verse: zero mismatches, duplicate segment IDs or fragment blob mismatches.
- Mapped 18,000 pinned Corpus Coranicum variant catalogue items to the 6,236-verse index; 3,492 verses with mapped entries; 10 items without valid references and 8 out-of-index word references. Coverage CSV readback verified. Regex extraction, not XML schema validation.
- Full pinned Bukhari source read through connector, blob identifier matched; not archived. Full Tabari fetch exceeded connector size limit. Local Git checkout blocked by DNS; MASAQ and remaining sources pending.

## 2026-12-14 — v0.5.0
- Joined all 6,236 verse IDs to both chapter chronology schemes and QAC coverage counts; readback checked all totals.
- Archived a concordance sample, intertext categories and one early Arabic poetry edition; source blob identities verified.
- Pinned external source revisions for full TEI, Tabari and Bukhari, and verified official MASAQ v6 metadata. Full bytes of these pending sources not acquired.
- Added repeatable integration and external acquisition utilities and static data status dashboard. Local script execution, schema and publisher verification remain open.

## 2026-12-14 — v0.4.0
- Resolved QAC upload blocker with 17 transport fragments; read back and compared complete reconstruction to upstream exactly.
- Archived Corpus Coranicum variant module (allvariants, reader, sources), 29 fragments. Read back and verified every fragment against the corresponding source content.
- Added offline reconstruction with Git blob SHA-1 verification and XML well-formedness check. Python execution on checkout and TEI schema validation remain pending.

## 2026-12-14 — v0.3.0
- Added verbatim numbered Tanzil Simple Clean 1.0.2; all 6,236 ordered verse IDs match the existing index.
- Added 114-surah Nöldeke chronology as reported by Palmer (1880).
- Retrieved QAC morphology and validated 128,219 unique segment IDs, 77,429 word IDs and 6,236 verse IDs; file upload failed, external download helper provided.
- Recorded MASAQ, Corpus Coranicum, OpenITI and early poetry sources, restrictions, acquisition gaps, and extended validation utility. Scripts not executed in local checkout.

## 2026-12-14 — v0.2.0
- Acquired first mirrored Tanzil Uthmani 1.1 and structural metadata 1.0 snapshots.
- Verified SHA-256, 114 chapters, 6,236 text records, metadata totals and offsets; recorded provenance, limitations and pending layers.
- Added reproducible Python validation and optional verse indexing utility (not yet run in a local checkout).
- No research hypothesis registered or tested.

## 2026-12-14 — v0.1.0
- Initialized GitHub repository with shared data architecture, research standards, study registry and reusable study template.
- Added study creation utility.

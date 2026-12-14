# Data foundation v0.2.0

Run from the repository root:

    python tools/validate_foundation.py
    python tools/validate_foundation.py --write-index

The first command validates pinned source bytes and structural counts. The second additionally creates an index linking stable verse IDs to 1-based raw text record positions (comments and blank lines excluded). It does not modify the Quran text. Traditional chapter chronology is a source metadata field, not a date or verse-level rank. Use source and edition IDs for future joins.

## Acceptance criteria before declaring the foundation complete
1. Obtain primary publisher snapshots, compare exact hashes and verse identifiers against the initial mirrored edition.
2. Add a second text edition and independent annotation resources with documented licenses and versions.
3. Verify coverage and explicitly report unmatched identifiers, segmentation, and Basmala conventions.
4. Add historical and exegetical layers as source-attributed claims with uncertainty, and comparison corpus with edition-level provenance and genre/time strata.
5. Run repeatable tests and report limitations. Never mark candidate sources as acquired.

The initial checks were run through the GitHub connector, not by executing the Python script on a checked-out repository. This release does not contain a scientific study.

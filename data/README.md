# Shared data

`raw/` holds immutable source snapshots where redistribution is permitted. `processed/` holds versioned derivatives. `metadata/` holds source and transformation manifests. `reference_corpora/` holds comparison corpus metadata and permitted files. `external/` holds local non-redistributable data (ignored by Git).

Every dataset must have a stable dataset identifier, source, version, acquisition date, checksum, license status and transformation history. Never treat different text editions as interchangeable. Chronological data, if acquired, are shared metadata with their own source and uncertainty fields; their interpretation belongs in a study.

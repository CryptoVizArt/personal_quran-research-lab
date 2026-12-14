# Quran Research Lab

An independent, reproducible research infrastructure for studying the Quran as a textual, historical and linguistic corpus. The lab does not assume or seek a predetermined theological conclusion. Individual studies may investigate any testable question.

## Architecture
- `data/`: shared source snapshots, normalized data, metadata and comparison corpora.
- `literature/`: shared bibliographic and source registry.
- `shared/`: reusable code, schemas and tests.
- `studies/`: independent studies, each with its own question, protocol, inputs, code, outputs and limitations.
- `registry/`: study inventory and dependency tracking.
- `dashboard/`: optional future presentation layer; not an evidence source.
- `docs/`: governance, research standards and roadmap.
- `tools/`: project utilities.

## Workflow
1. Register sources and their licenses before acquisition.
2. Preserve raw inputs and checksums; normalize only in derived files.
3. Create a study using `python tools/new_study.py H001 example-slug "Study title"`.
4. Specify the research question and protocol before confirmatory testing; label exploratory findings separately.
5. Run quality checks, document methods and archive results, including null findings.

Status: v0.4.0, extended data foundation (partial). Two Tanzil editions, two source-specific chapter chronologies, complete QAC morphology and Corpus Coranicum's variant module are committed. Transport fragments were read back and compared exactly with upstream files. MASAQ, remaining TEI modules, exegesis and comparison corpora are pending. No studies registered or hypotheses tested.

See [Data Foundation](docs/DATA_FOUNDATION.md), [Provenance](data/metadata/PROVENANCE.md) and [Source Catalog](data/metadata/source_catalog.csv).

See [extended status](data/metadata/foundation_status.json) and [acquisition register](data/metadata/acquisition_plan.md).

Reconstruct the archived datasets offline with `python tools/reassemble_archives.py`, then run `python tools/validate_extended.py`.

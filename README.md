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

Status: v0.5.0, extended data foundation (partial). Integrated verse-level index, two chronology schemes, complete QAC and Corpus Coranicum variants are available. Additional historical and poetry pilot files are archived. MASAQ, remaining TEI modules, full exegesis and a representative comparison corpus remain pending. No studies registered or hypotheses tested.

See [Data Foundation](docs/DATA_FOUNDATION.md), [Provenance](data/metadata/PROVENANCE.md) and [Source Catalog](data/metadata/source_catalog.csv).

See [extended status](data/metadata/foundation_status.json) and [acquisition register](data/metadata/acquisition_plan.md).

Reconstruct the archived datasets offline with `python tools/reassemble_archives.py`, then run `python tools/validate_extended.py`.

See [integrated foundation](docs/INTEGRATED_FOUNDATION.md), [pinned external sources](data/metadata/pinned_external_sources.json), and [dashboard HTML](dashboard/index.html).

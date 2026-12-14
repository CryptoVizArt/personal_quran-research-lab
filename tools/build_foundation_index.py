"""Join source-specific chapter chronology and QAC counts at verse level."""
import csv
import re
from collections import defaultdict
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def load(rel):
    with (ROOT / rel).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))
def build():
    verses = load("data/processed/verse_index.csv")
    chronology = {r["surah"]:r for r in load("data/processed/chronology/noldeke_palmer_1880.csv")}
    qac = ROOT / "data/external/quranic-corpus-morphology-0.4.txt"
    stats = defaultdict(lambda: [set(), 0, 0, 0])
    seen = set()
    for line in qac.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\((\d+):(\d+):(\d+):(\d+)\)\t([^\t]*)\t([^\t]*)\t(.*)$", line)
        if not m:
            continue
        a,b,c,d,_,_,features = m.groups()
        key = (a,b,c,d)
        if key in seen:
            raise ValueError(f"Duplicate segment {key}")
        seen.add(key)
        counts = stats[f"{a}:{b}"]
        counts[0].add(c)
        counts[1] += 1
        counts[2] += "ROOT:" in features
        counts[3] += "LEM:" in features
    if len(verses) != 6236 or len(chronology) != 114 or len(seen) != 128219 or set(stats) != {v["verse_id"] for v in verses}:
        raise ValueError("Unexpected coverage")
    if sum(len(v[0]) for v in stats.values()) != 77429:
        raise ValueError("Unexpected word count")
    rows = []
    for v in verses:
        c = chronology[v["surah"]]
        s = stats[v["verse_id"]]
        rows.append(dict(v, noldeke_palmer_surah_rank=c["rank"], noldeke_palmer_period=c["period"], qac_word_ids=len(s[0]), qac_segment_count=s[1], qac_root_annotated_segments=s[2], qac_lemma_annotated_segments=s[3]))
    return rows
if __name__ == "__main__":
    rows = build()
    out = ROOT / "data/processed/verse_foundation_index.csv"
    with out.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"Wrote {len(rows)} records to {out}")

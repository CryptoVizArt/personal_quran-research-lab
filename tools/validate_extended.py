"""Verify numbered text and optional QAC verse-level coverage."""
import csv
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main():
    subprocess.run([sys.executable, str(ROOT / "tools/validate_foundation.py")], check=True)
    with (ROOT / "data/processed/verse_index.csv").open(encoding="utf-8", newline="") as f:
        ids = [r["verse_id"] for r in csv.DictReader(f)]
    text = (ROOT / "data/raw/tanzil/tanzil-simple-clean-1.0.2-numbered.txt").read_text(encoding="utf-8")
    numbered = [":".join(x.split("|", 2)[:2]) for x in text.splitlines() if re.match(r"^\d+\|\d+\|", x)]
    if numbered != ids:
        raise ValueError("Numbered text/index mismatch")
    with (ROOT / "data/processed/chronology/noldeke_palmer_1880.csv").open(encoding="utf-8") as f:
        chron = list(csv.DictReader(f))
    if sorted(int(x["surah"]) for x in chron) != list(range(1,115)) or sorted(int(x["rank"]) for x in chron) != list(range(1,115)):
        raise ValueError("Chronology is not a 114-surah permutation")
    report = {"numbered_text_ids": len(numbered), "historical_ranks": len(chron), "qac": "not present"}
    qac = ROOT / "data/external/quranic-corpus-morphology-0.4.txt"
    if qac.exists():
        segments = []
        for line in qac.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^\((\d+):(\d+):(\d+):(\d+)\)\t", line)
            if m:
                segments.append(m.groups())
        verses = {":".join(x[:2]) for x in segments}
        if len(segments) != len(set(segments)) or verses != set(ids):
            raise ValueError("QAC duplicate or unmatched verse IDs")
        report["qac"] = {"segments":len(segments), "words":len({x[:3] for x in segments}), "verses":len(verses)}
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()

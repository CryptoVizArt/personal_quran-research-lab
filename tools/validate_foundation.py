"""Validate initial source snapshots; optionally write a structural verse index."""
import argparse
import csv
import hashlib
import json
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/tanzil"
EXPECTED = {
    "tanzil-uthmani-1.1.txt": "ac0724796cbbda0f4801470fbbd11d0f3c5802067bae0493466d0128b0c667af",
    "quran-data.xml": "8867c1d88191472adec9db694b3cd9f135b1a2ef580574d32cf888dcb22c5c7a",
}

def require(condition, reason):
    if not condition:
        raise ValueError(reason)

def validate():
    raw = {name: (RAW / name).read_bytes() for name in EXPECTED}
    hashes = {name: hashlib.sha256(data).hexdigest() for name, data in raw.items()}
    require(hashes == EXPECTED, "Raw snapshot checksum mismatch")
    text = raw["tanzil-uthmani-1.1.txt"].decode("utf-8")
    require("Tanzil Project" in text, "Missing source notice")
    verses = [line for line in text.splitlines() if line.strip() and not line.startswith("#")]
    require(len(verses) == 6236, "Unexpected number of text records")
    surahs = ET.fromstring(raw["quran-data.xml"]).findall("./suras/sura")
    require(len(surahs) == 114, "Unexpected number of chapters")
    require(sorted(int(s.get("order")) for s in surahs) == list(range(1, 115)),
            "Chronology ranks must be a permutation")
    offset = 0
    index = []
    for number, s in enumerate(surahs, 1):
        require(int(s.get("index")) == number, "Chapter index mismatch")
        require(int(s.get("start")) == offset, "Chapter offset mismatch")
        count = int(s.get("ayas"))
        require(count > 0, "Empty chapter")
        for ayah in range(1, count + 1):
            index.append((f"{number}:{ayah}", number, ayah, offset + ayah,
                          int(s.get("order")), s.get("type")))
        offset += count
    require(offset == len(verses), "Text and metadata totals disagree")
    return hashes, index

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--write-index", action="store_true")
    args = p.parse_args()
    hashes, index = validate()
    if args.write_index:
        out = ROOT / "data/processed/verse_index.csv"
        with out.open("w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["verse_id", "surah", "ayah", "text_record_1based",
                             "traditional_surah_rank", "traditional_surah_type"])
            writer.writerows(index)
    print(json.dumps({"status": "pass", "verses": len(index), "surahs": 114,
                      "sha256": hashes, "versewise_independent_check": False}, indent=2))

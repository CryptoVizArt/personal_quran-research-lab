"""Reassemble and verify lossless transport fragments without network access."""
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data/external"

def git_sha(data):
    return hashlib.sha1(f"blob {len(data)}".encode("ascii") + bytes([0]) + data).hexdigest()

def reassemble(manifest_path, destination, records):
    results = []
    destination.mkdir(parents=True, exist_ok=True)
    for record in records:
        parts = []
        for part in record["parts"]:
            p = manifest_path.parent / "parts" / part["path"]
            data = p.read_bytes()
            if git_sha(data) != part["git_blob_sha1"]:
                raise ValueError(f"Fragment hash mismatch: {p}")
            parts.append(data)
        data = b"".join(parts)
        if git_sha(data) != record["original_git_blob_sha1"]:
            raise ValueError(f"Original blob hash mismatch: {record['filename']}")
        path = destination / record["filename"]
        if path.suffix == ".xml":
            ET.fromstring(data)
        if path.exists() and path.read_bytes() != data:
            raise FileExistsError(f"Refusing to overwrite different file: {path}")
        path.write_bytes(data)
        results.append({"file": str(path.relative_to(ROOT)), "bytes":len(data),
                        "sha256":hashlib.sha256(data).hexdigest(),
                        "git_blob_sha1":git_sha(data), "verified":True})
    return results

def main():
    q = ROOT / "data/raw/qac/manifest.json"
    c = ROOT / "data/raw/corpus_coranicum/variants/manifest.json"
    qm = json.loads(q.read_text(encoding="utf-8"))
    cm = json.loads(c.read_text(encoding="utf-8"))
    qrec = dict(qm, filename="quranic-corpus-morphology-0.4.txt")
    crec = [dict(f, filename=Path(f["source_path"]).name) for f in cm["files"]]
    report = reassemble(q, OUTPUT, [qrec])
    report += reassemble(c, OUTPUT / "corpus_coranicum/variants", crec)
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()

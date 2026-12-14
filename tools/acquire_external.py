"""Acquire selected external files into ignored data/external; never overwrite raw data."""
import argparse
import hashlib
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "data/external"
SOURCES = {
    "qac": {
        "url": "https://raw.githubusercontent.com/bnjasim/quranic-corpus/master/quranic-corpus-morphology-0.4.txt",
        "filename": "quranic-corpus-morphology-0.4.txt",
        "git_blob_sha1": "b91cec6e95d5e0306550b4aedacc7380dc71152a",
        "source": "Quranic Arabic Corpus 0.4; GPL and embedded verbatim-only terms",
    },
    "openiti_metadata": {
        "url": "https://zenodo.org/records/18613982/files/OpenITI_metadata_2025-1-9_pri.tsv?download=1",
        "filename": "OpenITI_metadata_2025-1-9_pri.tsv",
        "md5": "b786907514b438a5a27558f521c312a1",
        "source": "OpenITI 2025.1.9; CC BY-NC-SA 4.0",
    },
}

def acquire(key):
    spec = SOURCES[key]
    DEST.mkdir(parents=True, exist_ok=True)
    path = DEST / spec["filename"]
    if path.exists():
        data = path.read_bytes()
    else:
        with urllib.request.urlopen(spec["url"], timeout=120) as resp:
            data = resp.read()
    if "git_blob_sha1" in spec:
        actual = hashlib.sha1(f"blob {len(data)}".encode() + bytes([0]) + data).hexdigest()
        if actual != spec["git_blob_sha1"]:
            raise ValueError(f"{key}: Git blob identity mismatch: {actual}")
    if "md5" in spec and hashlib.md5(data).hexdigest() != spec["md5"]:
        raise ValueError(f"{key}: publisher MD5 mismatch")
    if not path.exists():
        path.write_bytes(data)
    return {"dataset": key, "filename": path.name, "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(), "source": spec["source"]}

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("datasets", nargs="*", choices=list(SOURCES))
    a = p.parse_args()
    results = []
    for key in (a.datasets or SOURCES):
        try:
            results.append(acquire(key))
        except Exception as e:
            results.append({"dataset": key, "status": "failed", "error": str(e)})
    print(json.dumps(results, indent=2))
    raise SystemExit(any(r.get("status") == "failed" for r in results))

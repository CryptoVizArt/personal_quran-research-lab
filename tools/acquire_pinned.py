"""Explicitly download pinned source files into ignored data/external. No automatic publication."""
import argparse
import hashlib
import json
import subprocess
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "data/external"
SOURCES = json.loads((ROOT / "data/metadata/pinned_external_sources.json").read_text(encoding="utf-8"))

def blob_id(data):
    return hashlib.sha1(f"blob {len(data)}".encode() + bytes([0]) + data).hexdigest()

def fetch(spec):
    out = DEST / spec["id"]
    out.mkdir(parents=True, exist_ok=True)
    if spec["kind"] == "manual_publisher":
        return {"status": "manual_download_required", "url": spec["url"]}
    if spec["kind"] == "git_tree":
        checkout = out / "checkout"
        checkout.mkdir(exist_ok=True)
        if not (checkout / ".git").exists():
            subprocess.run(["git", "init", str(checkout)], check=True)
        remote = "https://github.com/" + spec["repository"] + ".git"
        subprocess.run(["git", "-C", str(checkout), "fetch", "--depth=1", remote, spec["commit"]], check=True)
        subprocess.run(["git", "-C", str(checkout), "checkout", "--detach", "FETCH_HEAD"], check=True)
        head = subprocess.check_output(["git", "-C", str(checkout), "rev-parse", "HEAD"], text=True).strip()
        if head != spec["commit"]:
            raise ValueError("Repository revision mismatch")
        paths = sorted(p for p in (checkout / "data").rglob("*.xml") if p.is_file())
        return {"status": "downloaded", "commit": head, "xml_files": len(paths)}
    url = "https://raw.githubusercontent.com/" + spec["repository"] + "/" + spec["commit"] + "/" + spec["path"]
    path = out / Path(spec["path"]).name
    if path.exists():
        data = path.read_bytes()
    else:
        with urllib.request.urlopen(url, timeout=120) as response:
            data = response.read()
    if blob_id(data) != spec["blob"]:
        raise ValueError("Source blob mismatch")
    if not path.exists():
        path.write_bytes(data)
    return {"status": "downloaded", "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("ids", nargs="+", choices=[s["id"] for s in SOURCES])
    args = p.parse_args()
    report = {}
    for spec in SOURCES:
        if spec["id"] not in args.ids:
            continue
        try:
            report[spec["id"]] = fetch(spec)
        except Exception as e:
            report[spec["id"]] = {"status": "failed", "error": str(e)}
    print(json.dumps(report, indent=2))
    raise SystemExit(any(x["status"] != "downloaded" for x in report.values()))

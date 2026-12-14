import argparse
import csv
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
p = argparse.ArgumentParser(description="Create and register an independent study.")
p.add_argument("study_id")
p.add_argument("slug")
p.add_argument("title")
a = p.parse_args()
if not re.fullmatch(r"H[0-9]{3,}", a.study_id) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", a.slug):
    p.error("Use an ID like H001 and a lowercase hyphenated slug.")
registry = ROOT / "registry/studies.csv"
with registry.open(newline="", encoding="utf-8") as f:
    if any(row["study_id"] == a.study_id for row in csv.DictReader(f)):
        p.error("Study ID already registered.")
dest = ROOT / "studies" / f"{a.study_id}_{a.slug}"
shutil.copytree(ROOT / "studies/_template", dest)
readme = dest / "README.md"
readme.write_text(readme.read_text(encoding="utf-8").replace("# Study title", "# " + a.title, 1), encoding="utf-8")
with registry.open("a", newline="", encoding="utf-8") as f:
    csv.writer(f).writerow([a.study_id, a.slug, a.title, "proposed", "0.1"])
print(dest.relative_to(ROOT))

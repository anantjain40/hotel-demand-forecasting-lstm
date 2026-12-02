"""Verify the preserved analytical snapshot."""

import csv
import json
import hashlib
import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output"

manifest_path = OUTPUT / "artifact_manifest.csv"
qa_path = OUTPUT / "final_qa_report.json"


def sha256(path):

    digest = hashlib.sha256()

    with path.open("rb") as f:

        for block in iter(
            lambda: f.read(1024 * 1024), b""
        ):
            digest.update(block)

    return digest.hexdigest()


qa = json.loads(
    qa_path.read_text(encoding="utf-8")
)

if qa["qa_status"] != "PASS":
    sys.exit("FAIL: Final analytical QA did not pass.")

if sha256(manifest_path) != qa["artifact_manifest_sha256"]:
    sys.exit("FAIL: Manifest fingerprint differs.")

with manifest_path.open(
    encoding="utf-8",
    newline=""
) as f:

    records = list(csv.DictReader(f))

if len(records) != qa["manifest_files"]:
    sys.exit("FAIL: Manifest file count differs.")

failures = []

for record in records:

    path = (ROOT / record["relative_path"]).resolve()

    if not path.is_relative_to(ROOT):
        failures.append(record["relative_path"])
        continue

    valid = (
        path.is_file()
        and path.stat().st_size == int(record["bytes"])
        and sha256(path) == record["sha256"]
    )

    if not valid:
        failures.append(record["relative_path"])

print("=" * 65)
print("PROJECT 11 - SAVED ARTIFACT VERIFICATION")
print("=" * 65)

print("Artifacts:", len(records))
print("Passed:", len(records) - len(failures))
print("Failed:", len(failures))

if failures:

    for name in failures:
        print("MISMATCH:", name)

    sys.exit(1)

print("QA STATUS: PASS - SAVED ARTIFACTS VERIFIED")

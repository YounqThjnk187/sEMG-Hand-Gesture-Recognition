"""Reconcile the original LR v2.2 CSV with ordered QA deltas; never modify reviewers."""
import argparse
import csv
import hashlib
from collections import Counter
from pathlib import Path

STAT = "Assistant preliminary"
FIELDS = ("Evidence / rationale", "Locator", "Source URL")
VALID = {"Pending", "Yes", "Partial", "Unclear", "No", "Not applicable"}
EXPECTED = {(f"LR{i:03d}", f"QA{j:02d}") for i in range(1,48) for j in range(1,13)}
def load(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        return reader.fieldnames, list(reader)
def key(row):
    return row["LR ID"], row["Domain"]
def reconcile(original, deltas):
    columns, rows = load(original)
    index = {key(r): r for r in rows}
    if len(rows) != 564 or set(index) != EXPECTED:
        raise ValueError("Unexpected baseline keys or duplicates")
    reviewers = {key(r): tuple(r[c] for c in ("Reviewer A","Reviewer B","Consensus")) for r in rows}
    for delta in deltas:
        _, patch = load(delta)
        seen = set()
        for r in patch:
            k = key(r)
            if k not in index or k in seen:
                raise ValueError(f"{delta}: invalid or duplicate key {k}")
            seen.add(k)
            old, new = r["Expected original assistant preliminary"], r["Proposed assistant preliminary"]
            if index[k][STAT] != old or new not in VALID:
                raise ValueError(f"{delta}: status conflict {k}: {index[k][STAT]} != {old}")
            index[k][STAT] = new
            for c in FIELDS:
                index[k][c] = r[c]
        print(delta.name, dict(Counter(r[STAT] for r in rows)))
    assert reviewers == {key(r): tuple(r[c] for c in ("Reviewer A","Reviewer B","Consensus")) for r in rows}
    return columns, rows
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("original", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--delta-dir", type=Path, default=Path(__file__).resolve().parent)
    args = p.parse_args()
    if args.output.exists() or args.output.resolve() == args.original.resolve():
        p.error("Output must be a new file; preserve the original")
    deltas = [args.delta_dir / n for n in ("QA_DOMAIN_DELTA.csv","QA_DOMAIN_DELTA_02.csv","QA_DOMAIN_DELTA_03.csv","QA_DOMAIN_DELTA_04.csv","QA_DOMAIN_DELTA_05.csv","QA_DOMAIN_DELTA_06.csv","QA_DOMAIN_DELTA_07.csv","QA_DOMAIN_DELTA_08.csv","QA_DOMAIN_DELTA_09.csv","QA_DOMAIN_DELTA_10.csv","QA_DOMAIN_DELTA_11.csv")]
    cols, rows = reconcile(args.original, deltas)
    _, snapshot = load(args.delta_dir / "QA_STATUS_SNAPSHOT_11.csv")
    if len(snapshot)!=564 or {key(r):r["Assistant preliminary after delta chain"] for r in snapshot} != {key(r):r[STAT] for r in rows}:
        raise ValueError("Snapshot mismatch; no output written")
    with args.output.open("x", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    print("Output SHA256:", hashlib.sha256(args.output.read_bytes()).hexdigest())
if __name__ == "__main__":
    main()

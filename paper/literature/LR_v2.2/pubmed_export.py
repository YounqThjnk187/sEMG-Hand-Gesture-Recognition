"""Proposed PubMed export for LR v2.2 §6 search blocks; live execution requires protocol approval."""
import argparse
import csv
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import time
from urllib.parse import urlencode
from urllib.request import urlopen
from xml.etree import ElementTree as ET

ROOT = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
SIGNAL = '(electromyograph*[tiab] OR sEMG[tiab] OR myoelectric[tiab])'
QUERIES = {
    "block_1_rejection_transition": (
        f'({SIGNAL} AND (gesture*[tiab] OR prosthe*[tiab] OR "hand motion"[tiab]) '
        'AND (reject*[tiab] OR abstain*[tiab] OR "false activation"[tiab] '
        'OR "no motion"[tiab] OR "out of distribution"[tiab] '
        'OR transition*[tiab] OR "temporal voting"[tiab]))'
    ),
    "block_2_low_channel_robustness": (
        f'({SIGNAL} AND (gesture*[tiab] OR "hand motion"[tiab]) '
        'AND ("channel selection"[tiab] OR "low channel"[tiab] '
        'OR "few channels"[tiab] OR MyoWare[tiab] OR "low cost"[tiab] '
        'OR "cross session"[tiab] OR "cross subject"[tiab]))'
    ),
}

def request(endpoint, params, email):
    args = dict(params, tool="semg_lr_export", email=email)
    if os.environ.get("NCBI_API_KEY"):
        args["api_key"] = os.environ["NCBI_API_KEY"]
    time.sleep(0.4)  # <=3 requests/s without an API key
    with urlopen(ROOT + endpoint + "?" + urlencode(args), timeout=60) as response:
        return response.read()

def parse_search(raw):
    result = json.loads(raw)["esearchresult"]
    count = int(result["count"])
    ids = result["idlist"]
    if count > 9999:
        raise ValueError("PubMed exceeds the ESearch retrieval cap; partition date range and audit counts before proceeding")
    if len(ids) != count or len(set(ids)) != count or any(not p.isdigit() for p in ids):
        raise ValueError("Incomplete or duplicate PMID list; do not use this export for PRISMA")
    return count, ids, result.get("querytranslation", "")

def xml_pmids(raw):
    root = ET.fromstring(raw)
    nodes = root.findall("./PubmedArticle/MedlineCitation/PMID") + root.findall("./PubmedBookArticle/BookDocument/PMID")
    return [x.text for x in nodes]

def _normalise_date(value, label):
    if value is None:
        return None
    try:
        return dt.date.fromisoformat(value).strftime("%Y/%m/%d")
    except ValueError as exc:
        raise ValueError(f"{label} must be YYYY-MM-DD") from exc

def export(out, email, date_from=None, date_to=None, fetch=request):
    date_from = _normalise_date(date_from, "date_from")
    date_to = _normalise_date(date_to, "date_to")
    if (date_from is None) != (date_to is None):
        raise ValueError("Provide both date_from and date_to, or neither")
    if date_from and dt.datetime.strptime(date_from, "%Y/%m/%d").date() > dt.datetime.strptime(date_to, "%Y/%m/%d").date():
        raise ValueError("date_from must be on or before date_to")

    out.mkdir(parents=True, exist_ok=False)
    manifest = {
        "status": "incomplete",
        "database": "PubMed",
        "started_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "publication_date_filter": {"from": date_from, "to": date_to} if date_from else None,
        "queries": [],
        "files": {},
    }

    def save(name, raw):
        (out / name).write_bytes(raw)
        manifest["files"][name] = hashlib.sha256(raw).hexdigest()

    def persist():
        (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    persist()
    try:
        memberships = []
        for name, query in QUERIES.items():
            term = query
            if date_from:
                term += f' AND ("{date_from}"[Date - Publication] : "{date_to}"[Date - Publication])'
            raw = fetch("esearch.fcgi", {"db": "pubmed", "term": term, "retmax": 9999, "retmode": "json"}, email)
            save(f"{name}_esearch.json", raw)
            count, ids, translation = parse_search(raw)
            manifest["queries"].append({
                "id": name,
                "term": term,
                "query_translation": translation,
                "retrieved_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
                "hits": count,
                "exported_pmids": len(ids),
            })
            memberships.extend((name, p) for p in ids)
            persist()

        ids = sorted({p for _, p in memberships}, key=int)
        lines = ["query_id,pmid"] + [f"{name},{p}" for name, p in memberships]
        save("query_memberships.csv", ("\n".join(lines) + "\n").encode())
        save("unique_pmids.txt", ("\n".join(ids) + ("\n" if ids else "")).encode())

        for start in range(0, len(ids), 100):
            batch = ids[start:start + 100]
            raw = fetch("efetch.fcgi", {"db": "pubmed", "id": ",".join(batch), "retmode": "xml"}, email)
            save(f"efetch_{start // 100 + 1:04d}.xml", raw)
            returned = xml_pmids(raw)
            if len(returned) != len(batch) or set(returned) != set(batch):
                raise ValueError("EFetch response PMID mismatch; export incomplete")
            persist()

        manifest.update(
            status="complete",
            total_query_memberships=len(memberships),
            unique_pmids=len(ids),
            finished_utc=dt.datetime.now(dt.timezone.utc).isoformat(),
        )
    except Exception as exc:
        manifest["error_type"] = type(exc).__name__  # do not persist credentials or request URLs
        persist()
        raise
    persist()
    return manifest

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("output", type=Path, help="New directory, not an existing export")
    p.add_argument("--email", required=True, help="Contact email for NCBI, not saved in the manifest")
    p.add_argument("--date-from", help="Optional publication-date lower bound, YYYY-MM-DD")
    p.add_argument("--date-to", help="Optional publication-date upper bound, YYYY-MM-DD")
    a = p.parse_args()
    m = export(a.output, a.email, a.date_from, a.date_to)
    print(json.dumps({k: m[k] for k in ("status", "total_query_memberships", "unique_pmids")}, indent=2))

if __name__ == "__main__":
    main()

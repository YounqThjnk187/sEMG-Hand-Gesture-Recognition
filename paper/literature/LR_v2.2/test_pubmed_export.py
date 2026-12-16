"""Offline fixture tests for the PubMed exporter; no live NCBI requests."""
import json
import tempfile
from pathlib import Path
from pubmed_export import QUERIES, export

EXPECTED = {
    "block_1_rejection_transition": (
        '(electromyograph*[tiab] OR sEMG[tiab] OR myoelectric[tiab]) '
        'AND (gesture*[tiab] OR prosthe*[tiab] OR "hand motion"[tiab]) '
        'AND (reject*[tiab] OR abstain*[tiab] OR "false activation"[tiab] '
        'OR "no motion"[tiab] OR "out of distribution"[tiab] '
        'OR transition*[tiab] OR "temporal voting"[tiab])'
    ),
    "block_2_low_channel_robustness": (
        '(electromyograph*[tiab] OR sEMG[tiab] OR myoelectric[tiab]) '
        'AND (gesture*[tiab] OR "hand motion"[tiab]) '
        'AND ("channel selection"[tiab] OR "low channel"[tiab] '
        'OR "few channels"[tiab] OR MyoWare[tiab] OR "low cost"[tiab] '
        'OR "cross session"[tiab] OR "cross subject"[tiab])'
    ),
}

def search(ids, count=None):
    return json.dumps({"esearchresult": {"count": str(len(ids) if count is None else count), "idlist": ids, "querytranslation": "fixture query"}}).encode()

def xml(ids):
    return ("<PubmedArticleSet>" + "".join(
        f"<PubmedArticle><MedlineCitation><PMID>{x}</PMID></MedlineCitation></PubmedArticle>" for x in ids
    ) + "</PubmedArticleSet>").encode()

def valid_fetch(endpoint, params, email):
    if endpoint == "esearch.fcgi":
        return search(["101", "102"])
    return xml(params["id"].split(","))

def incomplete_search_fetch(endpoint, params, email):
    if endpoint == "esearch.fcgi":
        return search(["101", "102"], count=3)
    return xml(params["id"].split(","))

def mismatch_fetch(endpoint, params, email):
    if endpoint == "esearch.fcgi":
        return search(["101"])
    return xml(["999"])

def main():
    assert set(QUERIES) == set(EXPECTED)
    for key, expected in EXPECTED.items():
        assert QUERIES[key][1:-1] == expected
    print("PASS PubMed query blocks match the approved §6 concept structure exactly")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        out = root / "valid"
        m = export(out, "reviewer@example.org", fetch=valid_fetch)
        assert m["status"] == "complete"
        assert m["total_query_memberships"] == 4 and m["unique_pmids"] == 2
        assert m["publication_date_filter"] is None
        assert (out / "unique_pmids.txt").read_text().splitlines() == ["101", "102"]
        assert len((out / "query_memberships.csv").read_text().splitlines()) == 5
        manifest = json.loads((out / "manifest.json").read_text())
        assert len(manifest["queries"]) == 2
        assert all("[Date - Publication]" not in q["term"] for q in manifest["queries"])
        print("PASS memberships preserved, PMIDs deduplicated, no implicit date restriction")

        out = root / "date_filter"
        m = export(out, "reviewer@example.org", "2020-01-01", "2026-12-16", fetch=valid_fetch)
        assert m["publication_date_filter"] == {"from": "2020/01/01", "to": "2026/12/16"}
        manifest = json.loads((out / "manifest.json").read_text())
        assert all("[Date - Publication]" in q["term"] for q in manifest["queries"])
        print("PASS optional explicit publication-date filter is recorded")

        invalid_ranges = [
            (None, "2026-12-16"),
            ("2026-12-16", None),
            ("2027-01-01", "2026-12-16"),
            ("2026-13-01", "2026-12-16"),
        ]
        for index, args in enumerate(invalid_ranges):
            try:
                export(root / f"invalid_{index}", "reviewer@example.org", *args, fetch=valid_fetch)
            except ValueError:
                pass
            else:
                raise AssertionError(f"invalid date range accepted: {args}")
        print("PASS incomplete, reversed and invalid date ranges rejected")

        out = root / "incomplete"
        try:
            export(out, "reviewer@example.org", fetch=incomplete_search_fetch)
        except ValueError as e:
            assert "Incomplete or duplicate PMID list" in str(e)
        else:
            raise AssertionError("incomplete ESearch must fail")
        assert json.loads((out / "manifest.json").read_text())["status"] == "incomplete"
        print("PASS incomplete ESearch export is marked incomplete")

        out = root / "mismatch"
        try:
            export(out, "reviewer@example.org", fetch=mismatch_fetch)
        except ValueError as e:
            assert "EFetch response PMID mismatch" in str(e)
        else:
            raise AssertionError("mismatched EFetch must fail")
        assert json.loads((out / "manifest.json").read_text())["status"] == "incomplete"
        print("PASS EFetch PMID mismatch blocks completion")

if __name__ == "__main__":
    main()

"""Offline unit tests for pubmed_export.py using fixture responses."""
from email.message import Message
import hashlib
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pubmed_export as pe  # noqa: E402


NCBI_HTML_BLOCK = b"""<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.1//EN" "http://www.w3.org/TR/xhtml11/DTD/xhtml11.dtd">
<html>
<head>
<title>NCBI - WWW Error Blocked Diagnostic</title>
</head>
<body class='denied'>
<h1 class="error">Access Denied</h1>
<dl id='diags'>
<dt>Error</dt><dd>blocked for possible abuse </dd>
<dt>Server</dt><dd>misuse.ncbi.nlm.nih.gov</dd>
<dt>Client</dt><dd>198.51.100.42</dd>
</dl>
</body>
</html>
"""


def make_esearch_json(pmids, count=None, translation="query_tr"):
    payload = {
        "esearchresult": {
            "count": str(len(pmids) if count is None else count),
            "idlist": pmids,
            "querytranslation": translation,
        }
    }
    return json.dumps(payload).encode("utf-8")


def make_efetch_xml(pmids, abstract="Standard sEMG abstract."):
    articles = "".join(
        f"<PubmedArticle><MedlineCitation><PMID>{pmid}</PMID>"
        f"<Article><Abstract><AbstractText>{abstract}</AbstractText></Abstract></Article>"
        f"</MedlineCitation></PubmedArticle>"
        for pmid in pmids
    )
    return f'<?xml version="1.0" encoding="utf-8"?><PubmedArticleSet>{articles}</PubmedArticleSet>'.encode("utf-8")


class _DummyResponse:
    def __init__(self, body):
        self._body = body

    def read(self):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False


class PubmedExportTests(unittest.TestCase):
    def test_happy_path_export_dedups_hashes_and_hides_credentials(self):
        search_map = {
            "reject*": ["300", "100"],
            "low-channel": ["200", "100"],
            "cross-session": ["400"],
            "TinyML": [],
        }

        def fake_fetch(endpoint, params, email):
            if endpoint == "esearch.fcgi":
                for marker, pmids in search_map.items():
                    if marker in params["term"]:
                        return make_esearch_json(pmids)
                raise AssertionError(f"Unexpected query term: {params['term']}")
            if endpoint == "efetch.fcgi":
                return make_efetch_xml(params["id"].split(","))
            raise AssertionError(f"Unexpected endpoint: {endpoint}")

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "export_ok"
            manifest = pe.export(out, "secret@example.com", "2026/12/11", fetch=fake_fetch)
            self.assertEqual(manifest["status"], "complete")
            self.assertEqual(manifest["total_query_memberships"], 5)
            self.assertEqual(manifest["unique_pmids"], 4)
            self.assertEqual((out / "unique_pmids.txt").read_text(encoding="utf-8").splitlines(), ["100", "200", "300", "400"])
            manifest_text = (out / "manifest.json").read_text(encoding="utf-8")
            self.assertNotIn("secret@example.com", manifest_text)
            for fname, digest in manifest["files"].items():
                self.assertEqual(hashlib.sha256((out / fname).read_bytes()).hexdigest(), digest)

    def test_completeness_guards_reject_mismatch_duplicate_and_cap(self):
        with self.assertRaisesRegex(ValueError, "Incomplete or duplicate"):
            pe.parse_search(make_esearch_json(["100"], count=2))
        with self.assertRaisesRegex(ValueError, "Incomplete or duplicate"):
            pe.parse_search(make_esearch_json(["100", "100"], count=2))
        with self.assertRaisesRegex(ValueError, "retrieval cap"):
            pe.parse_search(make_esearch_json([], count=10000))

    def test_xml_missing_pmid_fails_and_access_denied_abstract_is_allowed(self):
        xml = make_efetch_xml(["100", "200"], abstract="Patients reported access denied to clinic resources.")
        self.assertEqual(pe.xml_pmids(xml), ["100", "200"])

        def fake_fetch_missing_xml(endpoint, params, email):
            if endpoint == "esearch.fcgi":
                return make_esearch_json(["100", "200"] if "reject*" in params["term"] else [])
            return make_efetch_xml(["100"])

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "export_missing_xml"
            with self.assertRaisesRegex(ValueError, "PMID mismatch"):
                pe.export(out, "user@example.com", "2026/12/11", fetch=fake_fetch_missing_xml)
            manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["status"], "incomplete")
            self.assertEqual(manifest["error_type"], "ValueError")

    def test_request_retries_on_html_block_then_succeeds_with_headers(self):
        seen_requests = []
        sleeps = []
        responses = [NCBI_HTML_BLOCK, make_esearch_json(["123"])]

        def fake_opener(req, timeout=60):
            seen_requests.append(req)
            return _DummyResponse(responses.pop(0))

        prev_key = os.environ.pop("NCBI_API_KEY", None)
        try:
            raw = pe.request(
                "esearch.fcgi",
                {"db": "pubmed", "term": "sEMG", "retmode": "json"},
                "user@example.com\r\n",
                max_retries=2,
                backoff_base=2.0,
                sleep_fn=sleeps.append,
                opener=fake_opener,
            )
        finally:
            if prev_key is not None:
                os.environ["NCBI_API_KEY"] = prev_key

        self.assertEqual(pe.parse_search(raw)[0], 1)
        self.assertEqual(len(seen_requests), 2)
        self.assertEqual(sleeps, [1.0, 2.0])
        self.assertIn("semg-lr-export/1.0", seen_requests[0].get_header("User-agent"))
        self.assertNotIn("\r", seen_requests[0].get_header("User-agent"))
        self.assertEqual(seen_requests[0].get_header("Accept"), "application/json")

    def test_request_exhausted_html_block_raises_sanitized_error_and_respects_api_key_pacing(self):
        seen_urls = []
        sleeps = []

        def fake_opener(req, timeout=60):
            seen_urls.append(req.full_url)
            return _DummyResponse(NCBI_HTML_BLOCK)

        prev_key = os.environ.get("NCBI_API_KEY")
        os.environ["NCBI_API_KEY"] = "super_secret_key_123"
        try:
            with self.assertRaises(pe.NCBIBlockedError) as ctx:
                pe.request(
                    "esearch.fcgi",
                    {"db": "pubmed", "term": "sEMG", "retmode": "json"},
                    "user@example.com",
                    max_retries=1,
                    backoff_base=2.0,
                    sleep_fn=sleeps.append,
                    opener=fake_opener,
                )
        finally:
            if prev_key is None:
                os.environ.pop("NCBI_API_KEY", None)
            else:
                os.environ["NCBI_API_KEY"] = prev_key

        self.assertEqual(sleeps, [0.35, 2.0])
        qs = parse_qs(urlparse(seen_urls[0]).query)
        self.assertEqual(qs["api_key"], ["super_secret_key_123"])
        err_text = str(ctx.exception)
        self.assertIn("Access Denied", err_text)
        self.assertNotIn("super_secret_key_123", err_text)
        self.assertNotIn("198.51.100.42", err_text)

    def test_request_retries_http_429_with_retry_after_and_json_rate_limit(self):
        sleeps = []
        calls = {"n": 0}

        def fake_opener(req, timeout=60):
            calls["n"] += 1
            if calls["n"] == 1:
                hdrs = Message()
                hdrs["Retry-After"] = "5"
                raise HTTPError(req.full_url, 429, "Too Many Requests", hdrs, io.BytesIO(b""))
            if calls["n"] == 2:
                return _DummyResponse(b'{"error": "API rate limit exceeded"}')
            return _DummyResponse(make_esearch_json(["555"]))

        raw = pe.request(
            "esearch.fcgi",
            {"db": "pubmed", "term": "sEMG", "retmode": "json"},
            "user@example.com",
            max_retries=3,
            backoff_base=2.0,
            min_interval=0.1,
            sleep_fn=sleeps.append,
            opener=fake_opener,
        )
        self.assertEqual(pe.parse_search(raw)[1], ["555"])
        self.assertEqual(sleeps, [0.1, 5.0, 4.0])

    def test_export_does_not_persist_html_block_into_esearch_json(self):
        def fake_fetch(endpoint, params, email):
            if "cross-session" in params["term"]:
                return NCBI_HTML_BLOCK
            return make_esearch_json(["100"])

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "export_blocked"
            with self.assertRaises(pe.NCBIBlockedError):
                pe.export(out, "user@example.com", "2026/12/11", fetch=fake_fetch)
            self.assertFalse((out / "session_esearch.json").exists())
            manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["status"], "incomplete")
            self.assertEqual(manifest["error_type"], "NCBIBlockedError")
            self.assertNotIn("session_esearch.json", manifest["files"])

    def test_malformed_json_and_xml_raise_clear_value_error(self):
        with self.assertRaisesRegex(ValueError, "Invalid JSON"):
            pe.parse_search(b"not-json")
        with self.assertRaisesRegex(ValueError, "NCBI ESearch error"):
            pe.parse_search(b'{"esearchresult": {"ERROR": "Invalid field"}}')
        with self.assertRaisesRegex(ValueError, "Invalid XML"):
            pe.xml_pmids(b"<unclosed")
        with self.assertRaisesRegex(ValueError, "NCBI EFetch error"):
            pe.xml_pmids(b"<eFetchResult><ERROR>Invalid ID</ERROR></eFetchResult>")

    def test_request_http_403_html_block_raises_ncbi_blocked_error(self):
        sleeps = []

        def fake_opener(req, timeout=60):
            raise HTTPError(req.full_url, 403, "Forbidden", Message(), io.BytesIO(NCBI_HTML_BLOCK))

        with self.assertRaises(pe.NCBIBlockedError) as ctx:
            pe.request(
                "esearch.fcgi",
                {"db": "pubmed", "term": "sEMG", "retmode": "json"},
                "user@example.com",
                max_retries=1,
                backoff_base=2.0,
                min_interval=0.1,
                sleep_fn=sleeps.append,
                opener=fake_opener,
            )
        self.assertEqual(sleeps, [0.1, 2.0])
        self.assertIn("HTTP 403", str(ctx.exception))

    def test_request_retries_url_error_without_exposing_url(self):
        sleeps = []
        calls = {"n": 0}

        def fake_opener(req, timeout=60):
            calls["n"] += 1
            if calls["n"] == 1:
                raise URLError("temporary dns failure")
            return _DummyResponse(make_esearch_json(["777"]))

        raw = pe.request(
            "esearch.fcgi",
            {"db": "pubmed", "term": "sEMG", "retmode": "json"},
            "user@example.com",
            max_retries=1,
            backoff_base=2.0,
            min_interval=0.1,
            sleep_fn=sleeps.append,
            opener=fake_opener,
        )
        self.assertEqual(pe.parse_search(raw)[1], ["777"])
        self.assertEqual(sleeps, [0.1, 2.0])

        def always_fail(req, timeout=60):
            raise URLError("offline")

        prev_key = os.environ.get("NCBI_API_KEY")
        os.environ["NCBI_API_KEY"] = "secret_key_xyz"
        try:
            with self.assertRaises(RuntimeError) as ctx:
                pe.request(
                    "esearch.fcgi",
                    {"db": "pubmed", "term": "sEMG", "retmode": "json"},
                    "secret_mail@example.com",
                    max_retries=0,
                    min_interval=0.0,
                    sleep_fn=lambda _: None,
                    opener=always_fail,
                )
        finally:
            if prev_key is None:
                os.environ.pop("NCBI_API_KEY", None)
            else:
                os.environ["NCBI_API_KEY"] = prev_key

        self.assertIn("network error: offline", str(ctx.exception))
        self.assertNotIn("secret_key_xyz", str(ctx.exception))
        self.assertNotIn("secret_mail@example.com", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()

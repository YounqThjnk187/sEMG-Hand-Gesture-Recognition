"""Proposed PubMed search export for LR v2.2; run on a machine with NCBI access."""
import argparse
import csv
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

ROOT = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
BASE = '(electromyography[Title/Abstract] OR sEMG[Title/Abstract] OR myoelectric[Title/Abstract]) AND (gesture[Title/Abstract] OR prosthe*[Title/Abstract])'
QUERIES = {
    'rejection': BASE + ' AND (reject*[Title/Abstract] OR transition*[Title/Abstract] OR "false activation"[Title/Abstract] OR "no motion"[Title/Abstract] OR confidence[Title/Abstract])',
    'sparse': BASE + ' AND ("low-channel"[Title/Abstract] OR "channel selection"[Title/Abstract] OR "sensor placement"[Title/Abstract] OR "electrode placement"[Title/Abstract] OR "sparse"[Title/Abstract] OR "low-cost"[Title/Abstract])',
    'session': BASE + ' AND ("cross-session"[Title/Abstract] OR "inter-session"[Title/Abstract] OR "cross-day"[Title/Abstract] OR "inter-subject"[Title/Abstract] OR calibration[Title/Abstract] OR "electrode shift"[Title/Abstract])',
    'edge': BASE + ' AND (embedded[Title/Abstract] OR TinyML[Title/Abstract] OR microcontroller[Title/Abstract] OR "real-time"[Title/Abstract] OR "edge computing"[Title/Abstract])',
}
RETRYABLE_HTTP_CODES = frozenset({429, 500, 502, 503, 504})


class NCBIBlockedError(RuntimeError):
    """Raised when NCBI returns an access-denied or rate-limit block instead of E-utilities data."""


def _detect_ncbi_block(raw):
    """Return a sanitized diagnostic string if raw begins with an HTML error/block document."""
    head = raw.lstrip(b'\xef\xbb\xbf \t\r\n')[:512].lower()
    if not (head.startswith(b'<!doctype html') or head.startswith(b'<html')):
        return None
    snippet = raw[:8192].decode('utf-8', errors='replace')
    parts = []
    for pattern in (
        r'<title[^>]*>(.*?)</title>',
        r'<h1[^>]*>(.*?)</h1>',
        r'<dt>\s*Error\s*</dt>\s*<dd[^>]*>(.*?)</dd>',
    ):
        match = re.search(pattern, snippet, flags=re.IGNORECASE | re.DOTALL)
        if match:
            text = re.sub(r'\s+', ' ', match.group(1)).strip()
            if text and text not in parts:
                parts.append(text)
    detail = '; '.join(parts) if parts else 'HTML error page'
    return f'NCBI returned HTML instead of E-utilities data ({detail})'


def _ensure_not_blocked(raw):
    """Raise NCBIBlockedError if raw is an HTML block/error page."""
    msg = _detect_ncbi_block(raw)
    if msg:
        raise NCBIBlockedError(
            f'{msg}. Wait a few minutes, set NCBI_API_KEY, or retry from a non-rate-limited network.'
        )


def _json_rate_limit_error(raw):
    """Return the error message if raw is a JSON rate-limit response from NCBI."""
    if not raw.lstrip()[:16].startswith(b'{'):
        return None
    try:
        payload = json.loads(raw)
    except ValueError:
        return None
    if isinstance(payload, dict) and 'error' in payload and 'esearchresult' not in payload:
        err = str(payload['error'])
        if 'rate limit' in err.lower() or 'api key' in err.lower() or 'too many' in err.lower():
            return err
    return None


def _retry_delay(attempt, backoff_base, min_interval, headers=None):
    """Compute bounded exponential backoff delay in seconds, honoring numeric Retry-After."""
    wait = max(min_interval, backoff_base * (2 ** (attempt - 1)))
    if headers:
        retry_after = headers.get('Retry-After')
        if retry_after:
            try:
                wait = max(wait, float(retry_after))
            except ValueError:
                pass
    return min(wait, 60.0)


def request(endpoint, params, email, *, max_retries=3, backoff_base=2.0, min_interval=None, sleep_fn=time.sleep, opener=urlopen):
    """Fetch an NCBI E-utilities endpoint with rate-limit pacing, headers, and bounded retries."""
    api_key = os.environ.get('NCBI_API_KEY', '').strip()
    args = dict(params, tool='semg_lr_export', email=email)
    if api_key:
        args['api_key'] = api_key
    interval = (0.35 if api_key else 1.0) if min_interval is None else min_interval
    clean_email = email.replace('\r', '').replace('\n', '').strip()
    headers = {
        'User-Agent': f'semg-lr-export/1.0 (mailto:{clean_email})',
        'Accept': 'application/json' if params.get('retmode') == 'json' else 'application/xml, text/xml',
    }
    url = ROOT + endpoint + '?' + urlencode(args)

    for attempt in range(max_retries + 1):
        if attempt == 0 and interval > 0:
            sleep_fn(interval)
        req = Request(url, headers=headers)
        try:
            with opener(req, timeout=60) as response:
                raw = response.read()
        except HTTPError as exc:
            err_body = b''
            try:
                err_body = exc.read()
            except Exception:
                pass
            finally:
                try:
                    exc.close()
                except Exception:
                    pass
            block_msg = _detect_ncbi_block(err_body)
            if attempt < max_retries and (exc.code in RETRYABLE_HTTP_CODES or block_msg):
                sleep_fn(_retry_delay(attempt + 1, backoff_base, interval, exc.headers))
                continue
            if block_msg:
                raise NCBIBlockedError(
                    f'{block_msg} (HTTP {exc.code}). Wait a few minutes, set NCBI_API_KEY, or retry from a non-rate-limited network.'
                ) from None
            raise RuntimeError(f'NCBI {endpoint} returned HTTP {exc.code}: {exc.reason}') from None
        except (URLError, TimeoutError, OSError) as exc:
            if attempt < max_retries:
                sleep_fn(_retry_delay(attempt + 1, backoff_base, interval))
                continue
            reason = exc.reason if hasattr(exc, 'reason') else str(exc)
            raise RuntimeError(f'NCBI {endpoint} network error: {reason}') from None

        block_msg = _detect_ncbi_block(raw)
        if block_msg:
            if attempt < max_retries:
                sleep_fn(_retry_delay(attempt + 1, backoff_base, interval))
                continue
            raise NCBIBlockedError(
                f'{block_msg}. Wait a few minutes, set NCBI_API_KEY, or retry from a non-rate-limited network.'
            )

        rate_err = _json_rate_limit_error(raw) if params.get('retmode') == 'json' else None
        if rate_err:
            if attempt < max_retries:
                sleep_fn(_retry_delay(attempt + 1, backoff_base, interval))
                continue
            raise NCBIBlockedError(f'NCBI E-utilities rate limit error: {rate_err}')
        return raw


def parse_search(raw):
    _ensure_not_blocked(raw)
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ValueError(f'Invalid JSON in NCBI ESearch response ({exc.msg})') from None
    if not isinstance(payload, dict):
        raise ValueError('Unexpected JSON structure in NCBI ESearch response')
    if 'error' in payload and 'esearchresult' not in payload:
        raise ValueError(f"NCBI ESearch API error: {payload['error']}")
    result = payload.get('esearchresult')
    if not isinstance(result, dict):
        raise ValueError('Missing esearchresult in NCBI ESearch response')
    if 'ERROR' in result:
        raise ValueError(f"NCBI ESearch error: {result['ERROR']}")
    if 'count' not in result or 'idlist' not in result:
        raise ValueError('Incomplete esearchresult payload: missing count or idlist')
    count = int(result['count'])
    ids = result['idlist']
    if count > 9999:
        raise ValueError('PubMed exceeds the ESearch retrieval cap; partition date range and audit counts before proceeding')
    if not isinstance(ids, list) or len(ids) != count or len(set(ids)) != count or any(not isinstance(p, str) or not p.isdigit() for p in ids):
        raise ValueError('Incomplete or duplicate PMID list; do not use this export for PRISMA')
    return count, ids, result.get('querytranslation', '')


def xml_pmids(raw):
    _ensure_not_blocked(raw)
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        raise ValueError(f'Invalid XML in NCBI EFetch response: {exc}') from None
    err = root.find('./ERROR')
    if err is not None and (err.text or '').strip():
        raise ValueError(f'NCBI EFetch error: {err.text.strip()}')
    nodes = root.findall('./PubmedArticle/MedlineCitation/PMID') + root.findall('./PubmedBookArticle/BookDocument/PMID')
    return [x.text.strip() for x in nodes if x.text]


def export(out, email, cutoff, fetch=request):
    out.mkdir(parents=True, exist_ok=False)
    manifest = {'status': 'incomplete', 'database': 'PubMed', 'started_utc': dt.datetime.now(dt.timezone.utc).isoformat(), 'cutoff_publication_date': cutoff, 'queries': [], 'files': {}}
    def save(name, raw):
        (out/name).write_bytes(raw)
        manifest['files'][name] = hashlib.sha256(raw).hexdigest()
    def persist():
        (out/'manifest.json').write_text(json.dumps(manifest, indent=2)+'\n', encoding='utf-8')
    persist()
    try:
        memberships = []
        for name, query in QUERIES.items():
            term = query + f' AND ("1900/01/01"[Date - Publication] : "{cutoff}"[Date - Publication])'
            raw = fetch('esearch.fcgi', {'db':'pubmed', 'term':term, 'retmax':9999, 'retmode':'json'}, email)
            _ensure_not_blocked(raw)
            save(f'{name}_esearch.json', raw)
            count, ids, translation = parse_search(raw)
            manifest['queries'].append({'id':name, 'term':term, 'query_translation':translation, 'retrieved_utc':dt.datetime.now(dt.timezone.utc).isoformat(), 'hits':count, 'exported_pmids':len(ids)})
            memberships.extend((name, p) for p in ids)
            persist()
        ids = sorted({p for _, p in memberships}, key=int)
        lines = ['query_id,pmid'] + [f'{name},{p}' for name,p in memberships]
        save('query_memberships.csv', ('\n'.join(lines)+'\n').encode())
        save('unique_pmids.txt', ('\n'.join(ids)+ ('\n' if ids else '')).encode())
        for start in range(0, len(ids), 100):
            batch = ids[start:start+100]
            raw = fetch('efetch.fcgi', {'db':'pubmed', 'id':','.join(batch), 'retmode':'xml'}, email)
            _ensure_not_blocked(raw)
            save(f'efetch_{start//100+1:04d}.xml', raw)
            returned = xml_pmids(raw)
            if len(returned) != len(batch) or set(returned) != set(batch):
                raise ValueError('EFetch response PMID mismatch; export incomplete')
            persist()
        manifest.update(status='complete', total_query_memberships=len(memberships), unique_pmids=len(ids), finished_utc=dt.datetime.now(dt.timezone.utc).isoformat())
    except Exception as exc:
        manifest['error_type'] = type(exc).__name__  # do not persist credentials or request URLs
        persist()
        raise
    persist()
    return manifest

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('output', type=Path, help='New directory, not an existing export')
    p.add_argument('--email', required=True, help='Contact email for NCBI, not saved in the manifest')
    p.add_argument('--cutoff', default='2026-12-11', help='Publication-date cutoff, YYYY-MM-DD; agree before formal execution')
    a = p.parse_args()
    cutoff = dt.date.fromisoformat(a.cutoff).strftime('%Y/%m/%d')
    m = export(a.output, a.email, cutoff)
    print(json.dumps({k:m[k] for k in ('status','total_query_memberships','unique_pmids')}, indent=2))
if __name__ == '__main__':
    main()

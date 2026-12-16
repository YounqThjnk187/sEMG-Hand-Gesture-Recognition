"""Proposed PubMed search export for LR v2.2; run on a machine with NCBI access."""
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
BASE = '(electromyography[Title/Abstract] OR sEMG[Title/Abstract] OR myoelectric[Title/Abstract]) AND (gesture[Title/Abstract] OR prosthe*[Title/Abstract])'
QUERIES = {
    'rejection': BASE + ' AND (reject*[Title/Abstract] OR transition*[Title/Abstract] OR "false activation"[Title/Abstract] OR "no motion"[Title/Abstract] OR confidence[Title/Abstract])',
    'sparse': BASE + ' AND ("low-channel"[Title/Abstract] OR "channel selection"[Title/Abstract] OR "sensor placement"[Title/Abstract] OR "electrode placement"[Title/Abstract] OR "sparse"[Title/Abstract] OR "low-cost"[Title/Abstract])',
    'session': BASE + ' AND ("cross-session"[Title/Abstract] OR "inter-session"[Title/Abstract] OR "cross-day"[Title/Abstract] OR "inter-subject"[Title/Abstract] OR calibration[Title/Abstract] OR "electrode shift"[Title/Abstract])',
    'edge': BASE + ' AND (embedded[Title/Abstract] OR TinyML[Title/Abstract] OR microcontroller[Title/Abstract] OR "real-time"[Title/Abstract] OR "edge computing"[Title/Abstract])',
}

def request(endpoint, params, email):
    args = dict(params, tool='semg_lr_export', email=email)
    if os.environ.get('NCBI_API_KEY'):
        args['api_key'] = os.environ['NCBI_API_KEY']
    time.sleep(0.4)  # <=3 requests/s without a key
    with urlopen(ROOT + endpoint + '?' + urlencode(args), timeout=60) as response:
        return response.read()

def parse_search(raw):
    result = json.loads(raw)['esearchresult']
    count = int(result['count'])
    ids = result['idlist']
    if count > 9999:
        raise ValueError('PubMed exceeds the ESearch retrieval cap; partition date range and audit counts before proceeding')
    if len(ids) != count or len(set(ids)) != count or any(not p.isdigit() for p in ids):
        raise ValueError('Incomplete or duplicate PMID list; do not use this export for PRISMA')
    return count, ids, result.get('querytranslation', '')

def xml_pmids(raw):
    root = ET.fromstring(raw)
    nodes = root.findall('./PubmedArticle/MedlineCitation/PMID') + root.findall('./PubmedBookArticle/BookDocument/PMID')
    return [x.text for x in nodes]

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
    p.add_argument('--cutoff', default='2026-12-16', help='Publication-date cutoff, YYYY-MM-DD; confirm before formal execution')
    a = p.parse_args()
    cutoff = dt.date.fromisoformat(a.cutoff).strftime('%Y/%m/%d')
    m = export(a.output, a.email, cutoff)
    print(json.dumps({k:m[k] for k in ('status','total_query_memberships','unique_pmids')}, indent=2))
if __name__ == '__main__':
    main()

"""Offline fixture tests for the PubMed exporter; no live NCBI requests."""
import json
import tempfile
from pathlib import Path
from pubmed_export import export

def search(ids, count=None):
    return json.dumps({'esearchresult': {'count': str(len(ids) if count is None else count), 'idlist': ids, 'querytranslation': 'fixture query'}}).encode()

def xml(ids):
    return ('<PubmedArticleSet>' + ''.join(f'<PubmedArticle><MedlineCitation><PMID>{x}</PMID></MedlineCitation></PubmedArticle>' for x in ids) + '</PubmedArticleSet>').encode()

def valid_fetch(endpoint, params, email):
    if endpoint == 'esearch.fcgi': return search(['101','102'])
    return xml(params['id'].split(','))

def incomplete_search_fetch(endpoint, params, email):
    if endpoint == 'esearch.fcgi': return search(['101','102'], count=3)
    return xml(params['id'].split(','))

def mismatch_fetch(endpoint, params, email):
    if endpoint == 'esearch.fcgi': return search(['101'])
    return xml(['999'])

def main():
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)
        out=root/'valid'; m=export(out,'reviewer@example.org','2026/12/16',fetch=valid_fetch)
        assert m['status']=='complete' and m['total_query_memberships']==8 and m['unique_pmids']==2
        assert (out/'unique_pmids.txt').read_text().splitlines()==['101','102']
        assert len((out/'query_memberships.csv').read_text().splitlines())==9
        print('PASS query memberships preserved and PMIDs deduplicated across query blocks')
        out=root/'incomplete'
        try: export(out,'reviewer@example.org','2026/12/16',fetch=incomplete_search_fetch)
        except ValueError as e: assert 'Incomplete or duplicate PMID list' in str(e)
        else: raise AssertionError('incomplete ESearch must fail')
        assert json.loads((out/'manifest.json').read_text())['status']=='incomplete'
        print('PASS incomplete ESearch export is marked incomplete')
        out=root/'mismatch'
        try: export(out,'reviewer@example.org','2026/12/16',fetch=mismatch_fetch)
        except ValueError as e: assert 'EFetch response PMID mismatch' in str(e)
        else: raise AssertionError('mismatched EFetch must fail')
        assert json.loads((out/'manifest.json').read_text())['status']=='incomplete'
        print('PASS EFetch PMID mismatch blocks completion')

if __name__=='__main__': main()

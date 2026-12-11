"""Integration and failure-path checks; run against original QA CSV and LR v2.2 directory."""
import csv, sys, subprocess, tempfile, hashlib
from pathlib import Path
from collections import Counter
from shutil import copyfile

def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:
        rd=csv.DictReader(f);return rd.fieldnames,list(rd)
def write(p,cols,rows):
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=cols);wr.writeheader();wr.writerows(rows)
def main():
    original, directory=map(Path,sys.argv[1:3]); original=original.resolve();directory=directory.resolve()
    script=directory/'reconcile_qa.py'; original_hash=hashlib.sha256(original.read_bytes()).hexdigest()
    names=['QA_DOMAIN_DELTA.csv']+[f'QA_DOMAIN_DELTA_{i:02d}.csv' for i in range(2,8)]+['QA_STATUS_SNAPSHOT_07.csv']
    def run(src,out,d):return subprocess.run([sys.executable,str(script),str(src),str(out),'--delta-dir',str(d)],capture_output=True,text=True)
    with tempfile.TemporaryDirectory() as tmp:
        t=Path(tmp); ds=t/'deltas';ds.mkdir();
        for n in names:copyfile(directory/n,ds/n)
        o=t/'out.csv';res=run(original,o,ds);assert res.returncode==0,res.stderr
        h,base=read(original);h2,result=read(o);assert h==h2 and len(result)==len(base)==564
        immutable=['LR ID','Domain','Question','Reviewer A','Reviewer B','Consensus']
        assert all(all(a[c]==b[c] for c in immutable) for a,b in zip(base,result))
        assert Counter(r['Assistant preliminary'] for r in result)=={'Yes':126,'Partial':224,'Unclear':53,'No':12,'Not applicable':32,'Pending':117}
        assert hashlib.sha256(original.read_bytes()).hexdigest()==original_hash
        print('PASS exact full-CSV reconciliation, row keys, immutable columns, expected distribution, original hash')
        before=o.read_bytes();assert run(original,o,ds).returncode!=0 and o.read_bytes()==before
        print('PASS existing output protected')
        bad=t/'bad_baseline.csv';write(bad,h,base[:-1]+[base[0]])
        dst=t/'dup_base.csv';res=run(bad,dst,ds);assert res.returncode!=0 and not dst.exists() and 'Unexpected baseline keys' in res.stderr
        print('PASS duplicate/missing baseline key rejected')
        h3,d=read(ds/names[0]);old=d[0]['Expected original assistant preliminary'];d[0]['Expected original assistant preliminary']='No' if old!='No' else 'Yes';write(ds/names[0],h3,d)
        dst=t/'bad_status.csv';res=run(original,dst,ds);assert res.returncode!=0 and not dst.exists() and 'status conflict' in res.stderr
        print('PASS stale expected status rejected')
        copyfile(directory/names[0],ds/names[0]);h3,d=read(ds/names[0]);write(ds/names[0],h3,d+[d[0]])
        dst=t/'dup_delta.csv';res=run(original,dst,ds);assert res.returncode!=0 and not dst.exists() and 'duplicate key' in res.stderr
        print('PASS duplicate delta key rejected')
        copyfile(directory/names[0],ds/names[0]);h3,d=read(ds/names[-1]);d[0]['Assistant preliminary after delta chain']='No' if d[0]['Assistant preliminary after delta chain']!='No' else 'Yes';write(ds/names[-1],h3,d)
        dst=t/'bad_snapshot.csv';res=run(original,dst,ds);assert res.returncode!=0 and not dst.exists() and 'Snapshot mismatch' in res.stderr
        print('PASS mismatched snapshot rejected')
if __name__=='__main__':main()

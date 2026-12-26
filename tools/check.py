import json, hashlib
from pathlib import Path
root=Path(__file__).resolve().parents[1]
rows=json.loads((root/'catalog.json').read_text())
assert len({r['id'] for r in rows})==len(rows)
paths=set()
def check(d, suffix):
 p=(root/d['path']).resolve()
 assert (root/'works') in p.parents and p.is_file() and p.suffix==suffix
 assert p not in paths
 paths.add(p)
 b=p.read_bytes()
 assert hashlib.sha256(b).hexdigest()==d['sha256']
 if suffix=='.pdf':
  assert b.startswith(b'%PDF-') and d['pages']>0
for r in rows:
 assert set(r['languages']) in ({'sk','en'}, {'sk'}, {'en'})
 assert r['languages']
 if r['id']=='synthetic-culture-atlas':
  assert set(r['languages'])=={'sk','en'}
  assert r['edition']=='v1.1' and r['research_snapshot_date']=='2026-12-25'
  for ed in r['languages'].values():
   assert ed['markdown_source']=='structured-public-editorial-manuscript'
  assert r['languages']['sk']['pdf']['pages']==45
  assert r['languages']['en']['pdf']['pages']==46
 for lang,d in r['languages'].items():
  check(d,'.md')
  if 'pdf' in d: check(d['pdf'],'.pdf')
assert paths=={p.resolve() for p in (root/'works').rglob('*') if p.is_file()}
print('OK:',len(rows),'works;',len(paths),'verified files')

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
  assert r['languages']['sk']['markdown_source']=='pdf-transcription'
  assert r['languages']['sk']['pdf']['pages']==45
 for lang,d in r['languages'].items():
  check(d,'.md')
  if 'pdf' in d: check(d['pdf'],'.pdf')
assert paths=={p.resolve() for p in (root/'works').rglob('*') if p.is_file()}
print('OK:',len(rows),'works;',len(paths),'verified files')

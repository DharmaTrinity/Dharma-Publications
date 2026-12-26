import json, hashlib
from pathlib import Path
root=Path(__file__).resolve().parents[1]
rows=json.loads((root/'catalog.json').read_text())
assert len({r['id'] for r in rows})==len(rows)
for r in rows:
 for lang,d in r['languages'].items():
  p=(root/d['path']).resolve()
  assert (root/'works') in p.parents and p.is_file()
  assert hashlib.sha256(p.read_bytes()).hexdigest()==d['sha256']
print('OK:',len(rows),'works;',sum(len(r['languages']) for r in rows),'verified editions')

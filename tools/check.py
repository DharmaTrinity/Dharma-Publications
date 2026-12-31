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

# Unified public discovery index must mirror the authoritative library catalogue.
public=json.loads((root/'portal/public-index.json').read_text(encoding='utf-8'))
assert public['schema_version']=='1.0'
index={w['id']:w for w in public['library']['works']}
assert set(index)=={w['id'] for w in rows} and len(index)==len(public['library']['works'])
for w in rows:
 entry=index[w['id']]
 assert entry['status']==w['status']
 assert set(entry['editions'])==set(w['languages'])
 for lang,ed in w['languages'].items():
  md,pdf=entry['editions'][lang]['markdown'],entry['editions'][lang].get('pdf')
  assert md['path']==ed['path'] and md['sha256']==ed['sha256']
  if 'pdf' in ed:
   assert pdf['path']==ed['pdf']['path'] and pdf['sha256']==ed['pdf']['sha256']
   assert pdf['pages']==ed['pdf']['pages']
  else:
   assert pdf is None
allowed={'luraevim/Dharma-Publications','luraevim/Synthetic-Culture-Observatory'}
def check_public(value):
 if isinstance(value,dict):
  if 'repository' in value and 'path' in value:
   rp,p=value['repository'],value['path']
   assert rp in allowed and not p.startswith('/') and '..' not in Path(p).parts
   assert value['url']==f'https://github.com/{rp}/blob/main/{p}'
   assert value['raw_url']==f'https://raw.githubusercontent.com/{rp}/main/{p}'
   if rp=='luraevim/Dharma-Publications':
    src=root/p
    assert src.is_file(),p
    if 'sha256' in value:
     assert hashlib.sha256(src.read_bytes()).hexdigest()==value['sha256'],p
  for v in value.values(): check_public(v)
 elif isinstance(value,list):
  for v in value: check_public(v)
check_public(public)
assert 'href="public-index.json"' in (root/'portal/index.html').read_text(encoding='utf-8')
print('OK: unified public index matches library and local evidence files')

# The public-facing headline count and library cards must stay aligned.
import re
portal_html=(root/"portal/index.html").read_text(encoding="utf-8")
hero=re.search(r'<div class="stat"><b>(\d+)</b><span data-i="en">Published works</span>',portal_html)
assert hero and int(hero.group(1))==len(rows), "Public portal headline count differs from catalogue"
library=portal_html.split('<section id="publications"',1)[1].split('<section id="research"',1)[0]
assert library.count('<article class="work">')==len(rows), "Public portal library cards differ from catalogue"
print("OK: public portal work count and cards")

# Verify R08's immutable release package, frozen pre-run inputs and reproduced scoring.
import subprocess, sys
r08=root/"research/r08-intent-gap/v1.0"
def verify_manifest(manifest, base):
 for line in manifest.read_text(encoding="utf-8").splitlines():
  digest, relative=line.split("  ",1)
  path=(base/relative).resolve()
  assert base.resolve() in path.parents and path.is_file(), relative
  assert hashlib.sha256(path.read_bytes()).hexdigest()==digest, relative
verify_manifest(r08/"SHA256SUMS",r08)
verify_manifest(r08/"frozen/SHA256SUMS",r08)
expected=(r08/"results.json").read_bytes()
assert subprocess.check_output([sys.executable,str(r08/"frozen/score.py")])==expected, "R08 scorer output mismatch"
research_section=portal_html.split('<section id="research"',1)[1].split('<section id="observatory"',1)[0]
assert research_section.count('<article class="work">')==len(public['research']['studies']), "Public study cards differ from research index"
print("OK: R08 frozen evidence, reproduced scoring and study cards")

# Verify R09's approved aggregate-only release and deterministic arithmetic.
r09=root/"research/r09-distributed-persona/v1.0"
verify_manifest(r09/"SHA256SUMS",r09)
assert subprocess.check_output([sys.executable,str(r09/"reproduce.py")])==(r09/"results.json").read_bytes()
assert {p.name for p in r09.iterdir() if p.is_file()}=={"README.md","sk.md","en.md","sk.pdf","en.pdf","aggregate.json","reproduce.py","results.json","SHA256SUMS"}
print("OK: R09 aggregate checksums and arithmetic")

# Cultural case studies belong to the Observatory, not library or R-series counts.
cases=public['observatory']['case_studies']
assert cases['count']==len(cases['studies'])
assert len({x['id'] for x in cases['studies']})==cases['count']
case_section=portal_html.split('<section id="case-studies"',1)[1].split('<section id="architecture"',1)[0]
assert case_section.count('<article class="work">')==cases['count']
for st in cases['studies']:
 for lang,ed in st['editions'].items():
  assert ed['markdown']['url'] in case_section and ed['pdf']['url'] in case_section
print("OK: public case-study cards and discovery index")

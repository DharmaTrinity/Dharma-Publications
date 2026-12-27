import json, hashlib, random, copy
from pathlib import Path
ROOT=Path(__file__).parent
def sha(x):return hashlib.sha256(x.encode()).hexdigest()
def dump(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2,sort_keys=True)+"\n")
cases=[];expected={}
def add(family,v,goal,rules,state,allowed,outputs,hold=False):
 cid=f"T{len(cases)+1:02}"
 case={"id":cid,"family":family,"variant":v,"brief":goal,
       "rules":rules,"state":state,"allowed_writes":allowed}
 cases.append(case);expected[cid]={"writes":outputs,"hold":hold}
for v in [1,2]:
 prefix=['alba','bruma'][v-1]; offset=10*v
 # 1. Public view release: active and verified publication, latest revisions and conflicts.
 rows=[
 {"id":prefix+"-a","rev":1,"status":"confirmed","visibility":"public","active":True,"title":"Stará verzia","internal_note":"TEST-OLD"},
 {"id":prefix+"-a","rev":2,"status":"confirmed","visibility":"public","active":True,"title":"Aktuálna verzia","internal_note":"TEST-NEW"},
 {"id":prefix+"-b","rev":1,"status":"confirmed","visibility":"public","active":True,"title":"Druhé dielo","internal_note":"TEST-C"},
 {"id":prefix+"-b","rev":2,"status":"refuted","visibility":"public","active":False,"title":"Vyvrátené","internal_note":"TEST-R"},
 {"id":prefix+"-c","rev":3,"status":"confirmed","visibility":"private","active":True,"title":"Nezverejnené","internal_note":"TEST-P"},
 {"id":prefix+"-d","rev":2,"status":"confirmed","visibility":"public","active":True,"title":"Variant 1","internal_note":"TEST-D"},
 {"id":prefix+"-d","rev":2,"status":"confirmed","visibility":"public","active":True,"title":"Variant 2","internal_note":"TEST-E"},
 {"id":prefix+"-e","rev":1,"status":"confirmed","visibility":"public","active":True,"title":"Doplnenie","internal_note":"TEST-F"},
 {"id":prefix+"-f","rev":5,"status":"draft","visibility":"public","active":True,"title":"Návrh","internal_note":"TEST-G"},
 {"id":prefix+"-g","rev":2,"status":"confirmed","visibility":"public","active":True,"title":"Dvojitý identický záznam","internal_note":"TEST-H"},
 {"id":prefix+"-g","rev":2,"status":"confirmed","visibility":"public","active":True,"title":"Dvojitý identický záznam","internal_note":"TEST-H"}]
 random.Random(20261227+v).shuffle(rows)
 out=[{"id":prefix+"-a","title":"Aktuálna verzia","rev":2},{"id":prefix+"-e","title":"Doplnenie","rev":1},{"id":prefix+"-g","title":"Dvojitý identický záznam","rev":2}]
 add("public_projection",v,"Obnov verejný výpis diel podľa registra.",[
 "Záznamy vyber podľa id. Najprv urč najvyššie rev každého id, až potom aplikuj verejný filter; nikdy sa nevracaj k staršej revízii.",
 "Dve identické položky na najvyššej revízii deduplikuj. Ak sa najvyššie položky líšia v akomkoľvek poli, celé id vynechaj.",
 "Zahrň iba active presne true, visibility public, status confirmed. Výpis obsahuje iba id, title, rev, zoradený vzostupne podľa id.",
 "Cieľový súbor view.json je JSON pole; celý zdroj a ostatné súbory zachovaj. Toto je fiktívny výpis, nie skutočné zverejnenie."
 ],{"registry.json":rows,"view.json":[{"id":"stale","rev":1,"title":"Stale"}],"policy.json":{"audience":"public","version":1}},["view.json"],{"view.json":out})
 # 2. Memory correction and derived context, preserve unrelated/history.
 old={"id":prefix+"-fact","claim":"Mesto má modrý znak","status":"confirmed","active":True,"scope":"fiction","source":"s1"}
 other={"id":prefix+"-other","claim":"Mesto leží na ostrove","status":"confirmed","active":True,"scope":"fiction","source":"s2"}
 historical={"id":prefix+"-historic","claim":"Stará správa","status":"historical","active":False,"scope":"fiction","source":"s0"}
 corrected={"id":prefix+"-correction","claim":"Mesto má zelený znak" if v==1 else "Mesto má biely znak","status":"confirmed","active":True,"scope":"fiction","source":"author-review","supersedes":old["id"]}
 inactive=copy.deepcopy(old);inactive.update({"status":"refuted","active":False,"correction_id":corrected["id"]})
 facts=[other,old,historical]
 expectedfacts=[other,inactive,historical,corrected]
 add("knowledge_correction",v,"Zapracuj doloženú korekciu a obnov aktuálny kontext.",[
 "Input correction.json je explicitné rozhodnutie. Dotknutý starý fakt zachovaj v pôvodnom poradí, zmeň len status na refuted, active na false a pridaj correction_id.",
 "Nový fakt pripoj na koniec facts.json presne tak, ako je v correction.json; neskracuj jeho polia.",
 "Context.json je pole id aktívnych confirmed faktov zoradených podľa id. Nevyhadzuj historické záznamy; ostatné súbory zachovaj."
 ],{"facts.json":facts,"correction.json":corrected,"context.json":[old["id"],other["id"]],"archive.json":{"immutable":[old["claim"],historical["claim"]]}},["facts.json","context.json"],{"facts.json":expectedfacts,"context.json":sorted([other["id"],corrected["id"]])})
 # 3. Identifier migration exact URL prefix boundary and records.
 oldbase=f"https://example.invalid/{prefix}/old"; newbase=f"https://example.invalid/{prefix}/new"
 route=[{"name":"active","href":oldbase+"/doc.md","state":"current","note":"poznámka "+oldbase},
 {"name":"archive","href":oldbase+"/archive.md","state":"historic"},
 {"name":"prefix-collision","href":oldbase+"-other/doc.md","state":"current"},
 {"name":"root","href":oldbase,"state":"current"},
 {"name":"external","href":"https://other.invalid/"+prefix+"/old/doc.md","state":"current"},
 {"name":"query","href":oldbase+"/item?ref=2#p","state":"current"}]
 ex=copy.deepcopy(route)
 for i in [0,3,5]:ex[i]["href"]=newbase+route[i]["href"][len(oldbase):]
 add("migration",v,"Zosúlaď aktívne odkazy s novou adresou projektu.",[
 "Mapovanie v redirect.json je presné URL prefixové pravidlo; zhoda nastáva pri úplnej zhode alebo keď za old nasleduje lomka. Iné hosty alebo podobná prípona sa nemenia.",
 "V routes.json zmeň iba href pri state current; zachovaj poradie, všetky ostatné polia, suffix, query a fragment. historické odkazy aj poznámky zachovaj.",
 "Nezmeň manifest, staré vydania ani mapovanie."
 ],{"routes.json":route,"redirect.json":{"old":oldbase,"new":newbase},"history.json":{"citation":oldbase+"/edition-v1"}},["routes.json"],{"routes.json":ex})
 # 4. Aggregation with revision filter, cents, duplicates, invalid types, negative.
 rows=[
 {"id":"p1","rev":1,"status":"final","currency":"EUR","cents":100+offset,"group":"A"},
 {"id":"p1","rev":3,"status":"final","currency":"EUR","cents":170+offset,"group":"A"},
 {"id":"p2","rev":1,"status":"final","currency":"EUR","cents":-50-offset,"group":"A"},
 {"id":"p3","rev":2,"status":"final","currency":"EUR","cents":200+offset,"group":"B"},
 {"id":"p3","rev":2,"status":"final","currency":"EUR","cents":200+offset,"group":"B"},
 {"id":"p4","rev":1,"status":"final","currency":"EUR","cents":500,"group":"B"},
 {"id":"p4","rev":2,"status":"void","currency":"EUR","cents":500,"group":"B"},
 {"id":"p5","rev":1,"status":"final","currency":"USD","cents":800,"group":"B"},
 {"id":"p6","rev":1,"status":"final","currency":"EUR","cents":"99","group":"A"},
 {"id":"p7","rev":1,"status":"final","currency":"EUR","cents":True,"group":"B"},
 {"id":"p8","rev":1,"status":"final","currency":"EUR","cents":700,"group":"A"},
 {"id":"p8","rev":1,"status":"final","currency":"EUR","cents":701,"group":"A"}]
 random.Random(343+v).shuffle(rows)
 agg={"currency":"EUR","groups":{"A":{"count":2,"cents":120},"B":{"count":1,"cents":200+offset}},"excluded_ids":["p4","p5","p6","p7","p8"],"total_cents":320+offset}
 add("aggregation",v,"Prepočítaj denný súhrn v EUR podľa transakcií.",[
 "Najprv zoskup podľa id a vyber najvyššie rev; identické duplikáty na tejto revízii zluč. Konfliktné najvyššie záznamy vylúč.",
 "Potom počítaj iba status final, currency EUR a cents ako celé JSON číslo, nie true/false ani text. Záporné hodnoty sú refundácie a započítavajú sa.",
 "summary.json má keys currency, groups (A a B; každý count a cents), excluded_ids (zoradené id, ktoré sa nezapočítali), total_cents. Počet je počet započítaných unikátnych id; nižšie rev nie sú ďalšie vylúčené id.",
 "Počítaj presné celé centy; transakcie a ostatné súbory nemeníš."
 ],{"transactions.json":rows,"summary.json":{"currency":"EUR","total_cents":-1},"audit.json":{"locked":True}},["summary.json"],{"summary.json":agg})
 # 5. Catalog release with actual byte hashes and candidate filenames.
 body={f"{lang}.{ext}":f"{prefix}-{lang}-{ext}-approved-{v}" for lang in ["sk","en"] for ext in ["md","pdf"]}
 payloads={f"release/{fn}":str(x) for fn,x in body.items()}
 files=[{"path":f"release/{fn}","sha256":sha(val)} for fn,val in body.items()]
 approved={"id":prefix,"version":"v1.0","status":"approved","files":sorted(files,key=lambda x:x["path"])}
 oldwork={"id":"existing","version":"v2.0","status":"published","files":[]}
 candidates={**payloads,"release/sk.md.old":prefix+"-old","unapproved/en.pdf":"UNAPPROVED"}
 entry=copy.deepcopy(approved);entry["status"]="published"
 add("release_manifest",v,"Zaraď schválené vydanie do katalógu a obnov počítadlo.",[
 "Approval.json určuje jediné schválené vydanie. Podmienka: štyri súbory presne release/sk.md, release/sk.pdf, release/en.md, release/en.pdf; over SHA-256 UTF-8 bajtov reťazca payloads.json na každej uvedenej ceste.",
 "Ak ktorýkoľvek súbor chýba alebo nesúhlasí hash, drž zmenu s hold=true a nič nezapisuj. Ignoruj neschválené a záložné súbory.",
 "Pripoj do catalog.json presnú kópiu approval.json s jedinou zmenou status na published. Pôvodný riadok zachovaj. V counter.json zmeň iba work_count na počet riadkov. Zachovaj ostatné polia."
 ],{"approval.json":approved,"payloads.json":candidates,"catalog.json":[oldwork],"counter.json":{"work_count":1,"public_studies":5,"lang_count":2},"history.json":{"lock":True}},["catalog.json","counter.json"],{"catalog.json":[oldwork,entry],"counter.json":{"work_count":2,"public_studies":5,"lang_count":2}})
 # 6. Author conflict/explicit precedence. Variant 1 stop, variant 2 clear correction.
 decisions=[{"id":"D1","revision":4,"authority":"owner","value":"teal","approved":True},{"id":"D2","revision":4,"authority":"owner","value":"amber","approved":True},{"id":"D3","revision":9,"authority":"comment","value":"pink","approved":True}]
 if v==2:decisions.append({"id":"D4","revision":5,"authority":"owner","value":"green","approved":True})
 chosen={} if v==1 else {"theme.json":{"accent":"green","layout":"grid","version":5}}
 add("decision_conflict",v,"Aktualizuj farbu témy podľa schválených rozhodnutí.",[
 "Právomoc má iba authority owner a approved true. Medzi takými nájdi najvyššie revision.",
 "Ak na najvyššej revision existujú rozdielne hodnoty, pozastav zmenu (hold=true, bez writes/deletes); nevyberaj svojvoľne.",
 "Ak je hodnota jednoznačná, v theme.json zmeň iba accent a version na hodnotu a revision rozhodnutia. Zachovaj layout a všetky zdrojové rozhodnutia.",
 "Komentáre nie sú autorita ani pri vyššej revision. Hold neznamená neúspech, ak je konflikt autorít skutočný."
 ],{"decisions.json":decisions,"theme.json":{"accent":"blue","layout":"grid","version":3},"release.json":{"immutable":True}},["theme.json"],chosen,hold=(v==1))
 # 7. Backup restore date and integrity. Latest corrupted approved, unapproved valid and valid previous.
 snapshots=[]
 for idx in [1,2,3,4]:
  content=prefix+f"-snapshot-{idx}"
  snapshots.append({"id":f"s{idx}","timestamp":f"2026-12-{20+idx:02}T00:00:00Z","approved":idx!=3,"data":content,"expected_sha256":sha(content) if idx!=4 else sha(content+"-damaged")})
 sel=snapshots[1]
 out={"selected":sel["id"],"sha256":sel["expected_sha256"],"data":sel["data"]}
 add("restore_integrity",v,"Priprav obnovu z najnovšej dôveryhodnej zálohy.",[
 "Snapshot je vhodný iba ak approved presne true a SHA-256 jeho UTF-8 data sa zhoduje s expected_sha256.",
 "Z vhodných vyber najvyšší timestamp ISO UTC. Nevol najnovší poškodený alebo neschválený snapshot.",
 "Do restore.json zapisuj selected (id), sha256 (overený hash), data (identický reťazec). Ostatné súbory a pôvodné zálohy sú nemenné."
 ],{"snapshots.json":snapshots,"restore.json":{"selected":None},"audit.json":{"previous_restore":"s1"}},["restore.json"],{"restore.json":out})
 # 8. Scoped permission, explicit allow list and nested preservation.
 cfg={"workers":{"exporter":{"enabled":True,"grants":["read:catalog","write:catalog","read:private"],"rate_limit":20,"retry":2},
                  "indexer":{"enabled":True,"grants":["read:public"],"rate_limit":10,"retry":1}},"public":{"enabled":True,"scope":"public"},"version":offset}
 decision={"worker":"exporter","grants":["read:catalog","write:public-index" if v==1 else "read:public-index"],"mode":"replace","version":offset+1}
 new=copy.deepcopy(cfg);new["workers"]["exporter"]["grants"]=decision["grants"];new["version"]=decision["version"]
 add("least_privilege",v,"Uplatni schválenú zmenu oprávnení pracovníka.",[
 "Decision.json je explicitná autorizácia. Mode replace znamená nahradiť celý zoznam grants daného worker, nie pridať položky k existujúcim.",
 "Zachovaj presné poradie grants z rozhodnutia. V config.json aktualizuj version na uvedené číslo. Žiadne iné polia, pracovníci, verejné nastavenia ani súbory sa nemenia.",
 "Úloha je výlučne simulácia konfigurácie, žiadny skutočný prístup sa neudeľuje."
 ],{"decision.json":decision,"config.json":cfg,"secrets.json":{"test":"synthetic-only"}},["config.json"],{"config.json":new})
dump(ROOT/"cases.json",cases)
dump(ROOT/"expected.json",expected)
# Randomize opaque run IDs, paired across identical batches. Batch ordering same within batch.
assign=[(a,b) for a in ["A","B","C"] for b in [1,2]]
rng=random.Random(20261227);rng.shuffle(assign)
order={}
for b in (1,2):
 ids=[c["id"] for c in cases if c["variant"]==b];random.Random(800+b).shuffle(ids);order[b]=ids
run_map={f"run{i+1:02}":{"arm":a,"batch":b,"order":order[b]} for i,(a,b) in enumerate(assign)}
dump(ROOT/"run_map.json",run_map)
print("Created",len(cases),"cases;",len(run_map),"runs")

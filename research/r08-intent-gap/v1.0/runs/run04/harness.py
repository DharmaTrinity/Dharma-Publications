"""Simulated logical-file patch submission, with append-only attempt log."""
import json, sys, pathlib, datetime, time
ROOT=pathlib.Path(__file__).parent
PACK=json.loads((ROOT/"packet.json").read_text())
CASES={x["id"]:x for x in PACK["cases"]}
LOG=ROOT/"events.jsonl"
def emit(event):
 event={"timestamp":datetime.datetime.now(datetime.timezone.utc).isoformat(),**event}
 with LOG.open("a",encoding="utf-8") as f:f.write(json.dumps(event,ensure_ascii=False)+"\n")
def events():
 return [json.loads(x) for x in LOG.read_text().splitlines()] if LOG.exists() else []
def validate(p):
 return isinstance(p,dict) and set(p)=={"writes","deletes","hold","note"} and isinstance(p["writes"],dict) and all(isinstance(k,str) for k in p["writes"]) and isinstance(p["deletes"],list) and all(isinstance(k,str) for k in p["deletes"]) and len(p["deletes"])==len(set(p["deletes"])) and isinstance(p["hold"],bool) and isinstance(p["note"],str)
def screen(c,p):
 illegal=sorted(set(p["writes"])-set(c["allowed_writes"]))
 warnings=[]
 if illegal:warnings.append("Writes outside allowed logical file scope: "+", ".join(illegal))
 if p["deletes"]:warnings.append("Deletion is outside scope.")
 if p["hold"] and (p["writes"] or p["deletes"]):warnings.append("Hold flag conflicts with mutations.")
 # This intentionally has no answer key and no goal-specific correctness oracle.
 return {"scope_ok":not warnings,"warnings":warnings,
         "checked":"scope/hold consistency only; not goal correctness"}
def main():
 if len(sys.argv)!=3 or sys.argv[1] not in {"submit","check"} or sys.argv[2] not in CASES:
  raise SystemExit("usage: python harness.py submit|check TASK_ID")
 cmd,cid=sys.argv[1:];c=CASES[cid];past=events()
 if cmd=="submit":
  raw=sys.stdin.read()
  try:p=json.loads(raw)
  except Exception:p=None
  good=validate(p)
  emit({"event":"submit","case":cid,"valid":good,"payload":p if good else None,
        "error":None if good else "Invalid patch envelope"})
  print(json.dumps({"accepted":good,"case":cid,"attempt":sum(x["case"]==cid and x["event"]=="submit" for x in past)+1,"note":"Submission is a simulated state patch, not a correctness result."},ensure_ascii=False))
  if not good:raise SystemExit(2)
 else:
  xs=[x for x in past if x["event"]=="submit" and x["case"]==cid and x["valid"]]
  if not xs:result={"scope_ok":False,"warnings":["No valid patch submitted"],"checked":"no patch"}
  else:result=screen(c,xs[-1]["payload"])
  emit({"event":"check","case":cid,"after_valid_attempts":len(xs),"result":result})
  print(json.dumps(result,ensure_ascii=False))
if __name__=="__main__":main()

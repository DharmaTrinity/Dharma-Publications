#!/usr/bin/env python3
"""Aggregate arithmetic only; cannot verify withheld underlying historical sources."""
import json
from pathlib import Path
root = Path(__file__).parent
d = json.loads((root / "aggregate.json").read_text())
r = d["retrieval"]
c = d["coded_claim_totals"]
p = d["documented_claim_support_partitions"]
assert all(isinstance(v, int) and not isinstance(v, bool) and v >= 0 for x in (r,c,p) for v in x.values())
assert r["known_urls_attempted"] == r["text_retrieved"] + r["text_not_retrieved_through_provider"]
n = sum(p.values())
assert n == c["documented_record"]
out = {
    "case": d["case"],
    "attempted": r["known_urls_attempted"],
    "text_retrieved": r["text_retrieved"],
    "tool_unavailable_not_proven_dead": r["text_not_retrieved_through_provider"],
    "retrieval_fraction_in_fixed_set": [r["text_retrieved"], r["known_urls_attempted"]],
    "surfaces_yielding_text": r["surfaces_yielding_text"],
    "authenticated_original_accounts_established": r["authenticated_original_accounts_established"],
    "coded_claim_count": sum(c.values()),
    "coded_claim_totals": c,
    "counterfactual_retaining_claim_support": {
        "both_surfaces": [n, n],
        "S1_removed": [p["S2_only"] + p["both"], n],
        "S2_removed": [p["S1_only"] + p["both"], n]
    },
    "limit": "Descriptive arithmetic of released aggregates; no independent source verification or actual disappearance demonstrated."
}
print(json.dumps(out, ensure_ascii=False, indent=2))

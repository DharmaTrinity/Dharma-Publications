"""Reproduce the R05 comparative arithmetic and hypothetical scenario stress test."""
import csv, json, pathlib, hashlib, sys, itertools
from decimal import Decimal as D
root=pathlib.Path(__file__).parent
path=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else root/"inputs.json"
raw=path.read_bytes()
a=json.loads(raw,parse_float=D)
ref=a["reference"]; cfg=a["scenario_assumptions"]
B=next(x for x in ref["sk"] if x["year"]==cfg["anchor_year"])
G0=D(cfg["gdp_reference_units"]); C0=B["contributions"]*G0/100; E0=B["spending"]*G0/100
T0=E0-C0
rate=D(cfg["effective_contribution_rate_multiplier"]); count=D(cfg["pensioner_count_multiplier"])
taxbase=cfg["broader_incremental_tax_base_share_of_scenario_gdp"]
assert G0==100 and rate==1 and count==1 and 0<taxbase<=1
def rounded(x):return float(x.quantize(D("0.0001")))
def calc(v):
    n,w,Y,b=(D(v[k]) for k in ["contributors","taxable_real_base_per_contributor","gdp","real_pension_per_recipient"])
    assert n>0 and w>=0 and Y>0 and b>=0
    C=C0*n*w*rate; E=E0*count*b; GDP=G0*Y
    gap=E-C; extra=gap-T0
    # positive incremental top-up holding reference non-contribution funding constant in real reference-GDP units
    levy=max(D(0),extra)/(GDP*taxbase)*100
    return {"id":v.get("id","grid"),"contributors_multiplier":float(n),"taxable_base_per_contributor_multiplier":float(w),
            "gdp_multiplier":float(Y),"per_pensioner_benefit_multiplier":float(b),
            "contributors_thousand":rounded(D(B["contributors_k"])*n),
            "support_per_100_pensioners":rounded(D(B["contributors_k"])*n/(D(B["pensioners_k"])*count)*100),
            "contribution_units":rounded(C),"spending_units":rounded(E),"gdp_units":rounded(GDP),
            "funding_gap_units":rounded(gap),"funding_gap_pct_of_scenario_gdp":rounded(gap/GDP*100),
            "contribution_coverage_pct":rounded(C/E*100) if E else None,
            "incremental_gap_vs_reference_units":rounded(extra),
            "incremental_gap_pct_of_scenario_gdp":rounded(extra/GDP*100),
            "illustrative_incremental_levy_pct_of_assumed_35pct_gdp_base":rounded(levy),
            "required_taxable_base_per_contributor_multiplier_to_keep_reference_transfer":rounded(max(D(0),E-T0)/(C0*n*rate)),
            "benefit_multiplier_if_no_incremental_transfer":rounded((C+T0)/(E0*count))}
scenarios=[calc(v) for v in cfg["scenarios"]]
g=cfg["sensitivity_grid"]
grid=[calc({"id":f"n{n}-w{w}","contributors":n,"taxable_real_base_per_contributor":w,"gdp":g["gdp"],"real_pension_per_recipient":g["real_pension_per_recipient"]}) for n,w in itertools.product(g["contributors"],g["taxable_real_base_per_contributor"])]
diversion=[{"share_redirected":float(d),"funded_contributions_units":rounded(C0*d),"remaining_public_contribution_units":rounded(C0*(1-d)),
            "immediate_gap_units":rounded(E0-C0*(1-d)),"additional_gap_units":rounded(C0*d)} for d in cfg["funded_transition_diversion_shares"]]
assert scenarios[0]["funding_gap_units"]==4.4
assert scenarios[0]["incremental_gap_vs_reference_units"]==0
assert scenarios[0]["benefit_multiplier_if_no_incremental_transfer"]==1
assert scenarios[1]["funding_gap_units"]<scenarios[0]["funding_gap_units"]
assert scenarios[2]["funding_gap_units"]>scenarios[0]["funding_gap_units"]
assert scenarios[2]["funding_gap_pct_of_scenario_gdp"]<scenarios[0]["funding_gap_pct_of_scenario_gdp"]
assert diversion[1]["additional_gap_units"]==1.7
assert len(grid)==20
result={"inputs_sha256":hashlib.sha256(raw).hexdigest(),"anchor_year":B["year"],"anchor_gdp_units":rounded(G0),"anchor_contribution_units":rounded(C0),"anchor_spending_units":rounded(E0),"anchor_calculated_gap_units":rounded(T0),"anchor_official_reported_gap_pct_gdp":rounded(-B["reported_balance"]),
        "sk_reference":[{**x,"calculated_positive_gap_pct_gdp":rounded(x["spending"]-x["contributions"])} for x in ref["sk"]],
        "scenarios":scenarios,"sensitivity_grid":grid,"funded_transition":diversion}
print(json.dumps(result,default=float,indent=2,ensure_ascii=False))

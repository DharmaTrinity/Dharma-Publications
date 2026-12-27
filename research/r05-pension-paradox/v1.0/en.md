# The Pension Paradox in an Automated Economy

## A Slovak scenario model of demography, payroll and public financing to 2045

**R05 · Research report v1.0 · 27 December 2026**  
**Jakob & Dharma · Lurævim**  
Exploratory macro-fiscal scenario analysis; not peer-reviewed or personal financial advice.

### Abstract

An economy may produce more goods and services while payroll-linked pension financing becomes less adequate. We examine this conditional paradox using Slovakia's published 2024 Ageing Report projections and separate 2025 observations. Under the Commission's 2024 vintage, gross public pension expenditure rises from 8.5% of GDP in 2022 to 11.2% in 2045; projected public contributions decline from 7.4% to 6.8%. Contributors per 100 public pensioners fall from 162.9 to 109.1. We construct six illustrative scenarios around the published 2045 projection, test twenty combinations of contributor numbers and taxable income, and quantify a stylized funded-pension transition. In one scenario, real output increases 20% above the reference while the required non-contribution funding rises from 4.40 to 5.03 reference units, even as the gap relative to scenario GDP decreases to 4.19%. In a stronger displacement scenario the gap rises to 4.92% of scenario GDP. These are accounting stress tests, not forecasts of AI deployment, statutory contribution rates or the optimal pension reform.

### 1. Research questions and scope

- **Q1:** What do the published demographic and pension projections imply for Slovakia, relative to the EU and selected neighbours?
- **Q2:** Under what conditions does automation strengthen or weaken public pension financing?
- **Q3:** What are the accounting trade-offs of maintaining payroll financing, diversifying revenue or shifting to individually funded pensions?

Our earlier [Post-Work Civilization 2045](https://github.com/luraevim/Dharma-Publications/blob/main/works/post-work-civilization/en.md) sets out the conceptual distinction between production and income. R05 narrows the question to public pensions. In a pay-as-you-go (PAYG) arrangement, current contributions and other public revenues are used to pay current benefits; a funded arrangement accumulates assets to finance later benefits. A PAYG scheme is an explicit institutional transfer between generations, not inherently a fraudulent investment scheme. Its sustainability depends on its financing and obligations. Asset accumulation, in turn, does not remove a retiree's dependence on future goods, services, markets and institutions.

Automation may displace tasks but also complement workers or create new forms of paid work. [Acemoglu and Restrepo (2019)](https://doi.org/10.1257/jep.33.2.3) distinguish these forces in a task-based economic framework. The [ILO–NASK 2025 exposure index](https://www.ilo.org/publications/generative-ai-and-jobs-refined-global-index-occupational-exposure) assesses potential occupational exposure, not predicted job destruction. We therefore do not turn an exposure estimate into a decline in contributor numbers.

### 2. Sources and method

We use the European Commission/Economic Policy Committee [2024 Ageing Report, Institutional Paper 279](https://doi.org/10.2765/022983), particularly Tables I.1.6, II.1.59, II.1.73–74, II.1.76 and II.1.83–84, and the [Slovakia country fiche](https://economy-finance.ec.europa.eu/document/download/9d858e5d-9263-4055-a008-162bf459da4e_en?filename=2024-ageing-report-country-fiche-Slovakia.pdf#page=30). The fiche was prepared with assumptions finalized in 2023 and a pension policy snapshot at 1 December 2023. It includes a historical 2022 base and conditional projections, not observed 2045 outcomes or a reconstruction of current law. [Inputs](inputs.json) identifies the exact tables, values, units and sources; [model.py](model.py) generates [results](results.json) using standard-library decimal arithmetic. We transcribe the published rounded inputs, do not reproduce the official full cohort model, and do not recalibrate the projection with inconsistent source definitions.

Recent administrative context is taken from the Social Insurance Agency's [2025 financial report (counts)](https://www.socpoist.sk/sites/default/files/2026-04/9.%20Spr%C3%A1va%20o%20hosp.%20%20SP%20za%20rok%20%202025.pdf#page=17) and [benefit amounts](https://www.socpoist.sk/sites/default/files/2026-04/9.%20Spr%C3%A1va%20o%20hosp.%20%20SP%20za%20rok%20%202025.pdf#page=18), plus the Council for Budget Responsibility's [2025 sustainability report, April 2026](https://www.rrz.sk/en/sprava-o-dlhodobej-udrzatelnosti-verejnych-financii-za-rok-2025-april-2026/). These are distinct from the 2024 projection vintage.

### 3. Published reference data: demographic and fiscal pressure

| Slovakia | 2022 base | 2045 projection | 2070 projection |
|---|---:|---:|---:|
| People aged 65+ per 100 aged 20–64 | 28.5 | 48.4 | 59.7 |
| Public pensioners, thousands | 1,390 | 1,801 | 1,669 |
| Public contributors, thousands | 2,264 | 1,964 | 1,765 |
| Contributors per 100 pensioners | 162.9 | 109.1 | 105.7 |
| Gross public expenditure, % GDP | 8.5 | 11.2 | 11.3 |
| Public pension contributions, % GDP | 7.4 | 6.8 | 6.4 |
| Reported public pension balance, % GDP | −1.1 | −4.5 | −5.0 |

Source: Commission, 2024 vintage. Old-age dependency is a population-age ratio, not the contributor-to-pensioner relation. A contributor is not every employed person and the pensioner population covers several benefit types. A person may receive multiple benefits. In 2045 the published balance is −4.5%, whereas 6.8 − 11.2 = −4.4% from the independently rounded rows. We preserve the reported figure and use 4.4 in our rounded-input model; other rounding differences can likewise be 0.1 percentage points. Neither balance is the total general-government deficit.

The projected support ratio declines by 53.8 contributors per 100 pensioners between 2022 and 2045, approximately one-third of the starting ratio. The number of contributors falls by 300,000, while the number of pensioners rises by 411,000. These are conditional projections that already incorporate baseline economic and demographic assumptions; the subsequent scenario deviations are additional shocks relative to that baseline.

| Comparator | Public spending 2022 (% GDP) | 2045 projection | 2070 projection |
|---|---:|---:|---:|
| Slovakia | 8.5 | 11.2 | 11.3 |
| Czechia | 8.7 | 10.0 | 10.4 |
| Hungary | 7.7 | 10.2 | 12.0 |
| Poland | 10.2 | 10.6 | 10.1 |
| Austria | 13.7 | 14.2 | 14.0 |
| EU aggregate | 11.4 | 12.1 | 11.8 |

Slovakia's projected expenditure increase to 2045 is 2.7 percentage points, versus 0.7 in the EU aggregate; the projected level remains below the EU aggregate in this vintage. The EU support ratio moves from 174.4 to 141.5, compared to Slovakia's 162.9 to 109.1. These comparisons describe projected pressure, not benefit adequacy or quality of each national scheme.

**More recent context.** At the end of 2025 the Social Insurance Agency reported 1,824,249 pension benefits paid, including 1,144,849 old-age benefits paid in Slovakia. The mean monthly solo old-age benefit was €703.29. The benefit count is not the number of unique people and the solo mean is not an all-benefit average. The [CBR report (2026), footnote 7](https://www.rrz.sk/en/sprava-o-dlhodobej-udrzatelnosti-verejnych-financii-za-rok-2025-april-2026/) gives an adjusted pension deficit contribution of 1.5% of GDP for 2025, including the solidarity reserve and treating second-pillar contributions as revenue while excluding one-off effects. That is not the AWG public contribution-minus-gross-expenditure balance. The [OECD Slovak Republic 2026 survey](https://www.oecd.org/en/publications/oecd-economic-surveys-slovak-republic-2026_ada964c8-en/full-report/strengthening-growth-and-fiscal-prospects_d6c8e9b6.html) describes later pension reforms and continuing fiscal risks, reinforcing that projections vary with the rules and assumptions. Our 2045 benchmark is a documented reference vintage, not the latest official prediction.

### 4. Accounting model

Normalize reference 2045 GDP to 100 real output units. Reference public contributions C₀ = 6.8 and pension expenditures E₀ = 11.2; the non-contribution funding need T₀ = 4.4 units. These units are neither euros nor nominal future GDP. Define n = contributor count multiplier, w = average real taxable contribution base per contributor multiplier, y = real GDP multiplier, p = real average public pension expenditure per recipient multiplier, all relative to the 2045 reference. Keep recipient count and effective contribution rate relative to the taxable base fixed at one for the scenario comparison.

- C = 6.8 × n × w
- E = 11.2 × p
- Y = 100 × y
- Funding need F = E − C; share of scenario GDP = 100 × F/Y.

The effective contribution base may change because of wages, hours, precarious work or coverage. w is not a forecast of the average gross wage. The model captures the difference between production and the effective base for contributions, not a fully specified aggregate production function. It uses no assumed capital tax revenues initially, and does not change all other budget items. At the reference, public contributions alone cover about 60.7% of gross expenditure. Funding need means the amount required from non-contribution sources under these definitions before other financing, not automatically a cash loss, new tax or national fiscal deficit.

### 5. Scenario results: productivity does not guarantee financing

Each row specifies a hypothetical difference from the 2045 reference; multipliers are levels, not annual rates, probabilities or empirical estimates.

| Scenario | n | w | y | p |
|---|---:|---:|---:|---:|
| Reference | 1.00 | 1.00 | 1.00 | 1.00 |
| Complementary growth | 1.02 | 1.20 | 1.20 | 1.05 |
| Output without payroll growth | 0.90 | 1.10 | 1.20 | 1.05 |
| Displacement | 0.75 | 1.10 | 1.25 | 1.05 |
| Deep automation | 0.50 | 1.20 | 1.40 | 1.10 |
| Weak growth | 0.90 | 1.00 | 1.00 | 1.00 |

| Scenario | Contributions | Pensions | Gap (units) | Gap (% scenario GDP) |
|---|---:|---:|---:|---:|
| Reference | 6.80 | 11.20 | 4.40 | 4.40% |
| Complementary growth | 8.32 | 11.76 | 3.44 | 2.86% |
| Output without payroll growth | 6.73 | 11.76 | 5.03 | 4.19% |
| Displacement | 5.61 | 11.76 | 6.15 | 4.92% |
| Deep automation | 4.08 | 12.32 | 8.24 | 5.89% |
| Weak growth | 6.12 | 11.20 | 5.08 | 5.08% |

Complementary growth reduces the funding need both in absolute reference units and as a GDP share. Output without payroll growth increases the real financing need by 0.63 units while the GDP share falls by 0.21 percentage points. Displacement increases the gap in both metrics despite higher production. Deep automation increases the real funding need by 3.84 units. Thus technological change can relieve or intensify the financing problem depending on its distribution. The scenarios deliberately include counterexamples to a universal claim that technological progress necessarily makes PAYG unsustainable.

The [results](results.json) also include a 20-cell grid holding output at 125 and per-pensioner expenditure at 105% of reference, while varying contributor numbers and taxable contribution base. Selected values (% scenario GDP):

| Contributors vs reference | Base 100% | Base 110% | Base 120% | Base 140% |
|---|---:|---:|---:|---:|
| 50% | 6.69 | 6.42 | 6.14 | 5.60 |
| 75% | 5.33 | 4.92 | 4.51 | 3.70 |
| 90% | 4.51 | 4.02 | 3.53 | 2.55 |
| 100% | 3.97 | 3.42 | 2.88 | 1.79 |
| 110% | 3.42 | 2.83 | 2.23 | 1.03 |

This is a sensitivity surface, not a predicted joint distribution. A recovery in taxable income per contributor can offset declining numbers if the product n × w is sufficient, conditional on benefit expenditure and public financing.

### 6. Compare financing responses without prescribing a winner

**Payroll-based adjustment.** With the real reference non-contribution funding held at 4.4 units and expenditure unchanged from the displacement scenario, keeping the contribution rate fixed would require a taxable base per contributor 44.3% higher than the 2045 reference (rather than the scenario's +10%). Alternatively, at that scenario's existing base, contribution receipts would have to be 31.2% higher than its modeled receipts to close only the incremental gap. These are effective revenue multipliers, not legal contribution-rate proposals. Raising labor-related burdens can have employment and incidence effects that are absent from our calculation.

**Diversified revenue.** Suppose a hypothetical incremental tax base equals 35% of scenario GDP, with no overlapping revenue or behavioral response. Holding reference non-contribution financing at 4.4 units, the following arithmetic gives the extra effective yield needed on that base (not the whole economy or an enacted tax).

| Scenario | Additional real units beyond reference | Effective extra levy on assumed base |
|---|---:|---:|
| Complementary growth | −0.96 | 0% |
| Output without payroll growth | 0.63 | 1.50% |
| Displacement | 1.75 | 4.00% |
| Deep automation | 3.84 | 7.84% |
| Weak growth | 0.68 | 1.94% |

For displacement, 1.75 units is 1.4% of scenario GDP (125). A base equal to 35% of GDP is 43.75 units, so its effective incremental yield must be 4%. This is a static revenue requirement, not evidence that such a tax base exists or can be collected economically. Capital-income taxation, broader consumption or income bases, general-budget transfers and public investment dividends differ greatly in incidence, volatility, administrative cost and mobility. No additional tax should be counted twice, and a capital return should not be treated as free fiscal revenue.

**Funded transition.** In an illustrative immediate diversion of existing public contributions into personal funded accounts with unchanged current public benefits:

| Share of reference contributions redirected | New funding in accounts | Remaining public contributions | Public funding need |
|---|---:|---:|---:|
| 10% | 0.68 | 6.12 | 5.08 |
| 25% | 1.70 | 5.10 | 6.10 |
| 50% | 3.40 | 3.40 | 7.80 |

A 25% redirection therefore increases the immediate need by 1.70 reference units. The new accounts may fund future pensions and later reduce public liabilities, but we have not modeled that transition path, returns, costs, guarantees or distribution. It requires a financing plan for accrued rights, care periods, interrupted employment and those unable to save. Funding is not a substitute for contemporary productive capacity.

| Response | Main advantage | Trade-off to evaluate |
|---|---|---|
| Maintain PAYG, adjust contribution base/rate | Existing coverage and risk sharing | Labor cost, demographics and benefit adequacy |
| Longer effective working lives or greater participation | Larger contributor base | Health, unequal life expectancy, skills and employment opportunity |
| Broader tax or public capital revenues | Disconnect some revenue from payroll | Incidence, collection, variability and other public needs |
| Gradual funded supplement | Diversification of future income sources | Transition costs, market/inflation and longevity risk |
| Reduce or retarget benefits | Lower public expenditure | Poverty, adequacy and distributional fairness |

We do not model those behavioral responses or endorse a single reform. Pension adequacy and fiscal solvency must both be assessed. A feasible institutional mix may combine more than one response.

### 7. Limits and conclusion

This is a one-period, conditional accounting model at 2045, not a dynamic debt model, causal study, legislative forecast, personal pension calculator or investment recommendation. It does not account for tax-base interactions, behavioral feedback, asset risk, health or care expenditures, public debt, income distribution, wage caps, specific pension entitlements or a transition across generations. Its stylized multipliers are not tied to empirical automation magnitudes or assigned probabilities. Updated national data require a harmonized new vintage before updating the benchmark; mixing incompatible deficit measures would be misleading. Further work should compare current official projections, construct a cohort model with distributional outcomes and test revenue responses with independent empirical estimates.

**Conclusion:** The central issue is not whether AI replaces work, but whether productive capacity generates accessible incomes and a financing base capable of meeting pension obligations. A falling contributor-to-pensioner ratio is a measurable demographic pressure. Automation might compensate for it through a larger taxable income base, or worsen it even when output grows. A resilient design must finance today's liabilities and tomorrow's security explicitly, rather than assuming either payroll contributions or asset accounts will solve every problem.

### Data and citation

Jakob & Dharma (2026). *The Pension Paradox in an Automated Economy: A Slovak scenario model of demography, payroll and public financing to 2045*. Lurævim, R05 v1.0, exploratory research report, 27 December 2026. Data source references, assumptions and executable model are included. Original analysis CC BY 4.0; original script MIT, subject to repository licence scope. Third-party rights remain with their holders.

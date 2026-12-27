# R05 — The Pension Paradox in an Automated Economy / Dôchodkový paradox v automatizovanej ekonomike

**Version 1.0 · 2026-12-27 · Jakob & Dharma (Lurævim)**

- [English PDF](en.pdf) · [English Markdown](en.md)
- [Slovenské PDF](sk.pdf) · [Slovenský Markdown](sk.md)
- [Source data and scenario assumptions / Zdrojové dáta a predpoklady](inputs.json) · [Model](model.py) · [Results / Výsledky](results.json) · [SHA-256](SHA256SUMS)
- [2024 Ageing Report](https://doi.org/10.2765/022983) · [2025 CBR sustainability key conclusions (2026)](https://www.rrz.sk/en/sprava-o-dlhodobej-udrzatelnosti-verejnych-financii-za-rok-2025-april-2026/)

Exploratory one-period scenario analysis, not peer-reviewed. The model uses the 2024 Ageing Report projection vintage and normalizes its projected 2045 GDP to 100. Separate 2025 observations provide context only. Multipliers are hypothetical; they are not forecasts, statutory rates or personal financial advice. / Exploračná scenárová analýza jedného obdobia, bez externého recenzného konania. Model vychádza z projekčnej revízie Ageing Report 2024 a normalizuje jej projektované HDP roku 2045 na 100. Samostatné pozorovania z roku 2025 slúžia len ako kontext. Násobky sú hypotetické, nie prognózy, zákonné sadzby ani osobné finančné poradenstvo.

Reproduce the numeric calculations with Python 3 standard library. / Číselné výpočty reprodukovať štandardnou knižnicou Python 3.

```sh
python3 model.py > reproduced.json
diff -u results.json reproduced.json
sha256sum -c SHA256SUMS
```

All source tables and units are specified in inputs.json. The 2045 official expenditure and contributions are rounded independently; their difference (4.4 units) differs from the published balance (gap 4.5% GDP). Both are retained. The model is not a reconstruction of the Commission's cohort model, nor does it combine incompatible definitions from the CBR report. / Všetky zdrojové tabuľky a jednotky sú uvedené v inputs.json. Oficiálne výdavky a príspevky 2045 sú nezávisle zaokrúhlené; ich rozdiel (4,4 jednotky) sa líši od publikovaného salda (medzera 4,5 % HDP). Obe hodnoty zachovávame. Model nie je rekonštrukciou kohortového modelu EK ani nekombinuje nekompatibilné definície správy RRZ.

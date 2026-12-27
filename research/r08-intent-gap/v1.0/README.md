# R08 – The Intent Gap / Medzera medzi zámerom a výsledkom

**Exploratory pilot / Exploračný pilot · v1.0 · Jakob & Dharma · 2026-12-27**

- Slovak / Slovenčina: [Markdown](sk.md) · [PDF](sk.pdf)
- English / Angličtina: [Markdown](en.md) · [PDF](en.pdf)
- [Preregistration / Predregistrácia](frozen/PROTOCOL.md) · [Frozen SHA-256 manifest](frozen/SHA256SUMS)
- [Case inputs](frozen/cases.json) · [Reference outcomes](frozen/expected.json) · [Run assignments](frozen/run_map.json)
- [Deterministic scorer](frozen/score.py) · [Results and complete per-case metrics](results.json)
- Runs: run01–run06 under runs/, each containing packet.json, harness.py, events.jsonl. All 96 actual simulator events are included. No external actions were executed.
- [Package checksums](SHA256SUMS)

## Reproduction / Reprodukcia
From the package root:
```sh
sha256sum -c SHA256SUMS
sha256sum -c frozen/SHA256SUMS
python3 frozen/score.py > reproduced.json
cmp results.json reproduced.json
```

All inputs, packets, and expected outputs were frozen before running the six separate model-agent sessions. Reproducing scoring from recorded patches is deterministic; reproducing model generations is not guaranteed. To regenerate the cases or packets use a fresh copy, not the original recorded evidence. The observed 16/16 in every condition shows a ceiling effect and no measured difference, not equivalence or general effectiveness. A and B voluntarily used every available generic scope check; in C it was explicit. This is a fictional simulation, not a deployment evaluation or a peer-reviewed study. It contains no personal data, private records, or third-party assets.

Všetkých 48 výstupov splnilo fixované kritériá; režimy nedokážeme rozlíšiť. Záznamy prípadu sa nesmú nahrádzať novými výstupmi. Žiadne osobné údaje ani skutočné externé zásahy.

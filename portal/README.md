# Lurævim · portable website

The portable site consists of [index.html](index.html) and [public-index.json](public-index.json), matching the static [Lurævim website](https://luraevim.lonesorbet512.chatgpt.site). The library lists eight bilingual works (16 PDFs, 16 Markdown files), seven separately versioned bilingual research studies (14 PDFs, 14 Markdown files) and the living Synthetic Culture Observatory. All CSS and JavaScript are inline. No external runtime dependencies, credentials or private archive data are needed. Open index.html locally or host both files in the same static directory. Publication and research links point to the public GitHub repositories.

## Public index / Verejný index

[public-index.json](public-index.json) is a public-only, machine-readable discovery manifest for human and AI readers. It links to released works, study evidence, methods and checksums, and the 18 public Observatory datasets. Each file entry includes its repository path, human-facing GitHub URL and direct raw URL. The canonical library catalogue and the linked source data remain authoritative; registry statistics are dated observations.

Update this index when a public edition, study, linked dataset or reported snapshot changes. Keep the GitHub copy and deployed `/public-index.json` byte-identical. Do not copy private archives or unpublished materials into the public manifest. Revisions to the index do not revise any published manuscript or study.

## Public guides and evidence / Verejné príručky a dôkazy

[Reading guide / Sprievodca](READING-GUIDE.md) · [Technical architecture / Technická architektúra](DHARMA-ARCHITECTURE.md) · [Evidence register / Register dôkazov](EVIDENCE-REGISTER.md) · [Experiments / Experimenty](EXPERIMENTS.md) · [Open review / Otvorená kritika](../CONTRIBUTING.md).

The new `public_guides` entries link to versioned documentation with SHA-256; each study's `evidence_status` records the type, observed evidence and limitations without modifying the released package. Refresh these summaries when actual results change. / Nové záznamy `public_guides` odkazujú na verzovanú dokumentáciu so SHA-256; `evidence_status` každej štúdie eviduje typ, pozorované dôkazy a limity bez zásahu do vydaného balíka. Pri zmene výsledkov aktualizujte prehľady.

## Slovensky

Prenosný portál obsahuje osem dvojjazyčných diel, sedem samostatných verejných štúdií a živé observatórium. Spoločný JSON index slúži na orientáciu v publikáciách, štúdiách, dôkazoch a verejných dátach. Dátumované štatistiky nie sú živý súpis; autoritatívne zostávajú pôvodné zdroje a edície v repozitároch.

## Synthetic Culture — Case Studies / Prípadové štúdie

The Observatory includes a distinct bilingual work-level case-study series, beginning with SC–001 and SC–002 (v1.0, 31 December 2026). It is indexed separately under `observatory.case_studies` in the public JSON manifest, not included in the eight library works, seven research reports or the 18 dataset counts. / Samostatná séria dvojjazyčných kultúrnych rozborov nie je započítaná do knižničných diel, výskumných správ ani 18 datasetov. [Case-study catalogue / Katalóg](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/main/case-studies/README.md).

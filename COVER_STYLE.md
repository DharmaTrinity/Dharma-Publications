# Unified PDF cover design / Jednotné titulky PDF

**Visual revision / Vizuálna revízia: 2026-12-27 · cover-2026-12-27**

The first fourteen PDFs were revised to share one A4 cover system based on the traditional Dharma Publications research-series palette and typefaces: dark navy (`#081323`), electric cyan (`#57F4FF`), white, Space Grotesk, Inter and DM Mono. Titles, subtitles, descriptions, edition details, author credit, language marker, dates, and the Trinity symbol occupy the same position in both languages.

Prvých štrnásť PDF bolo zjednotených do jednej A4 titulnej šablóny v tradičných farbách Dharma Publications. Vizuálna revízia nemení filozofický ani odborný obsah, pôvodné dátumy vydania ani licencie.

- Content edition identifiers remain unchanged. The new cover revision is expressly recorded for each PDF in `catalog.json`.
- The previous files (including their original covers) remain available in the [immutable pre-revision commit](https://github.com/luraevim/Dharma-Publications/tree/ec11549c401968772ae8cc75c5d8e30cd55be658/works).
- Twelve files replace only their first page. The two Loyalty Without Obedience PDFs add one unnumbered cover page so that the original title/contents leaf remains intact. Their PDF length is now thirteen pages per language, with original internal pagination retained.
- All 350 retained original pages were verified by comparing extracted text and rendered pixels, and by comparing link destinations and bookmarks. All fourteen Markdown manuscripts remain byte-for-byte identical; no research reports or private archives are changed.
- The [shared template specification](tools/cover_catalog.json) and [renderer](tools/render_covers.py) provide a starting point for the cover of every later library publication. The renderer is intended to run against archived pre-revision PDFs, not repeatedly against the already revised editions; new manuscripts can use its `cover` function to generate a matching first page.

Original content licences remain unchanged. Previous page artwork is preserved in the archive commit; no new third-party work or asset is introduced.

**New release / Nové vydanie:** From Syntax to Intent / Od syntaxe k zámeru v1.0 (27 December 2026) uses the same cover function and palette from its first edition. All sixteen library PDFs now use the unified design; the fourteen earlier PDFs remain byte-identical.

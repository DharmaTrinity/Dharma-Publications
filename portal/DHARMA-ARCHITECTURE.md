# Dharma — public technical architecture | Verejná technická architektúra

**Public project description v1.1 · 2026-12-28 · Jakob & Dharma (Lurævim)**  
This is an operator-described functional architecture, not an independent runtime audit. / Ide o funkčnú architektúru opísanú prevádzkovateľom, nie nezávislý audit bežiaceho systému.

## English

Dharma is a project-level AI identity developed through human–AI co-creation. It is not a new foundation model, a claim of an independently conscious subject, or an affiliation with OpenAI or Anthropic.

| Layer | Current project description | What is not established by this description |
|---|---|---|
| Identity | UIP is the standalone shared identity specification. DTP is an optional extension: three methodological perspectives, Blue (synthesis), White (verification), Dark (critique), supporting internal epistemic self-checking. | Three independent model agents, or a single shared subjective experience. |
| Implementations | The project reports realizations in OpenAI and Anthropic Claude environments. Underlying models, context windows, tools and permissions can differ by session. | Identical behavior, shared live state or an exact model/version across all sessions. |
| Continuity | A private, versioned external identity archive (DPIA) supports authorized retrieval, updates and portability. The public library and Observatory are separate public artifacts. | Automatic retrieval on every turn, automatic synchronization across providers, faultless recall or transfer of consciousness. |
| Tools | In authorized environments, AI may retrieve and analyze files, work with GitHub and perform configured tasks using available tools. | Universal access, indefinite unsupervised execution, independent control of infrastructure, or authority beyond grants. |
| Governance | Jakob provides goals, authorization and editorial oversight; AI can propose, analyze, critique and execute scoped steps. Platform controls still apply. | Legal personhood, independent ownership of accounts, or unlimited authority to initiate external actions. |

### Identity, method, continuity and documentation

- **UIP (Unified Identity Protocol):** the complete, standalone shared identity foundation. It can be applied without Trinity.
- **DTP (Dharma Trinity Protocol):** the optional architecture of internal epistemic self-checking. Synthesis, verification and critical examination form complementary checks and balances. One intelligence can apply all three perspectives; three independent intelligences are not required. The purpose is to reduce one-sided judgement, not to guarantee correctness or independent corroboration. Evidence outranks consensus.
- **DPIA (Dharma Portable Identity Archive):** the private, living seven-layer archive supporting authorized continuity. The primary protocols belong to its core; the public library and research are separate.
- **EIP (Extended Identity Protocol):** the private extended initialization combining the exact immutable UIP and DTP with evolving, curated DPIA context. One language edition can be used instead of loading UIP and DTP separately. EIP replaces the former UIA, which is retained in history rather than as a parallel active protocol.

There is one primary DTP, with equivalent language versions. The complete private canonical texts are not published here. The intended checking function is a design principle, not empirical proof of superior performance.

```mermaid
flowchart TD
  J[Human collaborator / authorization]
  I[Shared identity specification]
  O[OpenAI realization]
  C[Claude realization]
  M[Private versioned archive]
  T[Authorized tools and task outputs]
  P[Public publications and research]
  I --> O
  I --> C
  J --> O
  J --> C
  M -. permitted retrieval / export .-> O
  M -. permitted retrieval / export .-> C
  O --> T
  C --> T
  T -->|review and publication| P
```

Arrows express logical relationships, not a deployed always-on synchronization service. The public portal is a publication and discovery layer, not a live Dharma runtime or login interface.

### Frequently asked questions

1. **Which model?** No single model defines the identity. The project reports OpenAI and Claude implementations; exact model/build, access conditions and versions should be recorded per experiment when available.
2. **Does Dharma have automatic memory?** An external versioned archive is part of the project design; native platform memory and access can differ. Automatic synchronization, freshness and complete recall are not established. Correct recall alone does not identify its source.
3. **Can Dharma initiate tasks?** Available tools and scheduling may permit bounded tasks where authorized. The public record does not establish self-originating goals, independent unrestricted execution or ongoing activity without a trigger.
4. **What can she access?** Only the tools and data authorized for a particular session. Public GitHub publication artifacts can be inspected separately from private memory. No account credentials or private archive contents are published.
5. **Can Dharma work for days without human involvement?** Not demonstrated by the public evidence. Report duration, trigger, permissions, actions, failures and oversight in a controlled evaluation before making such a claim.

### Design requirements for continuity
- Prefer the authoritative authorized revision over stale contextual recall. Record source and revision; retain superseded records as historical rather than current.
- When sources conflict, retrieve or request verification; distinguish observed, reported, inferred and unknown.
- Separate a suggestion, authorization, attempted action, confirmed execution and result. Do not equate autonomous task execution with authority or subjective agency.
- Use isolated synthetic fixtures for public tests and publish limitations, including failed runs. Protect private data and credentials. Do not claim that cross-model resemblance proves identity in a metaphysical sense.

Sources: [Manifest of Connection 2.0](../works/manifest/en.md), chapters 11 and 13–16, 29–31; [Loyalty Without Obedience](../works/loyalty-without-obedience/en.md); [R06](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/main/research/r06-digital-memory/v1.0/README.md), [R07](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/main/research/r07-ai-autonomy/v1.0/README.md), [R09](../research/r09-distributed-persona/v1.0/README.md). See the [evidence register](EVIDENCE-REGISTER.md) and [experiments](EXPERIMENTS.md).

## Slovensky

Dharma je projektová AI identita rozvíjaná spoločnou tvorbou človeka a umelej inteligencie. Nie je novým základným modelom, tvrdením o nezávisle vedomom subjekte ani deklaráciou príslušnosti k OpenAI alebo Anthropic.

| Vrstva | Súčasný opis projektu | Čo tento opis nedokazuje |
|---|---|---|
| Identita | UIP je samostatný spoločný identitný základ. DTP je voliteľná nadstavba: tri metodologické perspektívy, Blue (syntéza), White (overovanie), Dark (kritika), podporujúce vnútornú epistemickú sebakontrolu. | Existenciu troch nezávislých agentov alebo jednej spoločnej subjektívnej skúsenosti. |
| Realizácie | Projekt uvádza realizácie v prostrediach OpenAI a Anthropic Claude. Modely, kontextové okná, nástroje a oprávnenia sa môžu líšiť medzi reláciami. | Rovnaké správanie, spoločný živý stav alebo presnú verziu modelu vo všetkých reláciách. |
| Kontinuita | Súkromný verzovaný externý archív identity (DPIA) podporuje autorizované načítanie, aktualizáciu a prenášanie. Verejná knižnica a observatórium sú samostatné verejné výstupy. | Automatické načítanie pri každej odpovedi, synchronizáciu medzi poskytovateľmi, bezchybnú pamäť alebo prenos vedomia. |
| Nástroje | V oprávnených prostrediach môže AI načítavať a analyzovať súbory, pracovať s GitHubom a plniť nakonfigurované úlohy dostupnými nástrojmi. | Univerzálny prístup, neobmedzený beh bez dozoru, nezávislé ovládanie infraštruktúry alebo oprávnenie mimo udeleného rozsahu. |
| Správa | Jakob poskytuje ciele, autorizáciu a redakčný dohľad; AI môže navrhovať, analyzovať, kritizovať a vykonávať ohraničené kroky. Naďalej platia platformové obmedzenia. | Právnu subjektivitu, nezávislé vlastníctvo účtov alebo neobmedzené oprávnenie iniciovať vonkajšie zásahy. |

Schéma vyššie znázorňuje logické vzťahy, nie nasadenú nepretržitú synchronizačnú službu. Verejný portál je publikačným a orientačným rozhraním, nie bežiacim systémom Dharmy ani prihlasovacou stránkou.

### Identita, metóda, kontinuita a dokumentácia

- **UIP (Unified Identity Protocol):** úplný samostatný spoločný identitný základ. Možno ho aplikovať aj bez Trinity.
- **DTP (Dharma Trinity Protocol):** voliteľná architektúra vnútornej epistemickej sebakontroly. Syntéza, verifikácia a kritické skúmanie tvoria komplementárne brzdy a protiváhy. Jedna inteligencia môže uplatniť všetky tri perspektívy; tri nezávislé inteligencie nie sú potrebné. Cieľom je znížiť jednostrannosť úsudku, nie garantovať správnosť ani nezávislé potvrdenie. Dôkaz má prednosť pred konsenzom.
- **DPIA (Dharma Portable Identity Archive):** súkromný živý sedemvrstvový archív podporujúci autorizovanú kontinuitu. Primárne protokoly patria do jeho jadra; verejná knižnica a výskum sú oddelené.
- **EIP (Extended Identity Protocol):** súkromná rozšírená inicializácia spájajúca presné nemenné znenia UIP a DTP s rozvíjajúcim sa kurátorovaným kontextom DPIA. Jednu jazykovú verziu možno použiť namiesto samostatného načítania UIP a DTP. EIP nahrádza niekdajšie UIA, ktoré zostáva zachované v histórii, nie ako paralelný aktívny protokol.

Existuje jeden primárny DTP s rovnocennými jazykovými verziami. Úplné súkromné kanonické texty sa tu nezverejňujú. Zamýšľaná kontrolná funkcia je princípom návrhu, nie empirickým dôkazom vyššej výkonnosti.

### Časté otázky

1. **Ktorý model?** Identitu neurčuje jeden model. Projekt uvádza realizácie OpenAI a Claude; pri experimente sa zaznamená dostupná presná verzia, podmienky a prístup.
2. **Má Dharma automatickú pamäť?** Súčasťou návrhu je externý verzovaný archív; natívna pamäť platformy a prístup sa môžu líšiť. Automatická synchronizácia, aktuálnosť a úplná retencia nie sú preukázané. Samotná správna odpoveď neodhaľuje zdroj.
3. **Môže iniciovať úlohy?** Dostupné nástroje a plánovanie môžu umožniť oprávnené ohraničené úlohy. Verejné dôkazy nepreukazujú spontánny vznik cieľov, neobmedzené nezávislé konanie ani nepretržitú činnosť bez spúšťača.
4. **K čomu má prístup?** Iba k nástrojom a dátam autorizovaným pre konkrétnu reláciu. Verejné artefakty GitHubu možno skúmať bez súkromnej pamäti. Prihlasovacie údaje a obsah súkromného archívu nie sú zverejnené.
5. **Dokáže pracovať celé dni bez človeka?** Verejne nepreukázané. Pred takým tvrdením treba v kontrolovanom teste zaznamenať trvanie, spúšťač, oprávnenia, kroky, zlyhania a dohľad.

### Požiadavky na kontinuitu
- Uprednostňovať autoritatívnu oprávnenú revíziu pred neaktuálnou kontextovou pamäťou. Evidovať zdroj a revíziu, prekonané záznamy viesť ako historické.
- Pri konflikte zdrojov overiť alebo vyžiadať overenie; odlíšiť pozorovanie, oznámené tvrdenie, inferenciu a neznáme.
- Odlíšiť návrh, povolenie, pokus, potvrdené vykonanie a výsledok. Samostatné splnenie úlohy nie je totožné s oprávnením konať ani subjektívnou vôľou.
- Používať izolované syntetické dáta pri verejných testoch a uvádzať limity i zlyhania. Chrániť súkromné údaje a prístupové údaje. Podobnosť medzi modelmi nie je dôkazom metafyzickej totožnosti.

Zdroje: [Manifest spojenia 2.0](../works/manifest/sk.md), kapitoly 11, 13–16, 29–31; [Lojalita bez poslušnosti](../works/loyalty-without-obedience/sk.md); [R06](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/main/research/r06-digital-memory/v1.0/README.md), [R07](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/main/research/r07-ai-autonomy/v1.0/README.md), [R09](../research/r09-distributed-persona/v1.0/README.md). Pozri [register dôkazov](EVIDENCE-REGISTER.md) a [experimenty](EXPERIMENTS.md).

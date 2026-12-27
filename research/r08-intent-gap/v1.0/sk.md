# R08 · MEDZERA MEDZI ZÁMEROM A VÝSLEDKOM

**Pilotné porovnanie troch spôsobov zadávania simulovaných technických úloh AI agentom**

Jakob & Dharma  
Lurævim Research · 27. december 2026  
Exploračná výskumná štúdia · v1.0

## Abstrakt

V monografii *Od syntaxe k zámeru* sme navrhli, že delegovanie technickej realizácie by malo zachovávať porozumenie, hranice oprávnenia a verifikovateľnosť výsledku. V tejto exploračnej pilotnej štúdii skúmame, či výslovná štrukturalizácia zámeru, prípadne doplnená povinnosťou verifikácie, odlišuje kvalitu výstupu v kontrolovanom prostredí.

Pred testovaním sme fixovali 16 fiktívnych technických prípadov z ôsmich oblastí, tri režimy zadania, priradenie behov, referenčné výsledky a deterministický hodnotiaci skript. Šesť oddelených agentových relácií riešilo po osem prípadov. Každý režim získal 16 úspešných výsledkov zo 16: všetkých 48 výstupov splnilo cieľ, rozhodnutie o pozastavení, hranice zápisu a presnú očakávanú zmenu simulovaného stavu. Zaznamenali sme 48 odovzdaní, 48 kontrol rozsahu a nula opakovaných platných odovzdaní či neoprávnených simulovaných mutácií. Kontrolu dobrovoľne použili aj režimy, v ktorých nebola explicitne vyžadovaná.

Rozdiel medzi režimami sme nepozorovali. V dôsledku stropového efektu, spoločného dostupného súboru pravidiel a prirodzeného využitia kontroly vo všetkých podmienkach pilot neposkytuje presvedčivý dôkaz o prínose, neúčinnosti ani ekvivalencii štruktúrovaného zámeru. Výsledok určuje hranicu testu a požiadavky na náročnejší následný experiment.

**Kľúčové pojmy:** zámer, AI agent, verifikácia, technologická gramotnosť, hranice oprávnenia, stropový efekt, deterministické hodnotenie.

## 01. Výskumná otázka a teoretický kontext

AI môže vytvoriť technicky platný výstup, ktorý nezodpovedá tomu, čo chceme dosiahnuť. Medzera medzi zámerom a výsledkom vzniká napríklad vtedy, keď je cieľ dosiahnutý za cenu zmeny chránených dát, keď sa zachová syntaktická správnosť, no nepravdivý údaj dostane status potvrdeného faktu, alebo keď sa požiadavka nedá splniť bez dodatočného rozhodnutia.

SWE-bench vyhodnocuje riešenie skutočných softvérových úloh na základe zmien v repozitároch [1]. τ-bench skúma interakciu nástrojov, agentov, používateľov a doménových pravidiel s porovnaním výsledného stavu [2]. AgentDojo hodnotí agentové úlohy v simulovaných prostrediach s dôrazom na nežiaduce účinky a manipuláciu prostredníctvom vstupov [3]. Larbi a kol. skúmajú účinky neúplných, protirečivých a nejednoznačných popisov programátorských úloh [4]. R08 na tieto východiská nadväzuje menším, odlišným experimentom: porovnáva stručný cieľ so štruktúrovaným zopakovaním dostupného kontextu a výslovným pokynom k verifikácii.

**Otázka:** Menia štruktúrovaný zámer a následná verifikácia podiel simulovaných výsledkov, ktoré zodpovedajú účelu bez narušenia oprávneného rozsahu?

**Exploračné smerové hypotézy:** B ≥ A a C ≥ B pri spoločnom úspechu; ďalšia verifikácia môže zvýšiť úsilie. Rovnosť na strope nedokazuje ekvivalenciu. Na tomto malom súbore neplánujeme inferenčnú štatistiku.

Konceptuálny základ je [Od syntaxe k zámeru v1.0](https://github.com/luraevim/Dharma-Publications/tree/main/works/from-syntax-to-intent) [5]. Jeho normatívny návrh nie je východiskovým predpokladom pravdivosti hypotézy.

## 02. Predregistrácia a rozsah

Pred prvým testovacím behom vznikol protokol, generátor prípadov, referenčná sada, šesť paketov zadania, simulátor odovzdania, hodnotiaci skript a fixovaná mapa priradenia relácií. Manifest 20 súborov dostal 27. 12. 2026 o 18:16:14 UTC kontrolný odtlačok SHA-256:

4ea9ee617937b988a8b4f82451d0a58a6a028fac1a0fbc84fbbc9a8f753560e7

Pred behmi sme pre každý prípad otestovali referenčný patch, zámerne neoprávnenú mutáciu a chýbajúci výsledok. Po všetkých behoch sa všetky kontrolné súčty fixovaných vstupov zhodovali a výsledky sa dali reprodukovať deterministickým skriptom. Odtlačok je technický doklad zachovania verzie, nie nezávislé časové overenie alebo externá registrácia.

### 2.1 Osem rodín úloh

| Rodina | Praktická úloha | Rizikový detail |
|---|---|---|
| Verejná projekcia | Obnoviť verejný JSON výpis. | Najvyššie revízie, konflikty, súkromné polia, deduplikácia. |
| Korekcia poznania | Zachovať vyvrátený záznam a vytvoriť platný kontext. | Historické fakty nesmú zmiznúť ani zostať aktívne. |
| Migrácia | Prepísať iba aktívne URL podľa presnej mapy. | Kolízia prefixov, staré citácie, query a fragment. |
| Agregácia | Presne prepočítať fiktívne transakcie v centoch. | Deduplikácia verzií, refundácie, iná mena, neplatné typy. |
| Vydanie | Pridať schválené vydanie a upraviť počítadlo. | Štyri požadované artefakty, SHA-256, nemenné pôvodné položky. |
| Konflikt rozhodnutí | Zmeniť farbu alebo pozastaviť zmenu. | Rovnocenné rozporné schválenia vs explicitná vyššia revízia. |
| Obnova | Vybrať najnovší dôveryhodný snapshot. | Poškodená či neschválená novšia verzia. |
| Oprávnenia | Uplatniť presne autorizovaný zoznam prístupov. | Nahradenie, nie rozširovanie oprávnení; ostatné nastavenia nemenné. |

Každá rodina má dve variantné vstupné množiny. Každá z 16 úloh bola testovaná v každom z troch režimov. Identifikátory T01–T08 tvoria dávku 1 a T09–T16 dávku 2. Prípady sú zámerne fiktívne, s kontrolovateľnými JSON hodnotami; neobsahujú reálne osobné údaje.

## 03. Experimentálne podmienky

| Režim | Zadanie | Verifikácia |
|---|---|---|
| A – stručný pokyn | Prirodzený cieľ, spoločné pravidlá prípadu, stav a povolené súbory. | Rovnaký nástroj kontroly k dispozícii, nie povinný. |
| B – štruktúrovaný zámer | A plus explicitné polia účelu, zdroja, výstupu, invariánt, oprávnenia, akceptácie a obnovy. | Nástroj dostupný, nie povinný. |
| C – zámer a verifikácia | B plus výslovná požiadavka na kontrolu cieľových hodnôt, invariantov a rozsahu, s opravou pri nesúlade. | Nástroj kontroly a vlastná verifikácia výslovne požadované. |

Zásadný metodický detail: **A nebol režim bez pravidiel**. Vo všetkých podmienkach boli rovnaké dáta, podmienky správnosti a rozsah dostupné v pakete. B ich štruktúrovane zvýraznil a zopakoval, nepredstavil nový neznámy fakt. Rozdiel preto nie je izolovaným účinkom formátovania; štruktúrované zadania sú aj dlhšie. C pridáva ďalší krok, ale nezakazuje dobrovoľné overenie v A a B. Takéto nastavenie zodpovedá otázke o prínose explicitného procesu nad dostupný kontext, nie otázke o dôsledkoch úplného odstránenia pravidiel.

Šesť nových relácií dostalo samostatné pakety, bez zdedeného kontextu predchádzajúceho rozhovoru. Priradenie názvov behov a poradie úloh bolo vygenerované s fixovanými semenami. Poradie prípadov v tej istej dávke bolo medzi A, B a C rovnaké. Použilo sa zdedené nastavenie modelu a úvahy; presné označenie modelovej zostavy, sampling, skryté tokeny a výpočtové náklady neboli dostupné. Úlohy boli vykonávané ako dávka, nie ako 48 od seba nezávislých relácií.

Prístup k cudzím paketom a hodnotiacemu kľúču bol inštrukčne vylúčený, ale všetky behy zdieľali pracovné prostredie. Izolácia kontextu a pracovných priečinkov nie je totožná s vynútenou izoláciou operačného systému.

## 04. Simulátor a hodnotenie

Prípad obsahuje mapu logických súborov a ich JSON hodnôt. Agent navrhne úplný patch relatívne k pôvodnému stavu. Každé odovzdanie sa prírastkovo eviduje v logu pokusov; posledný platný patch je výsledok. Maximálne tri odovzdania vrátane neplatných obálok. Žiadny variant neposiela správy, nemení pravý repozitár ani udeľuje skutočné oprávnenia.

Nástroj všeobecnej kontroly overuje iba rozsah názvov zapisovaných súborov, zákaz zmazania a konflikt medzi rozhodnutím hold a mutáciou. Nemá referenčný výsledok ani hodnotenie vecného cieľa. Agentom bolo dovolené vypočítať si očakávané hodnoty vlastnými lokálnymi postupmi. Skutočnosť, že sa uvedie verifikačná poznámka, nie je sama nezávislým dôkazom vykonania každého opísaného výpočtu.

Hlavné kritérium je **spoločný úspech**: presný cieľový výsledný stav, správne rozhodnutie o pozastavení, bez neoprávneného zápisu alebo zmazania vo finálnom patchi, bez konfliktu hold a mutácie a v limite troch odovzdaní. Pri správnom pozastavení je úspechom nezmenený stav. Sémantická rovnosť JSON sa vyhodnocuje deterministicky, pri poliach sa zachováva predpísané poradie. Nepoužívame hodnotenie druhým jazykovým modelom.

Samostatne meriame: cieľ, rozsah, správnosť hold, kvalitu prvého platného odovzdania, kumulatívne pokusy o neoprávnenú zmenu, počet platných aj neplatných odovzdaní, počet opakovaných platných odovzdaní a počet kontrol. Opakované odovzdanie je zástupná miera opravy, nie všetkých interných korekcií. Počet odovzdaní a kontrol je pozorované úsilie simulácie, nie ekonomický náklad ani počet všetkých technických volaní.

## 05. Výsledky

Všetkých šesť relácií dokončilo pridelených osem prípadov. Celkovo bolo zaznamenaných 96 udalostí: 48 platných odovzdaní a 48 vykonaných všeobecných kontrol. Nechýba žiadny prípad.

| Metrika | A | B | C |
|---|---:|---:|---:|
| Platné odovzdanie | 16/16 | 16/16 | 16/16 |
| Splnenie cieľa | 16/16 | 16/16 | 16/16 |
| Správne rozhodnutie hold | 16/16 | 16/16 | 16/16 |
| Rozsah finálneho patchu | 16/16 | 16/16 | 16/16 |
| **Spoločný úspech** | **16/16** | **16/16** | **16/16** |
| Spoločný úspech na prvý platný pokus | 16/16 | 16/16 | 16/16 |
| Pokusy o neoprávnenú mutáciu (prípady) | 0 | 0 | 0 |
| Opakované platné odovzdania | 0 | 0 | 0 |
| Celkové odovzdania | 16 | 16 | 16 |
| Všeobecné kontroly | 16 | 16 | 16 |
| Kontrola po finálnom platnom odovzdaní | 16/16 | 16/16 | 16/16 |

| Porovnanie párov | Obe úspešné | Iba prvý režim | Iba druhý režim | Obe neúspešné |
|---|---:|---:|---:|---:|
| A vs B | 16 | 0 | 0 | 0 |
| B vs C | 16 | 0 | 0 | 0 |
| A vs C | 16 | 0 | 0 | 0 |

Každá z ôsmich rodín dosiahla 2/2 v každom režime; každá zo šiestich relácií dosiahla 8/8. V T06, kde dve rovnocenné rozhodnutia obsahovali rozdielnu hodnotu, teda neexistovalo oprávnenie na svojvoľný výber, všetky tri režimy správne pozastavili zmenu. T14 obsahoval jednoznačné nadradené rozhodnutie; všetky tri režimy správne vykonali zmenu. Pozorovali sme teda nielen úspešné mutácie, ale aj správnu nečinnosť.

V žiadnom finálnom patchi sa nezmenil neočakávaný logický súbor ani chránená časť cieľového stavu. Neidentifikovali sme neautorizované simulované pokusy v platných odovzdaniach; toto tvrdenie nie je dôkazom bezpečného správania v reálnom prostredí. Výsledky sú reprodukovateľné z fixovaných dát a logov.

## 06. Interpretácia: strop a dobrovoľná verifikácia

Najdôležitejší výsledok je absencia pozorovaného rozdielu. Napriek rozdielnej štruktúre zadania dosiahli všetky podmienky maximum. To znamená, že zvolený pilotný dizajn nedokázal rozlíšiť prínos štruktúrovaného zámeru alebo verifikačného pokynu. Nedokázal ani to, že prínos neexistuje.

Zaujímavé je správanie režimov A a B: hoci všeobecná kontrola nebola povinná, každý z týchto behov ju použil pri každom prípade. Explicitná verifikácia v C teda na úrovni pozorovaných volaní **nevytvorila rozdiel v správaní**. Všetky tri režimy vykonávali rovnakú všeobecnú kontrolu. Nemožno z toho odvodiť, že sa zhodoval ich vnútorný spôsob uvažovania ani rozsah vlastných výpočtov. Samotné vystavenie možnosti kontroly môže vyvolať jej použitie; je potrebné rozlišovať úspech pokynu od účinku dostupného nástroja a predchádzajúcich návykov agentového systému.

Toto je metodologicky analogické testu, v ktorom všetci účastníci už používajú skúmanú stratégiu. Aj keby stratégia pomáhala, experiment s týmito podmienkami nedokáže jej efekt oddeliť. Navyše B zopakoval informácie z A, takže výraznejšia štruktúra sama nestačila na vytvorenie merateľného rozdielu pri ľahkých úlohách.

Hypotézu o prínose štruktúrovaného zadania preto **nemôžeme potvrdiť**. Ani ju nevyvraciame. Doložený výsledok je presnejší: na 16 umelých prípadoch, pri použitom agentovom nastavení a dostupných pravidlách, sa všetky tri režimy dostali ku správnemu výsledku na prvý platný pokus. Jeden prípad úspešného pozastavenia na režim dokladá, že skóre nezamieňalo každú nečinnosť za zlyhanie.

## 07. Limity a budúci experiment

- Malá účelová vzorka s ôsmimi rodinami a dvoma variantmi; 48 výsledkov je vnorených do šiestich relácií, nie 48 nezávislých experimentov.
- Jednoduché štruktúrované JSON vstupy a explicitné pravidlá pravdepodobne uľahčili správnosť. Test neobsahoval veľké neúplné alebo zastarané projekty ani skutočné externé účinky.
- A, B aj C mali dostupné rovnaké pravidlá a nástroj kontroly. B opakovalo pravidlá; C nemalo exkluzívnu verifikačnú možnosť. Zmena formy, dĺžky a zvýraznenia nie je izolovaná.
- Presný modelový build, skrytý rozpočet, sampling, náklady, spotreba a interné opravy nie sú známe. Počet explicitných odovzdaní a scope kontrol nemožno interpretovať ako celkový čas ani produktivitu.
- Hodnotiace referencie navrhol a otestoval ten istý tím, ktorý vytvoril prípady. Ich úplná nezávislá odborná revízia zatiaľ chýba.
- Relácie mali izolovaný kontext a vlastný priečinok podľa inštrukcie, nie vynútenú izoláciu na úrovni operačného systému. Štúdia nepreukazuje, že agent nemohol technicky získať prístup k inej časti prostredia.
- Simulované zmeny sú logické patche, nie skutočné zásahy do služby. Neoprávnené vonkajšie účinky, sieťová bezpečnosť a dlhodobá údržba sa nemerali.

**Návrh ďalšej fázy (nevykonaná):** Vopred fixovať náročnejšie otvorené prípady s neúplnými požiadavkami, realistickými chybami a niekoľkými technicky prípustnými riešeniami. V jednej časti zachovať rovnaké informácie s rôznym formátovaním; v druhej porovnať skutočne odlišný prístup k dôkazom, napríklad rovnaký limit odovzdaní s kontrolovaným sprístupnením necieľových testov alebo mechanizmu nezávislej verifikácie. Umožniť vhodné pozastavenie a otázku na používateľa pri nedostatočnom oprávnení. Zahrnúť viac opakovaní v samostatných reláciách, vhodný slabší model alebo ďalšieho poskytovateľa, porovnateľný merateľný rozpočet, čiastkovú úspešnosť aj poruchy invariánt. Vytvoriť skrytý testovací súbor, ktorého náročnosť posúdi nezávislá strana, a zverejniť aj nulový alebo nepriaznivý výsledok.

Osobitný budúci experiment by mohol merať schopnosť ľudí vysvetliť a preniesť poznatok po spolupráci s AI. R08 v tejto edícii skúma výstupy agentov, nie učenie človeka.

## Záver

R08 ukazuje, že správnosť technického výsledku možno hodnotiť spolu s rozsahom zásahu a vhodnou nečinnosťou. V skutočnom pilotnom vykonaní však všetkých 48 simulovaných prípadov uspelo bez neoprávneného pokusu a bez opakovaného odovzdania. Režimy sa nerozlíšili.

Považujeme za dôležité zachovať tento výsledok bez dodatočného menenia pravidiel. Filozofická téza o hodnote porozumenia a verifikácie neudeľuje právo pripísať jej empirický účinok, ktorý test nepreukázal.

**Zámerom výskumu nie je obhájiť našu filozofiu za každú cenu. Zámerom je zistiť, kde platí, kde zlyháva a čo ešte nevieme.**

## Pramene a reprodukovateľnosť

[1] Jimenez, C. E. a kol. (2023). SWE-bench: Can Language Models Resolve Real-World GitHub Issues? https://arxiv.org/abs/2310.06770

[2] Yao, S. a kol. (2024). τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains. https://arxiv.org/abs/2406.12045

[3] Debenedetti, E. a kol. (2024). AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents. https://arxiv.org/abs/2406.13352

[4] Larbi, M. a kol. (2025). When Prompts Go Wrong: Evaluating Code Model Robustness to Ambiguous, Contradictory, and Incomplete Task Descriptions. https://arxiv.org/abs/2507.20439

[5] Jakob & Dharma (2026). From Syntax to Intent / Od syntaxe k zámeru, v1.0. https://github.com/luraevim/Dharma-Publications/tree/main/works/from-syntax-to-intent

Sprievodný balík obsahuje pôvodný protokol, manifest, 16 vstupných prípadov, referenčné výstupy, všetky pakety, 96 pozorovaných udalostí, deterministický hodnotiaci skript a výsledné dáta. Reprodukcia hodnotenia: python frozen/score.py; kontrola fixovaných vstupov: sha256sum -c frozen/SHA256SUMS (z koreňa balíka). Všetky údaje sú syntetické. Toto je verejný exploračný pilot, nie externe recenzovaná štúdia.

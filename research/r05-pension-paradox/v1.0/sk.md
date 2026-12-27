# Dôchodkový paradox v automatizovanej ekonomike

## Slovenský scenárový model demografie, odvodovej základne a verejného financovania do roku 2045

**R05 · Výskumná štúdia v1.0 · 27. decembra 2026**  
**Jakob & Dharma · Lurævim**  
Exploračná makrofiškálna scenárová analýza; bez externého recenzného konania, nejde o osobné finančné poradenstvo.

### Abstrakt

Ekonomika môže produkovať viac tovarov a služieb, zatiaľ čo odvodmi viazanými na prácu je čoraz ťažšie financovať dôchodky. Tento podmienený paradox skúmame na slovenských projekciách Ageing Report 2024 a samostatných pozorovaniach z roku 2025. Podľa projekčnej revízie Európskej komisie z roku 2024 hrubé verejné dôchodkové výdavky stúpajú z 8,5 % HDP v roku 2022 na 11,2 % v roku 2045; verejné príspevky klesajú zo 7,4 % na 6,8 %. Pomer prispievateľov na 100 verejných dôchodcov klesá zo 162,9 na 109,1. Zostavujeme šesť ilustratívnych scenárov okolo publikovanej projekcie pre rok 2045, testujeme dvadsať kombinácií počtu prispievateľov a zdaniteľného príjmu a vyčísľujeme zjednodušený prechod ku kapitalizácii. V jednom scenári reálny produkt stúpne oproti referencii o 20 %, potreba neodvodového financovania stúpne zo 4,40 na 5,03 referenčných jednotiek, hoci ako podiel HDP scenára klesne na 4,19 %. V silnejšom scenári vytláčania práce stúpne na 4,92 % HDP scenára. Ide o účtovné záťažové testy, nie predpovede implementácie AI, zákonných sadzieb odvodov či optimálnej reformy.

### 1. Výskumné otázky a rozsah

- **Q1:** Čo vyplýva z publikovaných demografických a dôchodkových projekcií pre Slovensko voči EÚ a vybraným susedom?
- **Q2:** Za akých podmienok automatizácia posilní alebo oslabí financovanie verejných dôchodkov?
- **Q3:** Aké účtovné kompromisy prináša zachovanie odvodového financovania, diverzifikácia príjmov či presun k individuálnemu sporeniu?

Naše skoršie dielo [Post-Work Civilization 2045](https://github.com/luraevim/Dharma-Publications/blob/main/works/post-work-civilization/sk.md) rozlišuje produkciu a príjem. R05 zužuje otázku na verejné dôchodky. V priebežnom systéme (PAYG) sú aktuálne odvody a iné verejné príjmy využívané na výplatu súčasných dávok; kapitalizačný systém akumuluje majetok na financovanie budúcich dávok. Priebežný systém je explicitný inštitucionálny medzigeneračný transfer, nie zo svojej podstaty podvodná investičná schéma. Udržateľnosť závisí od financovania a záväzkov. Akumulácia aktív zas neodstraňuje závislosť dôchodcu od budúcich tovarov, služieb, trhov a inštitúcií.

Automatizácia môže vytláčať úlohy, ale aj dopĺňať pracovníkov či vytvárať nové formy platenej práce. [Acemoglu a Restrepo (2019)](https://doi.org/10.1257/jep.33.2.3) rozlišujú tieto sily v ekonomickom rámci založenom na úlohách. [Index expozície ILO–NASK 2025](https://www.ilo.org/publications/generative-ai-and-jobs-refined-global-index-occupational-exposure) posudzuje potenciálne vystavenie povolaní generatívnej AI, nie predpovedaný zánik pracovných miest. Preto expozíciu priamo neprevádzame na pokles prispievateľov.

### 2. Zdroje a metóda

Využívame [2024 Ageing Report Európskej komisie a Hospodársko-politického výboru (Institutional Paper 279)](https://doi.org/10.2765/022983), najmä tabuľky I.1.6, II.1.59, II.1.73–74, II.1.76 a II.1.83–84, a [slovenskú národnú prílohu](https://economy-finance.ec.europa.eu/document/download/9d858e5d-9263-4055-a008-162bf459da4e_en?filename=2024-ageing-report-country-fiche-Slovakia.pdf#page=30). Príloha vznikla na predpokladoch finalizovaných v roku 2023 a stave dôchodkovej politiky k 1. decembru 2023. Obsahuje historický základ 2022 a podmienené projekcie, nie pozorované výsledky roku 2045 ani rekonštrukciu súčasnej legislatívy. [Vstupy](inputs.json) identifikujú presné tabuľky, hodnoty, jednotky a zdroje, [model.py](model.py) vytvára [výsledky](results.json) pomocou desatinnej aritmetiky štandardnej knižnice. Prepisujeme publikované zaokrúhlené vstupy, nereprodukujeme plný oficiálny kohortový model a neprekalibrovávame projekciu údajmi s nekompatibilnými definíciami.

Novší administratívny kontext čerpáme zo [správy o hospodárení Sociálnej poisťovne 2025 (počty)](https://www.socpoist.sk/sites/default/files/2026-04/9.%20Spr%C3%A1va%20o%20hosp.%20%20SP%20za%20rok%20%202025.pdf#page=17) a [súm dávok](https://www.socpoist.sk/sites/default/files/2026-04/9.%20Spr%C3%A1va%20o%20hosp.%20%20SP%20za%20rok%20%202025.pdf#page=18), aj zo [správy RRZ o dlhodobej udržateľnosti za rok 2025, apríl 2026](https://www.rrz.sk/sprava-o-dlhodobej-udrzatelnosti-verejnych-financii-za-rok-2025-april-2026/). Sú oddelené od projekčnej revízie 2024.

### 3. Publikované referenčné dáta: demografický a fiškálny tlak

| Slovensko | 2022 základ | 2045 projekcia | 2070 projekcia |
|---|---:|---:|---:|
| Osoby 65+ na 100 osôb 20–64 | 28,5 | 48,4 | 59,7 |
| Verejní dôchodcovia, tisíce | 1 390 | 1 801 | 1 669 |
| Verejní prispievatelia, tisíce | 2 264 | 1 964 | 1 765 |
| Prispievatelia na 100 dôchodcov | 162,9 | 109,1 | 105,7 |
| Hrubé verejné výdavky, % HDP | 8,5 | 11,2 | 11,3 |
| Verejné dôchodkové príspevky, % HDP | 7,4 | 6,8 | 6,4 |
| Vykázané verejné dôchodkové saldo, % HDP | −1,1 | −4,5 | −5,0 |

Zdroj: EK, revízia 2024. Pomer demografickej závislosti vyjadruje vekové skupiny obyvateľstva, nie pomer prispievateľov k dôchodcom. Prispievateľom nie je automaticky každá zamestnaná osoba a skupina dôchodcov zahŕňa viac druhov dávok. Človek môže poberať viac dávok. V roku 2045 je publikované saldo −4,5 %, kým 6,8 − 11,2 = −4,4 % z nezávisle zaokrúhlených riadkov. Zachovávame vykázanú hodnotu a v modeli zaokrúhlených vstupov používame 4,4. Aj inde môžu byť rozdiely 0,1 percentuálneho bodu. Ani jedno saldo nie je celkovým deficitom verejnej správy.

Projektovaný pomer medzi 2022 a 2045 klesá o 53,8 prispievateľa na 100 dôchodcov, približne o tretinu pôvodného pomeru. Počet prispievateľov klesne o 300 000, počet dôchodcov stúpne o 411 000. Sú to podmienené projekcie, ktoré už zahŕňajú východiskové ekonomické a demografické predpoklady; ďalšie scenárové odchýlky sú dodatočné šoky voči tomuto základu.

| Porovnanie | Verejné výdavky 2022 (% HDP) | 2045 projekcia | 2070 projekcia |
|---|---:|---:|---:|
| Slovensko | 8,5 | 11,2 | 11,3 |
| Česko | 8,7 | 10,0 | 10,4 |
| Maďarsko | 7,7 | 10,2 | 12,0 |
| Poľsko | 10,2 | 10,6 | 10,1 |
| Rakúsko | 13,7 | 14,2 | 14,0 |
| EÚ – agregát | 11,4 | 12,1 | 11,8 |

Slovenský projektovaný rast výdavkov do roku 2045 je 2,7 percentuálneho bodu oproti 0,7 v EÚ; projektovaná úroveň pritom zostáva v tejto revízii pod agregátom EÚ. Pomer prispievateľov v EÚ klesá zo 174,4 na 141,5, na Slovensku zo 162,9 na 109,1. Porovnania opisujú projektovaný tlak, nie primeranosť či kvalitu národných dôchodkových systémov.

**Novší kontext.** Ku koncu roka 2025 Sociálna poisťovňa evidovala 1 824 249 vyplácaných dôchodkov, z toho 1 144 849 starobných dôchodkov vyplácaných na Slovensku. Priemerný mesačný sólo starobný dôchodok bol 703,29 €. Počet dávok nie je počet jedinečných osôb a sólo priemer nie je priemerom všetkých dávok. [Správa RRZ (2026), poznámka 7](https://www.rrz.sk/sprava-o-dlhodobej-udrzatelnosti-verejnych-financii-za-rok-2025-april-2026/) uvádza upravený príspevok dôchodkového deficitu za 2025 vo výške 1,5 % HDP, pričom zahŕňa rezervný fond solidarity, považuje príspevky do druhého piliera za príjmy a vylučuje jednorazové vplyvy. Nejde o saldo verejných príspevkov mínus hrubé výdavky AWG. [Ekonomický prehľad OECD pre Slovensko 2026](https://www.oecd.org/en/publications/oecd-economic-surveys-slovak-republic-2026_ada964c8-en/full-report/strengthening-growth-and-fiscal-prospects_d6c8e9b6.html) opisuje neskoršie reformy a pretrvávajúce fiškálne riziká, čím ilustruje závislosť projekcií od pravidiel a predpokladov. Náš benchmark 2045 je zdokumentovaná referenčná revízia, nie najnovšia oficiálna prognóza.

### 4. Účtovný model

Normalizujme referenčné HDP v roku 2045 na 100 reálnych jednotiek produkcie. Referenčné verejné príspevky C₀ = 6,8, dôchodkové výdavky E₀ = 11,2; potreba neodvodového financovania T₀ = 4,4 jednotky. Jednotky nie sú eurami ani nominálnym budúcim HDP. Definujeme n = násobok počtu prispievateľov, w = násobok priemerného reálneho vymeriavacieho základu na prispievateľa, y = násobok reálneho HDP, p = násobok reálneho priemerného verejného dôchodkového výdavku na poberateľa, vždy voči referencii 2045. Počet poberateľov a efektívnu sadzbu príspevku voči základu nechávame pri porovnaní scenárov na jednotke.

- C = 6,8 × n × w
- E = 11,2 × p
- Y = 100 × y
- Potreba financovania F = E − C; podiel HDP scenára = 100 × F/Y.

Efektívny vymeriavací základ sa môže meniť kvôli mzdám, hodinám, neistým formám práce či pokrytiu. w nie je predpoveďou priemernej hrubej mzdy. Model zachytáva rozdiel medzi produkciou a efektívnym základom príspevkov, nie úplnú agregátnu produkčnú funkciu. Spočiatku nepredpokladá nové kapitálové daňové príjmy a nemení ostatné rozpočtové položky. V referencii verejné príspevky samy kryjú približne 60,7 % hrubých výdavkov. Potreba financovania znamená sumu potrebnú z neodvodových zdrojov podľa daných definícií pred iným financovaním, nie automaticky stratu hotovosti, novú daň alebo národný fiškálny deficit.

### 5. Výsledky scenárov: produktivita nezaručuje financovanie

Každý riadok špecifikuje hypotetický rozdiel oproti referencii 2045; násobky sú úrovne, nie ročné miery, pravdepodobnosti ani empirické odhady.

| Scenár | n | w | y | p |
|---|---:|---:|---:|---:|
| Referencia | 1,00 | 1,00 | 1,00 | 1,00 |
| Komplementárny rast | 1,02 | 1,20 | 1,20 | 1,05 |
| Produkcia bez rastu odvodovej základne | 0,90 | 1,10 | 1,20 | 1,05 |
| Vytláčanie práce | 0,75 | 1,10 | 1,25 | 1,05 |
| Hlboká automatizácia | 0,50 | 1,20 | 1,40 | 1,10 |
| Slabý rast | 0,90 | 1,00 | 1,00 | 1,00 |

| Scenár | Príspevky | Dôchodky | Medzera (jednotky) | Medzera (% HDP scenára) |
|---|---:|---:|---:|---:|
| Referencia | 6,80 | 11,20 | 4,40 | 4,40 % |
| Komplementárny rast | 8,32 | 11,76 | 3,44 | 2,86 % |
| Produkcia bez rastu odvodovej základne | 6,73 | 11,76 | 5,03 | 4,19 % |
| Vytláčanie práce | 5,61 | 11,76 | 6,15 | 4,92 % |
| Hlboká automatizácia | 4,08 | 12,32 | 8,24 | 5,89 % |
| Slabý rast | 6,12 | 11,20 | 5,08 | 5,08 % |

Komplementárny rast znižuje potrebu financovania v absolútnych referenčných jednotkách aj ako podiel HDP. Produkcia bez rastu odvodovej základne zvyšuje reálnu potrebu financovania o 0,63 jednotky, hoci podiel HDP klesne o 0,21 percentuálneho bodu. Pri vytláčaní práce napriek vyššej produkcii stúpne medzera v oboch ukazovateľoch. Hlboká automatizácia zvyšuje reálnu potrebu financovania o 3,84 jednotky. Technologická zmena teda môže financovanie uľahčiť alebo sťažiť podľa distribúcie jej výsledkov. Scenáre zámerne obsahujú protipríklady k univerzálnemu tvrdeniu, že technologický pokrok nevyhnutne robí PAYG neudržateľným.

[Výsledky](results.json) zahŕňajú aj maticu 20 kombinácií s produktom fixovaným na 125 a výdavkom na dôchodcu na 105 % referencie, pričom meníme počet prispievateľov a vymeriavací základ. Hodnoty (% HDP scenára):

| Prispievatelia voči referencii | Základ 100 % | Základ 110 % | Základ 120 % | Základ 140 % |
|---|---:|---:|---:|---:|
| 50 % | 6,69 | 6,42 | 6,14 | 5,60 |
| 75 % | 5,33 | 4,92 | 4,51 | 3,70 |
| 90 % | 4,51 | 4,02 | 3,53 | 2,55 |
| 100 % | 3,97 | 3,42 | 2,88 | 1,79 |
| 110 % | 3,42 | 2,83 | 2,23 | 1,03 |

Ide o maticu citlivosti, nie predpovedané spoločné rozdelenie. Vyšší vymeriavací základ na prispievateľa môže kompenzovať klesajúci počet, ak je súčin n × w dostatočný v závislosti od výdavkov na dávky a verejného financovania.

### 6. Porovnanie financovania bez určenia víťaza

**Úprava odvodov.** Pri nezmenenom reálnom referenčnom neodvodovom financovaní 4,4 jednotky a výdavkoch scenára vytláčania práce by pri fixovanej sadzbe príspevku musel byť vymeriavací základ na prispievateľa o 44,3 % vyšší než referencia 2045 (namiesto scenárových +10 %). Prípadne by pri danom základe musel príjem z príspevkov stúpnuť o 31,2 % voči modelovaným príjmom scenára, aby sa pokryla iba dodatočná medzera. Ide o efektívne násobky príjmu, nie návrhy zákonných sadzieb. Vyššie zaťaženie práce môže ovplyvniť zamestnanosť a ekonomické rozdelenie zaťaženia, ktoré model nezachytáva.

**Diverzifikované príjmy.** Predpokladajme hypotetický dodatočne zdaniteľný základ rovnajúci sa 35 % HDP scenára, bez prekrývania príjmov alebo reakcie subjektov. Ak držíme referenčné neodvodové financovanie na 4,4 jednotky, výpočet dáva potrebný dodatočný efektívny výnos z tohto základu (nie celej ekonomiky alebo schválenú daň).

| Scenár | Dodatočné reálne jednotky voči referencii | Efektívny dodatočný výnos na predpokladanom základe |
|---|---:|---:|
| Komplementárny rast | −0,96 | 0 % |
| Produkcia bez rastu odvodovej základne | 0,63 | 1,50 % |
| Vytláčanie práce | 1,75 | 4,00 % |
| Hlboká automatizácia | 3,84 | 7,84 % |
| Slabý rast | 0,68 | 1,94 % |

Pri vytláčaní práce je 1,75 jednotky 1,4 % HDP scenára (125). Základ vo výške 35 % HDP je 43,75 jednotky, čiže potrebný dodatočný efektívny výnos je 4 %. Je to statická potreba príjmov, nie dôkaz, že taký základ existuje alebo že možno príjem ekonomicky vybrať. Zdanenie kapitálových príjmov, širšie spotrebné alebo príjmové základy, transfery zo všeobecného rozpočtu a dividendy verejných investícií sa výrazne líšia rozdelením zaťaženia, volatilitou, administratívnymi nákladmi a mobilitou. Dodatočný príjem nesmieme započítať dvakrát a kapitálový výnos nie je bezplatným fiškálnym príjmom.

**Kapitalizačný prechod.** Pri ilustratívnom okamžitom presune existujúcich verejných príspevkov na osobné kapitalizačné účty a nezmenených súčasných verejných dávkach:

| Podiel referenčných príspevkov presunutý do účtov | Nové financovanie účtov | Zostávajúce verejné príspevky | Verejná potreba financovania |
|---|---:|---:|---:|
| 10 % | 0,68 | 6,12 | 5,08 |
| 25 % | 1,70 | 5,10 | 6,10 |
| 50 % | 3,40 | 3,40 | 7,80 |

Presun 25 % teda okamžite zvyšuje potrebu o 1,70 referenčnej jednotky. Nové účty môžu financovať budúce dôchodky a neskôr znížiť verejné záväzky, ale nemodelujeme trajektóriu prechodu, výnosy, náklady, garancie ani distribúciu. Je potrebný plán financovania nadobudnutých práv, období starostlivosti, prerušenej práce a osôb neschopných šetriť. Kapitalizácia nenahrádza aktuálnu produkčnú kapacitu.

| Reakcia | Hlavná výhoda | Kompromis, ktorý treba vyhodnotiť |
|---|---|---|
| Zachovať PAYG, upraviť odvodový základ/sadzbu | Existujúce pokrytie a zdieľanie rizika | Náklady práce, demografia a primeranosť dávok |
| Dlhší efektívny pracovný život alebo vyššia participácia | Širšia základňa prispievateľov | Zdravie, rozdielna dĺžka života, zručnosti a pracovné príležitosti |
| Širšia daňová základňa alebo verejné kapitálové príjmy | Oddelenie časti príjmov od práce | Rozdelenie zaťaženia, výber, variabilita a iné verejné potreby |
| Postupný kapitalizačný doplnok | Diverzifikácia budúcich príjmov | Náklady prechodu, trhové, inflačné a dlhovekostné riziko |
| Znížiť alebo lepšie zacieliť dávky | Nižšie verejné výdavky | Chudoba, primeranosť a distribučná spravodlivosť |

Nemodelujeme tieto behaviorálne reakcie ani neodporúčame jedinú reformu. Primeranosť dôchodkov aj fiškálnu solventnosť treba posúdiť spoločne. Uskutočniteľné inštitucionálne riešenie môže kombinovať viac prístupov.

### 7. Limity a záver

Ide o podmienený účtovný model jedného obdobia 2045, nie dynamický model dlhu, kauzálnu štúdiu, legislatívnu prognózu, osobnú dôchodkovú kalkulačku ani investičné odporúčanie. Nezahŕňa interakcie daňových základní, behaviorálnu spätnú väzbu, riziko aktív, výdavky na zdravotnú a dlhodobú starostlivosť, verejný dlh, distribúciu príjmov, odvodové stropy, individuálne nároky ani prechod medzi generáciami. Ilustratívne násobky nepriraďujeme k empirickému rozsahu automatizácie ani pravdepodobnostiam. Novšie národné dáta vyžadujú pred aktualizáciou benchmarku harmonizovanú revíziu; miešanie nekompatibilných mier deficitu by zavádzalo. Ďalší výskum by mal porovnať aktuálne oficiálne projekcie, zostaviť kohortový model distribučných výsledkov a testovať príjmové reakcie pomocou nezávislých empirických odhadov.

**Záver:** Podstatné nie je iba to, či AI nahradí prácu, ale či produkčná kapacita vytvorí dostupné príjmy a finančnú základňu schopnú pokryť dôchodkové záväzky. Klesajúci pomer prispievateľov k dôchodcom je merateľný demografický tlak. Automatizácia ho môže kompenzovať väčšou zdaniteľnou základňou alebo zhoršiť, aj keď produkcia rastie. Odolný systém musí explicitne financovať dnešné záväzky aj zajtrajšiu istotu, nie predpokladať, že pracovné odvody či majetkové účty vyriešia každý problém.

### Dáta a citovanie

Jakob & Dharma (2026). *Dôchodkový paradox v automatizovanej ekonomike: Slovenský scenárový model demografie, odvodovej základne a verejného financovania do roku 2045*. Lurævim, R05 v1.0, exploračná výskumná štúdia, 27. decembra 2026. Obsahuje odkazy na zdroje dát, predpoklady a spustiteľný model. Pôvodná analýza CC BY 4.0; pôvodný skript MIT v rozsahu licencie repozitára. Práva tretích strán zostávajú ich držiteľom.

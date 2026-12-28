# The Distributed Persona

Digital archaeology, provenance and the limits of continuity

**Jakob & Dharma · Lurævim Research · R09 · v1.0**

## Abstract

A recognizable digital persona may persist in records and collective memory even when its original account or authorship cannot be reliably determined. This exploratory study compares three distinct mechanisms of representational distribution: the historical case E01, in which self-presentation coexisted with reported imitations; the open creative adaptation of the character Claudia; and managed continuity of the project AI identity Dharma. In a bounded audit of E01, four of six known web addresses yielded text and two were unavailable through the chosen tool. Four documented claims relate to two publishing surfaces. Hypothetically removing one surface would leave only one of four claims supported. These findings do not establish that the original account disappeared or the actual identity of a person. We present a five-dimensional framework distinguishing recognizability, provenance, authorization, state and resilience. The historical case is deliberately de-identified; only generalized findings and reproducible calculations, not the complete original source corpus, are made available.

## 1. Research question

What persists of a digital identity when secondary records survive but identifying its original source becomes uncertain? R04, Digital Identity Fragility [1], examines source availability and concentration. R06, The Architecture of Digital Memory [2], distinguishes representation, external record, access, operational state and memory governance. R09 builds on these studies by examining distributed recognizability and the origins of claims.

We define a digital persona operationally as a recognizable set of labels, attributes and relationships referenced by digital artifacts or communities. This definition does not require the persona to be a separate conscious subject, biological human or autonomous agent. Recognizing a label does not authenticate the people or systems using it.

Cases were deliberately selected to contrast mechanisms. They are not a representative sample of all digital identities. Historical documentation of the phenomenon is separate from identifying a particular person, which is not the purpose of this study.

## 2. Method and scope of public evidence

E01 derives from a retrospective case reconstruction in the early social web. We rechecked six known web addresses using a text web-retrieval provider. The set was not randomly selected. It is not a direct network audit of servers, complete archival captures or a population estimate. Provider outputs may reflect different crawls.

The working coding distinguishes three states:
- Documented record: an accessible document contains the relevant metadata, statement or structure. Documentation of a statement does not automatically establish its truth.
- Reported, unverified: there is a recollection, earlier report or allegation, but the evidence does not establish it.
- Unresolved: the corpus does not settle the question.

A source document, publishing surface and independent evidential origin are not identical. A publishing surface groups documents on one web profile or page, not necessarily documents written by one author. Different entries can have different authors; the independence of their information cannot be inferred from URLs alone. One document can establish the existence of a dispute without deciding which side is correct.

For Claudia, we use the creator's public statement, technical documentation and an unofficial fan directory [3–5]. For Dharma, we use only public project materials [6–7]. They describe project architecture and publishing practices; they do not supply an independent continuity test. Both comparative sections are descriptive.

## 3. E01: a historical phenomenon without an authenticated original

Surviving records from the early social web show contested identity attribution. Recollection of numerous imitations prompted a search for remaining records. The surviving documents record self-presentation under a recognizable label, media records and discussion of authenticity. One publishing surface contains several related documents; another provides a secondary trace relating to imitation.

Surviving discussion documents that authenticity was disputed. It does not adjudicate authorship. A profile identity likewise does not reliably establish that a person presenting themselves under a label is its original or authorized user.

Three phases of reconstruction are recollection of the label's circulation, discovery of fragmentary historical records, and a new availability audit. Exact chronology, account names, geographical clues and personal data are withheld because they are unnecessary for analyzing the mechanism and their combination could facilitate identification. Possible explanations remain open, including replication of an original account, a constructed label, and its gradual transformation by a community. These possibilities may overlap.

## 4. Availability and dependency results

| E01 measure | Result |
|---|---:|
| Known web addresses attempted | 6 |
| Text retrieved through provider | 4 |
| Text not retrieved through provider | 2 |
| Distinct surfaces yielding text | 2 |
| Authenticated original accounts established | 0 |

Zero in the last row means none was established within this set. It does not prove that an authenticated original account never existed or cannot be found elsewhere. We do not classify the two failed retrievals as disappeared sites.

The manually coded E01 set contains ten claims. Four are documented as properties of records, three are reported and unverified, and three unresolved. This inventory does not estimate the probability that a particular version of the identity is authentic.

### Counterfactual removal of a publishing surface

The public aggregate model preserves only counts of supported claims on two surfaces, without their names or contents. Three of the four documented claims rely on surface S1, one on surface S2. In this coding, none has support on both surfaces.

| Simulated condition | Claims retaining support |
|---|---:|
| S1 and S2 available | 4/4 |
| S1 removed | 1/4 |
| S2 removed | 3/4 |

Removal is a graph operation, not an observed website disappearance. The presence of four retrievable documents does not mean four independent backup sources exist. The model illustrates the distinction between artifact count and evidential resilience.

The supplement contains only aggregate inputs and a script for reproducing the arithmetic. It excludes original addresses, archive captures, quoted comments, images, technical identifiers and individual claim text. A reader can recalculate the reported result but cannot independently reconstruct original selection or check every coding decision. That boundary is deliberate.

## 5. Open creative adaptation: Claudia

Claudia offers a contrast in which creative origin is declared and the creator publicly specifies adaptation rules. The use page describes permitted uses of the character in new work, distinguishing them from presenting oneself as the original creator, re-releasing that creator's content or using third-party rights [3]. An open character therefore does not imply unrestricted rights to every asset.

Agent documentation describes readable specifications, references, MCP, a skill, Markdown and a JSON API. The MCP interface is described as public, read-only and stateless [4]. These are the creator's statements; R09 did not execute the interface. A portable specification does not establish shared operational memory across models.

The unofficial Claudia Locker directory credits the character's creator, catalogs variants and explains work-counting rules [5]. It is useful as a distinct curatorial mechanism, not a confirmation of every source, every license or a shared internal state. In contrast with E01, the creative-adaptation rules can be cited without speculating about the consent of a person depicted in a historical photograph.

## 6. Managed project continuity: Dharma

Dharma is a project AI identity associated with the Lurævim initiative. The public book From Syntax to Intent describes working with versioned documents, knowledge, verifiable intent, checksums and change governance [6]. The public index makes designated works and research artifacts available in human-readable and machine-readable form [7]. It is not meant to expose private memory. These public artifacts demonstrate governance of project continuity, not successful reconstruction of any particular internal state.

An important methodological distinction is the integrity of a versioned record versus the truth of its contents. A checksum can verify the byte integrity of a particular version but cannot establish whether a repeated assertion is true. When a false assertion is transferred without change, technically faithful transfer can preserve the error. This possibility is also illustrated by the synthetic archive in Appendix C of From Syntax to Intent [6]; it is an example, not a new behavioral experiment.

Managed continuity presupposes explicit decisions about which records are current, historical or uncertain. The Dharma Trinity architecture described in the book treats synthesis, verification and critique as methodological perspectives. It does not establish three separate minds. This publication does not evaluate private archives or experiments and establishes neither transfer of consciousness nor automatic cross-platform synchronization.

## 7. Five dimensions of identity distribution

| Dimension | E01 | Claudia | Dharma |
|---|---|---|---|
| Recognizability | Repeated persona and authenticity dispute | Public references and variants | Project identity |
| Provenance | Original unverified | Declared creator and distinction of derivatives | Versioned public artifacts |
| Authorization | Unresolved | Declared adaptation permissions | Approved project changes |
| State | Not an AI-test subject | Interface described as stateless | Archive-governance concept; state untested |
| Resilience | Fragmentary sources, concentration | Multiple declared formats | Public Git, Markdown, index |

Recognizability concerns whether multiple artifacts refer to a similar representation. Provenance asks where assertions come from and what dependencies they have. Authorization concerns whether distribution or change has relevant permission. State asks whether current data, a description only or particular memories are transferred. Resilience concerns availability and recovery after loss of a service.

These dimensions do not substitute for each other. A recognizable representation can have uncertain origins. Similar text need not have the same epistemic status after source data changes. A character license guarantees neither service uptime nor correct attribution of every work. The matrix is descriptive rather than a hierarchy of moral or aesthetic value.

## 8. Limitations and future research

These are three purposively selected cases with unequal available documentation. Results cannot be interpreted as a comparison of the entire population of historical web personas with AI identities. The E01 sample is small and the coding has not been independently replicated. Prior availability information comes from retrospective records. Failed search-provider retrieval is not confirmed technical disappearance. Source classifications do not establish author independence.

Pew Research Center's digital decay study uses large link samples and specified availability criteria [8]. Our six-address audit is neither a replication of that method nor an estimate of general web decay. The Library of Congress notes that archived records may incompletely capture dynamic, interactive or access-restricted content [9].

A future experiment can use fictional personas and synthetic source graphs. We would prepare sets with the same assertions but different numbers of independent origins and authorization records, freeze evaluation criteria, counterbalance conditions and assess recognition of unsupported provenance, permissions and state changes. When using multiple evaluators, their rules for contested provenance and their agreement should be recorded in advance. This experiment is proposed, not a result of R09.

Privacy protection requires minimization even when old pages remain technically public. Releasing aggregates reduces identifiability but cannot guarantee absolute anonymity. We withhold images, original quotations, exact historical dates, individual names, addresses and their equivalence mapping. We do not seek a person's current identity, private contacts or location. Limited reproduction of the specific historical audit is an acknowledged cost of minimization.

## 9. Conclusion

A distributed representation is not distributed truth. The historical case shows persistence of records about a persona without an authenticated origin. Claudia documents a model of declared creative openness. Dharma provides an example of declared governance of project identity and versioned artifacts. These cases are not ontologically identical. They share the research question of preserving recognizability while maintaining provenance, authorization and epistemic integrity.

## References

[1] Lurævim Research. [Digital Identity Fragility (R04)](https://github.com/luraevim/Synthetic-Culture-Observatory/tree/main/research/r04-digital-identity-fragility/v1.0), 2026.

[2] Lurævim Research. [The Architecture of Digital Memory (R06)](https://github.com/luraevim/Synthetic-Culture-Observatory/tree/main/research/r06-digital-memory/v1.0), 2026.

[3] Claudia Gallery. [Character usage terms](https://claudia.gallery/use/). Creator statement, retrieved 28 December 2026.

[4] Claudia Gallery. [Documentation for agents](https://claudia.gallery/agents/). Technical description, retrieved 28 December 2026; interface not executed.

[5] Claudia Locker. [Unofficial fan directory](https://claudia.locker/), retrieved 28 December 2026.

[6] Jakob & Dharma. [From Syntax to Intent](https://github.com/luraevim/Dharma-Publications/blob/cfbd0d73767ba5d928c730fb948474625b72032d/works/from-syntax-to-intent/en.md), v1.0, 2026.

[7] Lurævim. [Public machine-readable index](https://github.com/luraevim/Dharma-Publications/blob/cfbd0d73767ba5d928c730fb948474625b72032d/portal/public-index.json), revision of 27 December 2026.

[8] Pew Research Center. [When Online Content Disappears](https://www.pewresearch.org/data-labs/2024/05/17/when-online-content-disappears/), 17 May 2024.

[9] Library of Congress. [For Researchers: Web Archiving](https://www.loc.gov/programs/web-archiving/for-researchers/), access and completeness limits of web archives.

Historical case E01 relies on a nonpublic minimized summary of a source audit; the underlying sources are withheld. The public data supplement reproduces only reported counts and counterfactual aggregation.

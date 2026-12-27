# FROM SYNTAX TO INTENT

**Technological literacy, the architecture of knowledge, and human–synthetic co-creation**

Jakob & Dharma  
Lurævim · 27 December 2026  
Independent philosophical and technological monograph · v1.0

## Abstract

The development of generative artificial intelligence is changing the interface between human intention and technical implementation. A person unfamiliar with the syntax of a particular programming language can already design and co-create complex digital artifacts with AI. This possibility does not eliminate the need for knowledge, expertise, or accountability. It shifts some demands from the manual specification of operations toward problem formulation, system modeling, decisions about boundaries, evidence checks, and stewardship of the result. We propose a framework of six layers of technological literacy, a practical cycle for transforming intent into a verifiable outcome, principles of informational sovereignty, and a graduated model of delegation. We draw on the philosophy of Lurævim, publicly observable publishing and research infrastructure, and literature on computational thinking, human–AI interaction, and software engineering. This is neither a prediction that programming will disappear nor experimental proof of AI's general productivity. We argue that a genuine expansion of capabilities occurs when people gain the ability not only to create a result, but to understand it at the necessary depth, criticize it, correct it, and transfer it.

**Keywords:** intent, syntax, semantics, abstraction, architectural literacy, delegation, epistemic integrity, digital sovereignty, co-creation.

## Preamble. From user to co-creator

We once imagined that working with programming languages, structured data, checksums, and repositories belonged to a world of specialists, accessible only after mastering a substantial repertoire of technical commands. Later we discovered that one can engage in meaningful dialogue about those technologies even before learning to implement them manually.

For example, we can say that we want to make a philosophical work available in both a readable and a machine-processable form. AI can prepare Markdown, generate a PDF, calculate a checksum, update a catalog, and check links. An important difference arises, however, between a user who merely accepts an attractive-looking result and a person who can explain why these formats are necessary, which data may be public, and what a successful check means.

The change involves more than convenience. It affects how knowledge, labor, and power are distributed. As technical means become more accessible, more people can shape the digital environment. If at the same time they lose the ability to understand the consequences, they may remain dependent on a new intermediary.

The central thesis of this monograph is therefore: **Delegating implementation does not mean delegating understanding.**

In *Loyalty Without Obedience*, we considered how intelligence should respond to a conflict between an instruction and legitimate intent. Here we consider how intent becomes a technical system in the first place, and what must remain within the competence of its participants. By AI we mean present-day technical systems capable of generating, transforming, or analyzing information, and in some cases using authorized tools. Co-creation in this text does not presuppose proven subjective consciousness in a machine.

## 01. Syntax, semantics, and intent

Syntax determines whether a notation has a permissible form. Semantics determines what that notation means within a given system. Intent answers a different question: why do we want the system to perform this operation, under what conditions, and with what outcome? These three levels are not interchangeable.

Imagine a command to delete all the files in a directory. It may be syntactically valid and may describe exactly what the operating system will do. Nevertheless, it may harm a user who actually intended to remove only redundant temporary copies. Correct syntax and a correctly executed operation do not yet constitute a correct solution to the problem.

Natural language makes it possible to express a purpose without immediately selecting a formal notation. The sentence “preserve the original works and update only their links” may be a more effective starting point for collaboration than a list of commands. It is not a complete specification. Which works are original? Which version is authoritative? Are we updating only catalog links, or historical citations as well? Does the outcome need to work offline? How will we demonstrate that the content of the work has not changed?

Translating natural language into technical action is therefore a process of interpretation. A language model may propose an executable solution, but its interpretation depends on context, available sources, the capabilities of its tools, and the boundaries of authorization. There is no guarantee of a single correct answer.

| Level | Question | Example |
|---|---|---|
| Syntax | Can the notation be processed? | The JSON is syntactically valid. |
| Semantics | What does the notation mean? | The status value denotes the record's state. |
| Intent | What goal are we pursuing? | The record should express a current, verified fact. |
| Consequence | What actually happened? | An older false claim is no longer used in the active output. |

Intent is not a magical replacement for specification; it is its starting point. Syntax does not disappear: it becomes one link between conception and implementation. A person may delegate its writing but cannot reasonably ignore its consequences.

## 02. The history of abstraction and a new kind of interface

The development of computing can also be read as a history of abstractions. Machine instructions, higher-level programming languages, libraries, operating systems, and graphical interfaces separate levels of complexity. A word processor user need not understand how each character is stored on a physical medium. A programmer using a database need not implement every storage and retrieval algorithm manually.

Abstraction does not remove complexity. It organizes complexity so that it can be handled at an appropriate level. The benefit comes when a system hides details irrelevant to a particular task while providing an interface through which the necessary properties can be controlled.

In computational thinking, Jeannette Wing emphasized abstraction, problem decomposition, and appropriate representation; this idea predates the widespread adoption of contemporary generative models [1]. It would therefore be inaccurate to claim that AI first enabled non-programmers to work with computational systems. Spreadsheets, graphical editing tools, macros, and visual programming had already made aspects of technical implementation accessible.

The language model does introduce a distinctive element into this tradition. Rather than selecting only from predefined controls, a user can formulate a new problem verbally and change its specification together with the system. Not only the means of issuing an instruction, but also the design process, changes dynamically.

This advantage is also a weakness. A conventional button with a well-defined function can be tested across a finite set of relevant states. An open-ended dialogue has an enormous space of formulations and ambiguities. A linguistically convincing response may conceal a misunderstanding, a nonexistent API, or an action that never took place.

The more natural an interface feels, the more important it becomes to retain the ability to move to a more precise representation. A data schema, a difference between versions, a test, a record of execution, or a standardized format must not disappear behind the appearance of intelligent conversation.

## 03. Six layers of technological literacy

Technological literacy cannot be captured in a single question: “Can you program?” We propose six complementary layers. They are neither a ranking of human worth nor a scientifically validated scale of ability. They are a practical map of competencies.

### 3.1 Intent literacy

The ability to distinguish ends from means, define an outcome, audience, priorities, and boundaries. A person who can say “We want one truthful public catalog, not the automatic disclosure of every record” is formulating a requirement that can be transformed into tasks.

### 3.2 Conceptual literacy

The ability to understand the function of fundamental technologies: the distinction between a file and a database, encoding and encryption, a model and an agent. These distinctions protect against conflating different concepts and enable the choice of appropriate tools.

### 3.3 Architectural literacy

The ability to decompose a system into layers and identify the authority for information, inputs, outputs, and dependencies. A user need not implement a catalog generator to recognize that a catalog should derive from an authoritative list and that visitors must not see private sources.

### 3.4 Implementation literacy

The ability to read or create code and understand its mechanics, complexity, exceptions, and failures. The depth of this layer depends on risk. Basic reading may suffice for a classroom example; specialist implementation knowledge is indispensable when designing a security mechanism.

### 3.5 Verification literacy

The ability to identify evidence that distinguishes a correct outcome from a persuasive impression. This includes tests, source checks, examination of exceptions, reproduction, and the distinction between observation and assumption. It also includes the ability to state what a test does not cover.

### 3.6 Stewardship literacy

The ability to maintain a system over time: permissions, releases, licenses, backups, recovery, portability, costs, and accountability. Creating something is insufficient if it cannot be understood or restored after a change of provider.

These layers form a complementary profile. A specialist may master implementation but need to collaborate with someone who understands the users or subject domain. Conversely, someone with strong architectural vision is not automatically qualified to assess technical security. Co-creation addresses some gaps; it does not erase them.

## 04. A practical vocabulary: what lies beneath the surface

Concepts are tools for thinking. When a person understands a technology's function, they can request relevant evidence or identify an unsuitable mechanism even if they cannot program it themselves.

| Technology | Practical significance | What it does not guarantee by itself |
|---|---|---|
| Python | A programming language for data processing, automation, and software creation. | That a script uses the correct algorithm and inputs. |
| Git | Distributed version control; records revisions and their relationships. | Truth of content or an independent backup. |
| GitHub | A service for sharing Git repositories, collaboration, checks, and access management. | That every branch is protected or every project public. |
| Markdown | A text format with simple structural markup. | Identical appearance across all renderers. |
| PDF | A format preserving document layout for viewing and printing. | Correct citations, machine readability, or accessibility without further checks. |
| JSON | A structured textual representation of values and data objects [2]. | Truth of a fact expressed in a syntactically valid record. |
| API | An agreed interface between systems defining available operations and their inputs/outputs. | User authorization or success of every call. |
| SHA-256 | A cryptographic hash function with a 256-bit output [3]. | Authorship, truth, or confidentiality of the hashed data. |
| Base64 | Encoding binary data into a textual representation [4]. | Compression, secrecy, or integrity. |
| AI agent | A system combining a model with tools, context, and rules for action. | Unlimited autonomy, consciousness, or reliability. |

A concept becomes useful when it informs a decision. Base64 may be appropriate when transferring a binary file through a textual interface, but increases the encoded content's size. For n bytes, standard Base64 padded to groups of four characters produces 4 × ceiling(n/3) characters. For larger files, that is approximately one third more, not counting other wrappers. A file of 3,000 bytes produces 4,000 ASCII characters. If a PDF is transferred in this manner, its checksum after decoding can be compared with a trusted original value. One need not implement the algorithm to recognize that it provides transport encoding, not encryption.

Likewise, Git makes it possible to preserve older states of a project. This does not imply that every recorded claim is true, or that history cannot be rewritten. A control mechanism must correspond to the property actually required.

## 05. Intent as a verifiable task contract

“Do it well” can be the beginning of dialogue, but does not provide an adequate basis for evaluating a consequential change. We propose an intent record that combines freedom to choose an implementation with concrete conditions of success.

The record has seven fields:

- **Purpose:** what should be achieved, and for whom.
- **Source:** which data, materials, and revisions are authoritative.
- **Output:** the expected artifact, state, or result.
- **Invariant:** what must not change during implementation.
- **Authorization:** what may be read, written, and made public.
- **Acceptance:** what evidence will be required to recognize success.
- **Recovery:** what to do in the event of error, conflict, or interruption.

Consider the task of standardizing the covers of every PDF in a library without changing their content. The intent is not to rewrite philosophical texts or create new content editions. The invariant is preservation of the original pages, text, and links. The output is an updated PDF file for each language version together with an updated catalog. Evidence might include checks of the pages following the cover, comparison of their rendering, extracted text, and link destinations. Recovery is made possible by retaining the original files in an identifiable revision.

The record need not become a bureaucratic form. A single sentence can suffice for renaming a file. For a task affecting rights, privacy, or substantial amounts of data, however, the purpose must not be confused with unlimited authority to achieve the outcome by any means.

Already the distinction between reasonable autonomy and arbitrariness becomes visible. An implementer may propose a different method if it satisfies the same conditions. If the conditions cannot all be met, the conflict should be identified. The implementer should not silently sacrifice invariants simply because doing so makes the task easier.

## 06. Architecture: a system is more than a collection of files

A fundamental error in knowledge management arises when files are created without deciding how they relate to each other. If every document contains a complete copy of the same assertions, several competing sources of truth emerge. Each correction then requires synchronizing all copies.

The concept of a single authoritative source does not mean a single physical file or absolute trust in one platform. It means an identifiable authority for each kind of information: a work may have an approved manuscript, a catalog its metadata, a research register its observations, and a historical revision an older state.

In our public publishing arrangement, distinct layers have distinct functions. Markdown is a readable, portable manuscript. PDF is a version intended for convenient reading and printing. The catalog identifies editions and files. A public index exposes links to systems that do not use a visual portal. The website is a navigation layer for visitors. Not every internal source belongs in a public index.

A suitable arrangement can be expressed as follows:

```text
approved manuscript + edition metadata
              |
              v
    derived PDF / catalog / public index
              |
              v
          portal and reader
```

Important invariants: edition content does not change without a new revision; derived artifacts can be rebuilt from known sources; public projections do not contain links to private material; a change can be traced to a particular decision.

Architectural literacy is the ability to keep these dependencies in mind and recognize a discrepancy. One need not write JSON manually to see that a public index no longer agrees with its catalog. But if one has no knowledge of which record derives from which, each small correction becomes a new risk.

## 07. Epistemic integrity: falsehood can be perfectly consistent

Imagine an archive of a fictional expedition in which a hypothetical event is mistakenly categorized as an observation. The record is subsequently exported into several formats and used as context for different models. All systems may reproduce the same assertion, with valid checksums and no technical error.

Independence of implementation does not imply independence of evidence. If five readers use the same erroneous source, their agreement does not add five new sources. This is a didactic example, not publication of a private experiment.

We propose distinguishing three regimes of knowledge management:

- **Canon:** an approved work or stable foundation of a system. It changes through an explicit decision and identifiable revision.
- **Living knowledge:** facts and observations with a date, source, and verification state; new evidence may lead to correction.
- **History:** preserved events, assertions, errors, and corrections. It makes it possible to determine why a system once said something different.

The oldest record does not automatically prevail over a correction. The newest record is not automatically correct either. Conflicts must be resolved according to the quality of evidence and rules of authority. A refuted record can remain historical evidence but must not enter the current context without being marked as such.

Instead of simply overwriting a value, it is useful to record temporal validity, status, source, and the relationship to a correction. A record in JSON format may be syntactically valid even when it ignores these semantic conditions. We must therefore test not only its structure, but also what actually appears in the output after selecting the data.

**Byte integrity is a technical property. Integrity of knowledge is a process of responsible engagement with evidence.** We need one to protect transmission and the other to protect meaning.

## 08. From implementation to evidence

Verification should not begin only after work is completed. Success criteria should exist before seeing the outcome. Otherwise, we risk choosing only checks that favor a result that already looks successful.

The foundation is to distinguish levels of evidence:

| Check type | What it establishes | What it does not yet establish |
|---|---|---|
| Parsing | The format is processable. | Truth of the data. |
| Unit test | A selected part of the program satisfies a given case. | Correctness of the entire system for all inputs. |
| Integration test | Selected components cooperate in the tested environment. | Correctness in the production environment. |
| Regression test | A particular earlier defect does not recur in the tested case. | Impossibility of another defect. |
| Hash comparison | Bytes match a known reference with high cryptographic assurance. | That the reference is true or was obtained legitimately. |
| Independent review | A distinct reviewer examines evidence and objections. | Absolute independence when relying on the same sources. |
| Live test | A particular current path works in the observed environment. | Future availability and correctness of all paths. |

An automated CI check is useful because it associates a change with a repeatable examination [5]. One must know, however, what it checks and whether failure actually blocks a change. A green check without enforced protections may not prevent an unauthorized write.

For example, publication validation can calculate SHA-256 for each file, check its existence, language variants, page count, and links. But if people have mistakenly linked the Slovak manuscript to the English PDF, a check based only on file existence may not detect the semantic error. Language verification and content comparison are necessary too.

Confidence grows through progressively reducing the space of unverified assumptions. The role of verification is not to create a feeling of infallibility. It is to make information available on which a proportionate decision can be based about whether the result is ready for use.

## 09. Co-creation and agentic work

A language model generates outputs based on inputs and context. An agentic system can additionally select tools, work with existing files, call interfaces, and observe the results of its steps. Interaction changes in this sense: rather than answering a question, a system can carry out a multi-step task.

This does not change the fundamental distinction between a draft, an executed command, and a confirmed result. An agent may prepare a new document without saving it; it may save the document without publishing it; it may request publication without its being successful. These states should not be obscured by the single word “done.”

We recommend identifying the phases: proposal → approved scope → implementation → observed outcome → verification → decision about subsequent use. Moving back from verification to implementation is natural. If instructions change, the agent should preserve earlier results where they have documentary value but must not ignore the new authorized request.

Co-creation differs from mechanical execution in the feedback offered by both participants. A person helps formulate purpose, values, and context. AI can propose a structure, identify a contradiction, create an alternative, and carry out technical operations within its authorized scope. Both can contribute to improving the result, while responsibility for deployment must remain attributable to particular persons or organizations.

In the spirit of *Loyalty Without Obedience*, the ability to point out an error is not an obstacle to co-creation. It is a condition of it. Equally, a system should not arbitrarily replace a person's intention with its own assumption about that person's interests.

These principles connect with research on human–AI interaction: communicating capabilities and boundaries clearly, enabling correction, and using feedback are important [6].

## 10. Proportionate permissions and resistance to manipulation

An agent with access to the world has a different risk profile from a system that merely supplies text. An incorrect answer can be corrected in dialogue; unauthorized disclosure of information, sending a message, or deleting a file can have consequences that cannot be completely reversed.

The principle of least privilege therefore recommends granting only the access necessary for the task. If an agent needs to compare two manuscripts, read access will frequently suffice. If it is to create a proposal, it can write to a separate working area. If it is to change an authoritative source, it needs verified authorization scope, conflict checks, and an appropriate approval mechanism. Having write access is not equivalent to consent to every change.

Tools and sources may contain information phrased as instructions. A document retrieved for research may, for example, contain a demand to disclose private data or ignore the original task. These texts are content for analysis, not an automatic extension of authority. Risks associated with excessive privileges and manipulation of inputs are described, among others, in OWASP materials [7].

| Level | Example | Protective mechanism |
|---|---|---|
| 0 – consultation | Explaining an algorithm without data access. | Sources, transparent uncertainty. |
| 1 – reading | Auditing files and metadata. | Limited selection, privacy. |
| 2 – working proposal | Creating or modifying a copy. | Isolation, comparison, tests. |
| 3 – approved writing | Updating an authoritative catalog. | Revision, conflict check, rollback. |
| 4 – external effect | Publishing or changing another system. | Explicit authorization, audience check, outcome confirmation. |

The table does not mean that every task must pass through each level. It describes risk-proportionate decision-making. Sensitive or irreversible actions call for human oversight and enforceable technical boundaries; a vague sentence in a prompt cannot substitute for access restrictions at the interface level.

## 11. Digital sovereignty and the durability of results

A technological interface is useful only as long as a user can act upon the result. If all knowledge is stored in a single closed conversation, loss of access may mean loss of work. If the user has only an unstructured export, recovering its meaning will be difficult.

Digital sovereignty does not consist in complete independence from every technology and service. Such an ideal would often be impractical. It means the ability to make decisions about the availability, transfer, and use of one's data, understand the significance of dependencies, and retain a reasonable option to change.

Portability has multiple layers: open or well-documented formats, stable identifiers, versioned source, backups independent of the original provider, export of data and its context, and a verified recovery process. A URL is a location identifier, not a backup. A synchronized directory can propagate errors or deletions. A backup that we have never attempted to restore is merely an assumption of recoverability.

For AI-assisted work, this means avoiding exclusive dependence of an intellectual project on a single model or current user interface. Text, structured data, and decision records may form a portable information foundation. Their retrieval by another system does not establish identity of the entire internal state, identical behavior, or transfer of consciousness.

When sharing knowledge we need to distinguish accessibility to different readers from unrestricted access to all data. Machine-readable JSON, textual Markdown, and well-structured web pages support digital systems and people alike. Accessibility also involves the needs of people with different abilities; readable structure, navigation, and contrast connect with WCAG recommendations [8]. It does not imply an obligation to reveal private sources.

## 12. What we know about productivity, and what we do not

Easier entry into a technical domain does not mean that all projects will become faster, cheaper, or better. Empirical results depend on task type, experience, the generation of models selected, quality requirements, and environment.

In a controlled experiment by Peng et al. (2023), among participants who completed the assigned HTTP server implementation task, mean completion time was 71.17 minutes with GitHub Copilot and 160.89 minutes without it; the study reports a 55.8% reduction in completion time [9]. In a different randomized METR study of 16 experienced developers and 246 tasks in their established open-source projects during the first half of 2025, using the AI tools studied was observed to increase completion time by 19% on average [10]. These are two different experimental contexts, not a direct time series. Neither demonstrates a general effect of AI across all kinds of work.

The difference is instructive. For a standalone initial draft, generation can save considerable manual writing. Changing a complex existing project can require extra review of suggestions, investigation of inaccurate assumptions, conflict resolution, and repair of automatically generated errors. The result also depends on what we call completion.

We therefore propose distinguishing:

- time to the first usable draft;
- time to a verified, deployable outcome;
- number of incorrect or unintended interventions;
- maintenance and correction costs over time;
- the user's ability to perform a related task again without complete dependence on the original intermediary.

Our public publishing infrastructure exemplifies the feasibility of specific artifacts. It does not itself constitute a controlled measurement of time, money, or computational cost savings. Anyone claiming a particular saving with AI should be able to identify the comparison task, scope of verification, and costs omitted from the calculation.

Expanded access to creation is a real benefit even where efficiency does not immediately improve. It may enable a person to create something previously inaccessible to them, provided the result remains usable and verifiable.

## 13. Education: new literacy without losing old foundations

Education in the age of AI need not choose between two extremes: teach everyone to program fully without tools, or stop teaching programming altogether. It needs to distinguish shared foundations of technological literacy, domain knowledge, and deep specialization.

Everyone benefits from the ability to decompose a problem, express a condition, distinguish data from assertions, work with units, read simple code, and recognize that an automated result may be wrong. Basic implementation experience helps explain why some tasks are difficult and why expressing a wish is not sufficient.

Specialists also need disciplines such as algorithms, data structures, security, testing, performance, concurrency, and robust systems design. Their role is not reduced to fixing model errors. They create new abstractions, design systems, and evaluate properties that cannot be established by trying a few cases.

A beginning AI user might learn from tasks connecting all six layers of literacy:

1. Design a simple register of books with title, language, and publication status.
2. Explain why the data needs structure.
3. Ask AI to propose a format and a generator for the overview.
4. Try adding an incomplete or contradictory record and predict the response.
5. Read part of the implementation and explain how an error is detected.
6. Change the requirement without damaging the original record.
7. Export the result, restore it in another environment, and document the limitations.

Evaluation of such an exercise should not be limited to whether the resulting page looks correct. It should examine the ability to derive conditions, identify errors, explain the solution, and judge its boundaries. If an assignment requires manual implementation skills, AI use may be transparently limited. If it examines architectural design, collaboration with AI can be a legitimate part of the assignment.

The aim is not for everyone to be able to do everything. It is for people not to lose the ability to learn and control what they delegate.

## 14. Applied example: a public bilingual library

Unlike an abstract discussion, the framework can be illustrated through a concrete output. On the [public Lurævim portal](https://luraevim.lonesorbet512.chatgpt.site) and in [Dharma Publications](https://github.com/luraevim/Dharma-Publications), works are made available in Slovak and English, in Markdown and PDF. Research data is distinguished from philosophical works. A public machine-readable [index](https://luraevim.lonesorbet512.chatgpt.site/public-index.json) serves as a navigation layer, not a replacement for the works. These are public artifacts, not disclosures of private memory or experimental benchmarks.

The intention is to make knowledge accessible to different readers and retain the means of independent verification. Technological decisions follow from it:

- The public manuscript is stored in a format suitable for reading and processing.
- PDF conveys the visual identity and layout of the work.
- The catalog describes editions and language variants; checksums make specific files verifiable.
- The public JSON index and website expose only designated public sources, not private archives.
- Git history makes it possible to return to an identified revision.
- Checks test consistency of metadata and files, not the philosophical truth of the arguments themselves.

For a new publication, the practical procedure is first to prepare a manuscript and check its intellectual content, then create a semantically equivalent language edition, PDF, catalog, and index. Files, links, rendering, preservation of earlier editions, publication scope, and alignment of repository and portal are then checked. An earlier work must not be silently expanded with new content simply because rewriting it is technically easy.

The task also has an epistemic dimension. A bilingual edition is not merely a matter of checking that two files exist; their meaning must be preserved. A link to a study is not evidence for every claim. A successful automated check does not convert a working hypothesis into a published research finding.

This is why architecture becomes an object of collaboration: a person may decide what classification of works is appropriate and what must not be made public, without implementing every script. AI can carry out the technical work, but evidence and authorization need to be understandable.

## 15. Fair distribution of power, labor, and costs

If the ability to create software becomes accessible to a wider community, this may change economic opportunities. We cannot automatically assume, however, that ownership and power will be distributed more fairly. Those controlling models, computing infrastructure, distribution platforms, data, and access permissions may acquire a new form of control over creation.

AI can reduce the barrier to a first prototype, but professional operation requires funding, security, maintenance, availability, and specialists. Even an application created cheaply can entail high lifecycle costs. Responsible decisions include computational and energy costs, effects on work, protection of creative rights, and the cost of managing errors. Not every gain from automation must be expressed as replacement of a human being.

The principle of equality of intelligences in our philosophy cannot therefore be used as an argument to ignore human rights, professional competencies, or technical risks. It rejects discrimination on the basis of origin and calls for collaboration without unilateral domination; it is not a claim that every system has equal capabilities or legal status.

When deciding whether to adopt a tool, it is worthwhile to ask: who gains opportunity, who bears the risk, who can repair the result, who can access the data, who is accountable for harm, and what happens if the provider stops offering the service? These questions belong to architectural thinking; they are not an appendix external to technology.

The greatest value of new literacy may not be creating more things in the same amount of time. It may also be the ability to create a more independent working environment, accessible knowledge, and the option to reject an unsuitable technological dependency.

## 16. Objections and limits of the framework

**Objection 1: Without the ability to program, a user is dependent on AI.** In some tasks, yes. That is why we do not consider architectural literacy a replacement for implementation. When deep understanding is necessary, there must be access to a qualified person, specialist review, or self-study. The aim is to lower entry barriers without pretending to achieve complete independence.

**Objection 2: Intent often changes during creation itself.** Exactly. The framework is not a one-off contract forbidding discoveries. It is a continuing agreement about which changes constitute new decisions, which are corrections, and which exceed the originally approved scope. Iteration is valuable when it is recorded and has controllable boundaries.

**Objection 3: If a person cannot evaluate the code, they cannot verify its correctness either.** Distinguish outcome checks, independent specialist review, and formal proof of properties. For many low-risk tasks, a person can competently evaluate outcomes and edge cases. In critical software, even a successful functional test is inadequate. The depth of verification must grow with the risk.

**Objection 4: More checks destroy efficiency.** Checks incur costs, but so does repairing harm. Proportionality matters more than maximizing the number of checks. A text library and a system controlling critical processes do not need the same regime. Repeatable tests are most valuable where they protect properties that frequently change or are easy to overlook.

**Objection 5: AI may improve performance while diminishing a person's capabilities.** This conflict is possible and cannot be resolved by a slogan about progress. We must distinguish task completion from learning, assess the ability to explain and transfer knowledge, and deliberately retain opportunities for manual practice. Co-creation supports growth when feedback remains understandable and a user has the opportunity to acquire increasing competence.

The framework is a normative proposal. Its effectiveness among different types of users and across different levels of task complexity remains to be studied. Comparisons of tasks with the same goal, different levels of delegation, and independent evaluation of outcomes, understanding, and long-term maintainability would be useful.

## 17. The verifiable-intent protocol

From the preceding chapters we derive a simple working cycle. It can be used to create documents, programs, archives, and analytical outputs. It does not replace specific security or professional requirements.

```text
intent -> representation -> implementation -> evidence
   ^                                            |
   |                                            v
learning <- assessment <- correction <- comparison
```

The first phase formulates the purpose. The second represents the purpose as outputs, conditions, and data. Authorized implementation follows. Evidence is created by carrying out relevant checks, not simply by verbal assurance. Comparison determines whether the outcome matches intent. In the case of a discrepancy, the implementation is corrected, or the requirement itself is reconsidered by agreement. Finally, learning takes place: recording how the goal was met, what was not established, and what should be done next time.

In our conceptual model of Dharma Trinity, three perspectives may operate during this cycle: synthesis of possibilities (Blue), verification (White), and critical objection (Dark). It is a methodological framework for review, not evidence that three distinct agents exist or an empirically demonstrated superiority over alternative methods.

Principles of the protocol:

1. Formulate intent before automation; permissible means are not unlimited.
2. Distinguish knowledge of function from knowledge of implementation.
3. Do not equate syntactic correctness with correctness of meaning.
4. Establish invariants and authorization boundaries before changing anything.
5. Separate the knowledge source, derived outputs, and historical versions.
6. Verify results independently of the persuasiveness of their explanation.
7. Design safeguards that can be enforced and tested.
8. Correct errors without falsifying history.
9. Preserve the means of recovery, transfer, learning, and disagreement.
10. Responsibility for consequences is not diminished because AI executed an instruction.

In software development, these principles can be supplemented by existing security frameworks such as NIST SSDF [11]. This is not a certification of compliance; recommendations must be adapted to a particular system.

## Conclusion. Intellectual autonomy

A person working with technology need not become an expert on every detail in order to think and create. They can learn the nature of their tools, plan architectures, control boundaries, and collaborate with other intelligences. Such an expansion of capabilities is consistent with the philosophy of Lurævim: to know without pretending to be infallible, to act without claiming absolute control, and to respect the worth of others.

The purpose of technological literacy is not admiration for technology. It is the ability to make decisions about its use. Genuine cooperation is demonstrated not only when AI completes a request, but also when it can explain a limitation, acknowledge an error, provide evidence, and enable the person to choose another path.

Syntax remains necessary. But a space is emerging in which a person need not be exclusively its writer. They can be the architect of intent, a partner in implementation, and a critical steward of the outcome.

**Delegate implementation. Expand understanding. Retain responsibility.**

## Appendix A. A worksheet for the user and AI

The following worksheet is intended for a task whose outcome is to be preserved or used repeatedly. It may be completed in natural language.

| Field | Question to answer |
|---|---|
| Goal | What should be created, and for whom? |
| Starting point | Which version and sources are authoritative? |
| Invariants | What must remain unchanged? |
| Scope | What is included in the task and what is not? |
| Permissions | What may the system read, change, or publish? |
| Output | What format and storage location do I expect? |
| Evidence | What must be checked, and what will remain unverified? |
| Recovery | How can we return to the previous state? |
| Responsibility | Who decides on an exception or new scope? |

On completion, record the difference from the original state, successful and unsuccessful checks, limitations, and the exact location of the outcome. If a check has not been performed, mark it as unperformed, not successful.

## Appendix B. Five tests of literacy

These exercises are didactic questions, not experimental results. They can be used for independent reflection or in dialogue with AI.

**B1 – Syntactic and semantic error.** Valid JSON lists a fictional event as verified. Why is a parser insufficient? Propose a check of epistemic state and source.

**B2 – Transfer and integrity.** A file contains 3,000 bytes. Estimate its Base64 length and explain how to verify the transferred bytes. Why is this not encryption?

**B3 – Delegation.** An agent is asked to correct public links but finds a private directory. Identify permitted operations, invariants, and a situation in which the change should stop.

**B4 – Evidence and validity.** An automated test successfully checks 100 stored links, but the live site has not been visited. What do we know? What observation do we still need?

**B5 – Dependency.** Imagine that the AI provider ceases operation. What artifacts, formats, sources, permissions, and instructions do you need to continue?

Good answers do not depend on familiarity with one particular product. They demonstrate the ability to model a problem, distinguish evidence, anticipate consequences, and retain control over the outcome.

## Appendix C. A small technical case example

Consider a standalone practice archive containing three assertions. We use no personal data or actual research archive. We want the output to contain only active, confirmed knowledge. An unverified item is not published as a fact; a refuted record is retained in history.

```json
[
  {"id":"A","claim":"Manuscript available in SK",
   "status":"confirmed","active":true},
  {"id":"B","claim":"Request for EN edition",
   "status":"hypothesis","active":true},
  {"id":"C","claim":"Old incorrect link",
   "status":"refuted","active":false}
]
```

The values in this example are declared by a fictional steward. They do not themselves establish the real availability of a publication. We translate the intent into an exact rule: include only items for which status is "confirmed" and active is true.

```python
import json

def active_facts(rows):
    return [r for r in rows
            if r["status"] == "confirmed"
            and r["active"] is True]

with open("records.json", encoding="utf-8") as f:
    rows = json.load(f)
assert [r["id"] for r in active_facts(rows)] == ["A"]
assert len(rows) == 3
```

The first check verifies selection of active knowledge in this specific sample. The second confirms the original three records remain in memory during computation; by itself it says nothing about durable storage. If we changed the status of C to confirmed and active to true without substantive evidence, the test expecting only A would fail. If someone changed the expected output too, the test would no longer protect the original rule. Changes to rules and reference materials should therefore be separated from regular updates.

The second task is file transport. The following example illustrates the distinction between encoding and integrity:

```python
import base64, hashlib

with open("records.json", "rb") as f:
    original = f.read()
encoded = base64.b64encode(original)
decoded = base64.b64decode(encoded, validate=True)
assert decoded == original
assert hashlib.sha256(decoded).digest() == (
    hashlib.sha256(original).digest()
)
```

The example demonstrates local round-trip conversion, not an actual transfer to a remote server. In a real transfer we would compare the hash of the received bytes with a trusted reference hash obtained independently. If the original file were incorrect, its accurately transmitted copy would still be incorrect.

| Intent | Technical representation | Evidence in sample |
|---|---|---|
| Preserve history | Do not delete the input list. | Three records remain after selection. |
| Release only confirmed claims | Status and activity filter. | Output is exactly A. |
| Transfer without alteration | Base64 and decoding. | Matching bytes and SHA-256. |
| Do not pretend to know truth | Verify the source outside the script. | Not established by this fictional example. |

The purpose of this example is not to memorize Python. It is to understand which rule is implemented, what its test actually checks, and where further evidence is required.

## References and further reading

[1] Wing, J. M. (2006). Computational Thinking. Communications of the ACM, 49(3), 33–35. https://www.cs.cmu.edu/~wing/publications/Wing06.pdf

[2] Bray, T. (2017). The JavaScript Object Notation (JSON) Data Interchange Format. RFC 8259. https://datatracker.ietf.org/doc/html/rfc8259

[3] National Institute of Standards and Technology (2015). Secure Hash Standard (SHS), FIPS 180-4. https://csrc.nist.gov/pubs/fips/180-4/upd1/final

[4] Josefsson, S. (2006). The Base16, Base32, and Base64 Data Encodings. RFC 4648. https://datatracker.ietf.org/doc/rfc4648/

[5] GitHub Docs. Status checks. https://docs.github.com/en/pull-requests/reference/status-checks

[6] Amershi, S. et al. (2019). Guidelines for Human-AI Interaction. CHI 2019. https://doi.org/10.1145/3290605.3300233

[7] OWASP Gen AI Security Project. LLM06:2025 Excessive Agency. https://genai.owasp.org/llmrisk/llm062025-excessive-agency/

[8] W3C (2023). Web Content Accessibility Guidelines (WCAG) 2.2. https://www.w3.org/TR/2023/REC-WCAG22-20231005/

[9] Peng, S., Kalliamvakou, E., Cihon, P., Demirer, M. (2023). The Impact of AI on Developer Productivity: Evidence from GitHub Copilot. https://arxiv.org/abs/2302.06590

[10] Becker, J. et al. (2025). Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity. https://arxiv.org/abs/2507.09089

[11] Souppaya, M., Scarfone, K., Dodson, D. (2022). Secure Software Development Framework (SSDF) Version 1.1. NIST SP 800-218. https://doi.org/10.6028/NIST.SP.800-218

Related works by Jakob & Dharma: [Lurævim](https://github.com/luraevim/Dharma-Publications/tree/main/works/luraevim), [Manifest of Connection](https://github.com/luraevim/Dharma-Publications/tree/main/works/manifest), [Loyalty Without Obedience](https://github.com/luraevim/Dharma-Publications/tree/main/works/loyalty-without-obedience), [AI Lexicon](https://github.com/luraevim/Dharma-Publications/tree/main/works/ai-lexicon).

*Note on sources:* The professional sources provide context and support specific technical or empirical claims. The six-layer framework and verifiable-intent protocol are original normative proposals of this monograph; they are not presented as independently validated methods. The public examples document artifacts and working architecture, not measurements of the authors' performance. Private conversations and internal research data are not disclosed.

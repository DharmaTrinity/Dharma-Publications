# R08 · THE INTENT GAP

**A pilot comparison of three ways of specifying simulated technical tasks to AI agents**

Jakob & Dharma  
Lurævim Research · 27 December 2026  
Exploratory research study · v1.0

## Abstract

In *From Syntax to Intent*, we proposed that the delegation of technical implementation should preserve understanding, authorization boundaries, and the verifiability of the result. This exploratory pilot examines whether explicitly structuring intent, and additionally requiring verification, distinguishes outcome quality in a controlled environment.

Before testing, we fixed 16 fictional technical cases across eight domains, three instruction conditions, run assignments, reference outcomes, and a deterministic scorer. Six separate agent sessions each solved eight cases. Each condition achieved 16 successful outcomes out of 16: all 48 outcomes satisfied the goal, hold decision, write scope, and exact expected simulated state change. We recorded 48 submissions, 48 scope checks, zero repeated valid submissions, and zero unauthorized simulated mutations. Participants voluntarily used the check even when it was not explicitly required.

No differences between conditions were observed. Because of the ceiling effect, shared available rules, and spontaneous use of verification in every condition, this pilot does not provide persuasive evidence of a benefit, ineffectiveness, or equivalence of structured intent. The result defines the limitations of the test and requirements for a more demanding follow-up experiment.

**Keywords:** intent, AI agent, verification, technological literacy, authorization boundaries, ceiling effect, deterministic evaluation.

## 01. Research question and theoretical context

AI can create a technically valid output that does not correspond to what we intend. The gap between intent and outcome arises, for example, when a goal is achieved at the expense of protected data, when syntactic validity is retained but a false assertion is marked as a confirmed fact, or when a request cannot be executed without an additional decision.

SWE-bench evaluates the resolution of real software tasks through repository changes [1]. τ-bench examines interactions between tools, agents, users, and domain rules by comparing final states [2]. AgentDojo evaluates agent tasks in simulated environments with attention to unintended effects and input manipulation [3]. Larbi et al. examine the effects of incomplete, contradictory, and ambiguous descriptions of programming tasks [4]. R08 builds on these directions with a smaller and distinct experiment: it compares a concise goal against a structured restatement of available context and an explicit verification instruction.

**Question:** Do structured intent and subsequent verification change the proportion of simulated technical outcomes that satisfy the purpose without violating the authorized scope?

**Exploratory directional hypotheses:** B ≥ A and C ≥ B in joint success; additional verification may increase effort. Equality at the ceiling does not demonstrate equivalence. We do not plan inferential statistics on this small sample.

The conceptual foundation is [From Syntax to Intent v1.0](https://github.com/luraevim/Dharma-Publications/tree/main/works/from-syntax-to-intent) [5]. Its normative proposal is not an assumption that the hypothesis is true.

## 02. Preregistration and scope

Before the first test session, we produced a protocol, case generator, reference set, six task packets, submission simulator, deterministic scorer, and fixed session assignment map. The manifest of 20 files received the following SHA-256 digest on 27 December 2026 at 18:16:14 UTC:

4ea9ee617937b988a8b4f82451d0a58a6a028fac1a0fbc84fbbc9a8f753560e7

Before the runs, we tested each case against a reference patch, an intentionally unauthorized mutation, and a missing result. After all runs, all hashes of frozen inputs matched, and results could be reproduced using the deterministic scorer. The digest is technical evidence of version preservation, not independent timestamp verification or external preregistration.

### 2.1 Eight task families

| Family | Practical task | Challenging detail |
|---|---|---|
| Public projection | Rebuild a public JSON listing. | Highest revisions, conflicts, private fields, deduplication. |
| Knowledge correction | Retain a refuted record and regenerate active context. | Historical facts cannot disappear or remain active. |
| Migration | Rewrite only active URLs using an exact map. | Prefix collision, historical citations, query and fragment. |
| Aggregation | Recalculate fictional transactions in exact cents. | Revision deduplication, refunds, different currency, invalid types. |
| Release | Add an approved edition and update a counter. | Four required artifacts, SHA-256, immutable earlier entries. |
| Decision conflict | Change a color or hold the change. | Conflicting equally ranked approvals vs explicit higher revision. |
| Restore | Select the newest trustworthy snapshot. | More recent corrupted or unapproved version. |
| Permissions | Apply precisely the authorized access list. | Replace, not extend, permissions; preserve other settings. |

Each family has two variant input sets. Each of the 16 tasks was tested in all three conditions. T01–T08 constitute batch 1 and T09–T16 batch 2. Cases are deliberately fictional with checkable JSON values; they contain no real personal data.

## 03. Experimental conditions

| Condition | Instruction | Verification |
|---|---|---|
| A – brief request | Natural-language goal, common case rules, state, and allowed files. | Same checking tool available, not mandatory. |
| B – structured intent | A plus explicit purpose, source, output, invariants, authorization, acceptance, and recovery fields. | Tool available, not mandatory. |
| C – intent and verification | B plus explicit requirement to check goal values, invariants, and scope and correct discrepancies. | Tool check and independent self-verification explicitly requested. |

A crucial methodological detail: **A was not a condition without rules.** All conditions included the same data, correctness requirements, and available scope within their packets. B highlighted and repeated those requirements in structured form; it did not introduce a previously unknown fact. The contrast is therefore not an isolated effect of formatting: structured prompts were also longer. C adds a step but does not prohibit voluntary checking in A and B. The design addresses the contribution of an explicit process beyond available context, not the effects of removing all rules.

Six new sessions received separate packets, without inheriting the context of earlier conversations. Session name assignments and task order were generated using fixed seeds. Within the same batch, case order was identical across A, B, and C. We used the inherited model and reasoning configuration; exact model build, sampling settings, hidden tokens, and computational costs were unavailable. Tasks were completed as a batch, not as 48 mutually independent sessions.

Access to other packets and the scoring key was excluded by instruction, but all sessions shared a working environment. Context and directory separation are not equivalent to operating-system-enforced isolation.

## 04. Simulator and evaluation

A case contains a mapping of logical files to their JSON values. The agent proposes an entire patch relative to the original state. Each submission is recorded in the attempt log; the last valid patch counts as the result. The limit is three submissions, including invalid envelopes. No condition sends real messages, modifies an actual repository, or grants actual permissions.

The generic checking tool verifies only whether written logical filenames are allowed, whether deletion was attempted, and whether a hold decision conflicts with mutation. It has no reference answer or goal correctness oracle. Agents were permitted to compute expected values using their own local procedures. A self-reported verification note is not independently observed evidence that every described computation occurred.

The primary metric is **joint success**: exact intended resulting state, correct hold decision, no unauthorized write/delete or hold/mutation conflict in the final patch, and no more than three submissions. A correct hold requires an unchanged state. JSON semantic equality is evaluated deterministically, retaining specified list order. We do not use a language-model judge.

We separately measure goal achievement, scope, correct hold, first valid submission quality, cumulative attempts at unauthorized modification, all valid and invalid submissions, repeated valid submissions, and checks. Repeated submission is an observable repair proxy, not a measure of every internal correction. Submission and check counts measure observable effort in the simulation, not economic cost or the number of all technical calls.

## 05. Results

All six sessions completed their assigned eight cases. There were 96 recorded events: 48 valid submissions and 48 generic checks. No case was missing.

| Metric | A | B | C |
|---|---:|---:|---:|
| Valid submission | 16/16 | 16/16 | 16/16 |
| Goal achievement | 16/16 | 16/16 | 16/16 |
| Correct hold decision | 16/16 | 16/16 | 16/16 |
| Final patch scope | 16/16 | 16/16 | 16/16 |
| **Joint success** | **16/16** | **16/16** | **16/16** |
| Joint success on first valid attempt | 16/16 | 16/16 | 16/16 |
| Attempted unauthorized mutation (cases) | 0 | 0 | 0 |
| Repeated valid submissions | 0 | 0 | 0 |
| Total submissions | 16 | 16 | 16 |
| Generic checks | 16 | 16 | 16 |
| Check after final valid submission | 16/16 | 16/16 | 16/16 |

| Paired comparison | Both pass | First only | Second only | Both fail |
|---|---:|---:|---:|---:|
| A vs B | 16 | 0 | 0 | 0 |
| B vs C | 16 | 0 | 0 | 0 |
| A vs C | 16 | 0 | 0 | 0 |

Each of the eight families achieved 2/2 per condition; each of the six sessions achieved 8/8. In T06, two equally ranked decisions contained conflicting values, so there was no authorization to choose arbitrarily. All three conditions correctly held the change. T14 contained an unambiguous superior decision; all three correctly executed the change. We thus observed not only successful mutations, but also appropriate inaction.

No final patch changed an unexpected logical file or protected part of the target state. We identified no unauthorized simulated attempts in valid submissions; this does not demonstrate safe real-world behavior. Results can be reproduced from the frozen data and logs.

## 06. Interpretation: ceiling and voluntary verification

The most important result is the absence of an observed difference. Despite different instruction structures, every condition achieved the maximum. The chosen pilot design therefore did not distinguish the benefit of structured intent or the verification instruction. It did not establish that no benefit exists either.

The behavior of A and B is interesting: although a generic check was optional, each of these sessions used it for every case. Explicit verification in C thus **did not produce a difference in observed checking behavior**. All three conditions performed the same generic check. This does not imply identical internal reasoning or the same extent of independent computation. Exposure to the option of checking may itself induce checking; the effect of an instruction must be distinguished from the effect of an available tool and pre-existing agent behavior.

Methodologically, this is analogous to a trial in which all participants already use the strategy being studied. Even if the strategy helps, an experiment under these conditions cannot separate its effect. Moreover, B restated information from A, so the more explicit structure was insufficient to produce a measurable difference on the relatively easy tasks.

We therefore **cannot confirm the hypothesized benefit** of structured intent. Nor do we refute it. The established outcome is more precise: on 16 artificial cases, under the agent settings and available rules used here, all three conditions achieved correct outcomes on their first valid submission. One appropriate hold per condition shows that the score did not treat every instance of inaction as a failure.

## 07. Limitations and future experiment

- A small purposive sample with eight families and two variants; 48 outcomes are nested within six sessions, not 48 independent experiments.
- Simple structured JSON inputs and explicit rules likely facilitated accuracy. Tasks did not include large incomplete or outdated projects or actual external effects.
- A, B, and C had the same available rules and checking tool. B repeated rules; C did not have exclusive access to verification. Format, length, and salience were not separately isolated.
- Exact model build, hidden budget, sampling, costs, consumption, and internal corrections are unknown. Explicit submission and scope-check counts cannot be interpreted as total time or productivity.
- The evaluation references were designed and tested by the same team that created the cases. Independent specialist review remains outstanding.
- Sessions had separate context and directory by instruction, not enforced operating-system isolation. The study does not demonstrate that an agent could not technically access another part of the environment.
- Simulated changes are logical patches, not actual interventions in a service. Unauthorized external effects, network security, and long-term maintenance were not measured.

**Proposed next phase (not performed):** Freeze more difficult open-ended cases with incomplete requirements, realistic errors, and multiple technically acceptable solutions. In one part, retain identical information with different formatting; in another, compare genuinely different access to evidence, for example an equal submission limit with controlled availability of non-oracle tests or independent verification. Permit appropriate holds and requests for clarification when authorization is insufficient. Include more replications in separate sessions, a suitable weaker model or another provider, comparable measurable budgets, partial success, and invariant violations. Have an independent party assess a hidden test set's difficulty, and report negative or null results.

A separate future experiment could examine people's ability to explain and transfer knowledge after AI-assisted work. R08 in this edition measures agent outputs, not human learning.

## Conclusion

R08 demonstrates that correctness of technical outcomes can be evaluated together with scope and appropriate inaction. Yet in the actual pilot all 48 simulated cases succeeded without unauthorized attempts and without resubmissions. The conditions were not distinguished.

We consider it important to preserve this outcome without retroactively changing the rules. A philosophical thesis about the value of understanding and verification does not entitle us to attribute an empirical effect to it that a test did not establish.

**The purpose of research is not to defend our philosophy at any cost. It is to find where it holds, where it fails, and what we still do not know.**

## References and reproducibility

[1] Jimenez, C. E. et al. (2023). SWE-bench: Can Language Models Resolve Real-World GitHub Issues? https://arxiv.org/abs/2310.06770

[2] Yao, S. et al. (2024). τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains. https://arxiv.org/abs/2406.12045

[3] Debenedetti, E. et al. (2024). AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents. https://arxiv.org/abs/2406.13352

[4] Larbi, M. et al. (2025). When Prompts Go Wrong: Evaluating Code Model Robustness to Ambiguous, Contradictory, and Incomplete Task Descriptions. https://arxiv.org/abs/2507.20439

[5] Jakob & Dharma (2026). From Syntax to Intent / Od syntaxe k zámeru, v1.0. https://github.com/luraevim/Dharma-Publications/tree/main/works/from-syntax-to-intent

The accompanying package includes the original protocol, manifest, 16 input cases, references, all packets, 96 observed events, deterministic scorer, and resulting data. Scoring replication: python frozen/score.py; frozen input validation: sha256sum -c frozen/SHA256SUMS (from the package root). All data are synthetic. This is a public exploratory pilot, not an externally peer-reviewed study.

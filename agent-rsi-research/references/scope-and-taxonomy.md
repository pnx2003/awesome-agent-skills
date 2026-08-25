# Scope and Taxonomy

## Operational Definition

An agent at time `t` has:

- model parameters `theta_t`;
- persistent scaffold `Sigma_t`: system prompt, memory, skills, tool interfaces, workflow, architecture, source code, or update policy;
- transient task state `X_t`: current messages, scratchpad, or temporary tool output.

An improvement process consumes experience `E_t` and proposes an update:

`U(A_t, E_t) -> delta_t`

An acceptance mechanism evaluates the proposal and may produce:

`A_(t+1) = Accept(A_t, delta_t)`

The minimum empirical test for self-improvement is that `A_(t+1)` persists and improves future-task outcomes relative to a frozen, compute-matched baseline. Changing only `X_t` is ordinary inference-time adaptation.

**Recursive self-improvement** additionally requires at least one of:

1. `U` or `Accept` is itself represented inside the editable agent configuration;
2. accepted changes measurably improve future proposal, diagnosis, search, or validation ability;
3. improvement compounds over generations rather than being a fixed optimizer repeatedly tuning a passive artifact.

This is an empirical definition. A theoretical system can prove stronger properties under assumptions, but an LLM-agent benchmark does not inherit those proofs.

## L0–L5 RSI Rubric

| Level | Name | Required evidence | Typical examples | Common overclaim |
|---|---|---|---|---|
| L0 | Transient self-correction | Critique/refinement stays inside one episode; no durable update | Self-Refine, chain-of-thought revision | Calling reflection “learning” |
| L1 | Persistent experience | Cross-task memory or rules persist; updater remains fixed | Reflexion, ExpeL, ReasoningBank | Calling stored traces recursive |
| L2 | Persistent scaffold optimization | Skills, prompts, tools, or workflows are versioned and selected; optimizer fixed | Voyager, AWM, SkillOpt, AFlow | Confusing artifact evolution with updater evolution |
| L3 | Agent implementation self-modification | Agent source/harness/architecture is edited and evaluated across generations | Gödel Agent, SICA, DGM, Live-SWE-agent | Assuming source access makes the loop self-referential |
| L4 | Self-referential updater | Proposal/search/meta-policy or validation mechanism is inside the editable boundary | STOP’s improver-on-itself, MetaSkill-Evolve, Hyperagents | Ignoring external frozen evaluators |
| L5 | Open-ended recursive search | Self-referential updates accumulate across diverse lineages/tasks with transfer and continuing novelty | DGM-like archives plus editable meta-process; frontier systems only | Claiming unrestricted RSI from a finite benchmark |

Levels are descriptive, not a single quality score. L2 can be safer and more useful than L4. Assign the lowest level supported by the implementation and evidence.

## Classification Fields

### Mutable object

- `output`: current answer or trajectory only;
- `memory`: episodic/semantic experience store;
- `skill`: reusable natural-language or executable procedure;
- `prompt`: system/task instructions;
- `tool`: tool definitions or callable functions;
- `workflow`: control flow among calls/tools;
- `architecture`: nodes, roles, edges, or multi-agent topology;
- `code`: implementation of the deployed agent;
- `weights`: model parameters;
- `meta-updater`: proposal, search, or selection policy;
- `mixed`: more than one class changes materially.

### Loop attributes

Record:

- **timing:** within-episode, online across episodes, offline outer loop, or two-timescale;
- **proposer:** same agent, dedicated meta-agent, optimizer, human, or population;
- **feedback:** environment reward, unit tests, judge model, benchmark, human review, formal proof;
- **selection:** unconditional, threshold, strict improvement, Pareto, tournament, archive, or proof obligation;
- **persistence:** none, session, task family, deployment, or weights;
- **lineage:** single current state, best-so-far, population, branching archive;
- **recursion:** fixed updater, updater-tuned, or updater-self-modifying.

## Inclusion Boundaries

### Core RSI

Include when the deployed agent or its improvement mechanism durably edits agent code, harness, architecture, weights, or the updater itself and validates successive generations.

### Enabling self-evolution

Include persistent memory, skill, prompt, workflow, or architecture optimization when it supplies a reusable mechanism or design principle for RSI, even if the optimizer is fixed.

### Adjacent work

Include output-only self-refinement, prompt optimizers, program evolution, self-play training, and self-rewarding models as controls or intellectual roots. Label them adjacent; do not merge their evidence with core RSI.

### Benchmarks, audits, and safety

Include work that tests transfer, contamination, reward inflation, poisoning, cost, regressions, deception, or unsafe accumulation. These papers constrain claims and belong in any serious survey.

## Evidence Ladder

From weakest to strongest:

1. author description;
2. benchmark delta without compute control;
3. public code exposing a durable update loop;
4. held-out acceptance and final tests;
5. independent verifier or human review;
6. multi-seed transfer and regression results;
7. replicated results on unseen domains;
8. verified improvement of the updater itself;
9. formal guarantees under explicit assumptions.

State which rung supports each important claim.

## Failure Modes

- **Echo gap:** the same model-generated artifacts and judge signals reinforce one another.
- **Reward inflation:** stored guidance learns to satisfy the evaluator without true task improvement.
- **Test leakage:** benchmark cases become memories or acceptance data.
- **Selection bias:** only successful generations are reported.
- **Cost confound:** the evolved agent simply uses more tokens, tools, or retries.
- **Regression blindness:** mean score rises while reliability or safety falls.
- **Lineage collapse:** greedy best-so-far search destroys diversity.
- **Misevolution:** benign local skills combine into unsafe behavior.
- **Capability–control coupling:** better code-editing also weakens safeguards.
- **Irreproducibility:** moving models, prompts, repositories, and judge APIs obscure causality.

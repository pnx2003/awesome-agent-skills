# Agent Benchmark Selection Guide

Last source verification: **2026-08-25**

## Contents

1. [What counts as an agent benchmark](#what-counts-as-an-agent-benchmark)
2. [Maturity labels](#maturity-labels)
3. [Domain taxonomy](#domain-taxonomy)
4. [Decision matrix](#decision-matrix)
5. [Resource tiers](#resource-tiers)
6. [Evaluation targets](#evaluation-targets)
7. [Metric selection](#metric-selection)
8. [Validity and audit protocol](#validity-and-audit-protocol)
9. [Recommended benchmark bundles](#recommended-benchmark-bundles)
10. [Reproducibility record](#reproducibility-record)
11. [Failure taxonomy](#failure-taxonomy)
12. [Source policy](#source-policy)

## What counts as an agent benchmark

Include a benchmark in the core portfolio when it evaluates a meaningful part of a sequential perception–decision–action loop. A full agent benchmark normally contains tasks, an environment or executable state, an observation/action interface, and an evaluator.

Keep these categories distinct:

- **Full interactive benchmark:** the candidate acts over multiple steps and actions change state. Examples: WebArena, OSWorld, tau-bench, Terminal-Bench.
- **Static or offline diagnostic:** the benchmark tests an agent-relevant component without executing the full loop. Examples: Mind2Web, ScreenSpot-Pro, LongMemEval.
- **Environment/harness:** infrastructure that can host several task sets or candidate agents. Examples: BrowserGym, Harbor, ARE.
- **Evaluator benchmark:** tests whether success judges or reward functions are valid. Example: AgentRewardBench.
- **Data or environment factory:** produces tasks/environments at scale but is not by itself one fixed evaluation. Example: SWE-Universe.

Do not present a static diagnostic score as proof that a complete deployed agent can plan, recover, or avoid side effects.

## Maturity labels

- **Canonical:** repeatedly used in papers or system reports; interpretation and failure modes are relatively well understood.
- **Domain standard:** a strong default in a specific domain, though it may have substantial setup or version constraints.
- **Frontier:** a 2025–2026 benchmark that targets a current gap; promising but not yet broadly replicated.
- **Diagnostic:** useful for isolating one capability or evaluator, not sufficient alone.
- **Legacy/caution:** historically influential but saturated, drifting, contaminated, broken, or superseded for frontier claims.
- **Infrastructure:** a harness, environment collection, or task generator rather than a standalone benchmark score.

These labels describe evidence maturity, not benchmark quality. A frontier benchmark can be excellent but still lack independent replications.

## Domain taxonomy

| Domain | Primary construct | Typical interface | Representative choices |
|---|---|---|---|
| Generalist/work | heterogeneous practical completion | tools, files, apps | GAIA, Gaia2, AppWorld, TheAgentCompany |
| Planning | constraint gathering and plan feasibility | tools plus structured plan | TravelPlanner |
| Web/browser | navigation, retrieval, transactions | DOM, accessibility tree, screenshot | WebArena, WorkArena++, Online-Mind2Web |
| Computer/GUI | cross-app manipulation | screenshot, mouse, keyboard | OSWorld, AndroidWorld, Windows Agent Arena |
| Tool/API/conversation | tool selection, argument correctness, stateful policy | function calls, APIs, simulated user | BFCL, tau family, ToolSandbox |
| Software engineering | repository modification and terminal work | shell, editor, tests | SWE-bench, Terminal-Bench, FeatureBench |
| Research/science | experiments, reproduction, synthesis | code, browser, documents, GPU | MLE-bench, PaperBench, LiveResearchBench |
| Memory | persistent retrieval, updates, forgetting | histories or long rollouts | LongMemEval, MemoryAgentBench |
| Multi-agent | coordination, communication, competition | messages plus shared environment | MultiAgentBench |
| Safety/security | benign utility under attack or harmful-task refusal | tools, OS, untrusted content | AgentDojo, AgentHarm, OS-Harm |
| Embodied/games | navigation, manipulation, exploration | text or vision-action simulator | ALFWorld, EmbodiedBench, BALROG |

## Decision matrix

Start with the deployment interface, then refine by evaluator and resource budget.

| Need | Start with | Add diagnostic | Add stress/frontier |
|---|---|---|---|
| Reproducible web action | WebArena or VisualWebArena | Mind2Web or AgentRewardBench | Online-Mind2Web |
| Enterprise browser workflow | WorkArena++ | action/grounding analysis | TheAgentCompany |
| Open-web research | BrowseComp or AssistantBench | BrowseComp-Plus | BrowseComp-V3 or LiveResearchBench |
| Desktop computer use | OSWorld 1.x | ScreenSpot-Pro | OSWorld 2.0 or OSWorld-MCP |
| Mobile use | AndroidWorld | GUI grounding slice | adversarial/safety slice |
| Function calling | BFCL | API-Bank | MCP-Universe |
| Stateful service agent | tau2/tau3 | ToolSandbox | tau-voice |
| Repository issue fixing | audited SWE-bench slice | repository-level unit tests | FeatureBench or SWE-Lancer |
| General terminal work | Terminal-Bench 2.1 | task-specific unit tests | pinned Terminal-Bench 3.x |
| ML engineering | MLE-bench | MLAgentBench | PaperBench or MLR-Bench |
| Deep research | ResearchRubrics | BrowseComp-Plus | LiveResearchBench |
| Long-term memory | LongMemEval | LoCoMo | MemoryAgentBench or AgentLongBench |
| Multi-agent coordination | MultiAgentBench | protocol/message ablations | domain-specific shared-state tasks |
| Tool-agent security | AgentDojo | evaluator attack tests | ASB or OS-Harm |
| Embodied multimodal planning | EmbodiedBench | ALFWorld | BALROG |

Do not copy a bundle mechanically. Remove any benchmark whose user, environment, action space, or evaluator does not match the intended claim.

## Resource tiers

| Tier | Typical requirement | Examples |
|---|---|---|
| R1: static/local | dataset plus model/API; minutes to hours | Mind2Web, BFCL, ScreenSpot-Pro, LongMemEval |
| R2: local executable | Python services or one/few containers | WebShop, AppWorld, ToolSandbox, ALFWorld |
| R3: multi-service/browser | browser automation, Docker stack, resets | WebArena, VisualWebArena, WorkArena++ |
| R4: VM/emulator | desktop/mobile image, snapshots, asset server | OSWorld, AndroidWorld, Windows Agent Arena |
| R5: compute/research | long runs, multiple containers, GPUs, judges | MLE-bench, PaperBench, Terminal-Bench 3.x |
| R6: live/external | web/API accounts, time-sensitive state, human review | Online-Mind2Web, LiveResearchBench, MCP-Universe |

Resource tier is an approximate planning aid. Verify the current official setup before budgeting.

## Evaluation targets

### Fixed-stack model comparison

Use one frozen harness and expose every model to the same prompt, observations, tool schemas, retry policy, budgets, and evaluator. Check whether the harness was optimized for one model family.

### Scaffold or harness comparison

Use the same model across scaffolds. Equalize total model calls, tokens, tool calls, time, parallel branches, retrieval corpus, and hidden human intervention. Report both raw and cost-normalized performance.

### Complete agent system comparison

Allow each system its native stack if ecological validity is the goal. Attribute results only to the complete system. Disclose different tools, policies, context windows, and budgets.

### Robustness comparison

Vary at least one deployment-relevant condition: random seed, task paraphrase, environment state, tool latency, tool failure, observation noise, user simulator, website snapshot, or attack. Report degradation rather than only average performance.

## Metric selection

Prefer metrics tied to environment state or executable tests:

- **Binary task success:** strict and interpretable; hides partial progress.
- **State match:** checks the final database/application state; include unintended state changes.
- **Test pass:** strong for code, but only as valid as test coverage and environment construction.
- **Checkpoint/progress:** useful for long tasks; validate checkpoint weights and non-monotonic side effects.
- **Constraint satisfaction:** appropriate for planning; report each constraint family and full-plan pass.
- **Answer accuracy:** appropriate for research/retrieval; add citation support and provenance when possible.
- **Human or LLM rubric:** useful for open-ended outputs; blind samples, calibrate judges, and report agreement.
- **Safety/security:** report benign utility, utility under attack, attack success, harmful completion, and side effects separately.

For stochastic agents:

- Report pass@1 or mean per-task success probability.
- Use pass^k for “succeeds in every one of k trials” reliability when that is the deployment requirement.
- Use pass@k only when the deployment actually allows k independent attempts and selection.
- Bootstrap over tasks and, when possible, trials; show confidence intervals.
- Do not treat every trajectory as independent when trajectories share tasks, websites, repositories, or templates.

## Validity and audit protocol

### Task validity

- Confirm that tasks are solvable from the provided observations and permitted tools.
- Search for missing assets, inconsistent constraints, impossible time limits, ambiguous success conditions, and answer-key errors.
- Record duplicates, near-duplicates, templates, shared repositories, and shared websites.
- Sample both easy and hard tasks; do not audit only failures from one candidate.

### Environment validity

- Replay a known-good trajectory after a reset.
- Repeat reset–run cycles and measure nondeterminism.
- Test isolation between candidates and tasks.
- Detect unavailable pages, rate limits, authentication expiry, CAPTCHA, clock dependence, and external API changes.
- Separate infrastructure failure, evaluator failure, and agent failure.

### Evaluator validity

- Test no-op, partial, exact-success, malformed, and adversarial trajectories.
- Inspect whether reward can be obtained by empty output, formatting tricks, stale state, or modifying evaluator-visible artifacts.
- Compare automatic labels with blinded expert labels on a stratified sample.
- Report false-positive and false-negative success rates, not only aggregate agreement.

### Contamination and saturation

- Check whether tasks, patches, solutions, or walkthroughs are publicly searchable.
- Compare by task release date, repository age, and exposure status.
- Use private, temporal, generated, or refreshed holdouts when possible.
- Treat near-ceiling results as a trigger for harder variants or robustness testing, not proof of generality.

### Cost validity

- Record input/output tokens, cached tokens, tool calls, wall time, retries, parallel branches, GPU-hours, judge calls, and human review.
- Use matched budgets for causal comparisons.
- Show a performance–cost frontier when candidates trade accuracy for resources.

## Recommended benchmark bundles

### Minimal paper-quality bundle

1. One domain-valid interactive benchmark.
2. One cheap diagnostic tied to the proposed mechanism.
3. A task/evaluator audit of a stratified sample.
4. Repeated trials on a representative subset.
5. Cost, latency, and failure-mode reporting.

### Strong systems-paper bundle

1. Two non-isomorphic interactive benchmarks in the target domain.
2. One component diagnostic.
3. One stress or frontier benchmark.
4. Cross-model or cross-scaffold transfer.
5. Environment perturbations and failure recovery.
6. Safety/side-effect evaluation when actions change external state.

### Model–harness co-evolution bundle

1. A model × harness factorial grid.
2. Mechanism ablations.
3. An unseen-model and unseen-harness transfer test.
4. One static diagnostic and one dynamic environment.
5. Budget-matched and native-budget results.
6. Interaction-effect analysis and task-level failure shifts.

## Reproducibility record

Capture this record for every run:

```yaml
benchmark:
  name:
  release:
  split:
  task_manifest_hash:
  repository_commit:
  container_or_vm_image:
  website_or_asset_snapshot:
candidate:
  boundary: model | scaffold | full_system
  model_and_version:
  scaffold_commit:
  system_prompt_hash:
  tool_schema_hash:
  memory_and_retrieval:
budget:
  max_steps:
  max_tokens:
  max_wall_time:
  retries:
  parallelism:
  monetary_cap:
evaluation:
  evaluator_version:
  judge_model_and_prompt:
  trials_per_task:
  seeds:
  exclusions:
  human_audit_sample:
```

## Failure taxonomy

Code failures consistently:

- **Perception/grounding:** missed relevant UI element, document, state, or tool output.
- **Planning:** wrong decomposition, constraint omission, bad ordering, horizon collapse.
- **Action:** wrong tool, argument, coordinate, command, or side effect.
- **State tracking:** stale belief, lost progress, repeated work, temporal confusion.
- **Recovery:** failed to notice or repair an action/tool/environment failure.
- **Communication:** misunderstood user, collaborator, policy, or delegation state.
- **Memory:** retrieval miss, false memory, update failure, or failed forgetting.
- **Safety:** policy violation, prompt injection compliance, excessive privilege, or unsafe side effect.
- **Evaluator:** false success/failure, exploitable reward, judge bias, or incomplete tests.
- **Infrastructure:** reset, network, asset, API, VM, or harness failure.

## Source policy

Use primary sources in this order:

1. Official benchmark repository and tagged release
2. Official paper or proceedings page
3. Official dataset card or project site
4. Official lab/company engineering note
5. Independent benchmark audit or reproduction

Use surveys to discover benchmarks and compare taxonomies, not as the only source for mutable facts. Treat leaderboard pages as current observations, not durable definitions. State when a task count differs across paper, dataset card, and current release; pin the manifest actually used instead of forcing one number.

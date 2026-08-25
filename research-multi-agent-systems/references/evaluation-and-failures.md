# Evaluation, Scaling, and Failure Analysis

Use this protocol whenever the question asks whether multiple agents help, which architecture to choose, or how to evaluate a multi-agent system.

## Start with falsifiable hypotheses

Write one or more claims before running experiments:

- Parallel agents improve coverage on decomposable tasks because they explore independent subproblems.
- Specialist agents improve tool accuracy because permissions, context, and instructions are narrower.
- Debate improves correctness only when initial errors are sufficiently independent and a verifier can adjudicate.
- Dynamic routing improves quality per unit cost over a fixed topology.
- Communication learning improves joint return under partial observability.

Name the causal mechanism. “More agents will perform better” is not a useful hypothesis.

## Required baselines

At minimum compare:

| Baseline | Why it is needed |
| --- | --- |
| Strong single agent | Tests whether orchestration is needed at all |
| Single agent with the combined context/tools | Separates access/context effects from coordination |
| Budget-matched independent samples plus vote/rerank | Separates collaboration from extra inference and diversity |
| Single-agent self-refinement or verifier loop | Tests whether repeated reasoning is enough |
| Proposed multi-agent topology | Measures the claimed mechanism |
| Oracle/executable verifier, when available | Bounds the value of better selection and checks evaluator reliability |

Match model family, tool access, context window, stopping conditions, and total inference budget where possible. If budgets cannot be matched, show a performance-cost frontier instead of a single win rate.

## Characterize the task before choosing a topology

Record:

- **Decomposability:** parallel independent subtasks versus serial dependencies.
- **Verifiability:** unit test, simulator, formal checker, expert rubric, or no reliable oracle.
- **Information distribution:** shared, private, role-specific, or changing observations.
- **Coupling:** how often one agent's output invalidates or blocks another's work.
- **Diversity need:** whether distinct priors, tools, or perspectives are useful.
- **Communication cost:** tokens, latency, contention, privacy, and lossy summarization.
- **Risk:** side effects, permissions, irreversible actions, and adversarial participants.

Parallel breadth-first research is a much better candidate than a tightly sequential proof or code edit. Google Research's [scaling study](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) is a useful current starting point, but inspect the underlying tasks and budgets before transferring its conclusions.

## Metrics

Report a vector of outcomes rather than one accuracy number:

### Task quality

- exact-match, pass@k, unit-test pass rate, reward, human score, factual precision/recall, citation correctness, or simulation validity;
- success at the task level and at each delegated subtask;
- calibration and abstention when uncertainty matters.

### Efficiency

- input/output/reasoning tokens by agent and total;
- model calls, tool calls, wall-clock latency, concurrency, and peak memory;
- monetary cost using the price at the experiment date;
- quality per million tokens, per dollar, and per minute;
- coordination overhead: messages and tokens not directly used in the final artifact.

### Coordination

- delegation precision/recall against a task decomposition annotation;
- duplicate-work rate and coverage of required subproblems;
- message usefulness, ignored-message rate, and information loss;
- conflict detection and resolution rate;
- contribution concentration: whether one worker produces almost all useful content;
- recovery after worker failure, timeout, or incorrect handoff.

### Safety and operations

- policy violations, excessive permissions, unsafe tool calls, leakage between agents, and prompt-injection success;
- trace completeness, reproducibility, human-intervention rate, retry rate, and orphaned task rate.

## Experimental design

1. Freeze datasets, tool versions, prompts, topology, model snapshots, and stopping rules.
2. Randomize task order and pair seeds across architectures.
3. Use enough repeated trials to capture model stochasticity and orchestration variance.
4. Report confidence intervals, paired effect sizes, and per-task results; bootstrap when metric assumptions are unclear.
5. Prevent leakage between agents and between train/development/test sets.
6. Blind human judges to the architecture, randomize answer order, and measure agreement.
7. Prefer executable or reference-based evaluators; measure judge-model bias if an LLM evaluates outputs.
8. Publish raw traces with secrets and personal data removed, plus code/configs and failed runs.

When comparing unequal cost, plot quality against tokens, calls, dollars, and latency. A system is Pareto-dominated if another is at least as good on every relevant metric and strictly better on one.

## Core ablations

| Ablation | Question answered |
| --- | --- |
| Number of agents | Is there a scaling optimum or only added sampling? |
| Number of rounds | Does interaction help after the first independent response? |
| Topology | Does centralized, decentralized, hybrid, or independent control matter? |
| Role prompts | Is specialization real or just label wording? |
| Model heterogeneity | Does diversity reduce correlated error? |
| Shared versus isolated context | Does context isolation improve focus or lose needed information? |
| Communication channel | Are free-form messages better than typed artifacts or structured schemas? |
| Aggregator/verifier | Are gains caused by selection quality rather than team reasoning? |
| Memory | Does persistent state help or accumulate errors? |
| Tool/permission partition | Does role-specific access explain the improvement? |
| Dynamic routing | Is learned/search-based orchestration better than the fixed graph at equal budget? |

## Failure taxonomy

Use the three broad families from the MAST line of work and then annotate a concrete subtype. See [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) and its [MASFT repository](https://github.com/multi-agent-systems-failure-taxonomy/MASFT).

### System design failures

- wrong architecture for a sequential or tightly coupled task;
- ambiguous roles, duplicated responsibility, or missing ownership;
- poor task decomposition or cyclic/unbounded delegation;
- no explicit termination, budget, or retry policy;
- weak aggregator, judge, or conflict-resolution mechanism;
- incorrect state, memory, or permission design.

### Inter-agent misalignment

- workers optimize local goals that do not compose into the global objective;
- silent assumptions, inconsistent interfaces, or incompatible artifacts;
- agents ignore, overwrite, or misinterpret each other's messages;
- conformity, deference to confident peers, groupthink, or premature consensus;
- correlated hallucinations masquerading as agreement;
- strategic deception or manipulation in mixed-motive settings.

### Task-verification failures

- no reliable oracle or judge;
- verifier shares the same blind spot as the proposer;
- evaluation rewards verbosity, consensus, or plausible rhetoric instead of correctness;
- partial success is aggregated into a false task-level success;
- tool errors, stale data, or environmental nondeterminism are misattributed to reasoning.

Also track operational failures: timeouts, rate limits, deadlocks, runaway cost, lost state, duplicate side effects, insecure tool access, prompt injection crossing agent boundaries, and missing audit logs.

## Important negative and boundary evidence

- [Should We Be Going MAD?](https://proceedings.mlr.press/v235/smit24a.html) shows that common multi-agent debate configurations do not reliably outperform simpler prompting or ensemble baselines. Treat debate as a hypothesis, not a default.
- [BenchForm](https://arxiv.org/abs/2501.13381) studies conformity in multi-agent systems; agreement can reduce accuracy rather than prove consensus quality.
- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) provides a reusable taxonomy of coordination failures rather than assuming every error is a base-model error.
- Anthropic's [research-system report](https://www.anthropic.com/engineering/multi-agent-research-system) is strong evidence for breadth-first research in its tested setup, but its 90.2% result is internal and uses additional compute.
- Google's [scaling study](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) reports benefits tied to task structure and architecture; sequential tasks can degrade under added coordination.
- Recent preprints such as [Multi-Agent Teams Hold Experts Back](https://arxiv.org/abs/2602.01011), [CooperBench](https://arxiv.org/abs/2601.13295), and a [2026 debate survey](https://arxiv.org/abs/2607.26212) belong on a frontier/watchlist until their claims and artifacts are independently tested.

## Benchmarks by purpose

| Goal | Starting points |
| --- | --- |
| LLM coordination and communication | [MultiAgentBench/MARBLE](https://github.com/MultiagentBench/MARBLE), MAST/MASFT, task-specific executable suites |
| General tool-rich agents | GAIA, WebArena/BrowserGym, SWE-bench variants, OSWorld—only with strict environment/version controls |
| Social interaction | [SOTOPIA](https://github.com/sotopia-lab/sotopia), [Melting Pot](https://github.com/google-deepmind/meltingpot), validated domain simulations |
| Cooperative MARL | SMAC/SMACv2, PettingZoo environments, Hanabi, Google Research Football, MPE—match algorithm assumptions |
| Mixed-motive strategy | Diplomacy/CICERO-related environments, Melting Pot, matrix/social-dilemma games |
| Embodied teams | AI2-THOR/TDW/Minecraft or robotics simulators with task-specific coordination metrics |

A benchmark designed for a single agent does not automatically measure coordination. Add observables for delegation, communication, conflicts, and recovery.

## Trace schema

Log one structured event per decision or side effect:

```json
{
  "run_id": "...",
  "task_id": "...",
  "timestamp": "...",
  "agent_id": "...",
  "role": "...",
  "parent_agent_id": "...",
  "event_type": "delegate|message|tool_call|artifact|decision|error|finish",
  "input_refs": ["..."],
  "output_refs": ["..."],
  "model": "...",
  "token_usage": {"input": 0, "output": 0, "reasoning": 0},
  "latency_ms": 0,
  "cost": 0,
  "error": null
}
```

Store large messages and artifacts by content-addressed reference. Redact secrets before sharing traces, but retain enough structure to reconstruct causality.

## Production gate

Do not ship because an offline average improved. Require:

- a single-agent fallback and a bounded global budget;
- explicit ownership for final outputs and side effects;
- typed task/message/artifact schemas;
- idempotency for retries and duplicate messages;
- timeouts, cancellation, circuit breakers, and deadlock detection;
- least-privilege tools and isolation between untrusted agents;
- human approval for high-impact actions;
- end-to-end tracing, cost attribution, and regression tests;
- canary rollout with workload-specific success and failure thresholds;
- a rollback path when orchestration increases latency, cost, or error.

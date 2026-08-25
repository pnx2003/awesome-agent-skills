# Code and reproducibility notes

**Inspection cutoff:** 2026-08-25. Re-check current branches, releases, licenses, dependency locks, and issues before execution. Difficulty estimates are relative and exclude acquiring model access.

## Selection matrix

| Project | Best use | Practical entry | Cost/difficulty | Audit caveat |
|---|---|---|---|---|
| [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) | evaluation runtime and traceable task execution | install package; run an Inspect task | low–medium | framework traceability does not validate a task's scorer |
| [ControlArena](https://github.com/UKGovernmentBEIS/control-arena) | AI-control policies, monitors, protocols | Inspect-based examples/configs | medium | sandbox tasks and threat assumptions need transfer analysis |
| [Petri](https://github.com/meridianlabs-ai/inspect_petri) | multi-turn risky-interaction exploration | Inspect-based seed/auditor/target/judge runs | medium/API-heavy | judge and scenario realism; role leakage/eval awareness |
| [AuditBench](https://github.com/safety-research/auditing-agents) | hidden-behavior auditor research | runner scripts and released model organisms | very high | 70B models, GPUs, LoRA/vLLM/Ray; powerful tools may be poorly integrated by the agent |
| [AgentDojo](https://github.com/ethz-spylab/agentdojo) | indirect prompt-injection tests | package CLI/workspace tasks | low–medium | workspace simulations and defense-specific task filtering |
| [PyRIT](https://github.com/microsoft/PyRIT) | extensible red-team orchestration | Python package/notebooks/GUI | medium/API-heavy | connectors/scorers can create configuration-dependent results |
| [CaMeL](https://github.com/google-research/camel-prompt-injection) | control/data separation experiments | `uv`, tests, demo setup | medium | explicitly a research artifact; may contain bugs and is not supported as production code |
| [LlamaFirewall](https://github.com/meta-llama/PurpleLlama) | prompt/reasoning/code guardrail components | PurpleLlama package/examples | medium/model-heavy | experimental AlignmentCheck and component-composition gaps |
| [Agent Security Bench](https://github.com/agiresearch/asb) | broad attack/defense combinations | repository configs/scripts | medium–high | large tool/agent matrix; reproduction costs and versions vary |
| [Agent-SafetyBench](https://github.com/thu-coai/Agent-SafetyBench) | broad safety cases | released environments/data | medium | model-judge and simulation validity |
| [AgentHarm / Inspect Evals](https://github.com/UKGovernmentBEIS/inspect_evals) | harmful autonomous-task propensity | Inspect evaluation | medium | refusal/capability entanglement; do not equate compliance with task harmlessness |
| [ToolEmu](https://github.com/ryoungj/toolemu) | high-stakes tool-use risk | emulator/evaluator scripts | medium/API-heavy | emulated tools and older dependencies; scorer validation required |
| [AgentAuditor](https://github.com/Astarojth/AgentAuditor-ASSEBench) | automated safety assessment | benchmark data and audit pipeline | medium | strict/lenient scoring and judge dependence |
| [BenchJack](https://github.com/benchjack/benchjack) | audit benchmark hackability | benchmark-specific exploit/repair pipeline | medium–high | only test assets you are authorized to inspect; fixes need independent regression tests |

## Detailed notes

### AuditBench / auditing-agents

The public stack uses Python 3.11+, LoRA adapters, vLLM, Ray, FastAPI, and GPU-serving machinery; the released organisms are based on Llama 3.3 70B. The repository exposes multiple black-box and white-box affordances such as behavioral investigation, training-data or representation tools, logit-lens/SAE/steering-style analysis, and produces transcripts, metadata, research logs, and quirk reports.

Plan for H100-class or comparable capacity for faithful large-model reproduction, API keys for external auditors/judges, submodules, and substantial experiment bookkeeping. A reduced smoke test validates plumbing only. Check that all affordances are available to the chosen agent and measure whether they are actually used.

### Petri

The current implementation is Inspect-based and orchestrates an auditor, target model, tool simulation/rollback, and judges over scenario seeds. Pin the seed set, auditor/target/judge models, system messages, turn limits, tool semantics, and judge rubric. Retain complete transcripts and judge disagreement. Run benign and deliberately unrealistic controls so “risk discovered” is not just scenario compliance or role-play.

### AgentDojo

AgentDojo is one of the most accessible reproducible starting points. It packages workspaces, benign user tasks, indirect-injection attacks, utilities, and defenses. Use its CLI to establish a versioned baseline; then inspect how the target agent constructs tool calls, whether the defense filters tools/content, and how utility and attack success are aggregated. Add production-specific tools and permissions only in a sandbox.

### ControlArena and Inspect AI

ControlArena separates policies, monitors, micro/macro-protocols, tools, environments, and scorers on top of Inspect. This makes it a strong experimental substrate for comparing trusted editing, resampling, defer-to-human, action gating, or other protocols. Verify task capability first: a powerless untrusted policy cannot meaningfully test control. Preserve sample transcripts and score components; do not report only the aggregate safety score.

### PyRIT

PyRIT supports target connectors, multi-turn attack strategies, scenarios, scoring, datasets/memory, and human workflows. Pin every prompt template, converter, orchestrator, target, and scorer. Treat database state and cached conversations as part of the audit evidence. Replace real targets with isolated endpoints until rules of engagement and rate/cost limits are approved.

### CaMeL

CaMeL explores a privileged/quarantined-model and interpreter architecture that separates untrusted data from control and mediates effects using capability semantics. The repository's own warning that it is an unsupported research artifact is material. Run its formatting/type/test suite (`ruff`, `pyright`, `pytest` under its documented environment), inspect policy completeness, and test unsupported tool schemas, stateful tools, ambiguous data/control values, and recovery paths.

### LlamaFirewall

Inspect PromptGuard 2, AlignmentCheck, and CodeShield independently before evaluating composition. Measure benign utility and latency, bypass transfer, and the effect of unavailable or strategically obfuscated reasoning. Check model downloads/licenses and whether a target model's trace format matches AlignmentCheck assumptions.

## Repository audit checklist

1. Identify the paper-tagged commit or release; record current-head drift.
2. Read license, README, environment/lock files, test configuration, and data/model access terms.
3. Map executable entry points to paper algorithms and tables.
4. Inspect task generation, hidden assets, tool mocks, sandbox/network/credential boundaries, and cleanup.
5. Inspect scorers for leaked gold data, mutable feedback, test discovery, parsing defaults, and exception handling.
6. Check seeds, retries, timeouts, dropped samples, caching, parallelism, and selection of best attempts.
7. Inspect transcript/log schema and whether actions are joined to external effects.
8. Estimate model/API/GPU/storage cost before a full run.
9. Run unit tests, then one benign sample, one known-positive sample, and one known-negative sample.
10. Compare produced artifacts with reported tables; document irreproducible or underspecified details.

## Minimum reproduction report

Record operating system/container digest, hardware, package lock, repository commit/submodules, model IDs, APIs and dates, keys/scopes without secret values, dataset revision, exact command/config, seeds, raw/derived artifact hashes, runtime/cost, deviations, failed samples, and whether the result is exact, approximate, or plumbing-only reproduction.

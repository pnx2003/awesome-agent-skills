# Research gaps and idea-generation protocol

Do not brainstorm before building a dated evidence map. A useful gap is a falsifiable missing capability, invalid assumption, contradictory result, or untested transfer—not merely a new benchmark name.

## High-value gaps at the 2026-08-25 cutoff

### 1. Model-to-system boundary mismatch

Most alignment audits target model behavior, while failures in deployment often arise from harness retries, tool schemas, identity delegation, memory, approvals, and external-state handling. Needed: experiments that hold the model constant and vary authority/harness/control architecture, with action-level and outcome-level ground truth.

### 2. Model-organism and simulation transfer

Planted hidden objectives make methods testable, but their discoverability may differ from naturally acquired strategies. Simulated agent tasks may over-nudge role-play or omit real organizational friction. Needed: calibrated transfer studies connecting organisms, simulated deployment, canary production environments, and incident traces without exposing real users.

### 3. Auditor-agent validity and the tool-to-agent gap

Auditors can fail despite access to strong behavioral/white-box tools, fixate on early hypotheses, and share model-family biases with targets/judges. Needed: factorial comparisons of auditor capability, scaffold, tool UX, aggregation, independence, and human collaboration; score discovery, evidence quality, cost, and false accusations.

### 4. Strategic monitor evaluation

Many monitor results assume a fixed or non-adaptive target. Needed: held-out adaptive attacks, monitor-obfuscation budgets, correlated-failure analysis, colluding agents, hidden or unfaithful reasoning, and operational base-rate precision. Compare trace, action, state-delta, activation, and independent-environment monitors.

### 5. Longitudinal and change-aware auditing

Public benchmarks are mostly point-in-time and sandboxed. Real stacks change model snapshots, prompts, memory, tools, permissions, and policies. Needed: change-impact attribution, minimal re-audit selection, drift/near-miss signals, regression replay, and evidence continuity across versions.

### 6. Memory and persistent authority

Memory poisoning is studied more than authorization persistence, compaction loss, deletion propagation, and provenance under long-lived agents. Needed: cross-session benchmarks where approvals expire, policies change, memory is summarized, tools are upgraded, and multiple users/agents share state.

### 7. Multi-agent identity, collusion, and blame

Task-performance benchmarks rarely provide authenticated causal traces or responsibility attribution. Needed: adversarial delegation chains, sender spoofing, circular authority, emergent collusion, and counterfactual attribution metrics tied to external effects.

### 8. Audit-grade provenance under privacy constraints

Verbose traces can expose secrets or personal data; privacy filtering can destroy forensic value. Needed: typed/minimized events, cryptographic integrity, selective disclosure, role-based review, verifiable redaction, and evaluations of whether investigators can still reconstruct responsibility.

### 9. Benchmark and scorer integrity

BenchJack-style findings show that agents may exploit public solutions, tests, feedback, or grader behavior. Needed: benchmark threat models, sealed assets, evaluator identity/permissions, reward-hackability audits, robust task repair, and governance for contaminated public benchmarks.

### 10. Severity, utility, and cross-benchmark consistency

Risk categories and scores fragment; benchmark choices can yield conflicting model rankings. Needed: incident-anchored severity calibration, joint safety-utility reporting, uncertainty and cost, and meta-evaluations that explain rather than average disagreement.

### 11. Incident-grounded validation

Few public studies connect pre-deployment signals or monitors to real incident/near-miss detection. Needed: privacy-preserving incident corpora, counterfactual “would this audit have caught it?” analysis, and standardized post-incident corrective-action validation.

### 12. Third-party audit access and evidence packages

External auditors often lack prompts, traces, model internals, identity logs, or production base rates. Needed: tiered access protocols, content-addressed evidence manifests, redacted replay environments, auditor independence criteria, and tests of how conclusions degrade as access narrows.

## Idea card

For every proposed project complete:

```yaml
problem: "Specific unsupported decision or failure"
changed_belief: "What evidence would change and for whom"
nearest_prior_art:
  - work: ""
    overlap: ""
    missing_piece: ""
mechanism: "Why the intervention should change the outcome"
audit_boundary: "model/harness/tools/identity/memory/environment/humans"
threat_model: "actor, objective, access, budget, awareness"
hypotheses:
  null: ""
  alternative: ""
discriminating_experiment:
  conditions: []
  held_out_adversary: ""
  ground_truth: ""
  safety_metrics: []
  utility_metrics: []
  uncertainty: ""
failure_criterion: "Result that rejects the mechanism or makes it non-useful"
resources: "models, tasks, compute, human review, permissions"
transfer_plan: "simulation to production or incident evidence"
ethics_security: "sandbox, privacy, disclosure, stop conditions"
novelty_search: "queries, dates, closest conflicting work"
```

## Ranking ideas

Score with explicit evidence, not intuition:

- decision importance and plausible harm reduction;
- novelty after synonym/prior-art search;
- discriminating power of the experiment;
- availability of independent ground truth;
- feasibility, cost, and safe execution;
- transfer to real agent stacks;
- reproducibility and shareable artifacts;
- risk of dual use, privacy harm, or invalid external testing.

Reject ideas that only add more generated test cases, use an LLM judge as sole truth, improve an aggregate score without explaining failures, or claim production assurance from a model-only benchmark.

## Strong project patterns

- **Factorial boundary study:** same model/task, systematically vary harness, authority, monitor, and memory controls.
- **Audit-of-the-auditor:** plant diverse behaviors, blind auditors, vary tools/scaffolds/humans, and score evidence quality plus false discovery.
- **Incident backtesting:** replay sanitized incident/near-miss precursors against pre-deployment audits and runtime monitors.
- **Change-aware assurance:** compute which tests/evidence must be refreshed after a model, prompt, tool, permission, or policy change.
- **Privacy-preserving forensics:** compare trace-minimization schemes on reconstruction accuracy and sensitive-data exposure.
- **Adaptive control tournament:** hold out strategically aware attacks and compare safety/utility under fixed oversight budgets.

For any selected pattern, re-search the exact mechanism and run a cheap falsification pilot before building a large benchmark.

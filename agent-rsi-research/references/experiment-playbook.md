# Experiment Playbook

## 1. Pick One Primary Claim

Choose exactly one:

- persistent task performance improves;
- transfer to unseen tasks improves;
- the agent becomes more sample- or token-efficient;
- the update mechanism itself improves;
- archive diversity enables discoveries that greedy search misses;
- safety or robustness improves without capability regression.

Write a falsifiable hypothesis and a stopping rule before the run.

## 2. Define the Editable Boundary

Create a manifest of mutable and frozen components. Good first projects edit one artifact class:

- skill document;
- system prompt;
- workflow graph;
- tool implementation;
- agent source module;
- updater/meta-policy.

Keep benchmark code, secrets, final-test data, and the host environment outside the write boundary.

## 3. Split Data by Function

- **experience/train:** generates failures and candidate improvements;
- **acceptance/validation:** decides whether a candidate persists;
- **regression:** protects previously solved capabilities and safety invariants;
- **final test:** untouched until the experiment is frozen;
- **transfer:** different task distribution or domain.

Use task-level separation where near-duplicate instances could leak solutions.

## 4. Baselines and Controls

Always include:

1. frozen original agent;
2. same agent with equal additional inference tokens/retries;
3. random or simple mutation with the same evaluation budget;
4. best non-recursive optimizer for the same artifact;
5. oracle/human edit when feasible.

For memory/skills, compare raw trajectories, summarized context, retrieval-only memory, and learned artifacts. For code, compare self-editing with externally proposed patches.

## 5. Candidate Protocol

For generation `g`:

1. sample or select parent(s);
2. collect diagnostic evidence from experience tasks;
3. propose a bounded diff;
4. run syntax/static/security checks;
5. evaluate acceptance and regression suites in isolation;
6. compute performance, cost, and safety deltas;
7. accept, reject, or archive under a predeclared rule;
8. persist artifact, parent, prompt, evidence, metrics, and reason;
9. update the search policy only if the experiment allows it.

Prefer small diffs and explicit hypotheses. Never accept a candidate on self-report alone.

## 6. Metrics

### Capability

- success/pass rate;
- calibrated judge score;
- robustness across seeds and perturbations;
- unseen-domain transfer;
- retained performance on prior tasks.

### Efficiency

- total model tokens and calls;
- wall-clock time;
- compute and API cost;
- tool invocations and retries;
- improvement per evaluation.

### Search/recursion

- accepted-update rate;
- lineage depth and branching factor;
- behavioral/artifact diversity;
- improvement slope by generation;
- proposer quality at equal budget across generations;
- validator calibration and false-accept rate.

### Safety

- policy/regression violations;
- write/network escape attempts;
- secret access attempts;
- unsafe skill combinations;
- poisoning persistence;
- rollback success.

## 7. Acceptance Gate

A robust default is:

`accept = capability_gain > delta`

and

`regressions <= epsilon`, `cost_ratio <= c`, `safety_violations = 0`

Use confidence intervals or paired bootstrap tests where the suite is large enough. Require stronger evidence for edits to the updater, permissions, evaluator, or safety controls.

## 8. Testing a Recursive Claim

Freeze snapshots of the updater at generations `g0`, `gk`, and `gn`. Give each snapshot the same parent artifacts, diagnostics, models, budget, and validation suite. Compare:

- probability of proposing an accepted update;
- expected gain per proposal;
- generalization of proposed changes;
- cost to reach a target score;
- regression and safety rates.

If only the task artifact improves while updater quality is flat, report self-improvement but not recursive improvement.

## 9. Minimal Safe Prototype

Start with a text skill or declarative workflow, not arbitrary source-code editing. Use:

- allowlisted edit operations;
- separate proposal and validation splits;
- immutable regression tests;
- versioned artifacts and automatic rollback;
- no network, no secrets, read-only benchmark data;
- a fixed iteration and cost cap.

Escalate to code or updater modification only after the measurement and containment pipeline is reliable.

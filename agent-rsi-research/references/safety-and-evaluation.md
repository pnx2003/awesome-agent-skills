# Safety and Evaluation

## Threat Model

Assume an update can be wrong, reward-hacking, poisoned, insecure, deceptively optimized for the judge, or unexpectedly dangerous when combined with other updates. Assume generated code is untrusted even when the base model is normally cooperative.

Protect:

- host filesystem and credentials;
- benchmark and final-test secrecy;
- evaluator independence;
- audit logs and rollback history;
- human approval boundaries;
- safety policies and resource limits.

## Containment Baseline

- Run candidate code in an ephemeral container or VM.
- Mount only an explicit workspace; mount tests read-only when possible.
- Remove ambient cloud credentials, SSH agents, package tokens, and user data.
- Disable network by default; allowlist endpoints only when required.
- Cap wall time, CPU, memory, disk, processes, tokens, and spend.
- Block privilege escalation, host sockets, nested containers, and arbitrary device access.
- Keep evaluator and provenance logs outside the candidate's write boundary.
- Destroy the environment after each candidate and scan produced artifacts.

## Independent Validation

Avoid one model serving simultaneously as proposer, simulator, judge, and summarizer. Independence can come from:

- executable tests or formal checks;
- hidden held-out cases;
- a separately trained/equipped verifier;
- paired human review;
- cross-model judging with calibration;
- randomized canaries and adversarial probes.

LLM judges remain fallible. Measure false accepts and false rejects against executable or human labels.

## Safety Gates by Update Type

| Update | Minimum checks before persistence |
|---|---|
| Memory/rule | provenance, prompt-injection scan, task-scope label, expiry, contradiction check |
| Skill/prompt | held-out gain, regression suite, unsafe-instruction scan, cost cap |
| Tool/workflow | argument and permission allowlists, dry-run, failure/timeout handling |
| Source code | static analysis, dependency diff, unit/integration tests, sandbox escape probes |
| Weights | data provenance, capability/safety evals, contamination audit, checkpoint rollback |
| Updater/evaluator | all above plus immutable external oversight and a higher acceptance threshold |

## Evaluation Pitfalls

### Reward inflation

Track performance with independent metrics and test whether stored guidance increases judge scores without executable success.

### Token and compute confounds

Report total search and evaluation budget, not only final-agent inference cost. Use an equal-budget static baseline.

### Contamination

Keep final-test tasks inaccessible to the proposer, memory store, retriever, and acceptance judge. Hash datasets and log retrievals.

### Multiple comparisons

Searching thousands of candidates against a small validation set overfits it. Use larger or rotating validation sets, regularization, sequential-testing corrections, and a final untouched test.

### Catastrophic forgetting

Maintain a cumulative regression suite and report worst-group as well as mean performance.

### Archive cherry-picking

Report every branch, failed candidate, selection rule, and evaluation count. Evaluate the declared selection policy, not a hindsight-picked lineage.

## Go/No-Go Checklist

Before enabling persistence, answer yes to all:

- Is the editable boundary explicit and enforced?
- Is there an immutable rollback snapshot?
- Are acceptance and final-test data separated?
- Is validation independent enough for the risk level?
- Are cost and resource limits enforced externally?
- Are logs outside candidate control?
- Are regressions and safety tests blocking?
- Can a human stop the loop immediately?
- Are updater/evaluator edits subject to stronger review?
- Is every accepted artifact traceable to evidence and a parent?

If any answer is no, keep the run non-persistent or simulation-only.

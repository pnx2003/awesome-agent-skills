# Rollout Sampling Experiment Protocols

Use these protocols to turn a sampling idea into a reproducible, matched-budget experiment.

## Contents

1. [Canonical JSONL schema](#canonical-jsonl-schema)
2. [Single-turn reasoning protocol](#single-turn-reasoning-protocol)
3. [Interactive-agent protocol](#interactive-agent-protocol)
4. [Power-sampling protocol](#power-sampling-protocol)
5. [Off-policy and importance-sampling protocol](#off-policy-and-importance-sampling-protocol)
6. [Budget matching](#budget-matching)
7. [Ablation grids](#ablation-grids)
8. [Reporting template](#reporting-template)
9. [Stop and failure criteria](#stop-and-failure-criteria)

## Canonical JSONL schema

Store one completed candidate per line. Keep raw values even when a derived summary will be reported.

```json
{
  "prompt_id": "math-0042",
  "rollout_id": "math-0042-s07",
  "root_id": "math-0042-s07",
  "parent_rollout_id": null,
  "branch_step": null,
  "seed": 7,
  "model": "provider/model",
  "policy_version": "checkpoint-1800",
  "sampler": {"temperature": 0.8, "top_p": 0.95, "max_tokens": 2048},
  "answer": "17",
  "correct": true,
  "reward": 1.0,
  "score": 0.83,
  "base_logp": -41.7,
  "behavior_logp": -43.1,
  "target_logp": -42.0,
  "tokens": 611,
  "model_calls": 1,
  "verifier_calls": 1,
  "environment_calls": 0,
  "wall_time_s": 4.21,
  "terminal_status": "success",
  "trajectory": "full text or structured event list",
  "trajectory_hash": "sha256:..."
}
```

Field meanings:

- `base_logp`: log-probability under the named base model for power-reweighting diagnostics.
- `behavior_logp`: log-probability under the distribution that actually collected the sample.
- `target_logp`: log-probability under the policy or target used for importance correction.
- `score`: selector/verifier score; do not silently substitute it for `reward`.
- `correct`/`reward`: independent evaluation outcome when available.
- `trajectory_hash`: hash a normalized trajectory, not the Python object address.

For step-level work, optionally add `steps`, where every record contains `index`, `action`, `observation_hash`, `behavior_logp`, `target_logp`, `process_score`, `snapshot_id`, and `latency_s`.

Do not log secrets, credentials, hidden chain-of-thought, or private tool payloads. Store a safe structured action trace or hash when full text is inappropriate.

## Single-turn reasoning protocol

### Stage A: generation capacity

1. Freeze prompt template, model checkpoint, stop conditions, and answer extractor.
2. Generate at least one greedy baseline.
3. Generate IID candidates at a fixed decoding configuration.
4. Sweep one decoding dimension at a time: temperature, then top-p/min-p if needed.
5. Use the same per-task sample count and maximum token budget.
6. Measure pass@1, pass@k, oracle@N, unique-answer rate, unique-trajectory rate, token cost, and failure rate.

This stage answers whether the generator contains successful trajectories. It does not evaluate a selector.

### Stage B: aggregation and selection

Reuse a frozen candidate pool when comparing selectors so generation noise is paired.

Compare:

- random candidate;
- canonicalized majority vote/self-consistency;
- weighted vote;
- Best-of-N by outcome verifier;
- sample-based MBR for free-form outputs;
- oracle selector for an upper bound only.

Tune answer canonicalization, reward temperature, and tie rules on development data. Evaluate the chosen configuration on a held-out set.

Report both selector accuracy and oracle@N. A widening gap means selection—not candidate generation—is the bottleneck.

### Stage C: sequential search

Compare search with an IID baseline using the same total budget:

- generated tokens;
- model forward or API calls;
- verifier calls;
- wall time;
- peak memory if locally hosted.

Log every expanded prefix, its parent, score, termination reason, and duplicate status. Report the effective number of distinct terminal trajectories.

### Stage D: adaptive allocation

Train or tune the allocation/gating rule on development tasks. On held-out tasks compare:

- fixed `N`;
- adaptive `N` at the same mean budget;
- oracle per-task allocation as an unattainable upper bound.

Plot or tabulate success by task-difficulty bin and actual compute consumed.

## Interactive-agent protocol

### Required environment record

Add the following to each branch or turn:

- environment name and version;
- initial state ID or task instance;
- environment seed;
- snapshot/replay ID;
- parent snapshot ID;
- action and sanitized arguments;
- observation hash and terminal flag;
- tool status, latency, retry count, and side-effect class;
- policy/model version and prompt hash.

### Baseline ladder

1. One greedy full trajectory.
2. `N` independent full trajectories.
3. Full-trajectory Best-of-N or listwise merge.
4. Per-turn Best-of-N with a one-step outcome/process score.
5. Shallow lookahead from restorable states.
6. Beam, ToT, DVTS, or MCTS/LATS only if previous stages expose allocation failure.

### Branching procedure

For every selected node:

1. Restore the exact environment snapshot.
2. Verify snapshot identity and observation hash.
3. Restore policy-visible context.
4. Set or record model and environment random seeds.
5. Generate candidate actions.
6. Execute each action in an isolated child snapshot.
7. Record child state before selecting the next node.

If isolation is unavailable, do not branch. Run independent episodes or use a simulator/world model.

### Agent metrics

Report:

- task success and partial reward;
- invalid-action, timeout, tool-error, and safety-stop rates;
- environment calls and irreversible-action attempts;
- model calls, generated tokens, wall time, and monetary cost if applicable;
- action-sequence diversity and state diversity;
- success conditioned on environment seed;
- selection accuracy against oracle among generated branches;
- recovery after an erroneous action;
- number of restored versus replayed states.

Separate model stochasticity from environment stochasticity. A practical factorial subset uses several model seeds for each of several environment seeds.

## Power-sampling protocol

### Define the claimed target

Write one of these explicitly:

- sequence power `q_α(τ) ∝ p(τ)^α`;
- reward tilt `q_β(τ) ∝ p(τ) exp(βr(τ))`;
- token-local tempered policy;
- candidate-pool reweighting approximation.

Do not compare them under the same name.

### Exact small-model check

Before using a large model:

1. Enumerate a tiny finite autoregressive tree.
2. Compute the exact target distribution.
3. Run the sampler long enough to estimate empirical mass.
4. Compare total variation or KL divergence.
5. Verify EOS, variable length, suffix proposal, and reverse-proposal calculations.

Use `scripts/power_vs_temperature.py` as the minimal local-temperature counterexample.

### MCMC diagnostics

Report per chain:

- initialization rule;
- number and distribution of suffix/block positions;
- proposal decoding parameters;
- burn-in and retained iterations;
- acceptance rate overall and by block position;
- autocorrelation or integrated autocorrelation time for length, log-probability, reward, and answer class;
- split-chain or multi-chain agreement;
- MCMC ESS, not only raw retained sample count;
- wall time and target/proposal scoring calls.

Compare against IID local-temperature samples at matched compute, and against exact enumeration on the toy model.

### Candidate-pool reweighting

If candidates are sampled from the base `p`, then `(α-1) log p(τ)` gives unnormalized weights for expectations under the sequence-power target restricted to the sampled pool. Label the result SNIS/reweighting, not independent sequence-power sampling.

Report ESS. At high `α`, a single candidate often dominates.

## Off-policy and importance-sampling protocol

### Collection requirements

Log at collection time:

- behavior policy/model version;
- exact decoding processors and their order;
- behavior log-probability of every sampled token/action after processors;
- raw-model log-probability separately if needed;
- rollout server/version and precision;
- target policy version used in training/evaluation;
- step, turn, and terminal boundaries.

Do not use logits before top-p filtering as behavior probabilities for samples drawn after filtering.

### Choose a correction that matches the objective

| Objective contribution | Candidate correction |
| --- | --- |
| Terminal trajectory reward | Full trajectory ratio or a justified sequence surrogate |
| Reward-to-go at step `t` | Prefix/per-decision ratio through `t` |
| Agent turn objective | Turn or turn-prefix ratio |
| Distributed actor-learner value targets | V-trace-style truncated correction |
| PPO/GRPO surrogate | Ratio and clipping at the algorithm's declared granularity |

Changing from sum to mean log-ratio changes length behavior. State the choice rather than treating it as an implementation detail.

### Required diagnostics

For every batch and task group, log:

- ESS and ESS divided by sample count;
- largest normalized weight;
- log-weight mean, standard deviation, and quantiles;
- positive/negative clipping fractions;
- policy lag in updates and wall time;
- fraction of samples outside the trust region;
- estimate with no clipping, intended clipping, and at least one sensitivity threshold;
- direct on-policy estimate on a smaller subset when feasible.

If target support is not covered by the behavior distribution, stop: the estimator is not identifiable from that log.

## Budget matching

Use more than one budget view. A method can be token-matched but not latency-matched.

| Budget | What to count |
| --- | --- |
| Generation | output tokens, cached/uncached input tokens, model forward calls |
| Scoring | verifier tokens/calls, process-score evaluations |
| Search | expanded nodes, stored states, duplicate candidates |
| Agent | environment/tool calls, state restores, retries, irreversible actions |
| Runtime | wall time, accelerator-hours, peak memory, concurrency |
| Financial | provider/model-specific charges at experiment time |

Report at least a fixed-budget comparison and a cost-performance curve. Do not extrapolate one method's scaling from a single `N`.

## Ablation grids

### Minimum single-turn grid

| Factor | Values |
| --- | --- |
| Candidate count | `1, 2, 4, 8, 16, 32` as budget permits |
| Temperature | greedy plus `0.4, 0.7, 1.0` |
| Truncation | no hard truncation plus one tuned top-p/min-p setting |
| Selection | random, majority, Best-of-N, oracle |
| Verifier | none, chosen verifier, held-out evaluator |
| Length handling | sum log-probability and declared normalized alternative |

### Minimum process-search grid

| Factor | Values |
| --- | --- |
| Method | IID, beam, DVTS, tree search |
| Width/depth | matched terminal candidates and matched calls |
| Score aggregation | last, minimum, product/sum as appropriate |
| Duplicate handling | off/on with rule recorded |
| Lookahead | none and one declared horizon |
| Verifier noise | calibrated score and perturbed/noisy score stress test |

### Minimum importance-sampling grid

| Factor | Values |
| --- | --- |
| Policy lag | zero, short, operational maximum |
| Ratio granularity | token, prefix/turn, sequence if applicable |
| Clipping | none, primary threshold, sensitivity threshold |
| Length | short/medium/long bins |
| Serving mismatch | trainer generation vs serving engine |

## Reporting template

Use this compact result structure:

1. **Claim** — exact target or decision objective.
2. **Access** — API/logits/weights/verifier/environment snapshots.
3. **Methods** — proposal, selector, estimator, and search allocation.
4. **Budgets** — all matched cost dimensions and any mismatch.
5. **Primary result** — held-out task-level mean with bootstrap interval.
6. **Coverage** — pass@k or oracle@N.
7. **Selection** — selected accuracy and oracle-selection gap.
8. **Diversity** — answer, semantic/action, and trajectory diversity.
9. **Diagnostics** — calibration, acceptance, ESS, clipping, duplicates, failures.
10. **Limitations** — dependence, verifier reuse, support gaps, non-replayable state, and domain scope.

## Stop and failure criteria

Stop escalation or reject a conclusion when any applicable condition holds:

- Candidate counts are too small for the reported `k`.
- The search verifier is also the only final evaluator.
- The method exceeds the matched budget by an unreported dimension.
- Hard truncation removes target support needed for IS.
- Behavior probabilities were recomputed from the wrong policy checkpoint.
- IS ESS collapses or one weight dominates; collect closer-to-policy data.
- MCMC chains have near-zero acceptance, fail toy exactness, or disagree across initializations.
- Tree branches do not restore environment state.
- The answer extractor changes between generation and evaluation.
- Duplicate candidates are counted as independent diversity.
- A claimed gain disappears under task-level bootstrap or across reasonable decoding settings.
- Adaptive compute is evaluated at a larger mean budget than the fixed baseline.

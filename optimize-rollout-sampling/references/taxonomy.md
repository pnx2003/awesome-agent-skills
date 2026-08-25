# Rollout Sampling Taxonomy

Use this reference to identify what distribution an algorithm actually changes. The same word—"sampling"—is often used for six different operations.

## Contents

1. [Formal setup](#formal-setup)
2. [Six mechanisms](#six-mechanisms)
3. [Token-local decoding](#token-local-decoding)
4. [Trajectory-level targets](#trajectory-level-targets)
5. [Importance sampling and off-policy correction](#importance-sampling-and-off-policy-correction)
6. [Population selection and aggregation](#population-selection-and-aggregation)
7. [Search and sequential allocation](#search-and-sequential-allocation)
8. [Interactive-agent constraints](#interactive-agent-constraints)
9. [Decision matrix](#decision-matrix)
10. [Common category errors](#common-category-errors)

## Formal setup

For a single-turn model, let a trajectory be a generated token sequence

`τ = (y_1, ..., y_T)`

with base probability

`p_θ(τ | x) = ∏_t π_θ(y_t | x, y_<t)`.

For an interactive agent, let

`τ = (a_1, o_1, ..., a_T, o_T)`

and

`p_θ(τ | x) = ∏_t π_θ(a_t | h_t) P_env(o_t | h_t, a_t)`.

State which components are controllable. Usually the language-model policy is controllable and the environment transition is not.

Common targets include:

- **Base sampling**: `q(τ) = p_θ(τ)`.
- **Power target**: `q_α(τ) ∝ p_θ(τ)^α`.
- **Reward tilt**: `q_β(τ) ∝ p_θ(τ) exp(β r(τ))`.
- **Constrained target**: `q(τ) ∝ p_θ(τ) 1[C(τ)]`.
- **Policy evaluation**: estimate `E_{τ~π}[r(τ)]` using data from a behavior policy `μ`.
- **Decision rule**: return `argmax_i s(τ_i)` from candidates rather than draw from an explicit target.

These are not interchangeable. Best-of-N is a decision rule; self-normalized importance sampling is an estimator; temperature is a proposal transformation; MCMC is a dependent sampler.

## Six mechanisms

Describe every method along these axes:

1. **Proposal generation** — how candidates or branches are produced.
2. **Target distribution** — the distribution the method claims to approximate, if any.
3. **Selection** — how one candidate is returned or retained.
4. **Aggregation** — how multiple candidates contribute to one answer.
5. **Estimation/correction** — how samples are reweighted for an expectation or gradient.
6. **Allocation/search** — where additional compute is spent after partial observations.

Example: Best-of-N with temperature 0.8 uses a temperature-transformed proposal, an argmax selector, no aggregation, no unbiased target sampler, and uniform one-shot allocation.

Example: particle filtering uses a proposal, incremental weights, resampling, and sequential allocation. Its particles are correlated after resampling.

## Token-local decoding

### Temperature

Given next-token logits `z_t`, sample from

`π_T(v | h_t) = softmax(z_t(v) / T)`.

`T < 1` sharpens and `T > 1` flattens. At `T → 0`, implementations usually switch to greedy or become numerically fragile.

### Top-k

Keep only the `k` highest-probability tokens, renormalize, and sample. This gives zero probability to every removed token, so it breaks support for any target that still assigns those tokens positive mass.

### Top-p / nucleus

Keep the smallest probability-ranked prefix whose cumulative mass reaches `p`, then renormalize. The number of retained tokens adapts to the entropy of the current prefix.

### Min-p

Keep tokens whose probability exceeds a fraction of the most likely token's probability. Treat empirical claims as task-dependent; compare it with equally tuned temperature/top-p baselines.

### Locally typical sampling

Keep tokens whose information content is close to the distribution's conditional entropy. It is a prefix-local typicality heuristic, not a trajectory-level typical-set sampler.

### Combined warpers

Order matters. Applying temperature and then top-p is generally different from top-p and then temperature. Record the exact framework version and processor order.

### Support warning

Hard truncation is often reasonable for generation but incompatible with exact importance correction to an untruncated target. If the proposal probability is zero where the target is positive, no finite importance weight repairs the missing support.

## Trajectory-level targets

### Why local temperature is not sequence power

The desired sequence power target is

`q_seq(τ) = p(τ)^α / Z_seq`.

Autoregressive sampling with local temperature `T = 1/α` instead produces

`q_local(τ) = ∏_t p(y_t | h_t)^α / Z(h_t)`.

The prefix-specific normalizers `Z(h_t)` depend on the sampled path. Therefore `q_local` and `q_seq` generally differ. They coincide only in special cases where the product of local normalizers is constant across trajectories.

Run `scripts/power_vs_temperature.py` for a concrete two-step counterexample.

### Autoregressive Metropolis-Hastings

One practical sequence-power method proposes a regenerated suffix from a tractable autoregressive proposal and accepts with a Metropolis-Hastings ratio. For current trajectory `τ`, proposal `τ'`, target `q`, and proposal transition `Q`:

`log A = min(0, log q(τ') - log q(τ) + log Q(τ | τ') - log Q(τ' | τ))`.

Suffix regeneration exploits the shared prefix. Verify that the reverse proposal is computed for the same regeneration rule. Report burn-in, acceptance, autocorrelation, effective sample size, and initialization sensitivity.

### Reward-tilted sampling

`q_β(τ) ∝ p(τ) exp(β r(τ))` expresses a KL-regularized preference for reward. It is not the same as Best-of-N. Exact sampling is usually unavailable; rejection sampling, MCMC, or SMC can approximate it.

### Rejection sampling

If a proposal `g` and bound `M` satisfy `q(τ) ≤ M g(τ)`, accept with probability `q(τ)/(M g(τ))`. Filtering all incorrect samples is a useful data-selection heuristic but should not be described as exact rejection sampling unless the acceptance rule and target are specified.

### Sequential Monte Carlo

SMC propagates a population through prefixes, multiplies incremental weights, and resamples when weights degenerate. A good twist/lookahead function approximates future constraint or reward likelihood; without it, terminal rewards often yield severe degeneracy.

Use conditional SMC or particle MCMC if exact invariance is required. Plain particle filtering is an approximate population method, not a set of independent draws.

## Importance sampling and off-policy correction

Let samples come from `μ(τ)` and the target be `π(τ)`. The trajectory ratio is

`w(τ) = π(τ) / μ(τ) = exp(log π(τ) - log μ(τ))`.

### Ordinary importance sampling

`V_IS = (1/n) ∑_i w_i r_i`.

It is unbiased under correct support and probabilities, but can have extreme variance.

### Self-normalized importance sampling

`V_SNIS = ∑_i w_i r_i / ∑_i w_i`.

SNIS is biased at finite sample size but often has lower variance. Never report it as unbiased.

### Effective sample size

`ESS = (∑_i w_i)^2 / ∑_i w_i^2`.

Compute weights in log space. Also report maximum normalized weight, weight quantiles, and the fraction affected by clipping.

### Granularities

- **Trajectory IS** uses the product over the full trajectory. Correct but often high variance.
- **Per-decision IS** weights each return contribution by ratios up to that decision.
- **Token IS** applies token ratios to token-level objectives; it is not automatically correct for a sequence-level reward.
- **Turn IS** aligns correction with semantic agent turns.
- **Prefix IS** uses cumulative ratios up to each token or turn; it matches causal dependence but can explode with horizon.
- **Sequence geometric ratio** exponentiates the mean log-ratio. It changes length scaling relative to the probability ratio.
- **V-trace/clipped ratios** trade bias for stability; record clip thresholds and the implied fixed point.

### Policy-lag logging

For asynchronous rollouts, store behavior-policy version and behavior log-probabilities at collection time. Recomputing probabilities with a later checkpoint does not reconstruct the behavior distribution.

When a serving engine and trainer differ numerically, distinguish inference-engine mismatch from true policy lag. Correct only the mismatch you can measure.

## Population selection and aggregation

### IID repeated sampling

Generate `N` complete trajectories independently under a fixed sampler. It is the mandatory baseline for test-time compute and the cleanest way to estimate coverage.

### pass@k

With `n` sampled programs and `c` correct ones, the unbiased estimator for the probability that at least one of `k` samples is correct is

`pass@k = 1 - C(n-c, k) / C(n, k)`, for `n ≥ k`.

Do not fabricate pass@k for tasks with fewer than `k` samples. This estimator assumes the observed `n` are exchangeable draws from the same sampling setup.

### Self-consistency

Canonicalize final answers and return the modal answer. Report canonicalization rules, tie handling, and the fraction of unparseable answers.

### Universal self-consistency and MBR

For free-form outputs, use model-based clustering/selection or minimum Bayes risk. Sample-based MBR selects the hypothesis with best average utility against the candidate population. The utility function is the effective evaluator and must be audited.

### Best-of-N

Generate `N` candidates, score them, and return the maximum. Report:

- oracle@N using ground truth;
- selector accuracy or selected reward;
- verifier score;
- score/reward calibration;
- cost of candidate generation and scoring.

Oracle@N measures generation capacity. The gap between oracle@N and selected accuracy measures selection failure.

### Reweight-and-vote

Softmax reward weighting, weighted voting, or resampling can be less brittle than argmax selection. Tune temperature on a development set and evaluate with an independent outcome.

### Diversity controls

Prompt diversification, seed changes, model mixtures, stochastic beams, and explicit dissimilarity penalties can raise coverage. Measure semantic or action-sequence diversity, not only surface text uniqueness.

## Search and sequential allocation

### Beam search

Keep the highest-scoring prefixes at each step. Length penalty, score aggregation, duplicate filtering, and terminal handling materially change the algorithm.

### Diverse verifier tree search

DVTS allocates beams into independent or diverse subtrees before verifier-guided expansion. It reduces beam collapse but still inherits verifier error and branch correlation.

### Tree of Thoughts

Define a thought generator, state evaluator or voter, and selection rule at each depth. ToT is a framework: breadth/depth, proposal granularity, and evaluation prompt determine the actual method.

### Monte Carlo Tree Search / LATS

Selection commonly balances value and exploration with UCT; expansion samples actions; rollout estimates terminal value; backpropagation updates ancestors. Language-agent implementations must restore environment state at the chosen node before expansion or rollout.

### Adaptive compute allocation

Use problem difficulty, answer disagreement, verifier uncertainty, or inter-rollout action disagreement to decide where to spend more samples. Evaluate the gating policy itself at matched total budget.

## Interactive-agent constraints

An agent rollout contains external state, latency, failures, and sometimes irreversible side effects. Apply these rules:

1. Start with independent whole-trajectory Best-of-N or voting.
2. Branch only from a verified environment snapshot or deterministic replay point.
3. Snapshot hidden state, files, browser/session state, tool results, random seeds, and time-dependent inputs when relevant.
4. Do not assume the transcript fully specifies the environment.
5. Separate model stochasticity from environment stochasticity with repeated seeds or factorial evaluation.
6. Count tool/environment calls and wall time, not only generated tokens.
7. Treat sibling branches as correlated because they share a prefix.
8. Record terminal, timeout, safety-stop, and invalid-action outcomes explicitly.
9. For non-replayable real-world actions, simulate or branch in a world model; never execute competing irreversible branches.
10. Sequence-power sampling over full agent trajectories also depends on environment-transition probabilities. If they are unknown, state the conditional target being approximated instead of claiming an exact joint power distribution.

## Decision matrix

| Objective | Signal/access | Recommended first method | Main diagnostic |
| --- | --- | --- | --- |
| Maximize at-least-one success | Ground truth after generation | IID sampling | pass@k and diversity |
| Return one correct structured answer | Answer equivalence | Self-consistency | selected accuracy vs oracle@N |
| Return one high-reward answer | Outcome verifier | Best-of-N | held-out reward and score calibration |
| Improve free-form consensus | Pairwise utility/judge | Sample-based MBR | judge robustness and candidate bias |
| Concentrate on likely sequences | Full sequence log-probs | Sequence-power MCMC | acceptance and MCMC ESS |
| Satisfy terminal constraint | Constraint score/lookahead | SMC or MCMC | particle ESS and constraint success |
| Use process scores | Reliable prefix score | Beam/DVTS | prefix calibration and beam diversity |
| Plan in an environment | Replayable state | Shallow lookahead, then MCTS/LATS | state restoration and env-call cost |
| Evaluate a new policy from old data | Logged behavior probabilities | IS/PDIS/V-trace | support, ESS, clipping bias |
| Train from filtered rollouts | Outcome reward | Rejection/RAFT-style selection | coverage, reward bias, retained fraction |

## Common category errors

- Calling any low-temperature generation “power sampling.”
- Calling reranking “sampling from the reward model.”
- Calling Best-of-N “search” without identifying any adaptive allocation.
- Calling clipped policy ratios unbiased importance sampling.
- Using mean token log-probability while claiming sequence probability.
- Comparing methods at equal `N` while one method uses many more verifier or environment calls.
- Reporting verifier score as final quality after optimizing against the same verifier.
- Interpreting correlated tree leaves with the IID pass@k formula.
- Treating a training-time rollout policy and deployment-time decoding policy as the same distribution.
- Ignoring tokenization, EOS handling, stop strings, and truncation when reproducing sequence probabilities.

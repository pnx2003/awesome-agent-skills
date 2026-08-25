# Code Review Notes

These notes record behavior observed in representative public implementations through **2026-08-25**. Repository branches can change; pin a commit before reproducing an experiment. “Reviewed” means the relevant source path was inspected, not that the full project was audited or executed end to end.

## Contents

1. [Hugging Face Transformers token warpers](#hugging-face-transformers-token-warpers)
2. [OpenAI HumanEval pass@k](#openai-humaneval-passk)
3. [Reasoning with Sampling sequence-power MCMC](#reasoning-with-sampling-sequence-power-mcmc)
4. [Hugging Face Search and Learn](#hugging-face-search-and-learn)
5. [Tree of Thoughts](#tree-of-thoughts)
6. [Language Agent Tree Search](#language-agent-tree-search)
7. [TRL token and sequence ratios](#trl-token-and-sequence-ratios)
8. [veRL asynchronous rollout correction](#verl-asynchronous-rollout-correction)
9. [SMC steering repository](#smc-steering-repository)
10. [Implementation checklist](#implementation-checklist)

## Hugging Face Transformers token warpers

Repository: [huggingface/transformers](https://github.com/huggingface/transformers)

Reviewed path: [`src/transformers/generation/logits_process.py`](https://github.com/huggingface/transformers/blob/main/src/transformers/generation/logits_process.py)

Observed abstractions include:

- `TemperatureLogitsWarper`
- `TopKLogitsWarper`
- `TopPLogitsWarper`
- `MinPLogitsWarper`
- `TypicalLogitsWarper`

Important behavior:

- Temperature divides logits before softmax-equivalent sampling.
- Top-k retains a fixed number of highest-scoring tokens, with a minimum-token safeguard.
- Top-p sorts scores, computes cumulative probability, and masks a tail while retaining at least a configured minimum.
- Min-p converts scores to probabilities, scales its cutoff using the largest probability, and masks tokens below that adaptive threshold.
- Typical sampling computes entropy-relative information distance, sorts by that distance, and keeps a cumulative-mass region.
- Masked tokens receive a filter value, usually negative infinity. This creates zero proposal support after renormalization.

Audit in an actual generation stack:

1. The order in which processors are assembled.
2. Whether logged probabilities are before or after warping.
3. Minimum tokens kept.
4. EOS and forced-token processors.
5. Framework and model versions.

Do not copy a raw-model log-probability into `behavior_logp` when generation sampled from a truncated, renormalized distribution.

## OpenAI HumanEval pass@k

Repository: [openai/human-eval](https://github.com/openai/human-eval)

Reviewed path: [`human_eval/evaluation.py`](https://github.com/openai/human-eval/blob/master/human_eval/evaluation.py)

The implementation uses the numerically convenient identity

```text
1 - product(1 - k / j), for j = n-c+1, ..., n
```

which equals

```text
1 - choose(n-c, k) / choose(n, k).
```

The evaluator includes a task in pass@k only when that task has at least `k` samples. This condition matters: a helper called directly with `n < k` can yield a meaningless result in edge cases.

The bundled `scripts/analyze_rollouts.py` treats `n < k` as unavailable and reports how many task groups contribute to each `k`.

Reproduction checks:

- sample count is per task, not total across the dataset;
- completion samples are exchangeable under one fixed sampling configuration;
- correctness is evaluated independently for each completion;
- correlated tree leaves are not passed through the IID interpretation;
- `pass@1`, the mean sample success, and oracle@N are not conflated.

## Reasoning with Sampling sequence-power MCMC

Repository: [aakaran/reasoning-with-sampling](https://github.com/aakaran/reasoning-with-sampling)

Reviewed path: [`llm_experiments/power_samp_utils.py`](https://github.com/aakaran/reasoning-with-sampling/blob/main/llm_experiments/power_samp_utils.py)

The repository contrasts ordinary local-temperature generation with an autoregressive Metropolis-Hastings procedure for a sequence-level power target.

Observed local-temperature path:

- calls Hugging Face `generate` with sampling enabled and a temperature;
- requests per-step scores/logits;
- records proposal-normalized log-probabilities and target-model log-probabilities.

Observed MCMC structure:

1. Initialize a complete sequence by generating blocks.
2. Choose a suffix/block boundary.
3. Retain the prefix and regenerate the suffix from the proposal.
4. Score current and proposed suffixes under target and proposal distributions.
5. Form the log Metropolis-Hastings ratio.
6. Accept or keep the current sequence.

A simplified form of the repository's suffix acceptance computation is:

```text
log_r = target_logp(proposed_suffix)
      + proposal_logp(current_suffix)
      - target_logp(current_suffix)
      - proposal_logp(proposed_suffix)
accept with min(1, exp(log_r))
```

For a power target, the target score applies the desired exponent to the base sequence probability. Shared-prefix terms cancel when the proposal and target are constructed consistently.

Implementation details that affect correctness:

- EOS truncation changes the suffix and score ranges.
- Block count and maximum generated length must be compatible in the reviewed implementation.
- The reverse proposal probability is required; an accept-if-better rule is not finite-temperature MH.
- Samples across MCMC iterations are dependent.
- Raw iteration count is not effective sample size.
- Initialization and suffix-position distribution can materially affect mixing.

The repository also contains a max-swap/zero-temperature-style variant that accepts target-probability improvements. Treat that as optimization behavior, not sampling from a finite-`α` target.

## Hugging Face Search and Learn

Repository: [huggingface/search-and-learn](https://github.com/huggingface/search-and-learn)

Reviewed paths:

- [`src/sal/search/best_of_n.py`](https://github.com/huggingface/search-and-learn/blob/main/src/sal/search/best_of_n.py)
- [`src/sal/config.py`](https://github.com/huggingface/search-and-learn/blob/main/src/sal/config.py)

The project is an open reproduction of inference-time-compute methods, with Best-of-N, beam search, and diverse verifier tree search configurations.

Observed Best-of-N flow:

1. Replicate prompts for batched generation.
2. Generate candidates with declared temperature/top-p parameters.
3. Score candidates with a process reward model.
4. Aggregate step scores according to configuration.
5. Choose the maximum-scoring candidate.

Configuration exposes method, number of samples, temperature, top-p, process reward model, beam width, iteration count, lookahead, and duplicate filtering. Score aggregation can use different rules such as last, minimum, or product-like accumulation; these induce different length and weak-link preferences.

Engineering lesson: equal terminal sample count is not equal cost. Beam/DVTS repeatedly score prefixes and can require far more wall time and verifier calls than one-shot Best-of-N. Preserve the repository's model-call and score-call structure when reporting a reproduction.

## Tree of Thoughts

Repository: [princeton-nlp/tree-of-thought-llm](https://github.com/princeton-nlp/tree-of-thought-llm)

Reviewed path: [`src/tot/methods/bfs.py`](https://github.com/princeton-nlp/tree-of-thought-llm/blob/master/src/tot/methods/bfs.py)

Observed breadth-first loop:

1. Generate samples or proposals from each current state.
2. Evaluate candidate states with a value prompt or vote prompt.
3. Select the next states either greedily by score or stochastically in proportion to scores.
4. Repeat by depth.

The code caches repeated value evaluations for identical candidate text. Candidate-generation mode, evaluator prompt, number of generated thoughts, selection mode, and depth jointly define the actual ToT algorithm.

Reproduction warnings:

- Value prompts can leak task-specific assumptions.
- Score-proportional selection requires nonnegative, well-behaved values.
- Text-level duplicate caching does not identify semantically equivalent states.
- A state string is sufficient for the included text tasks but not for a stateful external environment.

## Language Agent Tree Search

Repository: [lapisrocks/LanguageAgentTreeSearch](https://github.com/lapisrocks/LanguageAgentTreeSearch)

Reviewed representative path: [`hotpot/lats.py`](https://github.com/lapisrocks/LanguageAgentTreeSearch/blob/main/hotpot/lats.py)

The node object stores state, thought/action/observation information, visits, value, depth, reward, and tree relations. The control flow implements:

- UCT-like node selection;
- sampled action expansion;
- rollout and evaluation;
- reward/value backpropagation through ancestors;
- action/thought duplicate filtering.

The backpropagated node value is maintained as an empirical average in the reviewed path.

Generalization warning: a language-agent tree implementation is correct only if selecting a node also restores the environment represented by that node. Keeping the transcript or observation string alone is insufficient for browser state, files, hidden simulator state, stochastic tools, or external side effects.

For a new environment, add snapshot IDs to nodes and assert that the restored observation hash matches before every expansion and rollout.

## TRL token and sequence ratios

Repository: [huggingface/trl](https://github.com/huggingface/trl)

Reviewed path: [`trl/experimental/gspo_token/grpo_trainer.py`](https://github.com/huggingface/trl/blob/main/trl/experimental/gspo_token/grpo_trainer.py)

The trainer computes old/current per-token log-probabilities and their differences, then exposes multiple importance-ratio modes. The reviewed code distinguishes token-level, sequence-level, and sequence-token variants.

Observed implications:

- A token ratio exponentiates an individual token log-ratio.
- A sequence ratio aggregates log-ratios across completion tokens before exponentiation.
- Mean aggregation creates a geometric-mean likelihood ratio, not the full sequence probability ratio.
- Sequence-token modes can use a sequence-derived factor while retaining token-level losses/clipping behavior.
- The trainer includes an inference-engine correction path for vLLM-generated samples.
- When only one policy iteration is used and no serving mismatch exists, detached old probabilities can equal current probabilities, making the nominal old/current ratio one for that update.

Do not infer theoretical equivalence from similar variable names. Trace the mask, aggregation dimension, length normalization, clip placement, and gradient detachment in the exact installed version.

## veRL asynchronous rollout correction

Repository/documentation: [volcengine/verl](https://github.com/volcengine/verl) and [fully asynchronous training](https://verl.readthedocs.io/en/latest/advance/fully_async.html)

The documentation emphasizes that asynchronously collected trajectories can come from older policy versions. It distinguishes rollout-time log-probabilities from trainer recomputation and describes rollout importance sampling for trainer/rollout mismatch.

Operational requirements:

- attach a policy version to every rollout;
- retain rollout log-probabilities from the actor/serving engine;
- measure the lag distribution, not only its maximum;
- separate numerical engine mismatch from checkpoint lag;
- report ratio/clipping diagnostics by lag and trajectory length;
- keep a synchronous or near-on-policy baseline.

## SMC steering repository

Repository: [probcomp/llamppl](https://github.com/probcomp/llamppl)

Reviewed at repository/documentation level, not as a line-by-line audit. The project expresses language-model generation inside probabilistic programs and uses SMC-style inference to steer generation under constraints.

When adapting it:

- identify the proposal and every incremental weight;
- state when resampling occurs and which scheme is used;
- log particle ancestry and unique ancestors;
- report ESS before each resampling operation;
- distinguish exact conditioning from soft scoring;
- inspect whether a learned or hand-designed lookahead/twist is used;
- do not count resampled clones as independent trajectories.

## Implementation checklist

Before approving code, answer every applicable item:

### Distribution and probability

- What exact distribution emitted the sample?
- Are probabilities logged after all temperature and truncation processors?
- Does the proposal cover target support?
- Are EOS and variable lengths included in the probability?
- Are log-probability sums and means clearly distinguished?
- Is the target normalized only where necessary?
- Are all weight products computed in log space?

### Selection and evaluation

- Is generation separated from candidate selection?
- Is the same candidate pool reused for paired selector comparisons?
- Is oracle@N separated from selected performance?
- Is the search verifier independent from the final evaluator?
- Are ties, duplicates, invalid outputs, and unparseable answers handled deterministically?

### MCMC/SMC

- Does the MH ratio include forward and reverse proposal terms?
- Does a toy enumerated model recover the claimed invariant target?
- Are burn-in, autocorrelation, acceptance, and multi-chain diagnostics reported?
- Does SMC log incremental weights, resampling times, particle ESS, and ancestry?
- Are retained states or particles incorrectly treated as IID?

### Off-policy training

- Is the behavior policy version stored at collection time?
- Are ratios aligned to token, prefix, turn, or trajectory reward semantics?
- Is clipping bias acknowledged and sensitivity tested?
- Are engine correction and policy-lag correction separated?
- Are ESS, maximum weight, clipping fractions, and lag distributions logged?

### Agents

- Is the environment state restored at every branch?
- Are snapshots isolated across siblings?
- Are environment seeds and time-dependent inputs recorded?
- Are irreversible actions excluded from speculative branches?
- Are tool calls, failures, retries, latency, and side effects included in cost?

### Reproducibility

- Are repository commit, model checkpoint, tokenizer, and framework versions pinned?
- Are prompts, stop strings, processors, and answer extractors versioned?
- Are sample counts per task sufficient for every reported `k`?
- Are confidence intervals bootstrapped across tasks rather than correlated rollouts?
- Is the experiment search cutoff and code provenance recorded?

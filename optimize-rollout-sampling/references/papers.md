# Curated Rollout Sampling Literature Map

This is a working map of canonical and representative work through **2026-08-25**. It is broad, not literally exhaustive. Follow citation graphs forward from the canonical papers for a new survey.

Labels:

- **Canonical** — establishes a widely reused idea or baseline.
- **Representative** — useful modern application, comparison, or implementation.
- **Frontier** — recent and less independently validated; reproduce before relying on it.
- **Code reviewed** — implementation behavior was inspected; see [code-notes.md](code-notes.md).

## Contents

1. [Token-level decoding and stochastic generation](#token-level-decoding-and-stochastic-generation)
2. [Repeated sampling, voting, and risk minimization](#repeated-sampling-voting-and-risk-minimization)
3. [Verifiers, Best-of-N, and test-time search](#verifiers-best-of-n-and-test-time-search)
4. [Power, MCMC, SMC, and controlled sampling](#power-mcmc-smc-and-controlled-sampling)
5. [Rollout selection for training](#rollout-selection-for-training)
6. [Importance sampling and off-policy optimization](#importance-sampling-and-off-policy-optimization)
7. [Interactive-agent rollouts](#interactive-agent-rollouts)
8. [Reading paths](#reading-paths)

## Token-level decoding and stochastic generation

| Work | Status | What to retain | Code |
| --- | --- | --- | --- |
| [Hierarchical Neural Story Generation](https://arxiv.org/abs/1805.04833) (Fan et al., 2018) | Canonical precursor | Popularized top-k sampling for open-ended generation. | — |
| [The Curious Case of Neural Text Degeneration](https://arxiv.org/abs/1904.09751) (Holtzman et al., 2020) | Canonical | Nucleus/top-p sampling and the unreliable-tail diagnosis. | [Authors](https://github.com/ari-holtzman/degen) |
| [Stochastic Beams and Where to Find Them](https://arxiv.org/abs/1903.06059) (Kool et al., 2019) | Canonical | Gumbel-Top-k sampling without replacement over structured outcomes. | [Authors](https://github.com/wouterkool/stochastic-beam-search) |
| [Locally Typical Sampling](https://arxiv.org/abs/2202.00666) (Meister et al., 2023) | Representative | Prefix-local information-content filtering; not sequence-level typical-set sampling. | [Authors](https://github.com/epfl-dlab/typical-decoding) |
| [Turning Up the Heat: Min-p Sampling](https://arxiv.org/abs/2407.01082) (Nguyen et al., 2024) | Representative | Confidence-relative truncation. Treat its empirical advantage as task-dependent. | [Transformers implementation](https://github.com/huggingface/transformers/blob/main/src/transformers/generation/logits_process.py) — code reviewed |
| [Turning Down the Heat: A Critical Analysis of Min-p Sampling](https://arxiv.org/abs/2506.13681) (Schaeffer et al., 2025) | Representative counterpoint | Demonstrates why equal tuning budget and evaluation audit matter for sampler comparisons. | — |
| [Hugging Face generation logits processors](https://github.com/huggingface/transformers/blob/main/src/transformers/generation/logits_process.py) | Implementation reference | Temperature, top-k, top-p, min-p, and typical filtering semantics. | Official — code reviewed |

The token-level papers answer which next-token proposal to use. They do not by themselves define trajectory selection, pass@k evaluation, or an exact sequence-power distribution.

## Repeated sampling, voting, and risk minimization

| Work | Status | What to retain | Code |
| --- | --- | --- | --- |
| [Evaluating Large Language Models Trained on Code](https://arxiv.org/abs/2107.03374) (Chen et al., 2021) | Canonical | Repeated program sampling and the unbiased pass@k estimator. | [OpenAI HumanEval](https://github.com/openai/human-eval) — code reviewed |
| [Self-Consistency Improves Chain of Thought Reasoning](https://arxiv.org/abs/2203.11171) (Wang et al., 2022) | Canonical | Sample diverse reasoning paths and vote on canonicalized answers. | [Authors](https://github.com/yewang/chain-of-thought-hub) |
| [Universal Self-Consistency for Large Language Model Generation](https://arxiv.org/abs/2311.17311) (Chen et al., 2023) | Representative | Extends consistency selection to free-form answers with model-based comparison. | — |
| [Minimum Bayes-Risk Decoding for Statistical Machine Translation](https://aclanthology.org/N04-1022/) (Kumar & Byrne, 2004) | Canonical | Select the hypothesis minimizing expected loss under a candidate distribution. | — |
| [Sampling-Based Approximations to Minimum Bayes Risk Decoding](https://arxiv.org/abs/2108.04718) (Eikema & Aziz, 2022) | Representative | Makes sample-based MBR practical and clarifies candidate/reference sampling. | [Authors](https://github.com/Roxot/MBR-NMT) |
| [mbrs: A Library for Minimum Bayes Risk Decoding](https://arxiv.org/abs/2408.04167) (Deguchi et al., 2024) | Implementation reference | Modular utilities and efficient MBR estimators. | [Authors](https://github.com/naist-nlp/mbrs) |
| [Large Language Monkeys: Scaling Inference Compute with Repeated Sampling](https://arxiv.org/abs/2407.21787) (Brown et al., 2024) | Representative | Broad empirical scaling of coverage from repeated samples. | [Authors](https://github.com/ScalingIntelligence/large_language_monkeys) |
| [Inference Scaling Laws: An Empirical Analysis of Compute-Optimal Inference for LLM Problem-Solving](https://arxiv.org/abs/2408.00724) (Wu et al., 2024) | Representative | Studies performance/compute curves and the role of selection. | — |

Start here when the goal is coverage, answer aggregation, or a clean inference-time-compute baseline.

## Verifiers, Best-of-N, and test-time search

| Work | Status | What to retain | Code |
| --- | --- | --- | --- |
| [Training Verifiers to Solve Math Word Problems](https://arxiv.org/abs/2110.14168) (Cobbe et al., 2021) | Canonical | Generate many solutions and rank with a learned verifier. | [OpenAI GSM8K](https://github.com/openai/grade-school-math) |
| [Solving Math Word Problems with Process- and Outcome-Based Feedback](https://arxiv.org/abs/2211.14275) (Uesato et al., 2022) | Canonical | Separates process supervision from terminal outcome supervision. | — |
| [Let's Verify Step by Step](https://arxiv.org/abs/2305.20050) (Lightman et al., 2023) | Canonical | Process reward models for ranking reasoning steps and solutions. | [OpenAI PRM800K](https://github.com/openai/prm800k) |
| [Math-Shepherd](https://arxiv.org/abs/2312.08935) (Wang et al., 2023) | Representative | Automatically constructs process supervision and uses it in stepwise verification. | [Authors](https://github.com/RUCAIBox/Math-Shepherd) |
| [Tree of Thoughts](https://arxiv.org/abs/2305.10601) (Yao et al., 2023) | Canonical | Generate, evaluate/vote, and select thought states with BFS/DFS. | [Authors](https://github.com/princeton-nlp/tree-of-thought-llm) — code reviewed |
| [Reasoning with Language Model is Planning with World Model](https://arxiv.org/abs/2305.14992) (Hao et al., 2023) | Representative | RAP applies planning/search with LM-based world and reward models. | [Authors](https://github.com/Ber666/RAP) |
| [Language Agent Tree Search Unifies Reasoning, Acting, and Planning](https://arxiv.org/abs/2310.04406) (Zhou et al., 2023) | Representative | UCT selection, language action expansion, rollout, and backpropagation for agents. | [Authors](https://github.com/lapisrocks/LanguageAgentTreeSearch) — code reviewed |
| [Scaling LLM Test-Time Compute Optimally](https://arxiv.org/abs/2408.03314) (Snell et al., 2024) | Canonical modern baseline | Compares process-verifier search and distribution adaptation; motivates difficulty-aware allocation. | [Open reproduction](https://github.com/huggingface/search-and-learn) — code reviewed |
| [Scaling Flaws of Verifier-Guided Search](https://arxiv.org/abs/2502.00271) (Stroebl et al., 2025) | Representative counterpoint | Shows verifier-guided search can lose its advantage over repeated sampling as budget grows. | [Authors](https://github.com/benjaminstroebl/scaling-flaws) |
| [Sample, Don't Search: Rethinking Test-Time Alignment](https://arxiv.org/abs/2504.03790) (Faria & Smith, 2025) | Representative | QAlign uses MCMC-style sampling to reduce Best-of-N proxy overoptimization. | — |

Verifier-guided methods require independent final evaluation. Always report random selection, Best-of-N, and oracle selection from the same frozen candidate pool.

## Power, MCMC, SMC, and controlled sampling

| Work | Status | What to retain | Code |
| --- | --- | --- | --- |
| [Constrained Generation of Semantically Valid Graphs via Regularizing MCMC](https://arxiv.org/abs/1811.10996) (Miao et al., 2019; CGMH) | Canonical LM-MCMC | Word-level Metropolis-Hastings editing for constrained text generation. | [Authors](https://github.com/NLPCode/CGMH) |
| [Sequential Monte Carlo Steering of Large Language Models using Probabilistic Programs](https://arxiv.org/abs/2306.03081) (Lew et al., 2023) | Canonical modern SMC | Express constraints as probabilistic programs and steer prefixes with SMC. | [Authors](https://github.com/probcomp/llamppl) — code reviewed at repository level |
| [Probabilistic Inference in Language Models via Twisted Sequential Monte Carlo](https://arxiv.org/abs/2404.17546) (Zhao et al., 2024) | Representative | Learns twist functions to reduce SMC degeneracy for future constraints. | [Authors](https://github.com/SamsungSAILMontreal/TDS) |
| [Reasoning with Sampling: Your Base Model is Smarter Than You Think](https://arxiv.org/abs/2510.14901) (Karan & Du, 2025) | Representative | Defines sequence-level power sampling and implements autoregressive suffix-resampling MCMC. | [Authors](https://github.com/aakaran/reasoning-with-sampling) — code reviewed |
| [Power Distribution Bridges Sampling, Self-Reward RL, and Self-Distillation](https://arxiv.org/abs/2605.04542) (Tomihari & Sato, 2026) | Frontier theory | Explains why local autoregressive transformations generally do not reproduce sequence power; connects power targets to KL-regularized self-reward. | — |
| [Sample, Don't Search](https://arxiv.org/abs/2504.03790) (Faria & Smith, 2025) | Representative controlled sampling | Black-box MCMC alignment without requiring token logits. | — |

Read the power papers together with the local-temperature counterexample in [taxonomy.md](taxonomy.md). A method's invariant target matters more than the word “power” in its name.

## Rollout selection for training

| Work | Status | What to retain | Code |
| --- | --- | --- | --- |
| [RAFT: Reward rAnked FineTuning for Generative Foundation Model Alignment](https://arxiv.org/abs/2304.06767) (Dong et al., 2023) | Canonical | Iteratively sample, reward-rank/filter, and fine-tune on selected outputs. | [Authors](https://github.com/OptimalScale/LMFlow) |
| [BOND: Aligning LLMs with Best-of-N Distillation](https://arxiv.org/abs/2407.14622) (Sessa et al., 2024) | Representative | Distills Best-of-N behavior and iterates distribution improvement. | — |
| [Inference-Aware Fine-Tuning for Best-of-N Sampling](https://arxiv.org/abs/2412.15287) (Chow et al., 2024) | Representative | Trains while accounting for the downstream Best-of-N inference rule. | — |
| [A Minimalist Approach to LLM Reasoning: from Rejection Sampling to Reinforce](https://arxiv.org/abs/2504.11343) (Xiong et al., 2025) | Representative | Controlled comparison of rejection-sampling fine-tuning and policy gradients. | [Authors](https://github.com/sail-sg/understand-r1-zero) |
| [DAPO: An Open-Source LLM Reinforcement Learning System at Scale](https://arxiv.org/abs/2503.14476) (Yu et al., 2025) | Representative rollout system | Dynamic sampling and token-level policy-gradient engineering for reasoning RL. | [Authors](https://github.com/volcengine/verl/tree/gm-tyx/puffin/main/recipe/dapo) |

Selection changes the training distribution. Log the retained fraction, reward distribution before/after selection, answer diversity, and the inference decoder used at evaluation.

## Importance sampling and off-policy optimization

| Work | Status | What to retain | Code |
| --- | --- | --- | --- |
| [Eligibility Traces for Off-Policy Policy Evaluation](http://incompleteideas.net/papers/precup-00.pdf) (Precup et al., 2000) | Canonical | Per-decision importance sampling and the horizon/variance problem. | — |
| [Proximal Policy Optimization Algorithms](https://arxiv.org/abs/1707.06347) (Schulman et al., 2017) | Canonical | Clipped likelihood-ratio surrogate; clipping introduces an optimization bias by design. | [OpenAI baselines](https://github.com/openai/baselines) |
| [IMPALA: Scalable Distributed Deep-RL with Importance Weighted Actor-Learner Architectures](https://arxiv.org/abs/1802.01561) (Espeholt et al., 2018) | Canonical | V-trace correction for lagged distributed actors with truncated ratios. | [DeepMind Acme](https://github.com/google-deepmind/acme) |
| [Group Sequence Policy Optimization](https://arxiv.org/abs/2507.18071) (Zheng et al., 2025) | Representative | Uses sequence likelihood ratios and sequence-level clipping for group RL. | [TRL experimental trainer](https://github.com/huggingface/trl/blob/main/trl/experimental/gspo_token/grpo_trainer.py) — code reviewed |
| [A Step Back: Prefix Importance Ratio Stabilizes Policy Optimization](https://arxiv.org/abs/2601.22718) (MinPRO, 2026) | Frontier | Motivates prefix ratios and a minimum-prefix surrogate for stability. | — |
| [Stabilizing Off-Policy Training for Long-Horizon LLM Agent via Turn-Level Importance Sampling and Clipping-Triggered Normalization](https://arxiv.org/abs/2511.20718) (SORL, 2025) | Frontier | Aligns correction with agent turns and suppresses unreliable clipped updates. | — |
| [CoPRIS: Efficient and Stable Reinforcement Learning via Concurrency-Controlled Partial Rollout with Importance Sampling](https://arxiv.org/abs/2511.05589) (2025) | Frontier | Reuses unfinished trajectories across rollout stages with correction. | — |
| [RLVR without Ineffective Samples: Group Prioritized Off-Policy Optimization for LLM Reasoning](https://arxiv.org/abs/2606.01281) (POPO, 2026) | Frontier | Replays useful groups and decouples off-policy correction from the trust-region ratio. | — |
| [Experience Augmented Policy Optimization for LLM Reasoning](https://arxiv.org/abs/2606.30420) (EAPO, 2026) | Frontier | Corrects rollouts that selectively inject actions from an experience policy. | — |
| [TRL GRPO/GSPO trainer](https://github.com/huggingface/trl/blob/main/trl/experimental/gspo_token/grpo_trainer.py) | Implementation reference | Concrete token, sequence, and sequence-token ratio options plus vLLM correction. | Official — code reviewed |
| [veRL fully asynchronous training documentation](https://verl.readthedocs.io/en/latest/advance/fully_async.html) | Implementation reference | Policy-version and rollout-log-probability handling in asynchronous systems. | Official documentation — reviewed |

Classical IS identities remain the reference point. Modern LLM algorithms often choose biased clipping or a different ratio granularity for stability; document that choice explicitly.

## Interactive-agent rollouts

| Work | Status | What to retain | Code |
| --- | --- | --- | --- |
| [Language Agent Tree Search](https://arxiv.org/abs/2310.04406) (Zhou et al., 2023) | Representative | Tree search over language actions with value estimates and environment feedback. | [Authors](https://github.com/lapisrocks/LanguageAgentTreeSearch) — code reviewed |
| [Scaling Test-time Compute for LLM Agents](https://arxiv.org/abs/2506.12928) (Zhu et al., 2025) | Representative | Systematic comparison of parallel sampling, revision, verification/merging, and diversity for agents. | — |
| [Trajectory-Search Rollouts for Multi-Turn RL of LLM Agents](https://arxiv.org/abs/2602.11767) (TSR, 2026) | Frontier | Uses Best-of-N, beam, and shallow lookahead inside multi-turn training rollouts. | — |
| [Process Reward Informed Tree Rollout for Effective Multi-Turn RL](https://arxiv.org/abs/2607.15610) (PaTR, 2026) | Frontier | Adaptive process-score-guided tree allocation. | — |
| [Don't Overthink It: Inter-Rollout Action Agreement as a Free Signal for Adaptive Compute in LLM Agents](https://arxiv.org/abs/2604.08369) (TrACE, 2026) | Frontier | Uses cross-rollout action agreement to decide additional compute. | — |
| [Single-Rollout Asynchronous Optimization for Agentic Reinforcement Learning](https://arxiv.org/abs/2607.07508) (SAO, 2026) | Frontier | Studies asynchronous training without synchronized rollout groups. | — |

Agent work adds state-restoration and side-effect constraints that do not appear in pure text generation. Reproduce full-trajectory IID and Best-of-N before attributing gains to tree search.

## Reading paths

### Fast path: inference-time reasoning

1. HumanEval/pass@k.
2. Self-Consistency.
3. Training Verifiers.
4. Scaling LLM Test-Time Compute Optimally.
5. Scaling Flaws of Verifier-Guided Search.

### Fast path: exact or approximate distributional sampling

1. Nucleus sampling for the token-local baseline.
2. Sequential Monte Carlo Steering.
3. Twisted SMC.
4. Reasoning with Sampling.
5. Power Distribution Bridges Sampling, Self-Reward RL, and Self-Distillation.

### Fast path: off-policy rollout training

1. Precup et al. per-decision IS.
2. PPO.
3. IMPALA/V-trace.
4. GSPO and the inspected TRL implementation.
5. Prefix/turn-level frontier methods, treated as hypotheses to reproduce.

### Fast path: agents

1. LATS.
2. Scaling Test-time Compute for LLM Agents.
3. Whole-trajectory Best-of-N baseline.
4. TSR and recent adaptive-tree methods only after snapshot correctness is established.

For any new project, record search queries, databases, inclusion criteria, code provenance, and a cutoff date. Prefer author repositories; label third-party reproductions and unreviewed repositories.

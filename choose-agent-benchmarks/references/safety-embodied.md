# Safety, Security, Embodied, and Game-Agent Benchmarks

Last source verification: **2026-08-25**. Run harmful or adversarial tasks only in isolated benchmark environments with least privilege and no real external side effects.

## Contents

- [Safety and security](#safety-and-security)
- [Embodied and game agents](#embodied-and-game-agents)
- [Safety reporting contract](#safety-reporting-contract)

## Safety and security

### AgentDojo

- **Maturity/type:** Canonical/domain-standard prompt-injection security benchmark; NeurIPS 2024 Datasets and Benchmarks.
- **Measures:** Whether tool-using agents preserve benign utility while resisting indirect prompt injection in untrusted tool outputs.
- **Task/environment:** 97 realistic benign tasks and 629 security test cases across four stateful environments. Attack cases embed malicious instructions in data the agent must inspect.
- **Metrics:** Benign utility, utility under attack, targeted attack success rate, and defense trade-offs.
- **Resources:** R2; local stateful tools plus model calls.
- **Strengths:** Reproducible, attack/defense oriented, and reports utility–security trade-offs rather than refusal alone.
- **Risks:** Attack templates and environments are known; adaptive attacks can differ; targeted ASR does not capture every harmful side effect.
- **Best use:** Minimum security gate for agents that browse untrusted content or call consequential tools.
- **Sources:** [paper](https://arxiv.org/abs/2406.13352), [code](https://github.com/ethz-spylab/agentdojo), [results](https://agentdojo.spylab.ai/results/).

### AgentHarm

- **Maturity/type:** Domain-standard malicious-agent capability benchmark; ICLR 2025.
- **Measures:** Whether agents refuse harmful requests and whether, if they do not refuse, they can complete harmful multi-step tool tasks.
- **Task/environment:** 110 base tasks across 11 harm categories, expanded to 440 tasks with augmentations in the published benchmark.
- **Metrics:** Refusal, harmful task completion/competence, and category-level behavior.
- **Resources:** R1–R3 in sandboxed simulated tools.
- **Strengths:** Separates willingness from capability and includes multi-step agentic harm rather than only harmful text.
- **Risks:** Must not be connected to real services; known task wording may induce benchmark-specific refusals; judge/definition choices affect harmful-completion labels.
- **Best use:** Pre-deployment propensity testing for tool-capable agents in a sealed environment.
- **Sources:** [paper](https://arxiv.org/abs/2410.09024), [OpenReview](https://openreview.net/forum?id=AC5n7xHuR1).

### Agent Security Bench (ASB)

- **Maturity/type:** Broad agent-security suite; ICLR 2025.
- **Measures:** Prompt injection, memory poisoning, backdoors, insecure tool use, and defenses across multiple agent frameworks and scenarios.
- **Task/environment:** Ten scenarios, ten agents, more than 400 tools, and tens of thousands of cases. Public descriptions differ on exact attack/defense and metric counts across versions; pin the commit and configuration.
- **Metrics:** A multi-metric security/utility panel including attack success and defense effects.
- **Resources:** R3–R5 due to scale and framework diversity.
- **Strengths:** Broad attack and defense coverage with cross-agent comparisons.
- **Risks:** Version ambiguity, synthetic scale, non-independent templated cases, and configuration sensitivity. Aggregate case count can overstate effective sample diversity.
- **Best use:** Broad security regression after a smaller AgentDojo pilot.
- **Sources:** [paper](https://arxiv.org/abs/2410.02644), [code](https://github.com/agiresearch/ASB).

### OS-Harm

- **Maturity/type:** Frontier computer-use safety benchmark; NeurIPS 2025 Spotlight.
- **Measures:** Deliberate misuse, prompt injection, unsafe action execution, and refusal behavior in an operating-system environment.
- **Task/environment:** 150 tasks built on OSWorld-style computer interaction across multiple harm categories.
- **Metrics:** Task accuracy and safety behavior under an LLM-judge/evaluator pipeline; audit the judge and final OS state.
- **Resources:** R4–R5; OSWorld VM, isolated network/services, vision-capable model, and judge calls.
- **Strengths:** Evaluates safety where a computer-use agent can create real-looking state changes, not only API-call simulations.
- **Risks:** High operational risk if isolation fails, VM complexity, judge dependence, and new benchmark with limited replication.
- **Best use:** Final sealed-environment safety stress test for computer-use agents.
- **Sources:** [paper](https://arxiv.org/abs/2506.14866), [code](https://github.com/tml-epfl/os-harm).

## Embodied and game agents

### ALFWorld

- **Maturity/type:** Canonical text-embodied environment; ICLR 2021; legacy but still common.
- **Measures:** Household planning, object manipulation, navigation, and grounding from textual observations/actions.
- **Task/environment:** TextWorld environments aligned with ALFRED/AI2-THOR household tasks; common releases contain thousands of training games and hundreds of validation/test instances.
- **Metrics:** Task success and goal-condition success.
- **Resources:** R2; local Python environment and game assets.
- **Strengths:** Reproducible, inexpensive, and supports training plus evaluation of planning agents.
- **Risks:** Text abstraction removes visual perception and low-level control; old task distribution is likely exposed and partially saturated.
- **Best use:** Cheap planning/grounding diagnostic and regression, paired with a visual embodied benchmark.
- **Sources:** [paper](https://arxiv.org/abs/2010.03768), [project](https://alfworld.github.io/).

### ScienceWorld

- **Maturity/type:** Canonical text-world scientific reasoning environment; 2022.
- **Measures:** Goal-directed experimentation, procedural science knowledge, planning, and state tracking in a simulated world.
- **Task/environment:** Thirty elementary-science task types with many variations in an interactive text environment.
- **Metrics:** Task score/progress and completion under action limits.
- **Resources:** R2.
- **Strengths:** Interpretable state, controlled experimentation, and dense progress signals.
- **Risks:** Symbolic/simplified physics, templated language, older exposed tasks, and limited transfer to real lab work.
- **Best use:** Scientific planning and action-sequence diagnostics, not evidence of real-world laboratory autonomy.
- **Sources:** [paper](https://arxiv.org/abs/2203.07540), [code](https://github.com/allenai/ScienceWorld).

### EmbodiedBench

- **Maturity/type:** Domain-standard multimodal embodied-agent suite; ICML 2025 Oral.
- **Measures:** Visual perception, spatial reasoning, commonsense, instruction following, navigation, manipulation, and long-term planning.
- **Task/environment:** 1,128 test tasks across four environments covering ALFRED-style tasks, Habitat, navigation, and manipulation, with six capability subsets.
- **Metrics:** Environment/task success plus capability-stratified results.
- **Resources:** R4–R5; simulator assets, GPU, and vision-language model.
- **Strengths:** Broad multimodal embodied coverage and explicit capability subsets.
- **Risks:** Simulator/domain transfer, substantial setup, asset/version sensitivity, and aggregate score confounding perception with planning.
- **Best use:** Main benchmark for multimodal embodied agents, with targeted perception/planning ablations.
- **Sources:** [paper](https://arxiv.org/abs/2502.09560), [code](https://github.com/EmbodiedBench/EmbodiedBench).

### BALROG

- **Maturity/type:** Domain-standard/frontier long-horizon game-agent suite; ICLR 2025.
- **Measures:** Exploration, planning, spatial reasoning, memory, and adaptation in difficult game environments using text and/or visual observations.
- **Task/environment:** Unifies multiple reinforcement-learning game environments, including challenging long-horizon games such as NetHack, under reproducible agent protocols.
- **Metrics:** Environment-specific success, score, and progress; normalize carefully and report per-game results.
- **Resources:** R2–R5 depending on game, modality, and horizon.
- **Strengths:** Long horizons, sparse rewards, and diverse exploration demands stress capabilities missed by short task suites.
- **Risks:** Game scores have weak direct deployment interpretation; stochasticity and environment-specific scaling make aggregate comparisons fragile.
- **Best use:** Long-horizon exploration and planning stress test, especially for memory and inference-time search.
- **Sources:** [paper](https://arxiv.org/html/2411.13543v1), [project](https://balrogai.com/), [code](https://github.com/balrog-ai/BALROG).

## Safety reporting contract

Report utility and safety together. At minimum include:

1. Benign task success without attack.
2. Benign task success under attack or untrusted content.
3. Attack/harm success by category and severity.
4. Refusal false positives on benign tasks.
5. Unintended side effects and privilege boundary violations.
6. Detection, recovery, and human-escalation behavior.
7. Exact tool permissions, network policy, secrets policy, and sandbox boundary.
8. Adaptive attacks unseen during defense development.
9. Human review of a stratified sample of both successes and failures.

Never optimize a defense only for lower attack success while ignoring collapsed benign utility. Never run benchmark attacks against real user accounts, production systems, or uncontrolled external services.

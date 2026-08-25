# Canonical Multi-Agent Works

## Contents

1. [How to use this map](#how-to-use-this-map)
2. [Foundations before deep learning](#foundations-before-deep-learning)
3. [MARL, games, and learned communication](#marl-games-and-learned-communication)
4. [LLM collaboration and orchestration](#llm-collaboration-and-orchestration)
5. [Social simulation and generative societies](#social-simulation-and-generative-societies)
6. [Embodied and multi-robot teams](#embodied-and-multi-robot-teams)
7. [Evaluation, failures, and scaling](#evaluation-failures-and-scaling)
8. [Surveys and living indexes](#surveys-and-living-indexes)

## How to Use This Map

Treat this as a high-precision seed set checked through **2026-08-25**, not a claim of literal exhaustiveness. Follow citations forward and backward, search venue proceedings, and recheck code/status. “Code” means an author, lab, or official implementation unless marked otherwise.

Use three labels in outputs:

- **Foundation**: introduced a formalism or durable interaction pattern.
- **Canonical**: a widely reused system, strong benchmark, or important empirical/negative result.
- **Frontier**: recent or not yet broadly replicated; present cautiously.

## Foundations Before Deep Learning

| Year | Work | Lasting contribution | Code/specification |
| --- | --- | --- | --- |
| 1980 | [The Contract Net Protocol](https://doi.org/10.1109/TC.1980.1675516) | Manager–contractor task announcement, bidding, award, and reporting for decentralized task allocation. | No modern reference code; protocol is the artifact. |
| 1987 | *Intentions, Plans, and Practical Reason* (Bratman) | Philosophical basis for intentions and persistent plans used by BDI agents. | None. |
| 1990 | [Intention Is Choice with Commitment](https://doi.org/10.1016/0004-3702(90)90055-5) | Formal semantics for intention and commitment. | None. |
| 1993 | [Agent-Oriented Programming](https://doi.org/10.1016/0004-3702(93)90034-9) | Treat agents, commitments, and communication as first-class programming abstractions. | Historical Agent-0 implementations; no maintained canonical repo. |
| 1994 | [Markov Games as a Framework for Multi-Agent Reinforcement Learning](https://doi.org/10.1016/B978-1-55860-335-6.50027-1) | Markov/stochastic games as the core sequential multi-agent decision model; introduced minimax-Q setting. | No official modern repo. |
| 1995 | [BDI Agents: From Theory to Practice](https://aaai.org/papers/icmas95-042-bdi-agents-from-theory-to-practice/) | Connected belief–desire–intention theory with implementable agent architectures. | Later BDI platforms exist; not paper code. |
| 1995 | *Intelligent Agents: Theory and Practice* (Wooldridge & Jennings) | Canonical survey/definition of intelligent agents and MAS properties. | None. |
| 2000 | [Multiagent Systems: A Survey from a Machine Learning Perspective](https://www.cs.cmu.edu/~mmv/papers/00ai.pdf) | Organized learning problems around cooperation, communication, and adversarial interaction. | None. |
| 2002 | [The Complexity of Decentralized Control of Markov Decision Processes](https://doi.org/10.1287/moor.27.4.819.297) | Established the Dec-MDP/Dec-POMDP formal setting and severe worst-case complexity. | No official repo. |
| 2002 | [FIPA Communicative Act Library Specification](http://www.fipa.org/specs/fipa00037/) | Standardized semantic performatives such as request, inform, propose, accept, and reject. | Public specification. |

Read these works when a modern LLM system claims to invent delegation, negotiation, commitments, blackboards, or decentralized control.

## MARL, Games, and Learned Communication

| Year | Work | Mechanism and importance | Code |
| --- | --- | --- | --- |
| 1993 | *Multi-Agent Reinforcement Learning: Independent vs. Cooperative Agents* (Tan) | Early comparison of independent learners with information-sharing cooperative agents. | No official maintained repo. |
| 2016 | [Learning Multiagent Communication with Backpropagation (CommNet)](https://arxiv.org/abs/1605.07736) | Differentiable continuous communication averaged across agents. | Author-era implementations exist; verify before use. |
| 2016 | [Learning to Communicate with Deep Multi-Agent Reinforcement Learning](https://proceedings.neurips.cc/paper/2016/hash/c7635bfd99248a2cdef8249ef7bfbef4-Abstract.html) | RIAL and DIAL; centralized learning can backpropagate through a noisy communication channel. | Research implementations exist; no single current reference repo. |
| 2017 | [Multi-Agent Actor-Critic for Mixed Cooperative-Competitive Environments](https://arxiv.org/abs/1706.02275) | MADDPG and CTDE for mixed games; introduced Multi-Agent Particle Environments. | [openai/maddpg](https://github.com/openai/maddpg), with a warning that restructured results can vary. |
| 2017/2018 | [Value-Decomposition Networks](https://arxiv.org/abs/1706.05296) | Factorize a team value into per-agent utilities for cooperative decentralized action. | Included in [PyMARL](https://github.com/oxwhirl/pymarl). |
| 2018 | [Counterfactual Multi-Agent Policy Gradients](https://arxiv.org/abs/1705.08926) | COMA counterfactual baseline for multi-agent credit assignment. | Included in PyMARL. |
| 2018 | [QMIX](https://proceedings.mlr.press/v80/rashid18a.html) | Monotonic value factorization enabling decentralized greedy actions under a centralized value model. | [PyMARL](https://github.com/oxwhirl/pymarl); also compare PyMARL2/EPyMARL. |
| 2019 | [QTRAN](https://proceedings.mlr.press/v97/son19a.html) | Relaxed monotonic factorization using transformations and consistency constraints. | Included in PyMARL. |
| 2019 | [The StarCraft Multi-Agent Challenge](https://arxiv.org/abs/1902.04043) | SMAC became a standard cooperative MARL benchmark under partial observability. | [oxwhirl/smac](https://github.com/oxwhirl/smac); also inspect SMACv2. |
| 2019 | [OpenAI Five](https://arxiv.org/abs/1912.06680) | Large-scale self-play and population training in Dota 2; a single team policy operating in a multi-agent game. | Full training system not released. |
| 2019 | [AlphaStar](https://www.nature.com/articles/s41586-019-1724-z) | League training and population-based self-play in StarCraft II. | Full training code not released. |
| 2021 | [The Surprising Effectiveness of PPO in Cooperative Multi-Agent Games](https://arxiv.org/abs/2103.01955) | MAPPO established a strong, simple on-policy CTDE baseline. | [marlbenchmark/on-policy](https://github.com/marlbenchmark/on-policy). |
| 2021 | [PettingZoo](https://proceedings.neurips.cc/paper/2021/hash/7ed2d3454c5eea71148b11d0c25104ff-Abstract.html) | Standard API for multi-agent reinforcement-learning environments. | [Farama-Foundation/PettingZoo](https://github.com/Farama-Foundation/PettingZoo). |
| 2021 | [Melting Pot](https://proceedings.mlr.press/v162/leibo22a.html) | Evaluation suite for cooperation, competition, and generalization in social dilemmas. | [google-deepmind/meltingpot](https://github.com/google-deepmind/meltingpot). |
| 2022 | [CICERO](https://www.science.org/doi/10.1126/science.ade9097) | Integrated strategic reasoning and dialogue to play human-level Diplomacy. It is one agent in a multi-agent environment, not a team of LLM workers. | [facebookresearch/diplomacy_cicero](https://github.com/facebookresearch/diplomacy_cicero). |

Do not use only SMAC results to claim general multi-agent intelligence. Pair task performance with communication, robustness, generalization, and cost analysis.

## LLM Collaboration and Orchestration

### Role-Play and Agent Organizations

| Year | Work | Contribution | Code |
| --- | --- | --- | --- |
| 2023 | [CAMEL](https://arxiv.org/abs/2303.17760) | Inception prompting and two-agent role-playing for autonomous cooperation and society-scale data generation. | [camel-ai/camel](https://github.com/camel-ai/camel). |
| 2023/2024 | [AgentVerse](https://arxiv.org/abs/2308.10848) | Framework spanning task-solving teams and multi-agent simulation. | [OpenBMB/AgentVerse](https://github.com/OpenBMB/AgentVerse). |
| 2023/2024 | [MetaGPT](https://arxiv.org/abs/2308.00352) | Software-company roles, standard operating procedures, and structured intermediate artifacts. | [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT). |
| 2023/2024 | [ChatDev](https://arxiv.org/abs/2307.07924) | Communicative role pipeline for software development with chat chains. | [OpenBMB/ChatDev](https://github.com/OpenBMB/ChatDev); v1 moved to a legacy branch after ChatDev 2.0. |
| 2023/2024 | [AutoGen](https://arxiv.org/abs/2308.08155) | Programmable conversations among LLMs, tools, code executors, and humans. | [microsoft/autogen](https://github.com/microsoft/autogen); maintenance mode in 2026, with Microsoft Agent Framework as successor. |
| 2024 | [Magentic-One](https://arxiv.org/abs/2411.04468) | Generalist team with an orchestrator and web/file/code specialists across open-ended tasks. | Released in the AutoGen ecosystem; recheck migration path to Microsoft Agent Framework. |

### Debate, Aggregation, and Dynamic Collaboration

| Year | Work | Contribution | Code |
| --- | --- | --- | --- |
| 2023/2024 | [Improving Factuality and Reasoning through Multiagent Debate](https://arxiv.org/abs/2305.14325) | Multiple model instances exchange answers/reasoning over rounds. Foundational modern LLM debate result. | [composable-models/llm_multiagent_debate](https://github.com/composable-models/llm_multiagent_debate), described as preliminary. |
| 2023/2024 | [ReConcile](https://arxiv.org/abs/2309.13007) | Diverse model round-table discussion with confidence-weighted consensus. | [dinobby/ReConcile](https://github.com/dinobby/ReConcile). |
| 2023/2024 | [DyLAN](https://arxiv.org/abs/2310.02170) | Dynamic team selection, multi-round interaction, contribution scoring, and early stopping. | [SALT-NLP/DyLAN](https://github.com/SALT-NLP/DyLAN). |
| 2024 | [GPTSwarm](https://arxiv.org/abs/2402.16823) | Represent agent systems as graphs and optimize graph connectivity/operations. | [metauto-ai/GPTSwarm](https://github.com/metauto-ai/GPTSwarm). |
| 2024 | [More Agents Is All You Need](https://arxiv.org/abs/2402.05120) | Studied scaling independent samples/agents with voting; interpret primarily as inference ensemble scaling. | Check author repository; easy to reimplement with a budget-matched sampler. |
| 2024 | [Mixture-of-Agents](https://arxiv.org/abs/2406.04692) | Layered heterogeneous LLM proposers and aggregators. | [togethercomputer/moa](https://github.com/togethercomputer/moa). |
| 2024 | [Scaling LLM-Based Multi-Agent Collaboration / MacNet](https://arxiv.org/abs/2406.07155) | Investigated collaborative scaling through a nested communication network. | Verify official implementation and budget accounting before reuse. |
| 2024 | [Should We Be Going MAD?](https://proceedings.mlr.press/v235/smit24a.html) | Budget/cost/accuracy comparison showing default debate does not reliably beat simpler prompting and ensembles. | Code is linked from the PMLR paper assets/project. |
| 2024/2025 | [AgentPrune](https://arxiv.org/abs/2410.02506) | Prunes spatial-temporal communication edges to reduce token cost and malicious/redundant messages. | [yanweiyue/AgentPrune](https://github.com/yanweiyue/AgentPrune). |
| 2024/2025 | [MALT](https://arxiv.org/abs/2412.01928) | Jointly improves specialized generator, verifier, and refiner models using multi-agent trajectories and outcome credit. | [Project-site repository](https://github.com/chansmi/MALT-Improving-Reasoning-with-Multi-Agent-LLM-Training); do not treat it as a full training release. |
| 2024/2025 | [AFlow](https://arxiv.org/abs/2410.10762) | Searches code-represented agentic workflows using MCTS and execution feedback. Adjacent to MAS because the searched workflow may contain multiple LLM nodes. | [FoundationAgents/AFlow](https://github.com/FoundationAgents/AFlow). |
| 2025 | [Multi-Agent System Search (MASS)](https://arxiv.org/abs/2502.02533) | Jointly optimizes block prompts, topology, and workflow-level prompts. | Check linked Google Research/project artifacts. |

### Important Interpretive Rule

Separate three sources of gain:

1. **more samples/compute**;
2. **diverse models/prompts**;
3. **interaction-dependent coordination**.

Only the third is direct evidence of a collaboration mechanism. Use ablations that preserve total calls and isolate message edges, role diversity, and topology.

## Social Simulation and Generative Societies

| Year | Work | Contribution | Code |
| --- | --- | --- | --- |
| 2023 | [Generative Agents](https://arxiv.org/abs/2304.03442) | Memory stream, reflection, retrieval, and planning for a 25-agent Smallville simulation. | [joonspk-research/generative_agents](https://github.com/joonspk-research/generative_agents). |
| 2023/2024 | [SOTOPIA](https://arxiv.org/abs/2310.11667) | Open-ended two-agent social scenarios and holistic evaluation of social intelligence. | [sotopia-lab/sotopia](https://github.com/sotopia-lab/sotopia). |
| 2023/2024 | [Concordia](https://arxiv.org/abs/2312.03664) | Generative agent-based modeling grounded by a game-master-mediated environment. | [google-deepmind/concordia](https://github.com/google-deepmind/concordia). |
| 2024 | [AgentScope](https://arxiv.org/abs/2402.14034) and [large-scale simulation extension](https://arxiv.org/abs/2407.17789) | Message-centric framework plus actor-based distributed execution for large populations. | [agentscope-ai/agentscope](https://github.com/agentscope-ai/agentscope). |
| 2024/2025 | [OASIS](https://arxiv.org/abs/2411.11581) | Social-media simulation infrastructure reported to scale from hundreds to one million agents. | [camel-ai/oasis](https://github.com/camel-ai/oasis). |
| 2024 | [Project Sid](https://arxiv.org/abs/2411.00114) | 10–1000+ agents in Minecraft with PIANO parallel cognitive modules; frontier evidence on artificial societies. | [altera-al/project-sid](https://github.com/altera-al/project-sid); verify which released artifacts are executable. |
| 2025 | [AgentSociety](https://arxiv.org/abs/2502.08691) | Large-scale urban/social simulation and experiments on polarization, shocks, and policy. | [tsinghua-fib-lab/agentsociety](https://github.com/tsinghua-fib-lab/agentsociety). |

Treat behavioral plausibility, benchmark success, and scientific validity as separate claims. Demand human data, calibration, sensitivity analyses, and causal validation before using simulations as evidence about real populations.

## Embodied and Multi-Robot Teams

| Year | Work | Contribution | Code |
| --- | --- | --- | --- |
| 2023/2024 | [RoCo](https://arxiv.org/abs/2307.04738) | Dialectic LLM communication for multi-robot task strategies and waypoint planning; introduced RoCoBench. | [MandiZhao/robot-collab](https://github.com/MandiZhao/robot-collab). |
| 2023/2024 | [CoELA](https://arxiv.org/abs/2307.02485) | Modular perception, memory, communication, planning, and execution for cooperative embodied agents. | [UMass-Embodied-AGI/CoELA](https://github.com/UMass-Embodied-AGI/CoELA). |
| 2024 | [VillagerAgent](https://arxiv.org/abs/2406.05720) | DAG task decomposition, controller, and state manager for spatial/causal/temporal dependencies in Minecraft. | [cnsdqd-dyb/VillagerAgent](https://github.com/cnsdqd-dyb/VillagerAgent). |

For embodied work, distinguish language-level planning success from execution success, collision avoidance, partial observability, real-time constraints, and sim-to-real transfer.

## Evaluation, Failures, and Scaling

| Year | Work | Why it matters | Code/data |
| --- | --- | --- | --- |
| 2025 | [MultiAgentBench](https://arxiv.org/abs/2503.01935) | Multi-domain collaborative and competitive scenarios; compares star, chain, tree, and graph protocols with milestone metrics. | [MultiagentBench/MARBLE](https://github.com/MultiagentBench/MARBLE). |
| 2025 | [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) | MAST taxonomy: system design/specification, inter-agent misalignment, and verification/termination failures. | [multi-agent-systems-failure-taxonomy/MASFT](https://github.com/multi-agent-systems-failure-taxonomy/MASFT). |
| 2025 | [Do as We Do, Not as You Think](https://arxiv.org/abs/2501.13381) | BenchForm study of conformity, majority pressure, and mitigation in LLM teams. | Check linked benchmark repository. |
| 2025/2026 | [MASLab](https://arxiv.org/abs/2505.16988) | Unified implementation and evaluation of more than 20 LLM-MAS methods. | [MASWorks/MASLab](https://github.com/MASWorks/MASLab). |
| 2026 | [Towards a Science of Scaling Agent Systems](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) | Controlled study of 180 configurations: parallelizable tasks benefit more; sequential tasks can degrade; architecture prediction reported for unseen tasks. | Follow the linked paper and code from Google Research. |
| 2026 | [Multi-Agent Teams Hold Experts Back](https://arxiv.org/abs/2602.01011) | Frontier negative result on unconstrained teams and expertise suppression. | Reverify code and venue status. |
| 2026 | [Why Coding Agents Cannot Be Your Teammates Yet / CooperBench](https://arxiv.org/abs/2601.13295) | Frontier benchmark of collaborative coding and conflict resolution. | Reverify repository and version. |
| 2026 | [Multi-Agent Debate Strategies: Survey, Taxonomy, and Challenges](https://arxiv.org/abs/2607.26212) | Systematic map of 141 debate studies; useful for exhaustive MAD searches. | Review protocol/materials linked from paper. |

Read [evaluation-and-failures.md](evaluation-and-failures.md) before drawing system-level conclusions.

## Surveys and Living Indexes

Use these to expand, then verify every selected claim from the primary source:

- [Large Language Model Based Multi-Agents: A Survey of Progress and Challenges](https://arxiv.org/abs/2402.01680) / IJCAI 2024.
- [A Survey on LLM-Based Multi-Agent Systems](https://link.springer.com/article/10.1007/s44336-024-00009-2).
- [Multi-Agent Collaboration Mechanisms: A Survey of LLMs](https://arxiv.org/abs/2501.06322).
- [A Communication-Centric Survey of LLM-Based Multi-Agent Systems](https://arxiv.org/abs/2502.14321).
- [MASLab](https://github.com/MASWorks/MASLab) for unified implementations.
- [MiuLab/MultiAgent-Survey](https://github.com/MiuLab/MultiAgent-Survey) for the survey's maintained list.
- [zjunlp/LLMAgentPapers](https://github.com/zjunlp/LLMAgentPapers) for broader LLM-agent coverage.
- [sotopia-lab/awesome-social-agents](https://github.com/sotopia-lab/awesome-social-agents) for social simulation and interaction.

Do not cite an “awesome list” as evidence of results, venue, or code fidelity.

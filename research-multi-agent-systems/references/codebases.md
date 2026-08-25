# Codebases and Reproduction Guide

Checked through **2026-08-25**. Repository state, license, default branch, and provider compatibility are volatile; inspect them again before recommending a stack.

## Audit every repository

Do not treat a GitHub link as “code available” until these checks pass:

1. Confirm the repository is official or author-owned and maps to the cited paper/version.
2. Read the license, release history, dependency lockfiles, setup instructions, and open issue pattern.
3. Identify the executable entry point, evaluation harness, datasets, prompts/configs, seeds, and expected output.
4. Check which model APIs, local models, credentials, paid tools, cloud services, games, browsers, or simulators are required.
5. Determine whether the full paper evaluation, only a demo, or a partial component is released.
6. Record active, maintenance, archived, superseded, or unknown status with a check date.
7. Run a smoke test before promising reproducibility; preserve logs, environment files, and exact commit identifiers.

## Production and orchestration frameworks

| Repository | Control model and strengths | Use when | Important warning |
| --- | --- | --- | --- |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | Lightweight agent loop, agents-as-tools, handoffs, guardrails, sessions, tracing | Building on OpenAI with explicit ownership and observability | Compare handoffs against manager-owned agent tools; SDK features and model support change |
| [openai/openai-agents-js](https://github.com/openai/openai-agents-js) | TypeScript implementation of OpenAI's Agents SDK concepts | TypeScript applications and web/service integration | Verify parity with the Python SDK for the feature you need |
| [openai/swarm](https://github.com/openai/swarm) | Minimal routines and handoffs | Studying a historically influential, small reference design | Educational and superseded for new OpenAI production work |
| [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | Multi-provider agents and durable graph workflows; Python, .NET, Go | Enterprise workflows, multiple languages, Azure/Microsoft integration | Newer successor platform; validate feature maturity |
| [microsoft/autogen](https://github.com/microsoft/autogen) | Conversable/group agents and event-driven runtime | Reproducing AutoGen-era research and existing systems | Maintenance mode; consult the [migration guide](https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-autogen/) for new work |
| [google/adk-python](https://github.com/google/adk-python) | Hierarchical and workflow agents, delegation, callbacks, evaluation | Google/Gemini-aligned agent development or ADK interoperability | Recheck current major version and provider assumptions |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | Durable state machines/graphs with explicit control and checkpointing | Custom, long-running workflows where state and human review matter | Requires architecture work; supervisor helpers are not proof of multi-agent value |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | Role-based crews plus event-driven flows | Rapid role-oriented automation | Benchmark independently; examples often optimize usability rather than fair scientific comparison |
| [agentscope-ai/agentscope](https://github.com/agentscope-ai/agentscope) | Message-driven multi-agent framework, observability, deployment | Research-to-application projects and simulations | Verify the release family because interfaces have changed materially |
| [agentscope-ai/AgentTeams](https://github.com/agentscope-ai/AgentTeams) | Manager-worker teams and auditable shared workspaces | Studying team coordination for software/research tasks | Newer project; treat demonstrations separately from controlled results |
| [a2aproject/a2a-python](https://github.com/a2aproject/a2a-python) | A2A protocol SDK | Communicating across independently hosted agents | Protocol SDK, not an orchestration runtime or planner |

## LLM multi-agent research implementations

| Work | Repository | What is released / reproduction note |
| --- | --- | --- |
| CAMEL | [camel-ai/camel](https://github.com/camel-ai/camel) | Broad framework grown beyond the original role-playing paper; pin the relevant example/version |
| AgentVerse | [OpenBMB/AgentVerse](https://github.com/OpenBMB/AgentVerse) | Task-solving and simulation framework; inspect supported models and environments |
| MetaGPT | [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT) | Software-company role workflow; paper reproduction and current product features may differ |
| ChatDev | [OpenBMB/ChatDev](https://github.com/OpenBMB/ChatDev) | Chat-chain software development system and examples |
| AutoGen / Magentic-One | [microsoft/autogen](https://github.com/microsoft/autogen) | Research implementations live in a repository now in maintenance mode |
| Multi-agent debate | [composable-models/llm_multiagent_debate](https://github.com/composable-models/llm_multiagent_debate) | Author code for the 2023 debate work; check model/API assumptions |
| ReConcile | [dinobby/ReConcile](https://github.com/dinobby/ReConcile) | Author repository for confidence-weighted round-table discussion |
| DyLAN | [SALT-NLP/DyLAN](https://github.com/SALT-NLP/DyLAN) | Author implementation of dynamic agent-team optimization |
| GPTSwarm | [metauto-ai/GPTSwarm](https://github.com/metauto-ai/GPTSwarm) | Graph-based agent construction and optimization |
| Mixture-of-Agents | [togethercomputer/MoA](https://github.com/togethercomputer/MoA) | Layered proposer/aggregator inference; count it as an ensemble architecture unless interaction is present |
| AgentPrune | [yanweiyue/AgentPrune](https://github.com/yanweiyue/AgentPrune) | Communication-graph pruning for LLM teams |
| AFlow | [FoundationAgents/AFlow](https://github.com/FoundationAgents/AFlow) | Automated search over agentic workflows |
| MALT | [paper project repository](https://github.com/chansmi/MALT-Improving-Reasoning-with-Multi-Agent-LLM-Training) | Project website assets; no full official training implementation was established at the cutoff, so do not mark it fully reproducible |
| MultiAgentBench / MARBLE | [MultiagentBench/MARBLE](https://github.com/MultiagentBench/MARBLE) | Coordination benchmark and baseline systems |
| MAST / MASFT | [multi-agent-systems-failure-taxonomy/MASFT](https://github.com/multi-agent-systems-failure-taxonomy/MASFT) | Failure taxonomy data/tooling for annotation and analysis |
| MASLab | [MASWorks/MASLab](https://github.com/MASWorks/MASLab) | Unified harness covering many methods; useful for comparisons, but verify reproduction fidelity |

## Social and embodied multi-agent code

| Area | Repository | Fit and caveat |
| --- | --- | --- |
| Generative societies | [google-deepmind/concordia](https://github.com/google-deepmind/concordia) | Configurable social simulation; fidelity requires domain validation |
| Social benchmark | [sotopia-lab/sotopia](https://github.com/sotopia-lab/sotopia) | Social interaction environments and evaluation |
| Large-scale social simulation | [camel-ai/oasis](https://github.com/camel-ai/oasis) | Platform-scale simulations; audit assumptions and synthetic-population validity |
| Agent society | [tsinghua-fib-lab/AgentSociety](https://github.com/tsinghua-fib-lab/AgentSociety) | Large-scale social agents; compute and model costs can dominate |
| Open-world social agents | [altera-al/project-sid](https://github.com/altera-al/project-sid) | Official paper/project materials for civilization-scale Minecraft simulations; verify what executable components are released |
| Embodied collaboration | [UMass-Embodied-AGI/CoELA](https://github.com/UMass-Embodied-AGI/CoELA) | Author source for C-WAH and TDW-MAT cooperative embodied tasks |
| Multi-robot collaboration | [MandiZhao/robot-collab](https://github.com/MandiZhao/robot-collab) | Author RoCo/RoCoBench code; environment setup is specialized |
| Minecraft teams | [cnsdqd-dyb/VillagerAgent](https://github.com/cnsdqd-dyb/VillagerAgent) | Author implementation for multi-agent Minecraft tasks |

## MARL environments and algorithms

| Repository | Role | Caution |
| --- | --- | --- |
| [Farama-Foundation/PettingZoo](https://github.com/Farama-Foundation/PettingZoo) | Standard API and diverse multi-agent environments | Environment API, not an algorithm suite |
| [oxwhirl/pymarl](https://github.com/oxwhirl/pymarl) | Canonical QMIX and cooperative MARL baselines | Older dependencies; use for historical fidelity |
| [oxwhirl/pymarl2](https://github.com/hijkzzz/pymarl2) | Stronger PyMARL-style implementations | Third-party extension; verify exact baseline settings |
| [uoe-agents/epymarl](https://github.com/uoe-agents/epymarl) | Extended on-policy/off-policy cooperative MARL baselines | Confirm environment/version compatibility |
| [oxwhirl/smacv2](https://github.com/oxwhirl/smacv2) | Improved StarCraft Multi-Agent Challenge | Requires StarCraft II assets and careful map/version control |
| [Replicable-MARL/MARLlib](https://github.com/Replicable-MARL/MARLlib) | Unified MARL algorithms and environments | Large dependency surface; ensure reported configs match |
| [google-deepmind/meltingpot](https://github.com/google-deepmind/meltingpot) | Social dilemmas and generalization tests | Benchmark ecology differs from task-solving LLM teams |
| [openai/maddpg](https://github.com/openai/maddpg) | Historical MADDPG implementation | Archived-era research code; dependencies may require restoration |

## Selection recipes

- For a fair comparison across LLM multi-agent methods, begin with **MASLab**, then cross-check decisive results against each official repository.
- For an OpenAI-native application, start with **Agents SDK**; use agents-as-tools if one manager owns the answer, and handoffs if a specialist owns the next interaction.
- For a multi-language or Microsoft/Azure enterprise stack, evaluate **Microsoft Agent Framework**, not AutoGen by default.
- For Google/Gemini-oriented development, use **ADK** and add **A2A** only when independently hosted agents need interoperability.
- For custom durable control, checkpointing, and human approval, use **LangGraph**.
- For role-based business automation with an accessible abstraction, compare **CrewAI** with a deterministic workflow baseline.
- For social simulation, choose **Concordia**, **SOTOPIA**, **OASIS**, or **AgentSociety** based on scale and validation needs.
- For MARL research, combine **PettingZoo** or a domain benchmark with **EPyMARL/PyMARL/SMACv2** and report exact environment versions.

## Minimum reproduction record

Save the paper identifier, repository URL, commit, license, environment lockfile, model identifiers, prompts, datasets and hashes, tool versions, topology, message schema, agent/round limits, random seeds, token/call/cost budgets, raw traces, evaluator, and all failures. A result without the single-agent and budget-matched sampling baselines cannot establish a coordination benefit.

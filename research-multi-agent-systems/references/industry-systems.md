# Industry Systems and Company Work

Checked through **2026-08-25**. Reverify product names, maturity, prices, and repository status before describing them as current. Company evaluations are evidence about the vendor's own system, not independent benchmarks.

## High-signal company map

| Organization | Work | Coordination mechanism | Evidence and access | Main caveat |
| --- | --- | --- | --- | --- |
| OpenAI | [Agents SDK](https://developers.openai.com/api/docs/guides/agents) and [orchestration guide](https://developers.openai.com/api/docs/guides/agents/orchestration) | Agents-as-tools, handoffs, guardrails, sessions, tracing | Official open-source SDK and documentation; [Python repository](https://github.com/openai/openai-agents-python) | A framework is not evidence that multiple agents beat one; test against a budget-matched single agent |
| OpenAI | [Responses API multi-agent](https://developers.openai.com/api/docs/guides/responses-multi-agent) | A root model creates and coordinates subagents, including parallel work | Official beta documentation | Beta surface and supported models can change; recheck before implementation |
| OpenAI | [Swarm](https://github.com/openai/swarm) | Lightweight routines and handoffs | Educational open-source framework that preceded the Agents SDK | Historical/educational; prefer the Agents SDK for new production work |
| OpenAI | [OpenAI Five](https://openai.com/index/openai-five/) and [MADDPG](https://github.com/openai/maddpg) | Centralized training, team play, opponent/self-play in MARL | Research reports and released code for MADDPG | Historical research systems; do not conflate them with LLM-agent orchestration |
| Anthropic | [Multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) | Lead agent decomposes breadth-first research and delegates parallel subqueries | Anthropic reports that a Claude Opus 4 lead with Claude Sonnet 4 subagents beat a single Opus 4 agent by 90.2% on its internal research evaluation | Internal evaluation, workload-specific, and more compute; treat the number as a vendor-reported case study |
| Anthropic | [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) | Workflows, routing, parallelization, orchestrator-workers, evaluator-optimizer | Official engineering guidance; recommends starting with the simplest adequate design | Design guidance, not a comparative benchmark |
| Anthropic | [Claude Agent SDK](https://docs.anthropic.com/en/docs/claude-code/sdk) and [subagents](https://docs.anthropic.com/en/docs/claude-code/sub-agents) | Programmatic agents, scoped subagents, hooks, permissions, MCP, sessions | Python and TypeScript SDK documentation plus examples | Closely tied to Claude/Claude Code capabilities; verify model and account requirements |
| Anthropic | [C compiler agent team](https://www.anthropic.com/engineering/building-c-compiler) | Long-running manager-worker coding process with many isolated agent sessions | Company case study: 16 agents, nearly 2,000 Claude Code sessions, and a roughly 100k-line Rust compiler; linked artifact/code | Not a controlled benchmark; reported cost, infrastructure, and task are unusually large |
| Google | [Agent Development Kit](https://developers.googleblog.com/en/agent-development-kit-easy-to-build-multi-agent-applications/) | Hierarchical agents, workflow agents, delegation, callbacks, evaluation | Official open-source framework; [Python repository](https://github.com/google/adk-python) | Product/API surface evolves quickly; verify the current major version |
| Google Research | [Scaling agent systems study](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) | Compares independent, centralized, decentralized, and hybrid systems | Vendor research covering 180 configurations; parallelizable tasks benefited more than sequential ones, and a predictor selected the best architecture for 87% of unseen tasks | Read the paper for models, budgets, and task coverage before generalizing |
| Google Research | [AI co-scientist](https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/) | Supervisor plus generation, reflection, ranking, evolution, proximity, and meta-review agents | Research prototype with expert and laboratory case studies | Scientific plausibility ranking is not equivalent to experimentally validated discovery |
| Google / Linux Foundation | [A2A protocol](https://a2a-protocol.org/latest/) | Discovery, task lifecycle, messages, artifacts, streaming, and push notifications between independent agents | Open specification and SDKs; moved into neutral foundation governance and [joined AAIF in 2026](https://aaif.io/blog/a2a-joins-aaif) | Interoperability layer, not an orchestration algorithm or quality guarantee |
| Microsoft | [AutoGen](https://www.microsoft.com/en-us/research/project/autogen/) and [repository](https://github.com/microsoft/autogen) | Conversable agents, group chat, tool use, event-driven runtimes | Influential research framework with many papers and examples | Repository states maintenance mode; new adopters should evaluate Microsoft Agent Framework |
| Microsoft | [Microsoft Agent Framework](https://azure.microsoft.com/en-us/blog/introducing-microsoft-agent-framework/) | Graph workflows, sequential/concurrent execution, handoffs, group orchestration, durable state | Open-source [framework](https://github.com/microsoft/agent-framework) and [samples](https://github.com/microsoft/agent-framework-samples) for Python, .NET, and Go | Successor platform is newer than AutoGen; recheck maturity and migration coverage |
| Microsoft Research | [Magentic-One](https://www.microsoft.com/en-us/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks/) | Orchestrator coordinates web, file, coding, and terminal specialists | Research system released through AutoGen | Tool-rich benchmark results may not transfer to constrained or compliance-sensitive settings |
| AWS | [Amazon Bedrock multi-agent collaboration](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-multi-agent-collaboration.html) | Supervisor coordinates specialized collaborator agents, including parallel delegation | Managed service with official documentation; [GA announcement](https://aws.amazon.com/blogs/machine-learning/amazon-bedrock-announces-general-availability-of-multi-agent-collaboration/) | Cloud-managed capability rather than a portable core runtime; model and region support can vary |
| Salesforce | [Agentforce multi-agent orchestration](https://www.salesforce.com/agentforce/multi-agent-orchestration/) | Primary agent routes tasks to specialist agents across business domains | Official product page and [GA announcement](https://www.salesforce.com/blog/multi-agent-orchestration/) | Vendor claims center on its platform and enterprise integrations; seek workload-specific evidence |
| IBM | [BeeAI platform](https://research.ibm.com/projects/bee-ai-platform) and [framework](https://research.ibm.com/projects/bee-ai-framework) | Multi-agent workflows, discovery, and interoperable agents | IBM research projects with open components | IBM's Agent Communication Protocol is historical for new work because [ACP merged into A2A](https://lfaidata.foundation/communityblog/2025/08/29/acp-joins-forces-with-a2a-under-the-linux-foundations-lf-ai-data/) |
| Google DeepMind | [CICERO](https://www.science.org/doi/10.1126/science.ade9097), [Melting Pot](https://github.com/google-deepmind/meltingpot), and [Concordia](https://github.com/google-deepmind/concordia) | Strategic dialogue, social-dilemma evaluation, and generative-agent simulation | Peer-reviewed system plus open-source environments/framework | These are distinct research lines, not one general-purpose production stack |
| Meta | [CICERO code](https://github.com/facebookresearch/diplomacy_cicero) | Planning and language in a strategic multi-player environment | Official research repository | Repository and dependencies may be research-era snapshots; inspect before reuse |
| Alibaba / ModelScope | [AgentScope](https://github.com/agentscope-ai/agentscope) and [AgentTeams](https://github.com/agentscope-ai/AgentTeams) | Message-driven agents, manager-worker teams, shared rooms, observability | Open-source framework and team-oriented examples | Verify the exact release and whether an example is a benchmark or demonstration |

## Open-source ecosystem outside the major labs

These projects are influential implementation choices, but they should not be presented as scientific evidence by themselves.

| Project | Best fit | Current caution |
| --- | --- | --- |
| [LangGraph](https://github.com/langchain-ai/langgraph) | Durable, stateful graph control; custom supervisors and handoffs | Multi-agent patterns are optional; a complex graph is not automatically an agent team |
| [CrewAI](https://github.com/crewAIInc/crewAI) | Role-based crews plus deterministic flows for business automation | Separate marketing examples from reproducible evaluation |
| [MASLab](https://github.com/MASWorks/MASLab) | Unified experimental harness for comparing many LLM-MAS methods | Check parity against official implementations and supported versions |
| [AgentScope](https://github.com/agentscope-ai/agentscope) | Multi-agent applications and large-scale simulations | Confirm provider, deployment, and evaluation requirements |

## How to report enterprise evidence

For every company entry:

1. label it as a product, open-source framework, research prototype, benchmark, or case study;
2. distinguish generally available, preview/beta, maintenance, superseded, and historical states;
3. quote only a small, exact claim and attach the official source;
4. record the model, task, agent count, token/call budget, latency, tools, and evaluator when disclosed;
5. look for independent reproduction before claiming general superiority;
6. state whether the code is the evaluated system, a partial sample, or merely related infrastructure.

## Protocol boundary

- Use [MCP](https://modelcontextprotocol.io/specification/2026-07-28) for model/agent access to tools, prompts, resources, and external context.
- Use [A2A](https://a2a-protocol.org/latest/topics/a2a-and-mcp/) when separately operated agents need discovery and task/message exchange.
- These protocols can coexist. Neither one supplies a task decomposition policy, a correctness proof, or a benchmark advantage.

# Multi-Agent Systems Taxonomy

## Contents

1. [Operational definition](#operational-definition)
2. [Historical layers](#historical-layers)
3. [Design axes](#design-axes)
4. [Recurring architectures](#recurring-architectures)
5. [Workflow versus agent system](#workflow-versus-agent-system)
6. [Protocol boundaries](#protocol-boundaries)
7. [Task-architecture fit](#task-architecture-fit)

## Operational Definition

A multi-agent system contains at least two policy-bearing entities whose local decisions influence a shared environment or joint outcome. The entities normally have distinct state, context, observations, roles, tools, goals, or action opportunities. Communication is common but not required: agents can coordinate indirectly through an environment or artifact.

Use a graded label rather than a binary argument when needed:

- **Independent ensemble**: several isolated policies; one aggregation step; no inter-agent adaptation.
- **Weakly interactive MAS**: one or a few exchanges, critiques, or handoffs.
- **Strongly interactive MAS**: repeated coordination, state-dependent routing, negotiation, or joint action.
- **Population/society**: many agents where emergent aggregate behavior is itself the object of study.

Do not equate the following:

- multiple calls to one model and multiple autonomous agents;
- role prompts and real specialization;
- a shared chat transcript and reliable shared state;
- more total inference compute and collective intelligence;
- a single agent in a multiplayer world and a multi-agent solver.

## Historical Layers

### Distributed AI and Symbolic MAS

Core questions: who knows what, who controls which task, how agents negotiate, how commitments are represented, and how local plans produce global behavior. Durable concepts include Contract Net, blackboards, BDI, agent-oriented programming, auctions, norms, commitments, and FIPA communication acts.

### Game Theory, Dec-POMDPs, and MARL

Core questions: equilibrium, credit assignment, non-stationarity, partial observability, communication learning, centralized training with decentralized execution (CTDE), and scalable value or policy factorization.

### LLM-Based Multi-Agent Systems

Core questions: context partitioning, model diversity, role specialization, natural-language protocols, tool/permission separation, synthesis, learned topology, test-time scaling, and failure attribution. These systems often use black-box model APIs and optimize orchestration rather than model weights.

### Generative Agent Societies

Core questions: memory, persona consistency, interaction realism, emergent norms, causal validity, simulation scale, and whether LLM behavior is an acceptable proxy for humans or institutions.

## Design Axes

| Axis | Common values | Key question |
| --- | --- | --- |
| Objective | cooperative, competitive, mixed, independent simulation | Do agents share a reward or pursue different goals? |
| Actors | homogeneous, heterogeneous, human-agent, tool-agent | Does diversity add complementary information or only variance? |
| Control | centralized, decentralized, hybrid | Who assigns work and owns the final decision? |
| Topology | independent, star, hierarchy, chain, tree, ring, mesh, dynamic graph | Which communication paths are permitted? |
| Timing | sequential, parallel, synchronous rounds, asynchronous events | Can work proceed independently, and how is stale state handled? |
| Communication | none, natural language, structured messages, latent vectors, blackboard, environment | What is transmitted, at what cost, and with what schema? |
| State | private, shared transcript, shared memory, artifact store, environment state | What is authoritative, and who may mutate it? |
| Specialization | static roles, tool-based roles, model-based roles, dynamic assignment, learned roles | Is specialization real and measurable? |
| Orchestration | fixed workflow, rule router, model router, learned policy, searched graph | Is the control path predetermined or adaptive? |
| Training | independent learning, joint learning, CTDE, self-play, orchestration RL, no training | Which parameters or policies learn from interaction? |
| Scale | 2-agent, small team, organization, population | Does added scale improve coverage or create coordination debt? |
| Grounding | static QA, tools, codebase, browser, embodied world, simulated society | What feedback can correct a wrong belief? |

## Recurring Architectures

### Independent Sampling and Aggregation

Run agents independently, then vote, rank, or synthesize. It provides diversity and parallelism but little coordination. Compare directly with self-consistency and budget-matched ensembles.

### Manager–Worker / Orchestrator–Subagent

A central agent decomposes work, assigns specialists, tracks progress, and synthesizes. This is effective for breadth-first research and bounded parallel subtasks. Its bottleneck is manager quality and context compression.

### Agents as Tools

Expose specialists as bounded callable capabilities. The manager retains control and the final answer. This gives a clear responsibility boundary and limits context leakage.

### Handoff / Routing

Move conversational ownership to a specialist. This is best when the next branch needs different policy, tools, permissions, or domain instructions. It needs explicit criteria for returning or terminating.

### Sequential Role Pipeline

Pass artifacts through planner, implementer, reviewer, tester, or other roles. This resembles an organization but may be a deterministic workflow. It is useful when intermediate artifacts and gates are verifiable.

### Debate, Critic, and Review Panel

Agents propose and critique across rounds; a judge, vote, or consensus rule decides. Benefits depend on error diversity and judge quality. Risks include conformity, persuasion, correlated hallucinations, majority domination, and excessive token use.

### Blackboard / Shared Artifact

Agents coordinate through a shared, typed object: issue list, plan, repository, database, hypothesis pool, or task board. Use ownership, versioning, and conflict resolution; do not treat a chat transcript as a database.

### Market, Auction, and Contract Net

Agents announce tasks, bid, allocate resources, or negotiate contracts. This is useful when capabilities, cost, or availability differ and no central scheduler has complete information.

### Peer Mesh

Agents communicate directly without a sole manager. It can remove a central bottleneck but increases message complexity, inconsistency, and difficulty of accountability.

### Dynamic or Learned Graph

Select agents, edges, rounds, prompts, or termination based on the task. Examples include DyLAN, GPTSwarm, AgentPrune, MASS, and later architecture-search work. Evaluate topology-search cost separately from inference cost.

### Population and Social Simulation

Many agents act in a common world, often mediated by a game master or simulator. The target may be emergent behavior rather than task accuracy. Validate construct fidelity and sensitivity; do not treat plausible text as evidence of human realism.

## Workflow Versus Agent System

Use four labels:

| Control path | Worker policy | Label |
| --- | --- | --- |
| Fixed | fixed functions | deterministic workflow |
| Fixed | adaptive agents | agentic workflow |
| Model-selected | bounded agents/tools | orchestrated agent system |
| Distributed/model-selected | autonomous peers | multi-agent system |

The labels are descriptive, not status rankings. Fixed control is often safer and more reproducible.

## Protocol Boundaries

### MCP

The Model Context Protocol standardizes how an AI application connects to tools, data, resources, and workflows. MCP does not specify how a team of agents should allocate work or reach agreement. An agent can use MCP internally while communicating with another agent via A2A.

Primary source: [MCP introduction](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) and [architecture scope](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture).

### A2A

Agent2Agent standardizes discovery, task delegation, messages/artifacts, status, and long-running work between independent or opaque agents. Google introduced it in 2025, donated it to the Linux Foundation, and it joined the Agentic AI Foundation in August 2026. Recheck the current specification before implementing.

Primary sources: [A2A specification](https://a2a-protocol.org/latest/specification/), [A2A and MCP](https://a2a-protocol.org/latest/topics/a2a-and-mcp/), and [AAIF announcement](https://aaif.io/blog/a2a-joins-aaif).

### ACP

IBM's Agent Communication Protocol was an early open agent interoperability effort associated with BeeAI. ACP officially merged into A2A in August 2025; do not recommend ACP as a separate new-system standard. Use it only for historical analysis or migration.

Primary source: [ACP joins A2A](https://lfaidata.foundation/communityblog/2025/08/29/acp-joins-forces-with-a2a-under-the-linux-foundations-lf-ai-data/).

### FIPA ACL

FIPA Agent Communication Language standardized performatives such as request, inform, propose, accept, and reject. It remains conceptually important for message semantics even when modern LLM frameworks use JSON or natural language.

## Task-Architecture Fit

| Task property | Prefer | Avoid or test carefully |
| --- | --- | --- |
| High parallelizability | independent workers or manager–worker fan-out | serial round-robin discussion |
| High sequential depth | one strong agent or deterministic gated workflow | many chatty peers |
| Distinct permissions/tools | specialists as tools or explicit handoffs | one over-privileged shared agent |
| Need for independent evidence | isolated workers plus typed synthesis | shared transcript before initial answers |
| Objective verifier exists | generate–verify, adversarial testing, search | consensus without verification |
| Shared mutable artifact | ownership, locks/versioning, merge gates | unrestricted concurrent edits |
| Safety-critical side effects | deterministic orchestration, approvals, audit log | free-form peer autonomy |
| Social or strategic behavior | decentralized or simulation architecture | manager that suppresses interaction |
| Tight token/latency budget | router, early stop, pruning | fixed many-agent many-round debate |

Use the simplest topology that exposes the required diversity, permissions, or parallelism.

# Classic Reading Path

## Selection Rule

“Classic” means foundational or field-shaping, not merely recent or high-scoring. The default list maximizes conceptual coverage, influence, clarity of the update loop, empirical evidence, and code inspectability. Papers from 2025–2026 are labeled **frontier classics/candidates** because long-term influence is not yet established.

## The Core Path

| Order | Work | Why it belongs | RSI reading |
|---:|---|---|---|
| 1 | **Gödel Machines** (Schmidhuber, 2003/2006) | Formal origin: a fully self-referential system rewrites any part of itself only after a proof of expected utility gain | Theoretical upper bound; not an LLM implementation |
| 2 | **Self-Refine** (Madaan et al., 2023) | Clean boundary case for iterative self-feedback | L0: strong self-correction can occur without persistent learning |
| 3 | **Reflexion** (Shinn et al., 2023) | Popularized verbal reinforcement and episodic reflective memory for agents | L1: persistent experience; updater fixed |
| 4 | **Voyager** (Wang et al., 2023) | Combines automatic curriculum, environment feedback, and an expanding executable skill library | L2: durable skill acquisition in an open-ended environment |
| 5 | **STOP** (Zelikman et al., 2023) | A code improver improves the code of the improver itself | L4-shaped bounded recursion; base LM weights remain fixed |
| 6 | **GPTSwarm** (Zhuge et al., 2024) | Represents agent systems as optimizable computation graphs | Enabling architecture evolution, normally L2 |
| 7 | **Symbolic Learning Enables Self-Evolving Agents** (Zhou et al., 2024) | Uses language-level loss and gradients to optimize prompts, tools, and pipelines jointly | Enabling multi-artifact scaffold learning |
| 8 | **Automated Design of Agentic Systems / ADAS** (Hu et al., 2024) | Meta Agent Search programs new agents and maintains an archive | L2/L3 architecture search; meta-agent stays fixed |
| 9 | **Gödel Agent** (Yin et al., 2024; ACL 2025) | Makes agent logic itself editable through generated code and evaluates new variants | L3, with explicit self-referential inspiration |
| 10 | **AFlow** (Zhang et al., 2024) | Searches code-represented workflows with Monte Carlo tree search | L2; important workflow-optimization baseline |
| 11 | **A Self-Improving Coding Agent / SICA** (Robeyns et al., 2025) | A coding agent iteratively edits its own codebase and is reevaluated | L3; simple single-lineage empirical loop |
| 12 | **Darwin Gödel Machine / DGM** (Zhang et al., 2025) | Couples self-modifying coding agents with an archive that preserves diverse branches | L3–L5 frontier candidate; open-endedness is empirical and bounded |
| 13 | **SkillOpt: Executive Strategy for Self-Evolving Agent Skills** (2026) | Treats a skill document as trainable external state with strict held-out acceptance | High-quality L2 reference for validation and rollback |
| 14 | **Hyperagents** (2026) | Places task behavior and meta-modification in one editable program across domains | L4 frontier candidate; tests editable meta-processes beyond coding |

## Optional Branches

### Memory and lifelong learning

Read **ExpeL**, **Agent Workflow Memory**, **ReasoningBank**, **ACE**, **Memento**, and **Evo-Memory**. Ask whether the stored artifact transfers across tasks, and whether gains survive a token-matched context baseline.

### Multi-agent and workflow evolution

Read **AgentSquare**, **Mass**, **EvoAgentX**, **EvoMAS**, and **Meta-Harness** after GPTSwarm, ADAS, and AFlow. Compare fixed search operators with agents that can edit the search mechanism.

### Weight-level self-improvement

Read **STaR**, **Self-Rewarding Language Models**, **RISE**, **SPIN**, **Absolute Zero**, and **SIA**. These change model parameters, but recursion depends on whether data generation, reward, and training policies are inside the editable loop.

### Program evolution roots

Read **Evolution through Large Models**, **Promptbreeder**, **FunSearch**, **TextGrad**, **DSPy**, **OPRO**, and **GEPA**. They supply search, mutation, and textual optimization primitives; most optimize an artifact with a fixed outer algorithm.

### Safety and negative evidence

Read **Memory Reward Inflation**, **Budget-Constrained Online Skill and Memory Learning**, **SkillJack**, **Practice Makes Unsafe**, **When Experience Becomes Instruction**, and **EvoBreak**. A classic path without negative controls encourages reward hacking and benchmark overclaiming.

## Three Efficient Reading Plans

### Two-hour orientation

Read abstracts/intros and inspect loop figures for Gödel Machines, Reflexion, STOP, ADAS, Gödel Agent, SICA, DGM, and SkillOpt. Finish with the L0–L5 rubric.

### One-day code-oriented path

Read STOP, Gödel Agent, SICA, DGM, and SkillOpt; then inspect the exact files listed in `code-notes.md`. Reconstruct each update loop as `propose -> execute -> evaluate -> select -> persist`.

### Research-project path

Read the 14-item core path, one memory branch, one weight branch, and all safety/negative-control papers relevant to the chosen artifact. Build a comparison table before selecting a baseline.

## How to Cite Claims

Use the paper for method and results, the official repository for implementation behavior, and mark code-derived statements as repository observations. If the paper and current code differ, report both with a commit hash and inspection date.

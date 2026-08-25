# Code Audit Notes

These notes identify the implementation seam to inspect first. Repository heads can change; pin a commit and recheck before reproducing results.

## High-Value Repositories

| System | Mutable artifact | Loop and files to inspect | Selection/persistence | Reproduction and risk |
|---|---|---|---|---|
| [STOP](https://github.com/microsoft/stop) | Python improver program, including an improver applied to itself | `run_improver.py`, `eval_improver.py`; trace `run_improver_main`, `improve_algorithm`, utility evaluation, and exception handling | Iterative best/current improver selected by utility; failed candidates revert | Generated Python is executed. Use an isolated container with no secrets or network by default |
| [Gödel Agent](https://github.com/Arvid-pku/Godel_Agent) | Agent functions/methods | `src/agent_module.py`; `action_adjust_logic` compiles/executes generated code and can replace methods; task evaluator retains improved logic | Accuracy-gated logic updates across tasks | Dynamic `exec` and subprocess behavior make host execution high risk |
| [SICA](https://github.com/MaximeRobeyns/self_improving_coding_agent) | Coding-agent codebase | Follow the outer loop: evaluate current agent, archive, let the agent edit itself, reevaluate | Primarily a sequential lineage with archived versions | Docker is required; record benchmark subset and model configuration |
| [DGM](https://github.com/jennyzzt/dgm) | Coding-agent implementation | `DGM_outer.py` chooses parents and updates a growing archive; `self_improve_step.py` constructs a container, applies parent patches, asks the agent to edit itself, and benchmarks descendants | Branching archive; configurations can retain all children or only better ones | Repository explicitly warns about untrusted model-generated code; Docker isolation is essential |
| [SkillOpt](https://github.com/microsoft/skillopt) | Natural-language skill document | Inspect `skillopt/`, optimizer configuration, environment adapters, rejected-candidate buffer, and deployment of `best_skill.md` | Bounded edits; strict held-out improvement gate; rollback and best-so-far persistence | Lower code-execution risk when skills are text, but benchmark/judge leakage remains possible |
| [ADAS](https://github.com/ShengranHu/ADAS) | Programmed agent architecture | Locate Meta Agent Search, generated `forward` functions, evaluation, and archive insertion | New agents enter a growing archive after task evaluation | The meta-agent and evaluator are fixed, so classify as architecture search rather than full RSI |
| [GPTSwarm](https://github.com/metauto-ai/GPTSwarm) | Prompts and graph edges/topology | Inspect graph construction, node/edge parameters, optimizer, and evaluation scripts | Optimized graph is persisted; outer optimizer normally fixed | Reproduction depends on model/API versions and token budget |
| [AFlow](https://github.com/FoundationAgents/AFlow) | Code-represented workflow | Inspect MCTS nodes, mutation/proposal operators, workflow execution, scoring, and best-flow export | Tree search retains evaluated workflows | Control for extra samples consumed by search |
| [AgentSquare](https://github.com/tsinghua-fib-lab/AgentSquare) | Planning, reasoning, tool, and memory modules | Inspect module registry, recombination/evolution loop, evaluator, and selected system assembly | Modular archive and evolutionary selection | Verify benchmark split boundaries and module provenance |
| [Voyager](https://github.com/MineDojo/Voyager) | Executable Minecraft skill library and curriculum | Inspect curriculum, action code generation, environment feedback, skill retrieval, and skill admission | Successful reusable skills persist in a growing library | Requires Minecraft/Node/Python stack; generated actions still need containment |
| [Reflexion](https://github.com/noahshinn/reflexion) | Verbal episodic memory | Trace feedback, reflection generation, memory insertion, and memory reuse on later attempts | Reflections persist within the configured task loop | A reference L1 system; do not describe it as updater self-modification |
| [ExpeL](https://github.com/LeapLabTHU/ExpeL) | Cross-task insight/experience store | Trace training-task trajectories, insight extraction, retrieval, and test-time injection | Distilled insights persist across tasks | Audit train/test contamination and context-length controls |
| [Live-SWE-agent](https://github.com/OpenAutoCoder/live-swe-agent) | Runtime agent scaffold | Inspect how the scaffold is generated or modified during problem solving and how it is executed | Per-instance/runtime evolution; persistence semantics require careful reading | High generated-code risk; compare with a token-matched static scaffold |
| [HGM](https://github.com/metauto-ai/HGM) | Coding-agent implementation and search process | Compare the inherited DGM loop with Huxley-Gödel modifications, parent choice, and validation | Archive-based self-improvement | Treat headline benchmark scores as unreproduced until commit/model/data are pinned |

## What the Code Reveals That the Abstract May Not

### Editable boundary

Map every file or object the agent may write. If the proposer cannot edit its own prompt, search policy, evaluator, or tool permissions, the loop is less recursive than the phrase “self-improving” suggests.

### External frozen machinery

List all components outside the editable boundary: base model, benchmark harness, judge, unit tests, Docker image, parent sampler, mutation template, and human review. A system can be useful while depending heavily on fixed external machinery.

### Acceptance semantics

Distinguish current-vs-candidate, best-so-far, strict held-out improvement, Pareto selection, and archive admission. Check what happens on timeout, exception, flaky tests, ties, and score regressions.

### Actual persistence

Find the serialized artifact, commit, database row, or skill file that later tasks load. A value held in a Python variable for one run is weaker evidence than a versioned artifact with provenance.

### Resource accounting

Record proposal calls, evaluation calls, retries, parallel branches, wall time, GPU/CPU use, and total tokens. Compare against equal-budget random search and a larger static inference budget.

## Static Audit Procedure

1. Record repository URL, commit hash, license, and inspection date.
2. Search for `exec`, `eval`, `subprocess`, Docker, shell, network, filesystem writes, benchmark names, and score comparisons.
3. Draw the concrete loop from entry point to persisted artifact.
4. Identify which model calls propose, critique, judge, or summarize.
5. Verify split construction and whether public tests leak into proposal context.
6. Inspect rollback, exception, timeout, and archive logic.
7. Compare implementation defaults with paper settings.
8. Only then decide whether execution is necessary.

Useful search command:

```bash
rg -n "exec\(|eval\(|subprocess|docker|score|reward|archive|rollback|best_|test" .
```

## Reproduction Record

Save:

- commit hash and diff from upstream;
- environment lockfile/container digest;
- exact model identifiers and dates;
- prompts/configs and seeds;
- dataset revision and split hashes;
- full update lineage;
- accepted and rejected patches;
- judge outputs, costs, timeouts, and failures;
- final untouched-test results.

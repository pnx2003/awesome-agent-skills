# Research, Scientific, Memory, and Multi-Agent Benchmarks

Last source verification: **2026-08-25**. Research benchmarks often require expensive judges, GPUs, or live evidence; archive all artifacts allowed by the license.

## Contents

- [Machine learning and scientific agents](#machine-learning-and-scientific-agents)
- [Deep-research agents](#deep-research-agents)
- [Memory and long horizon](#memory-and-long-horizon)
- [Multi-agent systems](#multi-agent-systems)

## Machine learning and scientific agents

### MLAgentBench

- **Maturity/type:** Canonical compact ML-agent benchmark; ICML 2024.
- **Measures:** Reading an ML task, editing code, running experiments, interpreting results, and improving performance iteratively.
- **Task/environment:** 13 end-to-end machine-learning tasks with code and data in executable environments.
- **Metrics:** Task success and performance improvement relative to the provided baseline; track execution validity and experiment count.
- **Resources:** R3–R5 depending on task/model; code execution and sometimes GPUs.
- **Strengths:** Small, interpretable end-to-end test that exposes experiment-loop behavior.
- **Risks:** Only 13 tasks, substantial variance, possible contamination, and task-age effects. A few failures can swing the aggregate.
- **Best use:** Cheap pilot, agent-loop ablations, and qualitative trajectory analysis; not sufficient alone for broad research-agent claims.
- **Sources:** [paper](https://arxiv.org/abs/2310.03302), [code](https://github.com/snap-stanford/MLAgentBench).

### MLE-bench

- **Maturity/type:** Domain-standard ML-engineering benchmark; ICLR 2025.
- **Measures:** End-to-end competition work: data inspection, preprocessing, modeling, training, validation, and submission generation.
- **Task/environment:** 75 offline Kaggle competitions packaged with data and grading logic.
- **Metrics:** Competition-specific score mapped to human Kaggle bronze/silver/gold thresholds; report validity and resource use.
- **Resources:** R4–R5; Kaggle data access for setup, containers, long time budgets, and GPUs for many tasks.
- **Strengths:** Real tasks, diverse modalities, and human-performance anchors.
- **Risks:** Very expensive; competition solutions are publicly discussed; hardware and time budgets strongly determine outcomes; one submission score may hide invalid reasoning or leakage.
- **Best use:** Full ML-engineering agents with resource-matched comparisons and a temporal/leakage analysis.
- **Sources:** [paper](https://arxiv.org/abs/2410.07095), [code](https://github.com/openai/mle-bench).

### ScienceAgentBench

- **Maturity/type:** Domain-standard scientific workflow benchmark; ICLR 2025.
- **Measures:** Translating scientific research questions into data-processing and analysis code across multiple disciplines.
- **Task/environment:** 102 tasks drawn from 44 research papers in four scientific disciplines and reviewed by domain experts. Agents produce self-contained Python programs.
- **Metrics:** Program correctness/executability, output correctness, and cost-related measures in the official framework.
- **Resources:** R2–R4; datasets, Python execution, and model calls.
- **Strengths:** Expert-grounded tasks and executable artifacts support more objective evaluation than prose-only science QA.
- **Risks:** Focuses on coding/data analysis rather than full hypothesis generation or wet-lab work; source papers may be exposed in training data.
- **Best use:** Scientific data-analysis agents, code-generation reliability, and cost-aware evaluation.
- **Sources:** [paper](https://arxiv.org/abs/2410.05080), [code](https://github.com/OSU-NLP-Group/ScienceAgentBench).

### CORE-Bench

- **Maturity/type:** Domain-standard computational reproducibility benchmark; 2024–2025.
- **Measures:** Reproducing computational results from research papers using provided code and data.
- **Task/environment:** 270 tasks from 90 papers across computer science, social science, and medicine, with three difficulty levels and text/vision-language variants.
- **Metrics:** Executable output checks and task answers; report performance by difficulty and modality.
- **Resources:** R3–R5; containers, paper/code assets, and variable compute.
- **Strengths:** Broader disciplinary coverage than ML-only benchmarks and explicit reproducibility construct.
- **Risks:** Packaged artifacts simplify real replication; dependency rot and resource variance; output checks may not validate scientific reasoning.
- **Best use:** Reproduction agents and robustness to research-code environments.
- **Sources:** [paper](https://arxiv.org/abs/2409.11363), [project](https://crab.cs.princeton.edu/core-website/), [code](https://github.com/siegelz/core-bench).

### PaperBench

- **Maturity/type:** Frontier/domain-standard paper-replication benchmark; ICML 2025.
- **Measures:** Reproducing a research paper from its text: implementing methods, running experiments, and producing evidence matching the paper.
- **Task/environment:** 20 ICML 2024 Spotlight/Oral papers with 8,316 fine-grained rubric items co-developed with paper authors.
- **Metrics:** Rubric-based replication quality using an evaluated LLM judge, with artifact-level evidence.
- **Resources:** R5; long trajectories, many containers, substantial GPU compute, and judge calls.
- **Strengths:** High-fidelity, author-informed evaluation of long-horizon research execution.
- **Risks:** Small paper count, enormous cost, judge dependence, paper-specific infrastructure, and potential exposure. Exact reproduction is not the same as novel science.
- **Best use:** Frontier full research-agent evaluation when compute and artifact auditing are available.
- **Sources:** [official release](https://openai.com/index/paperbench/), [paper](https://arxiv.org/abs/2504.01848).

### MLR-Bench

- **Maturity/type:** Frontier open-ended ML research benchmark; NeurIPS 2025 Datasets and Benchmarks.
- **Measures:** Idea generation, proposal writing, experiment execution, result interpretation, and paper drafting.
- **Task/environment:** 201 research tasks derived from ML workshop topics across NeurIPS, ICLR, and ICML.
- **Metrics:** MLR-Judge rubric/LLM review across research stages, plus executable evidence where available.
- **Resources:** R4–R5; code execution, GPUs, and multiple judge calls.
- **Strengths:** Evaluates a broader research lifecycle and open-ended decision-making.
- **Risks:** LLM-judge validity, topic exposure, fabricated or invalid experiments, and difficulty separating scientific novelty from presentation quality.
- **Best use:** Research-process studies with mandatory artifact validation and blinded expert review.
- **Sources:** [paper](https://arxiv.org/abs/2505.19955), [code](https://github.com/chchenhui/mlrbench).

## Deep-research agents

### DeepResearch Bench (academic bilingual benchmark)

- **Maturity/type:** Frontier deep-research report benchmark; 2025.
- **Measures:** Research quality across factuality, completeness, reasoning, organization, and citation/evidence use.
- **Task/environment:** 100 PhD-level tasks spanning 22 fields, split evenly between Chinese and English in the published release.
- **Metrics:** Adaptive reference-based criteria and judge scoring; inspect dimension-level scores and human agreement.
- **Resources:** R2–R6 depending on fixed sources vs live web, plus judge calls.
- **Strengths:** Bilingual, multidisciplinary, and focused on full reports rather than short answers.
- **Risks:** Name collision with another “DeepResearchBench” project from FutureSearch; LLM-judge dependence; reference answers can become dated.
- **Best use:** Bilingual deep-research systems when the exact authors/repository are cited.
- **Sources:** [paper](https://arxiv.org/abs/2506.11763), [project](https://deepresearch-bench.github.io/), [code](https://github.com/Ayanami0730/deep_research_bench).

### ResearchRubrics

- **Maturity/type:** Frontier expert-rubric deep-research benchmark; ICLR 2026.
- **Measures:** Factual grounding, reasoning, completeness, clarity, and task-specific research quality.
- **Task/environment:** Diverse realistic prompts with more than 2,500 expert-written fine-grained rubric criteria, representing more than 2,800 hours of expert work.
- **Metrics:** Rubric-level expert/model grading; report per-dimension results and judge calibration.
- **Resources:** R2–R6 plus expensive judge or expert review.
- **Strengths:** Fine-grained domain-expert criteria make it useful for diagnosing report quality beyond final-answer accuracy.
- **Risks:** Rubric/judge dependence, open-ended output variance, and possible model optimization to known rubrics. Prompt/source access conditions may change.
- **Best use:** Deep-research report quality and evaluator studies; combine with an evidence-retrieval benchmark.
- **Sources:** [paper](https://arxiv.org/abs/2511.07685), [code](https://github.com/scaleapi/researchrubrics).

### LiveResearchBench

- **Maturity/type:** Frontier live deep-research benchmark; ICLR 2026.
- **Measures:** End-to-end user-centered research on evolving topics, including evidence gathering, synthesis, and report quality.
- **Task/environment:** 100 expert-curated dynamic tasks across seven domains and ten categories, constructed with roughly 1,500 hours of expert work.
- **Metrics:** DeepEval scores across six quality dimensions; preserve citations and evidence snapshots for audit.
- **Resources:** R6; live web/search, long model trajectories, judge calls, and human review.
- **Strengths:** High ecological validity and dynamic tasks reduce dependence on static answer keys.
- **Risks:** Time-sensitive evidence, search-engine differences, judge/model drift, high cost, and limited direct reproducibility across dates.
- **Best use:** Final stress test for deployed deep-research systems after a fixed-corpus evaluation.
- **Sources:** [paper](https://arxiv.org/abs/2510.14240), [ICLR proceedings](https://proceedings.iclr.cc/paper_files/paper/2026/file/998f8d8ff2697da2eae5f87143668754-Paper-Conference.pdf).

## Memory and long horizon

### LoCoMo

- **Maturity/type:** Canonical long-conversation memory diagnostic; ACL 2024.
- **Measures:** Long-term conversational memory, event understanding, temporal reasoning, summarization, and multimodal dialogue recall.
- **Task/environment:** Ten very long conversations, each around 300 turns over as many as 35 sessions; average length is roughly 9,000 tokens in the original release.
- **Metrics:** Question answering, event summarization, and related task metrics.
- **Resources:** R1.
- **Strengths:** Early influential test of multi-session conversational memory with rich event structure.
- **Risks:** Only ten source conversations, static supplied histories, possible speaker/entity shortcuts, and no autonomous write/retrieval loop.
- **Best use:** Memory-component regression and qualitative retrieval analysis, paired with a dynamic memory benchmark.
- **Sources:** [paper](https://arxiv.org/abs/2402.17753), [code](https://github.com/snap-research/locomo).

### LongMemEval

- **Maturity/type:** Domain-standard long-term memory system diagnostic; 2024–2025.
- **Measures:** Information extraction, multi-session reasoning, temporal reasoning, knowledge updates, and abstention over long histories.
- **Task/environment:** 500 curated questions with histories that can be scaled to different lengths and memory conditions.
- **Metrics:** QA accuracy by capability and history setting; evaluate both end-to-end memory systems and oracle-retrieval variants.
- **Resources:** R1–R2 depending on retrieval/indexing.
- **Strengths:** Separates memory competencies and supports analysis of index–retrieve–read pipelines.
- **Risks:** Static histories and answer-oriented evaluation do not test action-conditioned memory writes or real deployment drift.
- **Best use:** Diagnosing persistent-memory architecture, retrieval, compression, and update policies.
- **Sources:** [paper](https://arxiv.org/abs/2410.10813), [code](https://github.com/xiaowu0162/LongMemEval).

### MemoryAgentBench

- **Maturity/type:** Frontier comprehensive memory-agent suite; 2025.
- **Measures:** Accurate retrieval, test-time learning, long-range understanding, and selective forgetting/conflict resolution in incremental multi-turn settings.
- **Task/environment:** Combines transformed existing datasets with new tasks to exercise memory updates over interaction rather than one frozen context.
- **Metrics:** Capability-specific accuracy/success and aggregate score; inspect each competency separately.
- **Resources:** R1–R3 depending on memory store and sequence length.
- **Strengths:** Broader construct coverage than simple recall and explicitly tests forgetting/conflict handling.
- **Risks:** New, partly synthetic/compositional, and not a full real-world tool environment. Aggregate scores can hide incompatible memory behaviors.
- **Best use:** Comparing agent-memory architectures and update policies.
- **Sources:** [paper](https://arxiv.org/abs/2507.05257), [code](https://github.com/HUST-AI-HYZ/MemoryAgentBench).

### AgentLongBench

- **Maturity/type:** Frontier dynamic long-context agent benchmark; 2026.
- **Measures:** Maintaining state and synthesizing information over 32K to multi-million-token interactive rollouts.
- **Task/environment:** Uses dynamic lateral-thinking-puzzle environments with knowledge-intensive and knowledge-free variants, supporting contexts reported from 32K to 4M tokens.
- **Metrics:** Task success and long-horizon capability breakdown in the official framework.
- **Resources:** R2–R5; very long contexts and repeated environment interaction can be expensive.
- **Strengths:** Tests dynamic accumulation rather than simply reading a long static document.
- **Risks:** Synthetic puzzle construct, context-window cost, and limited independent replication.
- **Best use:** Frontier stress test for context management, state compression, and long-horizon exploration.
- **Sources:** [paper](https://arxiv.org/abs/2601.20730), [code](https://github.com/euReKa025/AgentLongBench).

## Multi-agent systems

### MultiAgentBench / MARBLE

- **Maturity/type:** Domain-standard multi-agent benchmark and framework; ACL 2025.
- **Measures:** Coordination, competition, planning, communication efficiency, and protocol/topology effects.
- **Task/environment:** Six interactive scenarios with collaboration and competition. MARBLE supports star, chain, tree, graph, group-discussion, and cognitive-planning protocols.
- **Metrics:** Task success plus milestone, communication, and planning diagnostics defined per scenario.
- **Resources:** R2–R5; costs scale with agent count, message rounds, and model calls.
- **Strengths:** Explicitly varies topology/protocol and offers a reusable multi-agent experimentation framework.
- **Risks:** Model count, message budget, role prompts, shared memory, and topology are major confounds; some open-ended metrics require judges.
- **Best use:** Coordination architecture and protocol studies with budget-normalized single-agent baselines.
- **Sources:** [paper](https://aclanthology.org/2025.acl-long.421/), [code](https://github.com/MultiagentBench/MARBLE).

### BattleAgentBench

- **Maturity/type:** Emerging game-based multi-agent benchmark; 2024.
- **Measures:** Navigation, paired tasks, cooperation, competition, and strategic adaptation over staged battle scenarios.
- **Task/environment:** Seven substages at three difficulty levels in an interactive game setting.
- **Metrics:** Stage/task success and game-specific outcomes.
- **Resources:** R2–R4 depending on simulator and number of agents.
- **Strengths:** Controlled environment for cooperation/competition and long interaction.
- **Risks:** Game-specific construct, protocol and model-call confounds, and lower adoption than MultiAgentBench.
- **Best use:** Stress test for strategic multi-agent behavior, not a general collaboration claim.
- **Sources:** [paper](https://arxiv.org/abs/2408.15971), [code](https://github.com/THUDM/BattleAgentBench).

## Multi-agent evaluation requirements

Always include a single-agent baseline with the same total model/token/tool budget. Report agent count, model identity per role, topology, message schema, shared/private memory, round limit, tool permissions, central controller, and termination policy. Measure duplicate work, communication overhead, conflict resolution, and error propagation; higher token use is not evidence of better collaboration.

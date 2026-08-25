# Agent Benchmark Frontier Watchlist, 2025–2026

Last source verification: **2026-08-25**. This file highlights moving targets. Re-check official releases before using any entry.

## Contents

- [Fast selection table](#fast-selection-table)
- [Version and validity alerts](#version-and-validity-alerts)
- [Frontier gaps](#frontier-gaps)
- [Adoption rubric](#adoption-rubric)

## Fast selection table

| Benchmark/family | Frontier capability | Evidence status | Main constraint | Recommended role |
|---|---|---|---|---|
| Gaia2 | dynamic, asynchronous, temporal general agents | 2026 paper + public framework | moving manifests, simulator validity | stress test |
| OSWorld 2.0 | hours-long professional computer work | 2026 paper + release | very high VM/time cost | stress test |
| OSWorld-MCP | hybrid GUI and structured tools | ICLR 2026 | OSWorld + MCP setup | mechanism benchmark |
| BrowseComp-Plus | fixed-corpus hard research | ACL 2026 | corpus-bound realism | diagnostic/core |
| BrowseComp-V3 | multimodal hard web research | 2026 preprint | live-web/judge drift | watchlist stress |
| LiveResearchBench | live user-centered deep research | ICLR 2026 | temporal reproducibility | final stress |
| ResearchRubrics | expert fine-grained report grading | ICLR 2026 | judge calibration/cost | quality diagnostic |
| Terminal-Bench 3.x | continuously refreshed technical work | August 2026 release | moving manifest, GPU tasks | frontier core |
| FeatureBench | feature-level repository work | ICLR 2026 | task-construction validity | core/stress |
| SWE-Universe | scalable verifiable SWE environments | 2026 paper | slice definition/audit | evaluation factory |
| tau3/tau-voice | knowledge and real-time voice service | 2026 family | latency/API/speech drift | domain stress |
| MCP-Universe | real MCP server composition | 2025 | credentials/service drift | frontier core |
| AgentLongBench | dynamic multi-million-token interaction | 2026 | synthetic construct/cost | memory stress |
| OS-Harm | safety of computer-use agents | NeurIPS 2025 | isolation + judge validity | safety stress |
| EmbodiedBench | broad multimodal embodied tasks | ICML 2025 Oral | simulator/GPU setup | domain core |

### Emerging 2026 watchlist, not yet paper-common

These are useful discovery targets but need independent replication before becoming default paper suites:

- **SciAgentArena:** roughly 200 real-world scientific tasks with stepwise verification and an interactive agent-agnostic environment. Use for emerging scientific-research evaluation after validating task construction. [Paper](https://arxiv.org/abs/2606.12736).
- **AgencyBench:** 138 tasks across 32 daily-use scenarios, targeting six capabilities and very long trajectories reported near one million tokens. Use as a costly general-agent stress test, not an established standard. [Paper](https://arxiv.org/abs/2601.11044).
- **GABench:** August 2026 executable benchmark for graph retrieval, graph theory, graph machine learning, and open-ended graph analysis. Use only for graph-agent claims. [Paper](https://arxiv.org/abs/2608.01684).
- **WindowsWorld:** 2026 long-horizon Windows workflows emphasizing multi-application subgoals. Compare carefully with Windows Agent Arena and pin application/VM versions. [Paper](https://arxiv.org/abs/2604.27776).

## Version and validity alerts

### SWE-bench family

- **SWE-bench Verified:** preserve for historical comparability, but public task/solution exposure and saturation make it weak evidence for frontier capability.
- **SWE-bench Pro:** do not treat as the automatic replacement. OpenAI's July 2026 audit estimated that roughly 30% of the public tasks were broken and retracted its earlier recommendation to adopt it.
- **SWE-bench Multimodal:** task counts differ across paper, site, and dataset versions. Publish the manifest/hash actually used.
- **Action:** use audited task-level slices, a private temporal holdout, and at least one non-SWE benchmark.
- **Key sources:** [Verified contamination note](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/), [Pro audit](https://openai.com/index/separating-signal-from-noise-coding-evaluations/).

### Terminal-Bench family

- **2.0:** original 89-task release; do not use when 2.1 is available unless reproducing an old result.
- **2.1:** fixed 28 of 89 tasks and added continuous validation; preferred stable baseline.
- **3.x:** moving frontier corpus launched in August 2026; “3.0” alone is not a reproducible identifier.
- **Action:** publish task manifest, Harbor version, images, resources, timeouts, and exclusion log.
- **Key sources:** [2.1 note](https://www.tbench.ai/news/terminal-bench-2-1), [official site](https://www.tbench.ai/).

### tau family

- The original tau-bench, tau2, tau3, and tau-voice test different control structures and modalities.
- Corrected tasks/frameworks and a verified fork exist; results from legacy code are not directly comparable.
- User-simulator model and settings are part of the benchmark condition.
- **Action:** name family member, domain, task commit, policy version, simulator model/prompt, tools, repetitions, and pass metric.
- **Key sources:** [tau2 paper](https://arxiv.org/abs/2506.07982), [current framework](https://github.com/sierra-research/tau2-bench), [verified fork](https://github.com/amazon-agi/tau2-bench-verified).

### OSWorld family

- OSWorld 1.x results vary with task exclusions, accessibility vs screenshot observations, image/assets, and external websites.
- OSWorld 2.0 explicitly requires release-aligned code, tasks, assets, websites, and VM image.
- OSWorld-MCP changes the action space; its results cannot be read as direct GUI-only progress.
- **Action:** publish full release bundle identity, reset failure rate, website outage rate, action interface, and task-level results.

### BFCL

- BFCL is refreshed and versioned. V1–V4 categories are not interchangeable.
- Later agentic/web-search categories add different environment and evaluator assumptions.
- **Action:** report version and category table; avoid one aggregate “BFCL score” without composition.

### Live web and deep research

- Online-Mind2Web, AssistantBench, BrowseComp, BrowseComp-V3, and LiveResearchBench depend on a time-varying web/search index.
- Search providers, geolocation, authentication, cookie state, and page availability are experimental variables.
- **Action:** time-stamp runs, archive retrieved evidence where allowed, record provider/settings, and maintain a fixed-corpus companion evaluation.

### Gaia2

- Paper, project site, and repository materials have described different scenario counts as releases evolved.
- Asynchronous time, injected events, collaborators, and verifier semantics are part of the construct.
- **Action:** pin the task manifest and ARE framework; report wall-clock/time-acceleration settings and event seeds.

## Frontier gaps

Do not infer coverage where current benchmarks remain weak:

### Persistent deployment

Most benchmarks last minutes or hours, not weeks. They rarely test memory governance, long-lived permissions, model/provider changes, or cumulative user trust. Add a longitudinal internal evaluation when these matter.

### Real human collaboration

User simulators are reproducible but can be predictable and model-dependent. Human-in-the-loop studies are still needed for clarification, delegation, preference learning, and escalation claims.

### Consequential side effects

Final-state success often ignores unnecessary messages, duplicate purchases, privacy leaks, or irreversible actions. Add side-effect invariants and least-privilege checks.

### Cross-language and cross-cultural work

Many environments and user simulators are English-centric. A bilingual benchmark does not guarantee culturally or operationally valid global coverage.

### Organization-level coordination

Multi-agent suites usually simulate small teams and short horizons. They do not establish effectiveness in organizations with heterogeneous incentives, access controls, and delayed feedback.

### Economic value

SWE-Lancer offers a rare economic anchor, but most benchmark points have no calibrated value. Cost-normalized performance is useful but not equivalent to business impact.

### Evaluator robustness

Rule-based evaluators can miss alternative valid paths; LLM judges can be biased or exploitable. AgentRewardBench and the Agentic Benchmark Checklist/BenchJack line show that evaluator auditing is itself a research problem.

### Contamination-resistant refresh

Continuously updated, private, temporal, or generated holdouts reduce leakage but can reduce comparability and introduce construction errors. Treat benchmark maintenance as a governed pipeline with task-level audits.

## Adoption rubric

Score a new benchmark from 0–2 on each item before adding it to a paper:

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| Claim fit | indirect | partial | direct deployment analogue |
| Task validity | unaudited | author audit only | independent/task-level evidence |
| Evaluator validity | opaque | spot-checked | adversarial + human validated |
| Reproducibility | live/undocumented | partly pinned | full manifest/images/seeds |
| Contamination | public/exposed | uncertain | temporal/private/refreshed analysis |
| Reliability | single run | repeated subset | repeated task-level estimates |
| Cost reporting | absent | partial | complete tokens/tools/time/money |
| Adoption | one preprint | official release + reuse | multiple independent replications |
| Maintenance | stale | active but ad hoc | versioned changelog + validation |
| Safety/side effects | ignored | limited | explicit invariants and metrics |

Interpret totals cautiously:

- **16–20:** strong candidate for a core benchmark.
- **11–15:** use with named limitations or as a complementary benchmark.
- **6–10:** diagnostic/watchlist only.
- **0–5:** do not use for a central claim without a substantial benchmark audit.

Never let a high total override poor claim fit. A perfectly maintained GUI benchmark still cannot prove scientific-research ability.

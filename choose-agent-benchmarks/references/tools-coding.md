# Tool/API, Conversational, Software-Engineering, and Terminal Benchmarks

Last source verification: **2026-08-25**. Pin every API schema, task manifest, container, and judge version.

## Contents

- [Tool and API use](#tool-and-api-use)
- [Stateful service and conversational agents](#stateful-service-and-conversational-agents)
- [Software engineering](#software-engineering)
- [Terminal and feature work](#terminal-and-feature-work)
- [Coding benchmark caution for 2026](#coding-benchmark-caution-for-2026)

## Tool and API use

### API-Bank

- **Maturity/type:** Canonical tool-use benchmark and runnable environment; EMNLP 2023.
- **Measures:** API calling, tool retrieval, argument generation, multi-step planning, and conversational interaction.
- **Task/environment:** Evaluation includes 73 executable API tools, 314 dialogues, and 753 API calls. Training resources are much larger, with synthetic dialogues and thousands of APIs across many domains.
- **Metrics:** API-call correctness, response correctness, and level-specific success.
- **Resources:** R1–R2; local executable APIs.
- **Strengths:** Clear difficulty levels separate direct calls from retrieval and planning; reproducible and inexpensive.
- **Risks:** Older/synthetic schemas, limited statefulness, and potential exposure. Correct calls do not prove end-to-end task success in a real service.
- **Best use:** Basic tool-use regression and controlled retrieval/planning ablations.
- **Source:** [paper and data](https://aclanthology.org/2023.emnlp-main.187/).

### ToolBench / ToolLLM

- **Maturity/type:** Canonical historical large tool-learning benchmark; ICLR 2024; legacy/caution for live execution.
- **Measures:** Tool retrieval, planning, and multi-tool REST API execution over a large catalog.
- **Task/environment:** Built from 16,464 RapidAPI APIs in 49 categories with synthetically generated instructions and solution traces.
- **Metrics:** Tool-use success and evaluator/judge scores in the released framework.
- **Resources:** R2–R6 depending on cached/local vs live API execution; many APIs require credentials or have drifted.
- **Strengths:** Scale and tool diversity made it influential for tool-learning and retrieval research.
- **Risks:** API churn, unavailable endpoints, synthetic instructions, LLM-judge dependence, and benchmark leakage. Current live execution may not reproduce the paper.
- **Best use:** Historical comparison or offline tool-retrieval studies with a pinned snapshot. Prefer newer executable suites for current end-to-end claims.
- **Sources:** [paper](https://openreview.net/forum?id=dHng2O0Jjr), [code](https://github.com/OpenBMB/ToolBench).

### Berkeley Function-Calling Leaderboard (BFCL)

- **Maturity/type:** Domain-standard function-calling diagnostic; ICML 2025 paper with actively versioned leaderboard through BFCL V4.
- **Measures:** Function selection, argument extraction, serial and parallel calls, abstention, languages, and stateful multi-turn function use. Later releases add agentic/web-search categories.
- **Task/environment:** The original benchmark contains roughly 2,000 question–function–answer examples; current versions rotate and expand categories. Treat each version as a distinct benchmark.
- **Metrics:** Executable/AST-based call correctness, category accuracy, relevance detection, and version-specific agentic metrics.
- **Resources:** R1 for most function-call categories; R2–R6 for stateful or web-search categories.
- **Strengths:** Precise executable grading, broad model support, and periodic refreshes.
- **Risks:** Version/category mixing invalidates comparisons; schema formatting can dominate; isolated call accuracy is not full agent planning, recovery, or state safety.
- **Best use:** Tool-call diagnostic and regression gate before an interactive benchmark.
- **Sources:** [paper](https://proceedings.mlr.press/v267/patil25a.html), [leaderboard](https://gorilla.cs.berkeley.edu/leaderboard.html), [code](https://github.com/ShishirPatil/gorilla/tree/main/berkeley-function-call-leaderboard).

### ToolHop

- **Maturity/type:** Frontier locally executable multi-hop tool benchmark; ACL 2025.
- **Measures:** Discovering and composing multiple tools to answer queries that cannot be solved by a single call.
- **Task/environment:** 995 queries associated with 3,912 tools in a locally executable setup.
- **Metrics:** Verifiable final-answer and tool-execution success under the official evaluator.
- **Resources:** R1–R2.
- **Strengths:** Avoids live API drift while targeting genuine multi-hop dependencies.
- **Risks:** Tool/query generation distribution may be learnable; primarily answer-oriented and less stateful than service workflows.
- **Best use:** Cheap multi-tool planning diagnostic, retriever ablation, or training/evaluation bridge.
- **Sources:** [paper](https://aclanthology.org/2025.acl-long.150/), [dataset](https://huggingface.co/datasets/bytedance-research/ToolHop).

### MCP-Universe

- **Maturity/type:** Frontier real-world MCP benchmark; 2025.
- **Measures:** Tool discovery, long-context schema understanding, multi-server planning, and execution across unfamiliar Model Context Protocol servers.
- **Task/environment:** Six domains and 11 MCP servers covering areas such as navigation, repositories, finance, Blender, browser, and web search.
- **Metrics:** Static, dynamic, and format-aware execution evaluators depending on task.
- **Resources:** R2–R6; local/external servers, network, credentials, and domain-specific applications may be required.
- **Strengths:** Directly tests the rapidly adopted MCP interface and cross-server composition.
- **Risks:** External service drift, credentials, side effects, server versioning, and tool-description sensitivity. Some tasks may become inaccessible.
- **Best use:** Production-relevant tool ecosystems and unknown-tool generalization, with strict sandboxing and version pins.
- **Sources:** [paper](https://arxiv.org/abs/2508.14704), [code](https://github.com/SalesforceAIResearch/MCP-Universe).

## Stateful service and conversational agents

### tau-bench

- **Maturity/type:** Canonical/domain-standard stateful conversational agent benchmark; ICLR 2025; use current corrected implementation.
- **Measures:** Following domain policy while interacting with a simulated user and modifying a database through tools.
- **Task/environment:** Airline and retail domains with policy documents, user goals, tool APIs, and stateful databases.
- **Metrics:** Final state/task reward and pass^k reliability over repeated trials.
- **Resources:** R2 plus model calls for both agent and user simulator.
- **Strengths:** Combines conversation, tools, policy compliance, and state change; pass^k exposes stochastic unreliability.
- **Risks:** Original tasks/evaluators have documented errors and exploitable cases; user-simulator behavior and model choice affect results. Do not mix legacy and corrected scores.
- **Best use:** Customer-service agents under policy, provided the exact family version/domain/simulator is named.
- **Sources:** [paper](https://arxiv.org/abs/2406.12045), [legacy code](https://github.com/sierra-research/tau-bench).

### tau2-bench

- **Maturity/type:** Frontier successor/correction; 2025.
- **Measures:** Stateful service interaction plus dual-control scenarios in which both user and agent can act through tools.
- **Task/environment:** Includes corrected airline/retail tasks and a telecom domain designed for shared control and information asymmetry.
- **Metrics:** Task reward and pass^k; report per-domain because control structure differs.
- **Resources:** R2–R3 plus agent and user-simulator model calls.
- **Strengths:** More realistic collaboration between user and agent and improved task/evaluator quality.
- **Risks:** Results depend on simulator, policy version, corrected fork, and domain. A verified fork and the current upstream framework may differ.
- **Best use:** Shared-control service agents, policy reasoning, and reliability studies.
- **Sources:** [paper](https://arxiv.org/abs/2506.07982), [current framework](https://github.com/sierra-research/tau2-bench), [verified fork](https://github.com/amazon-agi/tau2-bench-verified).

### tau3 and tau-voice

- **Maturity/type:** Frontier family; 2026.
- **Measures:** Knowledge-grounded service work and real-time spoken interaction, including interruptions, noise, accents, and full-duplex timing for voice variants.
- **Task/environment:** Current tau materials add banking and revised service domains; tau-voice reports 278 tasks across retail, airline, and telecom. Pin the exact text/voice release.
- **Metrics:** State-based task success/pass@1, repeated-trial reliability, latency, and conversation-quality measures.
- **Resources:** R2–R6; voice runs require ASR/TTS or native speech APIs, real-time orchestration, and substantial cost.
- **Strengths:** Tests temporal and acoustic failure modes omitted by text-only benchmarks.
- **Risks:** Fast-moving release family, API/model latency confounds, English-centric synthetic speech limits, and hard-to-reproduce real-time conditions.
- **Best use:** Mature service agents and voice-agent stress testing after text baselines.
- **Sources:** [tau site](https://taubench.com/), [voice paper](https://arxiv.org/abs/2603.13686), [current framework](https://github.com/sierra-research/tau2-bench).

### ToolSandbox

- **Maturity/type:** Domain-standard stateful conversational tool benchmark; NAACL Findings 2025.
- **Measures:** Tool selection under implicit dependencies, state tracking, user interaction, and avoidance of prohibited intermediate states.
- **Task/environment:** A sandbox of smartphone-like tools with an on-policy user simulator; tasks specify milestones and “minefields.”
- **Metrics:** Milestone completion, final success, and minefield/undesired-state violations.
- **Resources:** R2 plus user-simulator calls.
- **Strengths:** Evaluates trajectory structure and harmful intermediate states, not only the final answer.
- **Risks:** Synthetic tool world and simulator dependence; milestone design can shape behavior and must be audited.
- **Best use:** Stateful tool agents, recovery, and trajectory-safety analysis.
- **Sources:** [paper](https://aclanthology.org/2025.findings-naacl.65/), [Apple Research page](https://machinelearning.apple.com/research/toolsandbox-stateful-conversational-llm-benchmark).

## Software engineering

### SWE-bench Verified

- **Maturity/type:** Historically canonical issue-resolution benchmark; legacy/caution for sole frontier claims in 2026.
- **Measures:** Understanding a real GitHub issue, modifying a repository, and passing executable tests.
- **Task/environment:** 500 human-filtered Python tasks from 12 repositories, packaged in reproducible Docker environments.
- **Metrics:** Resolution rate: candidate patch passes `FAIL_TO_PASS` tests without breaking `PASS_TO_PASS` tests.
- **Resources:** R3–R5; Docker, repository images, substantial tokens/time.
- **Strengths:** Real issues, executable evaluation, and a large ecosystem of agents/harnesses.
- **Risks:** Public solutions and heavy exposure cause contamination; test coverage and issue validity are imperfect; harness/budget effects are large. OpenAI stated in 2026 that it no longer reliably measures frontier coding capability.
- **Best use:** Historical continuity, regression, or audited task-level analysis—not the only evidence for a frontier claim.
- **Sources:** [official introduction](https://openai.com/index/introducing-swe-bench-verified/), [benchmark site](https://www.swebench.com/verified.html), [code](https://github.com/swe-bench/SWE-bench), [2026 contamination note](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/).

### SWE-bench Multimodal

- **Maturity/type:** Domain-standard multimodal issue-resolution extension; ICLR 2025.
- **Measures:** Resolving front-end and JavaScript issues whose evidence includes screenshots or other images.
- **Task/environment:** Tasks come from 17 JavaScript libraries and require at least one image. Published counts vary across paper/site/dataset versions—commonly 617 in the paper and 612 or 517 in later public descriptions—so report the exact manifest.
- **Metrics:** Dockerized executable test resolution.
- **Resources:** R3–R5 plus a vision-capable model.
- **Strengths:** Adds visual bug evidence and a non-Python ecosystem to SWE evaluation.
- **Risks:** Version-count ambiguity, public issue exposure, incomplete tests, and screenshot preprocessing differences.
- **Best use:** Multimodal software agents and front-end issue resolution with a pinned release.
- **Sources:** [paper](https://arxiv.org/abs/2410.03859), [benchmark site](https://www.swebench.com/multimodal.html).

### SWE-bench Pro

- **Maturity/type:** Important 2025 expansion; high-risk/caution after a 2026 audit.
- **Measures:** Longer-horizon, multi-file issue resolution across a broader repository set.
- **Task/environment:** 1,865 tasks across 41 repositories in the published release, divided among public, held-out, and commercial portions.
- **Metrics:** Executable test resolution in repository-specific containers.
- **Resources:** R4–R5; large image set, long agent runs, and restricted access for some tasks.
- **Strengths:** More complex issues and broader repositories than Verified; temporal/held-out components aim to reduce leakage.
- **Risks:** OpenAI's July 2026 audit estimated roughly 30% of public tasks were broken and retracted its earlier recommendation to adopt the benchmark. Test/environment defects can dominate system differences.
- **Best use:** Only with an audited/cleaned subset, task-level exclusions, and complementary benchmarks. Do not use the public aggregate as the sole frontier signal.
- **Sources:** [paper](https://arxiv.org/abs/2509.16941), [open-source release](https://github.com/scaleapi/SWE-bench_Pro-os), [OpenAI audit](https://openai.com/index/separating-signal-from-noise-coding-evaluations/).

### SWE-Lancer

- **Maturity/type:** Frontier real-world freelance software-work benchmark; 2025.
- **Measures:** Independent engineering task completion and managerial selection of the best implementation proposal.
- **Task/environment:** More than 1,400 Upwork tasks worth about USD 1 million in payouts, drawn from work on the Expensify codebase. Tasks range from small fixes to high-value projects.
- **Metrics:** End-to-end executable tests, with a public Diamond subset and separate manager-task grading.
- **Resources:** R4–R5; large unified container, long runs, and model/API cost.
- **Strengths:** Economically grounded tasks and high-quality test verification; includes management decisions, not only patch generation.
- **Risks:** Single codebase/company distribution, public/private split, possible contamination of public tasks, and substantial compute.
- **Best use:** Full coding-agent systems and economic-value studies, paired with multi-repository evaluation.
- **Sources:** [official release](https://openai.com/index/swe-lancer/), [paper](https://arxiv.org/abs/2502.12115).

## Terminal and feature work

### Terminal-Bench 2.1

- **Maturity/type:** Domain-standard terminal-agent benchmark; 2026 maintenance release.
- **Measures:** End-to-end terminal work across software engineering, machine learning, security, data science, system administration, and related technical domains.
- **Task/environment:** Terminal-Bench 2.0 introduced 89 curated tasks; version 2.1 fixed 28 of those tasks and added continuous validation while retaining the task family.
- **Metrics:** Task-specific executable tests in isolated containers, generally binary success.
- **Resources:** R3–R5 via the Harbor harness; container storage and long wall-time budgets.
- **Strengths:** Broader than issue fixing, reproducible terminal interface, and strong per-task verification.
- **Risks:** Do not mix 2.0 and 2.1 results. Binary tests can be reward-hacked or incomplete; task-specific images and timeouts matter.
- **Best use:** Current reproducible baseline for general terminal agents.
- **Sources:** [2.0 paper](https://arxiv.org/html/2601.11868v1), [2.1 release note](https://www.tbench.ai/news/terminal-bench-2-1), [Harbor run guide](https://www.harborframework.com/docs/tutorials/running-terminal-bench).

### Terminal-Bench 3.x

- **Maturity/type:** Frontier, continuously maintained terminal benchmark; first 3.0 release August 2026.
- **Measures:** Economically valuable terminal work across seven top-level domains, including harder multi-container and GPU tasks.
- **Task/environment:** A moving, versioned corpus under the Frontier Bench/Harbor ecosystem. Some tasks can require up to an H100-class GPU; exact task count and resource needs are manifest-specific.
- **Metrics:** Executable task verifiers with strengthened quality assurance and reward-hack checks.
- **Resources:** R3–R5; ranges from CPU containers to GPU/multi-container environments.
- **Strengths:** Targets saturation and benchmark maintenance rather than freezing an aging task set.
- **Risks:** Too new for broad paper replication; a continuously changing corpus makes “Terminal-Bench 3” an insufficient identifier.
- **Best use:** Frontier stress test with exact release/manifest hash and per-resource stratification.
- **Sources:** [official site](https://www.tbench.ai/), [task repository](https://github.com/harbor-framework/frontier-bench).

### FeatureBench

- **Maturity/type:** Frontier feature-development benchmark; ICLR 2026.
- **Measures:** Implementing repository features that span multiple files, commits, or pull-request-level changes rather than one bug fix.
- **Task/environment:** 200 feature tasks, 3,825 executable environments, and 24 repositories in the published release.
- **Metrics:** Execution-based tests in task-specific environments.
- **Resources:** R4–R5; many containers and long agent trajectories.
- **Strengths:** Expands coding evaluation to feature-level work and attempts scalable environment construction.
- **Risks:** New; automated construction can introduce invalid tasks/tests; environment count does not equal independent task count.
- **Best use:** Long-horizon feature engineering and planning across repository history.
- **Sources:** [paper](https://arxiv.org/abs/2602.10975), [code](https://github.com/LiberCoders/FeatureBench).

### SWE-Universe

- **Maturity/type:** Frontier environment/data factory, not one fixed leaderboard benchmark; 2026.
- **Role:** Generates a very large set of verifiable software-engineering environments—reported at 807,693—useful for training, private/temporal holdouts, and scalable evaluation construction.
- **Metrics:** Defined by the selected generated task slice and verifier, not by the resource name alone.
- **Resources:** R4–R5 at scale.
- **Strengths:** Enables distributional breadth and fresh holdouts beyond a few public repositories.
- **Risks:** Automatic verification can scale defects; generated environments may share templates or dependencies; users must publish slice construction and hashes.
- **Best use:** Building a custom audited evaluation or training corpus. Never report “SWE-Universe score” without specifying the task set.
- **Source:** [paper](https://arxiv.org/abs/2602.02361).

## Coding benchmark caution for 2026

The coding-agent benchmark landscape is unusually unstable. Follow these rules:

1. Keep SWE-bench Verified for historical continuity only if needed.
2. Do not substitute SWE-bench Pro uncritically; its public split has a documented large broken-task fraction.
3. Use Terminal-Bench 2.1 for a maintained reproducible baseline, or pin an exact 3.x manifest for frontier work.
4. Add FeatureBench or SWE-Lancer when long-horizon/economic work is central.
5. Build a small private temporal holdout when the paper's main claim depends on coding ability.
6. Publish per-task outcomes, environment failures, test audits, and task exclusions.
7. Cross at least two agent harnesses with two models before attributing a gain to the model or scaffold.

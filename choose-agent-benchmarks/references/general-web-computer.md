# Generalist, Planning, Web, and Computer-Use Benchmarks

Last source verification: **2026-08-25**. Counts and access conditions may change; pin the release and task manifest used.

## Contents

- [Generalist and planning](#generalist-and-planning)
- [Web and browser](#web-and-browser)
- [Computer and GUI](#computer-and-gui)
- [Infrastructure and evaluator resources](#infrastructure-and-evaluator-resources)

## Generalist and planning

### AgentBench

- **Maturity/type:** Canonical heterogeneous interactive suite; ICLR 2024.
- **Measures:** Multi-turn reasoning, planning, grounding, tool use, and recovery across eight distinct environments spanning operating systems, databases, knowledge graphs, games, web shopping, and embodied tasks.
- **Task/environment:** Each environment has its own observation/action schema and evaluator. The benchmark aggregates heterogeneous success signals into an overall view of general agent ability.
- **Metrics:** Environment-specific success or reward plus aggregate score; inspect domain-level results rather than only the mean.
- **Resources:** R2–R4 depending on selected environments; several dependencies and services make full reproduction heavier than a static benchmark.
- **Strengths:** Historically influential; useful for broad capability profiling and for testing whether a scaffold transfers across interfaces.
- **Risks:** Older dependencies, heterogeneous budgets and metrics, and domain averaging can obscure why a system improved. Some component environments are simplified or saturated.
- **Best use:** Broad regression suite or cross-domain scaffold transfer. Do not use as the sole frontier claim.
- **Sources:** [paper](https://openreview.net/forum?id=zAdUB0aCTQ), [code](https://github.com/THUDM/AgentBench).

### AgentBoard

- **Maturity/type:** Canonical analytical suite and evaluation board; ICLR 2024.
- **Measures:** Multi-turn agent progress across embodied, game, web, and tool environments, with emphasis on intermediate progress rather than final success alone.
- **Task/environment:** Integrates nine environments and human-labelled milestones. Treat it as both a suite and an analysis framework.
- **Metrics:** Success rate, progress rate, grounding accuracy, and task-specific diagnostics.
- **Resources:** R2–R4 depending on selected environment.
- **Strengths:** Useful when binary success is too sparse; supports capability and failure-stage analysis.
- **Risks:** Progress milestones encode designer assumptions and may reward activity that does not monotonically lead to valid completion. Scores across environments are not directly commensurate.
- **Best use:** Diagnosing planning/grounding bottlenecks or comparing scaffolds under a shared environment subset.
- **Sources:** [paper](https://openreview.net/forum?id=4S8agvKjle), [project](https://hkust-nlp.github.io/agentboard/), [code](https://github.com/hkust-nlp/AgentBoard).

### GAIA

- **Maturity/type:** Canonical general-assistant benchmark; ICLR 2024; primarily answer-oriented rather than state-changing.
- **Measures:** Tool-augmented reasoning, browsing, document handling, multimodal interpretation, and information synthesis.
- **Task/environment:** 466 human-authored questions in three difficulty levels. A substantial answer set is held out for leaderboard evaluation.
- **Metrics:** Exact or normalized final-answer accuracy by level and overall.
- **Resources:** R1–R2 plus browser/search/code tools; live-web behavior can introduce R6 drift.
- **Strengths:** Human-designed, easy to understand, and widely used in generalist-agent reports. Difficulty levels support error analysis.
- **Risks:** Final-answer scoring misses unsafe or wasteful trajectories; public questions and live-web evidence create contamination and temporal drift. It does not directly test write actions.
- **Best use:** Tool-augmented information work and general-assistant regression; pair with a stateful benchmark.
- **Sources:** [paper](https://arxiv.org/abs/2311.12983), [Meta publication](https://ai.meta.com/research/publications/gaia-a-benchmark-for-general-ai-assistants/), [dataset organization](https://huggingface.co/gaia-benchmark).

### Gaia2

- **Maturity/type:** Frontier dynamic/asynchronous general-agent benchmark; 2026.
- **Measures:** Acting while the world evolves independently, temporal constraints, ambiguity, noisy events, collaboration, and read/write operations.
- **Task/environment:** Built on Meta's Agents Research Environments (ARE). Current public materials describe hundreds of scenarios across multiple simulated “universes”; counts have changed between paper/repository releases, so pin the manifest.
- **Metrics:** Write-action verifiers and pass@1; add latency, cost, recovery, and repeated-trial reliability.
- **Resources:** R3–R5; simulation services and asynchronous timing require careful orchestration.
- **Strengths:** Targets failure modes invisible in static/synchronous benchmarks and supports verifiable rewards.
- **Risks:** New and not yet broadly replicated; framework maturity and scenario counts are moving; simulator realism and time acceleration may not transfer to production.
- **Best use:** Frontier stress test for temporal/adaptive agents, persistent orchestration, and multi-agent interaction.
- **Sources:** [paper](https://arxiv.org/abs/2602.11964), [ARE project](https://facebookresearch.github.io/meta-agents-research-environments/), [code](https://github.com/facebookresearch/meta-agents-research-environments).

### AppWorld

- **Maturity/type:** Domain-standard stateful API benchmark and environment; ACL 2024 Best Resource.
- **Measures:** Multi-app planning, API selection, state tracking, coding-assisted tool use, and goal completion.
- **Task/environment:** 750 natural-language tasks over nine apps, 457 APIs, and roughly 100 fictitious users. Tasks specify a supervisor, instruction, and initial state in a reproducible sandbox.
- **Metrics:** Programmatic state-based evaluators; report task-goal completion and any goal-condition aggregates used by the pinned release.
- **Resources:** R2; local services and Python environment, with no need for live third-party accounts.
- **Strengths:** Reproducible, stateful, and much closer to application workflows than isolated function-call tests.
- **Risks:** API-first interface omits visual grounding; finite apps and synthetic users constrain ecological validity; agents may exploit evaluator-visible state.
- **Best use:** Tool orchestration, multi-app planning, memory/state tracking, and agent training with verifiable rewards.
- **Sources:** [paper](https://aclanthology.org/2024.acl-long.850/), [project](https://appworld.dev/), [code](https://github.com/StonyBrookNLP/appworld).

### TheAgentCompany

- **Maturity/type:** Emerging realistic work benchmark; 2024–2025.
- **Measures:** Long-horizon professional work involving browsing, coding, file manipulation, internal communication, and cross-application workflows.
- **Task/environment:** A self-hosted simulated software company with websites and productivity/development tools. Public releases contain roughly 175 tasks; verify current task manifest.
- **Metrics:** Programmatic completion checks and partial-credit checkpoints where defined.
- **Resources:** R3–R5; multi-service Docker deployment, browser, shell, and substantial wall time.
- **Strengths:** Integrates heterogeneous tools into realistic workplace goals and exposes long-horizon coordination failures.
- **Risks:** One-company simulation limits domain breadth; environment setup and evaluator maintenance are substantial; aggregate completion can hide harmful side effects.
- **Best use:** Full-system evaluation of workplace agents and cross-tool orchestration; pair with targeted diagnostics.
- **Sources:** [paper](https://arxiv.org/html/2412.14161v2), [project](https://the-agent-company.com/), [code](https://github.com/TheAgentCompany/TheAgentCompany).

### TravelPlanner

- **Maturity/type:** Canonical planning/tool-use benchmark; ICML 2024.
- **Measures:** Information gathering and construction of feasible travel plans under hard, commonsense, and environment constraints.
- **Task/environment:** 1,225 curated planning intents and reference plans; a sandbox exposes tools backed by nearly four million travel records. Outputs cover transportation, meals, attractions, and accommodation.
- **Metrics:** Delivery within the action budget, commonsense-constraint pass, hard-constraint pass, and final plan pass. Report each component because full-pass is very sparse.
- **Resources:** R1–R2; local data/tool sandbox plus model calls.
- **Strengths:** Explicitly tests constraint satisfaction and tool-informed planning rather than prose plausibility.
- **Risks:** Domain-specific; static database and rigid constraints differ from live travel; exact formatting and evaluator assumptions can dominate.
- **Best use:** Planning algorithms, verifier-guided search, and constraint tracking. Pair with a dynamic replanning benchmark for adaptation claims.
- **Sources:** [paper](https://arxiv.org/abs/2402.01622), [project](https://osu-nlp-group.github.io/TravelPlanner/), [code](https://github.com/OSU-NLP-Group/TravelPlanner).

## Web and browser

### WebShop

- **Maturity/type:** Canonical simulated web-shopping benchmark; NeurIPS 2022.
- **Measures:** Search, product comparison, attribute grounding, navigation, and purchase decisions from natural-language goals.
- **Task/environment:** A reproducible shopping website built from about 1.18 million products and 12,087 crowd-authored instructions.
- **Metrics:** Exact success and shaped reward based on matching requested attributes.
- **Resources:** R2; local website and browser/text interface.
- **Strengths:** Easy to deploy, reproducible, and useful for RL or planning ablations.
- **Risks:** Narrow synthetic environment, templated goals, simplified checkout, and likely saturation. Shaped reward may not correspond to real shopping quality.
- **Best use:** Cheap web-agent regression and planning/tool-learning studies, not a frontier standalone claim.
- **Sources:** [paper](https://papers.nips.cc/paper_files/paper/2022/hash/82ad13ec01f9fe44c01cb91814fd7b8c-Abstract-Conference.html), [project](https://webshop-pnlp.github.io/), [code](https://github.com/princeton-nlp/webshop).

### Mind2Web

- **Maturity/type:** Canonical static/offline web-action diagnostic; NeurIPS 2023.
- **Measures:** Mapping instructions and page observations to element selection and actions across unseen tasks, websites, and domains.
- **Task/environment:** 2,350 tasks collected from 137 real websites in 31 domains; demonstration traces support cross-task, cross-website, and cross-domain splits.
- **Metrics:** Element/action accuracy and step success under offline replay.
- **Resources:** R1; dataset and model inference.
- **Strengths:** Broad real-site diversity and useful controlled generalization splits.
- **Risks:** No live execution, recovery, compounding errors, or state changes. Website snapshots age, and action matching can reject alternative valid paths.
- **Best use:** Web grounding/action prediction diagnostic; never present as full browser-agent success.
- **Sources:** [paper](https://proceedings.neurips.cc/paper_files/paper/2023/hash/5950bf290a1570ea401bf98882128160-Abstract-Datasets_and_Benchmarks.html), [project](https://osu-nlp-group.github.io/Mind2Web/), [code](https://github.com/OSU-NLP-Group/Mind2Web).

### WebArena

- **Maturity/type:** Canonical/domain-standard interactive web benchmark; ICLR 2024.
- **Measures:** Multi-step navigation, reasoning, state-changing actions, and cross-site workflows in realistic self-hosted websites.
- **Task/environment:** 812 benchmark examples derived from task templates over functional sites such as shopping, social forum, development, content management, and mapping services.
- **Metrics:** Programmatic functional correctness based on final website state, URL/content, or task-specific checks.
- **Resources:** R3; multi-site Docker stack, browser automation, resets, and significant storage/RAM.
- **Strengths:** Reproducible websites and execution-based evaluation made it a central browser-agent benchmark.
- **Risks:** Setup fragility, evaluator blind spots/reward hacking, finite templates, and increasing exposure. Candidate scores depend strongly on observation representation and browser harness.
- **Best use:** Reproducible browser planning and action evaluation. Audit evaluators and report harness/version.
- **Sources:** [paper](https://openreview.net/forum?id=oKn9c6ytLx), [code](https://github.com/web-arena-x/webarena).

### VisualWebArena

- **Maturity/type:** Domain-standard multimodal extension of WebArena; ACL 2024.
- **Measures:** Visual grounding, screenshot understanding, and execution of tasks whose solution depends on images or layout.
- **Task/environment:** 910 tasks over three realistic self-hosted sites: classifieds, shopping, and social forum, using both screenshot and text/DOM observations.
- **Metrics:** WebArena-style execution-based functional correctness.
- **Resources:** R3–R4; browser, multi-service stack, and vision-capable model.
- **Strengths:** Tests web information omitted by text-only DOM representations and supports controlled visual-agent comparison.
- **Risks:** Shares WebArena setup/evaluator risks; visual encoding, screenshot resolution, and coordinate action policy materially affect results.
- **Best use:** Multimodal browser agents and visual-grounding improvements under stateful execution.
- **Sources:** [paper](https://aclanthology.org/2024.acl-long.50/), [code](https://github.com/web-arena-x/visualwebarena).

### WorkArena and WorkArena++

- **Maturity/type:** Domain-standard enterprise-browser family; ICML 2024 and NeurIPS 2024.
- **Measures:** Knowledge work in ServiceNow, including form filling, list filtering, data retrieval, navigation, and compositional workflows.
- **Task/environment:** WorkArena introduced a few dozen atomic tasks; WorkArena++ expands to 682 realistic workflows composed from atomic capabilities. Releases may differ in atomic-task counts.
- **Metrics:** Programmatic state checks and task success; analyze atomic vs compositional performance.
- **Resources:** R3–R6; browser plus configured ServiceNow instance or supported hosted setup.
- **Strengths:** Real enterprise software and compositional task structure expose long-horizon and UI-generalization failures.
- **Risks:** ServiceNow-specific construct, account/instance requirements, version drift, and potential dependence on BrowserGym configuration.
- **Best use:** Enterprise browser agents, compositional planning, and cross-task transfer.
- **Sources:** [WorkArena paper](https://arxiv.org/html/2403.07718v5), [project](https://servicenow.github.io/WorkArena/), [code](https://github.com/ServiceNow/workarena), [WorkArena++ paper](https://proceedings.neurips.cc/paper_files/paper/2024/file/0b82662b6c32e887bb252a74d8cb2d5e-Paper-Datasets_and_Benchmarks_Track.pdf).

### AssistantBench

- **Maturity/type:** Domain-standard live-web information-work benchmark; EMNLP 2024.
- **Measures:** Autonomous information retrieval and synthesis for realistic, time-consuming user tasks.
- **Task/environment:** 214 tasks requiring navigation across more than 525 pages and 258 websites.
- **Metrics:** Automatic final-answer evaluation; add citation support and trajectory review.
- **Resources:** R6; live browser/search and potentially paid APIs.
- **Strengths:** Real-world breadth and tasks that are difficult to answer from one page.
- **Risks:** Website and answer drift, unavailable pages, search-engine confounds, contamination, and limited measurement of side effects because tasks are primarily retrieval-oriented.
- **Best use:** Open-web research assistants when runs are time-stamped and evidence is archived.
- **Sources:** [paper](https://aclanthology.org/2024.emnlp-main.505/), [project](https://assistantbench.github.io/), [code](https://github.com/oriyor/assistantbench).

### Online-Mind2Web

- **Maturity/type:** Frontier live-web execution benchmark; COLM 2025.
- **Measures:** End-to-end browser task completion on live websites, including compounding errors and recovery.
- **Task/environment:** 300 verified tasks across 136 live websites in the published release; later maintenance updated invalid and CAPTCHA-affected tasks.
- **Metrics:** Automatic WebJudge and human evaluation of task completion.
- **Resources:** R6; live web, browser automation, rate/CAPTCHA handling, and human audit.
- **Strengths:** Converts offline Mind2Web-style intent diversity into real execution.
- **Risks:** Poor temporal reproducibility, changing sites, bot defenses, regional differences, and judge drift. Scores from different dates are not directly comparable.
- **Best use:** Ecological-validity stress test after a reproducible local web benchmark.
- **Sources:** [paper](https://arxiv.org/html/2504.01382v4), [code](https://github.com/OSU-NLP-Group/Online-Mind2Web), [dataset](https://huggingface.co/datasets/osunlp/Online-Mind2Web).

### BrowseComp

- **Maturity/type:** Frontier/canonical hard web-research benchmark; OpenAI 2025.
- **Measures:** Finding difficult, obscure facts through persistent multi-hop browsing and synthesis.
- **Task/environment:** 1,266 human-designed questions with short, unambiguous answers and deliberately hard-to-find evidence on the public web.
- **Metrics:** Exact/normalized final-answer accuracy; track citations, search/tool cost, and evidence validity separately.
- **Resources:** R6; web search/browser and potentially substantial context/tool budget.
- **Strengths:** High difficulty and low shortcutability at release; useful for inference-time search/scaling research.
- **Risks:** Final answers do not validate the trajectory; public questions/evidence can become contaminated; search index and page drift confound results.
- **Best use:** Deep web-retrieval agents. Pair with a fixed-corpus variant or archived evidence for reproducibility.
- **Sources:** [official benchmark](https://openai.com/index/browsecomp/).

### BrowseComp-Plus

- **Maturity/type:** Frontier fixed-corpus retrieval-agent diagnostic; ACL 2026.
- **Measures:** Retrieval and evidence synthesis while controlling the underlying corpus.
- **Task/environment:** Recasts BrowseComp-like tasks against a curated corpus of roughly 100,000 human-verified documents with supporting and hard-negative evidence.
- **Metrics:** Answer accuracy plus retrieval/evidence metrics supported by the release.
- **Resources:** R1–R3 depending on local index and retriever.
- **Strengths:** More reproducible than live-web browsing and enables controlled retriever, reranker, and agent ablations.
- **Risks:** Corpus-bound performance may not transfer to live search; inherits aspects of BrowseComp question distribution.
- **Best use:** Causal studies of retrieval agents and fixed-corpus baselines for BrowseComp-style work.
- **Sources:** [paper](https://arxiv.org/abs/2508.06600), [code](https://github.com/texttron/BrowseComp-Plus).

### BrowseComp-V3

- **Maturity/type:** Frontier watchlist; 2026 preprint.
- **Measures:** Multimodal, cross-source, multi-hop browsing with attention to process quality.
- **Task/environment:** 300 questions requiring evidence across text and visual sources on the searchable public web.
- **Metrics:** Final task success plus a process-oriented score in the published framework.
- **Resources:** R6; multimodal browser/search stack and judge/evidence review.
- **Strengths:** Extends hard web research beyond text-only answer retrieval.
- **Risks:** Very new, live-web drift, judge validity, and limited independent replication.
- **Best use:** Stress test for mature deep-research agents, not the only benchmark in a paper.
- **Sources:** [paper](https://arxiv.org/abs/2602.12876), [code](https://github.com/Halcyon-Zhang/BrowseComp-V3).

## Computer and GUI

### OSWorld 1.x

- **Maturity/type:** Canonical/domain-standard computer-use benchmark; NeurIPS 2024.
- **Measures:** Visual grounding, mouse/keyboard control, file I/O, application use, browser use, and cross-app planning on real operating systems.
- **Task/environment:** 369 tasks in the original collection; many reports use 361 tasks after excluding a small manually evaluated/Google Drive subset. Ubuntu is the primary environment, with supplementary Windows tasks.
- **Metrics:** Task-specific execution evaluators over final OS/app state; some tasks require manual handling.
- **Resources:** R4; VM or supported virtualization/cloud image, browser, assets, snapshots, and long wall time.
- **Strengths:** Real applications and a unified visual interaction interface established a central CUA benchmark.
- **Risks:** Version-sensitive images/assets, fragile third-party websites, evaluator coverage, security exposure, and high variance. Accessibility-tree vs screenshot interfaces are not comparable.
- **Best use:** Full computer-use systems. Pin code, task manifest, image, assets, and website services.
- **Sources:** [paper](https://arxiv.org/abs/2404.07972), [project](https://os-world.github.io/), [code](https://github.com/xlang-ai/osworld).

### OSWorld 2.0

- **Maturity/type:** Frontier long-horizon professional computer-use benchmark; 2026.
- **Measures:** Sustained work over hundreds of actions, cross-application workflows, artifact creation, and recovery over tasks comparable to skilled human work.
- **Task/environment:** 108 workflows; published descriptions report a median skilled-human duration near 1.6 hours and agent trajectories averaging hundreds of tool calls. It uses pinned self-hosted web services and desktop applications.
- **Metrics:** Binary completion at a large action budget plus partial checkpoints.
- **Resources:** R4–R5; VM image, assets, self-hosted services, large step/time budgets, and extensive logging.
- **Strengths:** Directly targets horizon and professional-work gaps left by OSWorld 1.x.
- **Risks:** Extremely expensive, new, and sensitive to exact release. Partial-credit checkpoint weights require audit.
- **Best use:** Frontier stress test after OSWorld 1.x or a smaller diagnostic. Use one official release bundle consistently; the project recommends release-aligned code/tasks/assets/websites/image.
- **Sources:** [paper](https://arxiv.org/abs/2606.29537), [code](https://github.com/xlang-ai/OSWorld-V2).

### AndroidWorld

- **Maturity/type:** Domain-standard mobile agent benchmark; ICLR 2025.
- **Measures:** Natural-language task completion in real Android apps through taps, swipes, typing, and system actions.
- **Task/environment:** About 116 tasks across 20 apps in the paper/release family; tasks are dynamically parameterized to produce many instances with initialization, checking, and teardown logic.
- **Metrics:** Programmatic success based on device/app state.
- **Resources:** R4; Android emulator, app packages, ADB/controller, and snapshots.
- **Strengths:** Dynamic task generation reduces memorization and supports reproducible stateful evaluation.
- **Risks:** Android/app-version specificity, emulator flakiness, UI animation/timing, and differing task counts across releases.
- **Best use:** Mobile-use agents, visual grounding under execution, and dynamic-instance generalization.
- **Sources:** [paper](https://arxiv.org/abs/2405.14573), [project](https://google-research.github.io/android_world/), [code](https://github.com/google-research/android_world).

### Windows Agent Arena

- **Maturity/type:** Domain-standard Windows CUA benchmark; ICML 2025.
- **Measures:** Visual desktop control across office tools, browser, OS settings, development, media, and utility applications.
- **Task/environment:** 154 tasks in a Windows VM spanning applications such as Office, browser, VS Code, VLC, and Notepad. The framework supports parallel cloud evaluation.
- **Metrics:** Programmatic task success over final application/OS state.
- **Resources:** R4–R5; Windows VM/licensing, snapshots, optional Azure infrastructure.
- **Strengths:** Covers an important commercial desktop ecosystem and enables scalable parallel runs.
- **Risks:** Cloud/licensing cost, application version sensitivity, environment reset complexity, and limited comparability with Ubuntu-centric CUA results.
- **Best use:** Windows-native enterprise or productivity agents.
- **Sources:** [paper](https://openreview.net/forum?id=W9s817KqYf), [project](https://microsoft.github.io/WindowsAgentArena/), [code](https://github.com/microsoft/WindowsAgentArena).

### ScreenSpot-Pro

- **Maturity/type:** Frontier static GUI-grounding diagnostic; 2025.
- **Measures:** Locating small, dense, professional UI targets from natural-language instructions.
- **Task/environment:** 1,581 instructions on unique screenshots from 23 applications, five industries, and three operating systems.
- **Metrics:** Coordinate or bounding-box grounding accuracy under the official tolerance.
- **Resources:** R1; image dataset and vision model.
- **Strengths:** Cheap, focused test of a major computer-agent bottleneck using professional interfaces.
- **Risks:** No sequential planning, action consequences, scrolling, recovery, or dynamic state. Coordinate preprocessing can change scores.
- **Best use:** Diagnostic or ablation for visual grounding; pair with OSWorld/AndroidWorld for end-to-end claims.
- **Sources:** [paper](https://arxiv.org/abs/2504.07981), [code](https://github.com/likaixin2000/screenspot-pro-gui-grounding).

### OSWorld-MCP

- **Maturity/type:** Frontier hybrid GUI/tool benchmark; ICLR 2026.
- **Measures:** Choosing between direct GUI control and structured MCP tools while completing computer tasks.
- **Task/environment:** Extends OSWorld with 158 high-quality tools across seven applications and a mixed GUI–MCP action space.
- **Metrics:** Task success plus tool-invocation/path analysis.
- **Resources:** R4–R5; OSWorld setup plus MCP servers and schemas.
- **Strengths:** Directly evaluates interface selection and hybrid action policies, an important production-agent design choice.
- **Risks:** New, setup-heavy, and tool coverage may favor tasks aligned with provided APIs. Results depend on tool descriptions and routing policy.
- **Best use:** GUI/API routing, tool discovery, and hybrid computer-use systems.
- **Sources:** [paper](https://arxiv.org/abs/2510.24563), [code](https://github.com/X-PLUG/OSWorld-MCP).

## Infrastructure and evaluator resources

### BrowserGym

- **Type:** Infrastructure, not one benchmark score.
- **Role:** Provides a common browser-agent API and integrations for MiniWoB++, WebArena, VisualWebArena, WorkArena, AssistantBench, WebLINX, and related task sets.
- **Use:** Standardize browser observations/actions and reduce harness duplication. Always name the underlying benchmark, BrowserGym version, action set, observation mode, and task release.
- **Risk:** A shared harness does not make scores comparable when task versions, budgets, browser state, or observation representations differ.
- **Source:** [code](https://github.com/ServiceNow/BrowserGym).

### AgentRewardBench

- **Maturity/type:** Frontier evaluator benchmark; 2025.
- **Measures:** Whether automatic judges correctly assess web-agent trajectories for success, side effects, and repetitive behavior.
- **Task/environment:** 1,302 expert-reviewed trajectories drawn from five web benchmarks and four agent/model sources.
- **Metrics:** Judge agreement and error across trajectory labels; inspect false positives and false negatives per benchmark.
- **Resources:** R1–R2 plus judge API calls.
- **Strengths:** Evaluates the measurement layer directly and shows that neither rule-based nor one LLM judge is uniformly reliable.
- **Risks:** Judge validity may shift with new models and trajectory distributions; it does not measure agent capability itself.
- **Best use:** Selecting/calibrating a web-agent evaluator and auditing claimed leaderboard gains.
- **Sources:** [paper](https://arxiv.org/abs/2504.08942), [project](https://agent-reward-bench.github.io/).

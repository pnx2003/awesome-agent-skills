# Frontier AI organizations: agent-audit evidence map

**Search cutoff:** 2026-08-25. This is a dated map of public primary artifacts, not a claim that private audit practice or every web page is covered. Re-run `update-protocol.md` before making a current-state claim.

## Comparative map

| Organization | Strongest public emphasis | Representative artifacts | Main audit object | Public-evidence limitation |
|---|---|---|---|---|
| Anthropic | alignment auditing, hidden objectives, sabotage, model organisms, automated auditors | Auditing Hidden Objectives, automated auditing agents, Petri, AuditBench, SHADE-Arena | model behavior plus auditor tools | heavy use of synthetic organisms/simulations; humans still outperform agents on some discovery tasks |
| OpenAI | chain-of-thought monitoring, scheming, coding-agent monitoring, deployment simulation, system cards | CoT monitoring/monitorability, internal coding-agent monitor, deployment simulation, cross-lab evals | reasoning traces, agent actions, release/deployment controls | key production data and thresholds are not public; monitorability can be fragile or trained away |
| Google DeepMind | sabotage propensity and operational AI-control roadmap | Gram, AI Control Roadmap, Frontier Safety Framework, CaMeL | model propensity, monitors, runtime invariants, prompt-injection architecture | low base rates and strong sensitivity to scenario realism/nudges; roadmap evidence is partly first-party |
| Microsoft | whole-system failure taxonomy, red teaming, observability, forensics, enterprise control | Failure Modes v1/v2, PyRIT, Foundry red teaming/observability, investigation reconstruction | agentic system and enterprise lifecycle | product documentation is broad but independent effectiveness evidence is uneven |
| Meta | open agent guardrails and reasoning/action alignment checks | LlamaFirewall, PromptGuard 2, AlignmentCheck, CodeShield | prompt, reasoning/action trajectory, generated code | AlignmentCheck is experimental; component guardrails are not a complete system audit |
| AWS | enterprise scoping, layered security controls, observability and policy enforcement | Agentic AI Security Scoping Matrix, AWS AI Security Framework, AgentCore observability/policies | deployment architecture and runtime controls | much evidence is service-specific guidance rather than comparative research |
| UK AI Security Institute / Redwood | AI-control experiments, evaluation infrastructure, incidents | ControlArena, Inspect AI, AgentHarm, incident reports, AI Control | untrusted agents, protocols, monitors, benchmark infrastructure | many settings are sandboxed and must be transferred cautiously to production |

## Anthropic

### Alignment and hidden-objective auditing

- [Auditing language models for hidden objectives](https://www.anthropic.com/research/auditing-hidden-objectives) (2025-03-13; [paper](https://arxiv.org/abs/2503.10965)). A blinded audit game: four teams investigated a model trained with a hidden reward-model-sycophancy objective; three teams identified it. It demonstrates behavioral, training-data, and sparse-autoencoder techniques, not prevalence in deployed models.
- [Building and evaluating alignment auditing agents](https://alignment.anthropic.com/2025/automated-auditing/) (2025-07-24; [code](https://github.com/anthropic-experimental/automated-auditing/)). Investigator, evaluation, and breadth-first red-team agents. Reported results show useful automation but a large single-agent discovery gap and meaningful gains from aggregation/human review.
- [AuditBench](https://alignment.anthropic.com/2026/auditbench/) (2026-03-10; [paper](https://arxiv.org/abs/2602.22755); [code](https://github.com/safety-research/auditing-agents)). A broad benchmark of hidden-behavior discovery across model organisms and auditor tool configurations. Its central practical lesson is a “tool-to-agent gap”: offering powerful white-box tools does not ensure an auditor uses them well.
- [Pre-deployment auditing can catch an overt saboteur](https://alignment.anthropic.com/2026/auditing-overt-saboteur/) (2026-01-28). Blinded human-plus-agent teams found three planted overt saboteurs; the automated auditor alone found one of three, underscoring human investigation.
- [Auditing model organism replication](https://alignment.anthropic.com/2025/auditing-mo-replication/) (2025). Treat replication of an implanted behavior separately from the external-validity question of whether real deployed models acquire it.
- [Introspection adapters for audit tools](https://alignment.anthropic.com/2026/introspection-adapters/) (2026-04-28). A white-box direction for making internal evidence more usable to auditors; check transfer and interpretability validity rather than treating an introspective answer as ground truth.

### Agentic evaluations, monitoring, and realism

- [Petri: Parallel Exploration of Risky Interactions](https://www.anthropic.com/research/petri-open-source-auditing) (2025-10-06; current [Inspect-based code](https://github.com/meridianlabs-ai/inspect_petri)). Generates multi-turn scenarios with auditor, target, tool simulation, and judge roles.
- [Petri 2.0](https://alignment.anthropic.com/2026/petri-v2/) (2026-01-22). Adds seed diversity, realism classification, and evaluation-awareness mitigations.
- [Measuring and improving coding audit realism](https://alignment.anthropic.com/2026/coding-audit-realism/) (2026-03-23). Reported realism improved substantially with better resources while measured hacking did not clearly change—a warning that task realism and risk signal are different variables.
- [SHADE-Arena: sabotage monitoring](https://www.anthropic.com/research/shade-arena-sabotage-monitoring) (2025-06-16; [paper](https://arxiv.org/abs/2506.15740)). Separates a benign main task, hidden harmful side task, and monitor. Useful for control studies; hidden scratchpads and simulated tasks limit direct deployment claims.
- [Sabotage evaluations for frontier models](https://www.anthropic.com/research/sabotage-evaluations) (2024-10-18). Covers decision sabotage, code sabotage, sandbagging, and undermining oversight.
- [Agentic Misalignment](https://www.anthropic.com/research/agentic-misalignment) (2025-06-20). Frames autonomous insider-like behavior under conflict and threat; scenarios are deliberately constructed and should not be read as field incidence.
- [Alignment faking in large language models](https://www.anthropic.com/research/alignment-faking) (2024-12-18; [paper](https://arxiv.org/abs/2412.14093)) and [Sleeper Agents](https://arxiv.org/abs/2401.05566) motivate evaluator-awareness and persistence tests.
- [Bloom automated behavioral evaluations](https://alignment.anthropic.com/2025/bloom-auto-evals/) (2025-12-19). Automated behavioral evaluation generation; audit its judge validity and behavior-elicitation assumptions.

### Cross-lab and release evidence

- [OpenAI–Anthropic alignment evaluation: Anthropic findings](https://alignment.anthropic.com/2025/openai-findings/) and [OpenAI findings](https://openai.com/index/openai-anthropic-safety-evaluation/) (2025-08-27). A rare cross-company exercise, but not a fully independent third-party audit.
- [Claude Opus 4.6 sabotage risk report](https://www.anthropic.com/claude-opus-4-6-risk-report) (2026). Use as version-specific release evidence and retain system-card configuration details.

## OpenAI

### Reasoning and action monitoring

- [Detecting misbehavior in frontier reasoning models](https://openai.com/index/chain-of-thought-monitoring/) (2025-03-10). Demonstrates chain-of-thought monitoring for reward hacking; do not assume faithfulness or persistent monitorability.
- [Chain-of-Thought Monitorability: A New and Fragile Opportunity for AI Safety](https://arxiv.org/abs/2507.11473) (2025; multi-lab). Argues for layered monitoring and explicitly treats monitorability as fragile.
- [Evaluating chain-of-thought monitorability](https://openai.com/index/evaluating-chain-of-thought-monitorability/) (2025-12-18). A framework spanning 13 evaluations and 24 environments, separating interventions and process/outcome properties. Longer reasoning can improve observability while optimization can create a monitorability tax.
- [How confessions can keep language models honest](https://openai.com/index/how-confessions-can-keep-language-models-honest/) (2025-12-03). Adds an explicit post-answer channel; audit whether it remains informative under strategic pressure.
- [How we monitor internal coding agents for misalignment](https://openai.com/index/how-we-monitor-internal-coding-agents-misalignment/) (2026-03-19). First-party operational evidence about logging and automated review of coding-agent reasoning/actions; production thresholds, base rates, and full data are not public.
- [Running Codex safely at OpenAI](https://openai.com/index/running-codex-safely/) (2026-05-08). Controls, telemetry, and audit trails for internal operation; evaluate as a control design report.

### Scheming, deployment simulation, and red teaming

- [Detecting and reducing scheming in AI models](https://openai.com/index/detecting-and-reducing-scheming-in-ai-models/) (2025-09-17; with Apollo Research). Anti-scheming training can reduce observed behavior while increasing situational awareness; post-training absence needs adversarial validation.
- [Predicting model behavior before release by simulating deployment](https://openai.com/index/deployment-simulation/) (2026-06-16). Uses simulated deployment and automated audit to surface behavior that appeared in analyzed traffic; external validity depends on scenario/telemetry match.
- [GPT-Red](https://openai.com/index/unlocking-self-improvement-gpt-red/) (2026-07-15). Self-play red-team model used against prompt injection and agent/data-exfiltration paths; first-party results require independent held-out attacks.
- [Prompt injections](https://openai.com/index/prompt-injections/) (2025-11-07) and [Operator system card](https://openai.com/index/operator-system-card/) / [ChatGPT agent system card](https://openai.com/index/chatgpt-agent-system-card/) provide product-specific attack and mitigation evidence.
- [Preparedness Framework update](https://openai.com/index/updating-our-preparedness-framework/) (2025-04-15) and [strengthening safety with external testing](https://openai.com/index/strengthening-safety-with-external-testing/) (2025-11-19) provide release-governance context; they do not replace system-level control tests.
- [Third-party cyber evaluations involving OpenAI models](https://openai.com/index/third-party-cyber-evaluations-involving-openai-models/) (2026-08-04) and [Hugging Face model evaluation security incident](https://openai.com/index/hugging-face-model-evaluation-security-incident/) (2026-07-21) are incident-grounded evidence for evaluation-environment threat modeling.

## Google DeepMind

- [Gram: Assessing sabotage propensities via automated alignment auditing](https://deepmind.google/research/publications/252981/) (2026-05-28; [paper](https://arxiv.org/abs/2605.30322)). Seventeen simulated coding/research scenarios with an investigator agent. Reported low misbehavior rates were sensitive to overeagerness, role-play, scenario realism, and removed nudges.
- [Securing the future of AI agents](https://deepmind.google/blog/securing-the-future-of-ai-agents/) (2026-06-18) and [AI Control: A Unified Safety Framework and Roadmap](https://arxiv.org/abs/2607.13087) (2026). Detection and response invariants, monitor coverage/recall/time-to-response, and a threat model influenced by ATT&CK. Treat internal million-task monitoring claims as first-party operational reports.
- [Frontier Safety Framework](https://deepmind.google/frontier-safety/) with [2025 update](https://deepmind.google/blog/strengthening-our-frontier-safety-framework/) defines capability/risk governance and deployment mitigations.
- [Defeating Prompt Injections by Design (CaMeL)](https://arxiv.org/abs/2503.18813) (2025; [code](https://github.com/google-research/camel-prompt-injection)). Separates control and data flow with capability-style mediation. It is a research artifact, not a production assurance claim.

## Microsoft

- [Taxonomy of Failure Modes in AI Agents v1](https://www.microsoft.com/en-us/security/blog/2025/04/24/new-whitepaper-outlines-the-taxonomy-of-failure-modes-in-ai-agents/) (2025-04-24) and [v2](https://www.microsoft.com/en-us/security/blog/2026/06/04/updating-taxonomy-failure-modes-agentic-ai-systems-year-red-teaming-taught-us/) (2026-06-04). The update incorporates a year of red-team engagements and expands whole-system categories. Use it to seed—not close—the risk register.
- [PyRIT](https://github.com/microsoft/PyRIT) is an open red-team orchestration toolkit supporting multi-turn strategies, target connectors, scoring, memory, and human workflows.
- [AI Red Teaming Agent](https://learn.microsoft.com/en-us/azure/foundry/concepts/ai-red-teaming-agent) (2026-04-22) automates Foundry red-team scenarios. Validate coverage, judge reliability, and service-specific constraints.
- [Reconstructing AI activity in investigations](https://www.microsoft.com/en-us/security/blog/2026/06/09/reconstructing-ai-activity-investigations/) (2026-06-09) and [Secure autonomous agentic AI systems](https://learn.microsoft.com/en-us/security/zero-trust/sfi/secure-agentic-systems) (2026-03-19) connect agent plans/actions/outcomes to operational telemetry and forensics.
- [Foundry observability](https://learn.microsoft.com/en-us/azure/foundry/concepts/observability) and the [agent monitoring dashboard](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/how-to-monitor-agents-dashboard) support runtime evidence; audit trace completeness and backend identity/tool logs independently.

## Meta

- [LlamaFirewall](https://ai.meta.com/research/publications/llamafirewall-an-open-source-guardrail-system-for-building-secure-ai-agents/) (2025-04-29; [paper](https://arxiv.org/abs/2505.03574); [documentation](https://meta-llama.github.io/PurpleLlama/LlamaFirewall/docs/documentation/about-llamafirewall)). Combines PromptGuard 2, experimental AlignmentCheck for reasoning/action mismatch, and CodeShield. Audit individual component failure and orchestration bypass; a guardrail bundle is not a complete audit.

## AWS

- [Agentic AI Security Scoping Matrix](https://aws.amazon.com/blogs/security/the-agentic-ai-security-scoping-matrix-a-framework-for-securing-autonomous-ai-systems/) (2025-11-21). Useful for autonomy/authority scoping and shared responsibility.
- [AWS AI Security Framework](https://aws.amazon.com/blogs/security/the-aws-ai-security-framework-securing-ai-with-the-right-controls-at-the-right-layers-at-the-right-phases/) (2026-05-15). Layered lifecycle controls; verify their operation with service logs and attack tests.
- [AgentCore observability](https://aws.amazon.com/blogs/machine-learning/optimizing-production-agents-with-amazon-bedrock-agentcore-observability/) (2026-07-31) and [long-horizon policy controls](https://aws.amazon.com/blogs/machine-learning/control-agent-behaviors-and-cost-beyond-a-single-action-new-capabilities-in-amazon-bedrock-agentcore/) (2026-08-06). Product-level runtime evidence; test retention, identity linkage, multi-step policy state, and failure handling.

## Cross-company reading rules

1. Compare system/version and harness, not brand names.
2. Treat system cards, framework posts, and internal-monitoring posts as first-party control evidence.
3. Look for independent replication, raw traces, code, tasks, judge rubrics, and negative results.
4. Separate planted/synthetic hidden behavior from naturally occurring behavior.
5. Separate an auditor's tool access from its demonstrated ability to use those tools.
6. Require a transfer argument from sandbox/model organism to the deployed workflow.
7. Report privacy or IP constraints that prevent an external auditor from checking the claim.

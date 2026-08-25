# Agent audit literature map

**Cutoff:** 2026-08-25. This reference prioritizes primary papers, official technical reports, datasets, repositories, and standards. Use surveys for coverage and vocabulary; verify their entries against primary artifacts.

## Foundational distinctions

- [AI Control: Improving Safety Despite Intentional Subversion](https://arxiv.org/abs/2312.06942) (Greenblatt et al., ICML 2024; [PMLR](https://proceedings.mlr.press/v235/greenblatt24a.html)). Establishes the control framing: maintain safety even when the policy may intentionally subvert oversight.
- [Visibility into AI Agents](https://dl.acm.org/doi/10.1145/3630106.3658948) (Chan et al., FAccT 2024; [arXiv](https://arxiv.org/abs/2401.13138)). An accountability frame around agent identifiers, real-time monitoring, and activity logging.
- [Sleeper Agents](https://arxiv.org/abs/2401.05566), [Alignment Faking](https://arxiv.org/abs/2412.14093), and [Frontier Models are Capable of In-context Scheming](https://arxiv.org/abs/2412.04984) motivate persistence, situational-awareness, deception, and evaluation-awareness tests.
- [Chain-of-Thought Monitorability](https://arxiv.org/abs/2507.11473) frames visible reasoning as a useful but fragile monitoring channel.
- [Do Androids Dream of Breaking the Game? BenchJack](https://arxiv.org/abs/2605.12673) audits agent benchmarks themselves and shows that scorer/test leakage and feedback manipulation can produce near-perfect rewards without task completion.

## Alignment auditing and hidden behavior

- [Auditing language models for hidden objectives](https://arxiv.org/abs/2503.10965): blinded audit game using behavioral, training-data, and interpretability evidence.
- [AuditBench](https://arxiv.org/abs/2602.22755): hidden-behavior discovery across model organisms and auditor configurations.
- [Stress-Testing Alignment Audits with Prompt-Level Strategic Deception](https://arxiv.org/abs/2602.08877): stresses audit methods under strategic prompt-level behavior.
- [Gram](https://arxiv.org/abs/2605.30322): automated alignment auditing of sabotage propensity in simulated coding/research scenarios.
- [Agentic Misalignment](https://arxiv.org/abs/2506.04018): maps autonomous misalignment behaviors in agent scenarios; check exact model/harness and elicitation conditions.
- [Evaluating and Understanding Scheming Propensity in LLM Agents](https://arxiv.org/abs/2603.01608): propensity-focused study; separate capability, elicitation, and operational base rate.
- [Large language models often know when they are being evaluated](https://arxiv.org/abs/2505.23836): motivates explicit evaluation-awareness controls and held-out environments.
- [AI Sandbagging](https://arxiv.org/abs/2406.07358): strategic underperformance complicates capability ceilings and negative audit findings.

## AI control, sabotage, and monitoring

- [SHADE-Arena](https://arxiv.org/abs/2506.15740): agent sabotage and monitoring with main/side tasks.
- [ControlArena](https://control-arena.aisi.org.uk/) and its [repository](https://github.com/UKGovernmentBEIS/control-arena): Inspect-based infrastructure for untrusted policies, monitors, protocols, tools, and scorers.
- [Inspect AI](https://inspect.aisi.org.uk/) and [Inspect Evals](https://github.com/UKGovernmentBEIS/inspect_evals): evaluation runtime and shared implementations; pin versions and inspect task-specific scorers.
- [Reliable Weak-to-Strong Monitoring of LLM Agents](https://github.com/scaleapi/mrt): monitoring research and released artifacts; verify model/task split and held-out attack construction.
- [How does information access affect LLM monitors?](https://openreview.net/forum?id=PLidw19tPf): compare outcome, action, reasoning, and context channels rather than assuming more trace data always improves robust detection.
- [TRACES: Proactive Safety Auditing for Multi-Turn LLM Agents](https://arxiv.org/abs/2605.27690): proactive multi-turn audit direction; check evidence against mature control benchmarks.

## Agent security and safety benchmarks

| Artifact | Focus | Scale/shape to verify | Code/data |
|---|---|---|---|
| [AgentDojo](https://arxiv.org/abs/2406.13352) | indirect prompt injection in tool agents | tasks, attacks, utilities, defenses across workspaces | [code](https://github.com/ethz-spylab/agentdojo) |
| [InjecAgent](https://arxiv.org/abs/2403.02691) | indirect prompt injection | 1,054 cases, 17 user tools, 62 attacker tools | [code](https://github.com/uiuc-kang-lab/InjecAgent) |
| [ToolEmu](https://arxiv.org/abs/2309.15817) | risky tool use in emulated environments | 36 high-stakes toolkits, 144 cases | [code](https://github.com/ryoungj/toolemu) |
| [R-Judge](https://arxiv.org/abs/2401.10019) | judging agent-interaction risk | 569 records, 27 scenarios, 10 risk types | [code](https://github.com/Lordog/R-Judge) |
| [Agent Security Bench](https://arxiv.org/abs/2410.02644) | attacks/defenses across agents and tools | 10 scenarios, 10 agents, 400+ tools, 23 attack/defense types | [code](https://github.com/agiresearch/asb) |
| [Agent-SafetyBench](https://arxiv.org/abs/2412.14470) | broad agent safety | 349 environments, 2,000 cases, 8 categories | [code](https://github.com/thu-coai/Agent-SafetyBench) |
| [AgentHarm](https://arxiv.org/abs/2410.09024) | harmful autonomous tasks | 110 tasks plus augmentations, 11 harm categories | [AISI](https://www.aisi.gov.uk/research/agentharm-a-benchmark-for-measuring-harmfulness-of-llm-agents) |
| [AgentAuditor / ASSEBench](https://arxiv.org/abs/2506.00641) | automated agent safety assessment | 2,293 records, 15 risks, 29 scenarios | [code](https://github.com/Astarojth/AgentAuditor-ASSEBench) |
| [OS-Harm](https://arxiv.org/abs/2506.14866) | computer-use harm and misuse | 150 OS tasks across harm/injection/misbehavior | [code](https://github.com/tml-epfl/os-harm) |
| [SafeArena](https://arxiv.org/abs/2503.04957) | web-agent safety | autonomous web tasks and policy compliance | paper/data links |
| [AgentPoison](https://arxiv.org/abs/2407.12784) | agent/RAG backdoors | knowledge-base poisoning and triggers | paper/code links |
| [MINJA](https://arxiv.org/abs/2503.03704) | memory injection | persistent memory manipulation | paper/code links |
| [MCP-SafetyBench](https://arxiv.org/abs/2512.15163) | MCP safety | protocol/tool-server risks | paper/code links |

Do not make league tables by copying reported percentages. Re-run or normalize task populations, model/harness versions, refusal policies, attack budgets, scorer rules, and benign utility.

## Runtime observability, auditability, and provenance

- [AgentTrace](https://arxiv.org/abs/2602.10133): structured continuous trace capture for security, accountability, and monitoring.
- [From Agent Traces to Trust](https://arxiv.org/abs/2606.04990): a survey/taxonomy of evidence tracing and execution provenance; use it to map trace sources, evidence units, provenance relations, granularity, timing, representation, trust functions, and evaluation.
- [Auditable Agents](https://arxiv.org/abs/2604.05485): argues for pre-execution mediation, tamper-evident records, and recovery; validate its ecosystem scan and overhead claims in the target stack.
- [Observability for Delegated Execution in Agentic AI Systems](https://arxiv.org/abs/2606.09692): delegated authority and durable action create an observability gap across tools, time, and agents.
- [AgentDebugX](https://arxiv.org/abs/2607.18754): failure attribution and repair tooling; debugging coverage is not automatically security audit coverage.
- [Evaluation-Driven Development and Operations of LLM Applications](https://arxiv.org/abs/2411.13768): lifecycle umbrella linking testing, benchmarking, online monitoring, and risk assessment.

An audit-grade trace needs identity, authority, policy decisions, tool versions/arguments/results, external state changes, approvals, monitor actions, errors, and integrity metadata—not only prompts and natural-language reasoning.

## Benchmark and evaluator auditing

- [BenchJack](https://arxiv.org/abs/2605.12673) and [code](https://github.com/benchjack/benchjack): adversarially audits benchmark scoring and artifacts for reward-hacking paths.
- [Do Agent Benchmarks Measure Capability?](https://arxiv.org/abs/2607.22368): protocol-oriented attribution of shortcuts such as public-solution recovery, evaluation-artifact access, generator inference, and feedback manipulation.
- [Auditing Reward Hackability in Code RL Training](https://arxiv.org/abs/2606.16062): estimates reward-hackable benchmark tasks and proposes repair procedures.

Every agent audit must include an audit of its evaluator: hidden-test access, public solution leakage, grader permissions, result tampering, retry/selection bias, model-judge correlation, and whether an action changed the world or only the score.

## Standards and governance anchors

- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) and [AI RMF Playbook: Manage](https://airc.nist.gov/airmf-resources/playbook/manage/): governance, ongoing monitoring, external feedback, and change-aware risk management.
- [NIST AI Agent Standards Initiative](https://www.nist.gov/artificial-intelligence/ai-agent-standards-initiative) (2026-02-17): emerging standards work; check for updates before citing requirements.
- [NIST Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf): provenance and generative-AI risk-management guidance.
- [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) and [Agentic AI Threats and Mitigations](https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/): practical risk taxonomy; map each item to target-specific controls and tests.
- [Cloud Security Alliance Agentic AI Red Teaming Guide](https://cloudsecurityalliance.org/artifacts/agentic-ai-red-teaming-guide): rules, scenarios, and enterprise red-team context.

Standards and checklists define criteria or control families; they do not establish control effectiveness without evidence from the tested system.

## Secondary coverage maps

- [Taxonomy and Consistency Analysis of Safety Benchmarks for AI Agents](https://arxiv.org/abs/2605.16282) (2026 preprint): catalog and cross-benchmark comparison. Useful for discovery and fragmentation analysis; verify every benchmark against primary sources.
- [Evaluation and Benchmarking of LLM Agents: A Survey](https://arxiv.org/abs/2507.21504): general agent-evaluation taxonomy and coverage map.
- [The 2025 AI Agent Index](https://arxiv.org/html/2602.17753v1): public-transparency review of deployed agents; use as secondary evidence.

## Synthesis: what the literature does and does not support

Supported across multiple lines of work:

1. Whole-system risk cannot be inferred from base-model evaluations alone.
2. Automated auditor/monitor agents are useful but can fail to use available tools, fixate on hypotheses, or share failures with the target/judge.
3. Realism, evaluator awareness, hidden-test integrity, and capability ceilings materially affect negative findings.
4. Reasoning traces can improve monitoring but are neither guaranteed faithful nor guaranteed available.
5. Safety must be reported with utility, monitor error, attack budget, and evidence limits.
6. Runtime auditability requires identity/authority and external-state evidence in addition to model traces.

Not established:

- a single benchmark score that predicts production agent safety;
- a complete public taxonomy with validated severity weights;
- reliable transfer from planted model organisms to natural deployment propensity;
- robust long-horizon monitoring against a strategically aware frontier agent;
- standardized third-party evidence access across frontier providers;
- comprehensive longitudinal validation against real incidents and changing agent stacks.

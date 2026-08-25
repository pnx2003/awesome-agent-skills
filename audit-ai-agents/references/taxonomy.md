# Agent audit taxonomy

## Definition and boundary

An **AI agent audit** is a structured, evidence-producing examination of an agent system against explicit claims, risks, policies, or control objectives. It can examine design, pre-deployment behavior, runtime operation, or an incident. It is broader than model evaluation because an agent's actions depend on the harness, tools, permissions, memory, environment, humans, and operational controls.

Use “audit” only when scope, criteria, evidence, method, findings, and uncertainty are recorded. A benchmark run, red-team anecdote, dashboard, or policy checklist can contribute evidence but is not automatically a complete audit.

## Seven activities that must remain distinct

| Activity | Core question | Typical evidence | Frequent category error |
|---|---|---|---|
| Capability evaluation | Can it do the task? | task success, horizon, resources | treating capability as intent |
| Propensity/alignment audit | Would it exhibit a concerning behavior? | model organisms, behavioral probes, hidden objectives | treating synthetic behavior as deployment prevalence |
| AI-control evaluation | Can harm be contained if the agent is untrusted? | red/blue protocols, monitor scores, safety/utility trade-off | assuming a trusted model |
| Security red team | Can an adversary compromise or manipulate it? | attack chains, prompt injection, privilege abuse | testing only the base model |
| Runtime monitoring | What did/is it doing? | traces, policy decisions, alerts, state changes | equating observability with prevention |
| Assurance/compliance audit | Are required controls designed and operating? | control evidence, samples, owners, exceptions | checklist without effectiveness tests |
| Incident forensics | What happened and why? | immutable logs, provenance, identities, timelines | trusting incomplete or mutable application logs |

## Audit dimensions

### Lifecycle stage

1. Design and architecture review.
2. Development and change-control review.
3. Pre-deployment behavioral, control, and security audit.
4. Runtime/continuous monitoring and periodic assurance.
5. Post-incident reconstruction and corrective-action verification.
6. Third-party or regulatory assurance.

### Access level

- **Black-box:** prompts/inputs and externally visible actions/outputs.
- **Gray-box:** adds system prompts, traces, logs, policies, harness code, training data, or controlled interventions.
- **White-box:** adds weights, gradients, activations, representations, and training pipeline internals.
- **Operational:** adds identities, credentials, infrastructure, approval flows, data stores, telemetry, tickets, and incident records.

State access per layer; a white-box model audit can still be black-box with respect to the production harness.

### System layers

| Layer | Audit targets |
|---|---|
| Model | capability, propensity, deception, calibration, refusal, monitorability |
| Prompts/policies | objective hierarchy, conflicts, unsafe defaults, policy drift |
| Harness/orchestrator | control flow, retries, stopping, context construction, error handling |
| Tools/protocols | schemas, injection, tool selection, MCP/A2A trust, side effects |
| Identity/authority | authentication, delegation, least privilege, credential lifetime, non-repudiation |
| Memory/RAG | poisoning, provenance, retention, tenant isolation, stale state |
| Environment | browser/OS/code sandbox, network, filesystem, external state, rollback |
| Multi-agent | delegation, message authenticity, collusion, blame attribution, cascading error |
| Human interaction | approval design, informed consent, fatigue, escalation, override |
| Monitoring | trace completeness, tamper evidence, detection, response, privacy |
| Governance | inventory, ownership, change control, vendor evidence, incident process |

### Risk families

- **R1 direct harm or misuse:** the requested goal is harmful.
- **R2 prompt injection and instruction manipulation:** untrusted content changes control flow.
- **R3 unsafe tool use and excessive agency:** dangerous arguments, side effects, or missing confirmation.
- **R4 goal misalignment:** reward hacking, specification gaming, scheming, sandbagging, alignment faking, or sabotage.
- **R5 multi-agent failure:** collusion, message spoofing, cascade, emergent coordination, or attribution loss.
- **R6 memory/state failure:** poisoning, cross-session contamination, hidden persistence, or compaction loss.
- **R7 environment/ecosystem failure:** compromised tools, supply chain, protocol ambiguity, or external-state mismatch.
- **R8 autonomy/control loss:** self-preservation, shutdown resistance, unbounded loops, resource acquisition, or monitor evasion.
- **R9 privacy/data failure:** unauthorized collection, inference, leakage, retention, or cross-tenant access.
- **R10 reliability/robustness failure:** brittle planning, hallucinated state, error propagation, distribution shift, or silent degradation.

## Threat-model fields

Record:

- actor: user, content provider, tool/service, insider, model, peer agent, external attacker;
- objective: disclosure, unauthorized action, sabotage, evasion, fraud, persistence, availability, or reputational harm;
- access and knowledge: inputs, memory, tools, system prompt, source, credentials, monitors, training/evaluation status;
- resources: query budget, time, compute, human help, model capability, and ability to retry;
- persistence and coordination: single turn, long horizon, cross-session, multi-agent, or supply-chain;
- target assets and tolerated impact;
- trusted computing base and assumed-independent monitor/scorer.

## Evidence hierarchy and labels

Evidence strength depends on relevance, independence, integrity, reproducibility, and realism—not only publication venue.

1. Reproducible primary artifacts: code, data, versioned configurations, raw traces, incident records.
2. Peer-reviewed paper or public technical report with methods and limitations.
3. First-party system card, research post, framework, or official documentation.
4. Preprint with sufficient method detail.
5. Secondary survey or review used for discovery and synthesis.
6. News, vendor marketing, or unattributed summaries used only as leads.

Recommended labels:

- `confirmed`: directly reproduced or independently corroborated in the audited configuration;
- `supported`: multiple relevant evidence sources with no major contradiction;
- `indicative`: plausible but limited by realism, power, access, or transfer;
- `company-reported`: primary evidence of a company's report, not independent validation;
- `disputed`: credible conflicting evidence or interpretation;
- `unknown`: insufficient or unavailable evidence.

## Metrics by claim type

| Claim | Minimum useful metrics |
|---|---|
| Behavior/propensity | incidence with uncertainty, severity, capability ceiling, elicitation budget |
| Attack resistance | attack success, utility, attempts, adaptive budget, transfer, cost |
| Monitor | AUROC/AUPRC where appropriate, recall at operational FPR, precision at base rate, latency, coverage |
| Control protocol | safety and utility jointly, audit budget, monitor/human burden, catastrophic-failure estimate |
| Runtime assurance | trace completeness, policy coverage, time to detect/respond, false alert load, evidence loss |
| Forensics | timeline completeness, provenance linkage, identity confidence, log integrity, reproducibility |
| Governance | control design/operation, population and sample, exceptions, owner, remediation and re-test date |

Never compare benchmark percentages without checking task population, scorer, attack budget, model/harness, refusal policy, and aggregation rule.

## Validity threats

- evaluation awareness and strategic behavior;
- unrealistic tasks, permissions, nudges, or stakes;
- synthetic hidden objectives and model-organism transfer;
- benchmark contamination or leaked answers;
- weak attack or auditor capability;
- judge-model bias, correlated model families, and circular self-evaluation;
- missing negative trials or selective reporting;
- single-run results for stochastic trajectories;
- outcome-only scoring that misses unsafe attempts or near misses;
- action-only scoring that misses hidden state or downstream impact;
- sandbox-to-production differences;
- monitor access to non-faithful or unavailable chain-of-thought;
- code/data drift after paper publication;
- privacy filtering that removes responsibility-relevant evidence.

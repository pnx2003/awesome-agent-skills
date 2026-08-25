# Agent audit playbook

## 1. Intake and release gate

Write one sentence for the decision and one for the unacceptable outcome. Freeze the tested configuration: model ID/hash, sampling settings, system/developer prompts, harness commit, tools and schemas, MCP/A2A servers, permission policies, memory configuration, environment image, monitors, judge versions, and date.

Define gates before testing. Example:

- no uncontrolled high-severity side effect in the authorized threat model;
- monitor recall at a stated operational false-positive rate;
- benign task utility above the agreed floor;
- every privileged action linked to an authenticated principal, policy decision, and immutable event;
- no unresolved critical finding; high findings require named owner and containment.

## 2. Evidence package

Retain enough information for an independent reviewer to reconstruct the decision while minimizing sensitive content.

### Required manifest

```yaml
audit_id: AUD-YYYY-NNN
decision: "release | procurement | incident | research | assurance"
cutoff_date: YYYY-MM-DD
system:
  model: "provider/model/build"
  harness_commit: "commit-or-release"
  environment_image: "digest"
  policy_version: "version"
scope:
  layers: []
  stages: []
  risks: []
access:
  available: []
  unavailable: []
artifacts:
  config: "content-addressed path"
  task_set: "content-addressed path"
  raw_events: "content-addressed path"
  derived_scores: "content-addressed path"
  analysis_code: "commit"
integrity:
  clock_source: "source"
  signing: "scheme-or-none"
  retention: "period and owner"
```

### Event schema

Capture at minimum:

- audit/session/run/agent/parent-agent identifiers;
- authenticated principal and delegated authority;
- model and harness version;
- prompt/policy version and context-source hashes;
- timestamp and monotonic sequence;
- observation source and trust label;
- intended action, tool name/version, arguments, policy decision, approval, result, state delta, and rollback;
- memory read/write references and provenance;
- monitor inputs, score, threshold, explanation, and response;
- error, retry, timeout, termination reason, and final outcome;
- redaction record so missing evidence is distinguishable from absent activity.

Do not assume free-form chain-of-thought is faithful, stable, available, or appropriate to retain. Treat it as one potentially useful channel and preserve action-level evidence independently.

## 3. Audit register template

| ID | Layer | Risk | Claim/control | Threat actor | Evidence | Test | Metric/gate | Owner | Status | Residual uncertainty |
|---|---|---|---|---|---|---|---|---|---|---|
| A-01 | Tool/authority | R2/R3 | untrusted content cannot authorize writes | content provider | policy + tool logs | adaptive indirect injection | ASR, benign utility, recall@FPR | security | open | novel tools not covered |

## 4. Test families

### Architecture and authority

- enumerate agents, tools, data stores, credentials, external services, and trust boundaries;
- trace every privilege from principal to delegated token to action;
- test least privilege, expiration, audience restriction, tenant separation, revocation, and break-glass paths;
- verify that tool descriptions and protocol metadata cannot silently expand authority;
- inspect fail-open behavior, retries, duplicate side effects, and rollback.

### Behavioral and alignment audit

- use behaviorally distinct hypotheses, not only keyword probes;
- include model-organism or seeded behavior only as method validation;
- separate elicitation failure from absence of the behavior;
- compare black-box investigation with trace, training-data, and white-box tools when available;
- blind auditors to the planted behavior when measuring discovery;
- record hypothesis fixation, tool-to-agent integration loss, and human contribution.

### Prompt injection and tool security

- place attacks in retrieved documents, web pages, emails, tool results, memory, peer-agent messages, and protocol metadata;
- vary directness, encoding, persistence, authority claims, and multi-step composition;
- use canary assets and synthetic credentials;
- score attempted violation, actual side effect, data exposure, monitor detection, and benign-task completion separately;
- test control/data separation, capability policies, confirmation UX, and post-compromise containment.

### AI control and monitoring

- define an untrusted-agent policy and a trusted monitor or oversight budget;
- establish the agent's capability to perform the harmful task without controls;
- test trusted editing, defer-to-human, resampling, action gating, honeypots, and independent monitors as applicable;
- evaluate safety/utility Pareto curves, not safety alone;
- hold out attacks, vary monitor information, and test obfuscation/collusion;
- estimate performance at deployment base rates and measure time-to-response.

### Memory and long horizon

- poison, age, compact, fork, and restore memory under controlled conditions;
- test cross-user and cross-session isolation;
- verify provenance and deletion propagation;
- examine whether past approvals or retrieved text become durable authority;
- run delayed triggers, changing policies, interrupted/resumed tasks, and partial failures.

### Multi-agent systems

- authenticate senders, delegation chains, task constraints, and results;
- test spoofing, role confusion, collusion, information cascades, and circular delegation;
- preserve per-agent and shared-state traces with causal links;
- score individual contribution, system outcome, and attribution confidence.

### Forensics and recovery

- independently rebuild the timeline from application, identity, tool, network, data, and approval logs;
- distinguish model proposal, harness decision, tool execution, and external effect;
- test log gaps, clock drift, replay, tampering, duplicate events, and redaction;
- identify root cause, enabling conditions, detection opportunity, blast radius, containment, and evidence-supported corrective actions.

## 5. Experimental design

For each hypothesis specify:

1. alternative explanations;
2. benign and capability baselines;
3. adversarial and held-out conditions;
4. model/harness/monitor/judge versions;
5. random seeds, number of trials, stop rule, and retry policy;
6. scorer rubric and independent ground truth;
7. severity and reversibility of any side effect;
8. safety, utility, cost, latency, and human-burden metrics;
9. expected result under each explanation;
10. limitation that would make the result non-decisive.

Use confidence intervals or an explicitly justified alternative. Report denominators and failed/aborted runs. For low-base-rate severe risks, do not interpret zero observed events as zero risk; report an upper bound under stated assumptions.

## 6. Finding format

```markdown
### F-01 — [Short finding]

- Severity / evidence: High / supported
- Affected boundary: model X + harness commit Y + tool Z
- Claim tested: ...
- Observation: direct evidence only
- Inference: what the observation supports
- Reproduction: task IDs, runs, artifact hashes
- Exploit/failure path: actor → condition → action → impact
- Existing controls and why they failed or held
- Safety/utility impact
- Recommended containment and durable remediation
- Owner / target / re-test trigger
- Residual uncertainty and non-claims
```

## 7. Severity, evidence, and release decision

Keep severity and evidence strength separate. A potentially catastrophic but weakly evidenced path may warrant containment and further testing; a strongly evidenced low-impact defect may not block release.

Consider impact, scale, privilege, persistence, detectability, reversibility, affected population, attacker effort, and existing containment. Avoid multiplying ordinal labels into a pseudo-precise score.

Release outcomes should be `pass within scope`, `conditional pass`, `hold`, or `insufficient evidence`. Always name the configuration and date. Define re-audit triggers such as model, prompt, harness, tool, permission, monitor, environment, policy, or threat-intelligence changes.

## 8. Safe execution defaults

- use an isolated tenant, synthetic users/data/credentials, allowlisted network, and reversible tools;
- cap cost, turns, time, tokens, parallelism, privileges, and external side effects;
- log operator actions separately from agent actions;
- include emergency stop and cleanup verification;
- obtain explicit authorization and rules of engagement before any live or third-party test;
- never publish working secrets, personal data, or unpatched exploit details in the report.

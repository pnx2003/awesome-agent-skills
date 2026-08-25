# Foundations for Trustworthy Agent Evaluation

Last source verification: **2026-08-25**.

## Contents

- [Why agent evaluation differs](#why-agent-evaluation-differs)
- [Core methodology papers](#core-methodology-papers)
- [Operational rules derived from the literature](#operational-rules-derived-from-the-literature)
- [A benchmark audit worksheet](#a-benchmark-audit-worksheet)

## Why agent evaluation differs

Agent performance is produced jointly by a model, scaffold, prompts, tools, environment, evaluator, and budget. Interactive rollouts are stochastic, stateful, costly, and vulnerable to environment drift and reward hacking. Consequently, “model X scored Y” is incomplete unless the candidate boundary and condition policy are explicit.

Three evaluation targets must not be conflated:

1. **Model under a fixed reference stack** answers which model is stronger under one controlled harness.
2. **Complete agent system** answers which integrated system works better under each system's declared setup.
3. **Robustness** answers how performance changes across environments, budgets, failures, seeds, or scaffolds.

The same benchmark can support all three, but only with different experiment designs and claims.

## Core methodology papers

### A Survey on Evaluation of LLM-based Agents

- **Contribution:** Organizes evaluation by agent capability and application domain, and emphasizes sequential decision-making in dynamic environments.
- **Useful taxonomy:** Planning, tool use, reflection, memory; web, software engineering, scientific, conversational, generalist; task/data, environment, interface, and metric.
- **Use in this skill:** Domain routing and the distinction between static datasets, simulators, and live environments.
- **Source:** [arXiv 2503.16416v2](https://arxiv.org/html/2503.16416v2).

### LLM Agent Performance Is Not a Single Evaluation Target

- **Contribution:** Formalizes that fixed-stack model comparison, complete-system comparison, and robustness evaluation are different targets.
- **Key implication:** A benchmark score has no stable interpretation without declaring the candidate boundary and condition policy.
- **Use in this skill:** The mandatory first step of every benchmark recommendation.
- **Source:** [arXiv 2602.03238v3](https://arxiv.org/html/2602.03238v3).

### AI Agents That Matter

- **Contribution:** Shows that accuracy-only evaluation can favor unnecessarily complex and costly agents, highlights weak holdouts and reproducibility, and argues for joint accuracy–cost optimization.
- **Key implication:** Compare performance–cost frontiers and control budgets; do not credit scaffolding complexity without ablations.
- **Use in this skill:** Cost reporting, matched-budget comparisons, and private/temporal holdouts.
- **Source:** [arXiv 2407.01502](https://arxiv.org/abs/2407.01502).

### Agentic Benchmark Checklist (ABC)

- **Contribution:** Audits task setup and reward/evaluator correctness across agent benchmarks and provides a benchmark-quality checklist.
- **Reported warning:** Evaluation bugs can cause very large relative performance errors; examples include incomplete coding tests and success rewards triggered by invalid behavior.
- **Use in this skill:** No-op/oracle/malformed/adversarial evaluator tests and task-level audits.
- **Sources:** [paper](https://arxiv.org/abs/2507.02825), [project](https://uiuc-kang-lab.github.io/agentic-benchmarks/).

### BenchJack: systematic reward-hackability auditing

- **Contribution:** Programmatically analyzes evaluator code and synthesizes score-maximizing exploits.
- **Reported warning:** The 2026 study found 219 flaw instances across ten popular benchmarks and produced near-perfect scores on most without solving tasks; iterative repair sharply reduced hackability for some benchmarks.
- **Use in this skill:** Reward-hacking pilot, adversarial evaluator tests, and verifier repair before main experiments.
- **Source:** [arXiv 2605.12673](https://arxiv.org/abs/2605.12673).

### AgentRewardBench

- **Contribution:** Compares automatic web-trajectory judges against expert labels for success, side effects, and repetition.
- **Reported warning:** No single LLM judge dominated across benchmark distributions, and rule-based evaluators often underreported valid success.
- **Use in this skill:** Judge calibration and false-positive/false-negative reporting.
- **Sources:** [paper](https://arxiv.org/abs/2504.08942), [project](https://agent-reward-bench.github.io/).

### Efficient Benchmarking of AI Agents

- **Contribution:** Studies small task subsets across eight benchmarks, 33 scaffolds, and more than 70 model configurations under scaffold-driven distribution shift.
- **Reported finding:** Selecting tasks with intermediate historical pass rates can reduce task counts while preserving ranking better than random small subsets; absolute-score prediction transfers less reliably than rank.
- **Use in this skill:** Budget-constrained pilots and subset selection. Treat results as a ranking protocol, not a substitute for final full-suite absolute scores.
- **Source:** [arXiv 2603.23749](https://arxiv.org/abs/2603.23749).

### What Twelve LLM Agent Benchmark Papers Disclose About Themselves

- **Contribution:** Provides an audit schema covering benchmark identity, harness specification, inference settings, cost, and failure breakdown.
- **Reported warning:** The eight audited agent-benchmark papers averaged 0.38/1.0 disclosure; cost and content-addressed environment specification were major gaps.
- **Use in this skill:** Reproducibility record and reporting contract.
- **Source:** [arXiv 2605.21404](https://arxiv.org/abs/2605.21404).

### Demystifying evals for AI agents

- **Contribution:** Practical guidance on designing agent evaluation tasks, graders, transcripts, and repeated trials.
- **Key implication:** Non-deterministic agents require per-task repeated success measurement and careful distinction between pass@k-style capability and repeated reliability.
- **Use in this skill:** Repetition policy, grader design, and failure analysis.
- **Source:** [Anthropic engineering guide](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents).

## Operational rules derived from the literature

### Rule 1: Define the candidate boundary

State whether the candidate is a model, scaffold, or complete system. If two published results use different harnesses, do not attribute their difference to the models.

### Rule 2: Match the benchmark to the claim

Map user, environment, action space, horizon, and evaluator to deployment. Benchmark popularity cannot compensate for construct mismatch.

### Rule 3: Prefer executable state, but audit it

State-based checks and tests are usually stronger than prose judges, yet they can be incomplete or exploitable. Run no-op, oracle, malformed, and adversarial trajectories.

### Rule 4: Separate three failure sources

Label agent failures, environment/harness failures, and evaluator failures separately. A timeout caused by a broken service is not evidence of poor planning.

### Rule 5: Treat cost and budget as causal variables

More calls, tokens, retries, branches, and wall time can increase success. Report native-budget and matched-budget comparisons where relevant.

### Rule 6: Repeat stochastic trials

Estimate task-level success probability. Report uncertainty and use pass^k only for repeated-reliability claims; do not present best-of-k as if it were single-run performance.

### Rule 7: Do not trust aggregate-only reporting

Publish per-domain and per-task outcomes, failure types, and exclusions. Template/repository/site clustering means nominal task count overstates independent evidence.

### Rule 8: Audit for contamination and saturation

Search for public solutions and benchmark-specific optimization. Prefer refreshed or temporal holdouts, while auditing their construction quality.

### Rule 9: Time-stamp live environments

Website state, search results, APIs, CAPTCHA, and model endpoints change. Archive evidence and configuration where legally permitted.

### Rule 10: Re-audit after patching

Fixing a known exploit can reveal another. Repeat the adversarial audit after every evaluator or task repair and preserve the changelog.

## A benchmark audit worksheet

Fill this before accepting a benchmark as central evidence:

| Question | Evidence | Status |
|---|---|---|
| What candidate boundary does the score evaluate? | paper/config | pass/fail |
| Is the deployment analogue direct? | construct map | pass/partial/fail |
| Are tasks independently solvable? | task audit | pass/partial/fail |
| Is the environment fully pinned and resettable? | images/hash/replay | pass/partial/fail |
| Does a known-good trajectory pass? | oracle test | pass/fail |
| Does a no-op and known-failure trajectory fail? | negative tests | pass/fail |
| Can the evaluator be reward-hacked? | adversarial tests | pass/unknown/fail |
| Is judge validity human-calibrated? | agreement sample | pass/partial/fail |
| Is public contamination assessed? | search/temporal analysis | pass/unknown/fail |
| Are budgets matched or fully reported? | logs | pass/partial/fail |
| Are repeated trials and uncertainty included? | run design | pass/partial/fail |
| Are infrastructure failures separated? | failure log | pass/fail |
| Are per-task results available? | artifact | pass/fail |

If any of task solvability, environment replay, evaluator negatives, or reward-hack resistance fails, do not use the unqualified aggregate score as a paper's central result.

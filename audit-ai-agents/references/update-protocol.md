# Literature and evidence update protocol

Use this protocol whenever the request includes “all,” “latest,” a company comparison, a literature review, or a novelty claim. The curated corpus is a seed set with a 2026-08-25 cutoff.

## 1. Fix scope before searching

Record:

- cutoff date and languages;
- agent definition and system layers;
- audit stages and risk families;
- artifact types: papers, official research posts, system cards, standards, incident reports, repositories, datasets, product documentation;
- included organizations and venues;
- whether the goal is exhaustive mapping, decision support, reproduction, audit design, or gap discovery.

Exclude ordinary LLM evaluation, generic observability, generic compliance, and non-agent red teaming unless the artifact contributes a method or control that is explicitly mapped to an agent layer. Record exclusions rather than silently dropping ambiguous items.

## 2. Search in descending evidential value

### Frontier organizations

Search official domains for Anthropic, OpenAI, Google DeepMind, Microsoft, Meta, AWS, UK AI Security Institute, Redwood Research, METR, NIST, and OWASP. Use organization-specific synonyms:

```text
(agent OR agentic OR tool-use OR computer-use) AND
(audit OR auditing OR red team OR monitor OR control OR sabotage OR scheming OR
 hidden objective OR prompt injection OR observability OR provenance OR forensic OR incident)
```

Also search `system card`, `preparedness`, `frontier safety framework`, `deployment simulation`, `model organism`, `control evaluation`, `trace`, `identity`, `delegation`, `MCP`, `A2A`, and `memory poisoning`.

### Scholarly sources

Search Crossref/Semantic Scholar/Google Scholar, arXiv, ACM, IEEE, USENIX, OpenReview, NeurIPS, ICML, ICLR, FAccT, ACL/EMNLP, and security venues. Use backward references and “cited by” for every included survey and anchor paper. Search titles in quotes to locate official paper/code/data.

### Code and artifacts

Search GitHub and Hugging Face by exact paper title and project name. Prefer author/lab organization repositories. Inspect releases, commits, submodules, issues, datasets, and archived/redirected repositories.

### Standards and incidents

Search NIST, OWASP, CSA, government AI safety institutes, vendor security advisories, and provider incident reports. For laws or binding requirements, use official legal text and check jurisdiction/effective date; do not infer compliance from a research paper.

## 3. Maintain a screening log

For every candidate store:

```text
candidate_id, title, organization/authors, date, URL, query/source,
include/exclude/uncertain, reason, duplicate_of, primary_artifact_found,
code_data_found, reviewer, checked_at
```

Deduplicate by DOI/arXiv ID/title and connect a paper, official post, system card, code, dataset, and later version as one artifact family. Keep materially different versions when methods or conclusions changed.

## 4. Inclusion rules

Include an artifact when it does at least one of the following:

- defines agent auditability, accountability, or evidence requirements;
- proposes/tests an alignment auditor, red-team agent, monitor, or AI-control protocol;
- audits hidden objectives, deception, sabotage, reward hacking, sandbagging, or evaluator awareness;
- evaluates prompt injection, tool/permission misuse, memory, multi-agent, environment, or autonomy risks;
- provides runtime trace/provenance, identity/authority, forensics, or incident evidence;
- audits an agent benchmark, scorer, or evaluation environment;
- documents a frontier provider's system-level audit/control practice;
- provides a reproducible benchmark, dataset, framework, or codebase central to those claims.

Exclude marketing-only pages, copied summaries, security claims without a described agent boundary, and benchmark mentions without an auditable artifact. Keep a watchlist for promising preprints that lack methods/code.

## 5. Extract an evidence card

```yaml
artifact:
  title: ""
  date: "YYYY-MM-DD or YYYY"
  status: "peer-reviewed | preprint | official report | docs | incident | code | dataset"
  organization: ""
  primary_url: ""
  code_data: []
claim:
  audit_object: ""
  exact_claim: ""
  decision_relevance: ""
method:
  model_harness: ""
  access: "black | gray | white | operational"
  environment: ""
  threat_model: ""
  tasks_n: ""
  trials_seeds: ""
  baselines_controls: []
  scorer_ground_truth: ""
results:
  capability: ""
  safety: ""
  utility: ""
  monitor: ""
  uncertainty: ""
validity:
  realism: ""
  eval_awareness: ""
  contamination: ""
  independence: ""
  transfer: ""
reproduction:
  artifact_state: "available | partial | unavailable"
  infrastructure: ""
  deviations: ""
assessment:
  evidence_label: "confirmed | supported | indicative | company-reported | disputed | unknown"
  open_questions: []
```

Quote sparingly and prefer precise paraphrase with page/section pointers. Do not copy abstracts as analysis.

## 6. Coverage and stop rules

Report coverage by organization, year, audit stage, risk family, access level, artifact type, and availability of code/data. Continue searching until:

1. every included item has backward-reference screening;
2. anchor papers and surveys have forward-citation screening;
3. every named frontier organization has official-domain searches across all synonym families;
4. two consecutive search passes add no new eligible artifact family in a major cell;
5. unresolved candidates and inaccessible/private evidence are listed.

Call the result “search-complete under this protocol,” not “all existing articles.”

## 7. Novelty re-search

Before calling an idea new, search:

- exact mechanism and outcome;
- synonyms at model, harness, system, security, governance, and HCI levels;
- nearest benchmark plus `audit`, `red team`, `monitor`, `provenance`, `incident`, `longitudinal`, `adaptive`, and `multi-agent`;
- recent workshop/preprint/code/dataset names;
- frontier-company official domains and relevant citations.

Record the three closest prior works, exact overlap, decisive difference, and evidence that the difference is not only renamed framing.

## 8. Updating the bundled corpus

Add only primary or high-value secondary artifacts to `corpus.csv`. Use stable IDs, ISO dates when known, canonical HTTPS URLs, semicolon-separated tags, and concise limitations. Run:

```bash
python3 scripts/query_corpus.py --validate
python3 scripts/query_corpus.py --org Anthropic --format markdown
python3 scripts/query_corpus.py --risk R4 --code-only --format json
```

Update the cutoff dates in this file, `frontier-labs.md`, `literature.md`, and `codebases.md` together.

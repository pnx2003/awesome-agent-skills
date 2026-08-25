# Catalog Notes

## Coverage

The bundled catalog is a working census of 96 records through **2026-08-25**. It covers:

- formal RSI foundations;
- persistent memory, skill, prompt, tool, workflow, architecture, code, weight, and meta-updater methods;
- self-play and program/prompt optimization roots;
- agent self-evolution surveys and benchmarks;
- negative results, audits, poisoning, reward inflation, and safety work.

It is intentionally broader than “papers with RSI in the title.” It is not mathematically exhaustive: terminology is unstable, preprints can be revised, and new work appears continuously.

## Record Semantics

- `tier=classic`: foundational/default reading spine, including explicit boundary cases.
- `tier=core`: high-priority RSI, evaluation, or safety work.
- `tier=representative`: useful coverage of a design family.
- `tier=adjacent`: important precursor/control but not agent RSI on its own.
- `rsi_level`: L0–L5 evidence-based level from `scope-and-taxonomy.md`; surveys, benchmarks, audits, and safety analyses use L0 because they are not improvement systems.
- `code_checked=yes`: implementation seams were inspected, not independently reproduced.
- `code_url`: official repository when identified; blank does not prove that no code exists.

## Maintenance Protocol

1. Search arXiv, major venue proceedings, and cited-by graphs using the concentric queries in `SKILL.md`.
2. Verify title, date, paper URL, and repository from a primary source.
3. Deduplicate by arXiv ID and normalized title.
4. Extract the mutable artifact, timing, persistence, feedback, and updater boundary.
5. Assign the lowest defensible RSI level.
6. Mark code checked only after inspecting the outer loop, acceptance rule, and persistence mechanism.
7. Run `python scripts/query_catalog.py --validate`.
8. Report additions, removals, and level changes with reasons.

## Important Interpretation Rule

The catalog is a discovery and triage asset, not a substitute for reading. Re-open primary papers and current repository commits before reporting exact results, code behavior, or “latest” status.

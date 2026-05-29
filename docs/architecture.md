# Architecture

LLM QA Lab separates case definition, scoring, and reporting.

1. `EvalCase` describes the scenario, prompt version, required terms, forbidden terms, and escalation expectation.
2. `evaluate_case` compares an answer against deterministic checks.
3. `compare_runs` summarizes prompt-version regressions.
4. `build_markdown_report` creates a compact audit trail.

## Boundaries

- Cases describe expected behavior.
- Evaluators produce scores and flags.
- Reports make the result readable for product and engineering review.

## Failure Handling

Failures are explicit: missing terms, forbidden hits, and escalation flags are listed separately so prompt changes can be fixed with precision.

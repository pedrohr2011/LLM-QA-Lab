# Engineering Decisions

## Deterministic first

The first release does not require a paid model provider. This makes the project easy to run during portfolio review and keeps tests stable.

## Explainable scores

The evaluator exposes missing terms, forbidden terms, and flags instead of returning only a numeric score. This helps engineers understand why a prompt version regressed.

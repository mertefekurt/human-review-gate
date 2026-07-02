# human-review-gate

> Check AI workflow configs for human review thresholds and escalation logic.

## Operator guide Overview

Check AI workflow configs for human review thresholds and escalation logic. It solves review drift by turning plain-text plans into deterministic CI-friendly findings.

## Input Contract 22

Accepts human review gate config. The reader supports plain text, JSON, JSONL, and CSV so the
tool can fit into scripts, CI jobs, and review exports.

## CLI Walkthrough 22

```bash
python -m pip install -e ".[dev]"
human-review-gate examples/sample.txt
human-review-gate examples/sample.txt --json --fail-on medium
python -m human_review_gate --help
```

## Rule Surface 22

| Rule | Severity | Meaning |
|---|---:|---|
| `missing-threshold` | high | review threshold missing |
| `missing-escalation` | medium | escalation missing |
| `unknown-reviewer` | low | reviewer unclear |

## Validation Notes 22

```bash
ruff check .
pytest
python -m human_review_gate --help
```

Example risky input:

```text
confidence_threshold none escalation missing reviewer unknown
```

Architecture: `cli.py` handles arguments, `core.py` reads and evaluates records, and
`rules.py` keeps the project-specific policy explicit.

License: MIT.

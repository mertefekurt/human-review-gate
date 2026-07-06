<p align="center">
  <img src="assets/readme-cover.svg" alt="Human Review Gate cover" width="100%" />
</p>

# Human Review Gate

![stack](https://img.shields.io/badge/stack-Python-2563eb?style=flat-square) ![python](https://img.shields.io/badge/python-3.11-16a34a?style=flat-square) ![license](https://img.shields.io/badge/license-MIT-dc2626?style=flat-square) ![ci](https://img.shields.io/badge/ci-GitHub%20Actions-7c3aed?style=flat-square)

Check AI workflow configs for human review thresholds and escalation logic.

## Why it exists

Small review tasks are easy to skip when the signal lives in notes, spreadsheets, or loosely formatted exports. `human-review-gate` turns those checks into a repeatable command with plain findings and CI-friendly exit codes.

## Quick run

```bash
python -m pip install -e ".[dev]"
human-review-gate examples/sample.txt
human-review-gate examples/sample.txt --json --fail-on medium
```

## Rule set

| Rule | Severity | What it catches |
| --- | --- | --- |
| `missing-threshold` | high | review threshold missing |
| `missing-escalation` | medium | escalation missing |
| `unknown-reviewer` | low | reviewer unclear |

## Input

The reader accepts plain text, JSON, JSONL, and CSV. That keeps it useful for hand-written notes, review exports, and small automation jobs.

## Sample risky input

```text
confidence_threshold none escalation missing reviewer unknown
```

## Development

```bash
python -m pip install -e ".[dev]"
ruff check .
pytest
python -m human_review_gate --help
```

`cli.py` handles arguments, `core.py` reads and evaluates records, and `rules.py` keeps the Human Review Gate policy easy to review.

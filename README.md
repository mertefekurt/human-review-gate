# Human Review Gate

![Human Review Gate cover](assets/readme-cover.svg)

Check AI workflow configs for human review thresholds and escalation logic. I keep it small because this kind of check is most useful when it can run beside the work, not after the work has already shipped.

## Human Review Gate catches

- `missing-threshold` (high): review threshold missing. Fix: set confidence threshold.
- `missing-escalation` (medium): escalation missing. Fix: define escalation target.
- `unknown-reviewer` (low): reviewer unclear. Fix: assign review queue.

## A normal pass

```bash
git clone https://github.com/mertefekurt/human-review-gate.git
cd human-review-gate
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
human-review-gate examples/sample.txt
human-review-gate examples/sample.txt --json
```

The input can be text, JSON, JSONL, or CSV. Use `--json` when another script needs the result instead of a Markdown report.

## A deliberately bad line

```text
confidence_threshold none escalation missing reviewer unknown
```

## Maintainer loop

```bash
ruff check .
pytest
python -m human_review_gate --help
```

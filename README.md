# Human Review Gate

![Human Review Gate cover](assets/readme-cover.svg)

## Where it helps

Check AI workflow configs for human review thresholds and escalation logic. The command is intentionally direct so it can sit in a local review, a CI step, or a one-off audit.

## Run the sample

```bash
git clone https://github.com/mertefekurt/human-review-gate.git
cd human-review-gate
python -m pip install -e ".[dev]"
human-review-gate examples/sample.txt
```

## Inspection line

![Workflow diagram](assets/readme-diagram.svg)

## Signals

| Signal | Level | What it flags | Fix direction |
| --- | --- | --- | --- |
| `missing-threshold` | high | review threshold missing | set confidence threshold |
| `missing-escalation` | medium | escalation missing | define escalation target |
| `unknown-reviewer` | low | reviewer unclear | assign review queue |

## Small safety pass

```bash
ruff check .
pytest
python -m human_review_gate --help
```

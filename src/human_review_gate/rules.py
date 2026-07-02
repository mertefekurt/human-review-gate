from __future__ import annotations

from human_review_gate.models import Rule

PROJECT_NAME = 'human-review-gate'
SUMMARY = 'Check AI workflow configs for human review thresholds and escalation logic.'
SAMPLE_RISK = 'confidence_threshold none escalation missing reviewer unknown'
SAMPLE_CLEAN = 'confidence_threshold 0.75 escalation support reviewer qa-team'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "path", "service", "endpoint", "field", "event")

RULES = (
    Rule(
        code='missing-threshold',
        severity='high',
        pattern='confidence_threshold\\s+(none|missing|unknown)',
        message='review threshold missing',
        recommendation='set confidence threshold',
    ),
    Rule(
        code='missing-escalation',
        severity='medium',
        pattern='escalation\\s+(missing|none|unknown)',
        message='escalation missing',
        recommendation='define escalation target',
    ),
    Rule(
        code='unknown-reviewer',
        severity='low',
        pattern='reviewer\\s+(unknown|none|missing)',
        message='reviewer unclear',
        recommendation='assign review queue',
    ),
)

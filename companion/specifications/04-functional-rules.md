# Appendix D — Functional rules

> Transcribed from the book appendix. See the full book for explanatory context.

FDS-v1.0 | Decision details

RULE-001: Group failed login events by account. Sort by (timestamp,event_id). A group of five failures where last.timestamp minus first.timestamp ≤ 600 seconds meets burst threshold. To avoid duplicate alerts, report the first qualifying cluster per account in this teaching edition.

RULE-002: If a successful admin-login event has at least three earlier failed admin-login events for that same account within 600 seconds, report an admin-review alert.

RULE-003: Unknown actions and outcomes fail validation instead of being silently interpreted.

RULE-004: Times are timezone-aware ISO 8601 strings; convert to UTC before comparison.

Reader lab

Review the material above. Circle anything ambiguous. Identify at least one requirement ID and one way to prove it. Write your revision below.

_________________________________________________________________

_________________________________________________________________

_________________________________________________________________

_________________________________________________________________

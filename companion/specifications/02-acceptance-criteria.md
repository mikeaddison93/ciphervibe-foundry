# Appendix B — Acceptance criteria

> Transcribed from the book appendix. See the full book for explanatory context.

AC-v1.0 | Evidence-ready rules

AC-001: Given five valid failures for one account with first-to-fifth gap ≤ 600 s, when analysis runs, then exactly one failure-burst alert includes all five IDs.

AC-002: Given only four failures in any 600 s window, then no failure-burst alert is emitted.

AC-003: Given a broken JSON row alongside valid rows, then valid rows are analyzed and the error lists the bad line.

AC-004: Given three failed admin events and a subsequent successful admin login within 600 s, then one admin-review alert is emitted.

AC-005: The JSON report has analyzed_events, rejected_rows, and alerts; repeated runs with same input produce the same alert content.

AC-006: The program performs no network communication.

Reader lab

Review the material above. Circle anything ambiguous. Identify at least one requirement ID and one way to prove it. Write your revision below.

_________________________________________________________________

_________________________________________________________________

_________________________________________________________________

_________________________________________________________________

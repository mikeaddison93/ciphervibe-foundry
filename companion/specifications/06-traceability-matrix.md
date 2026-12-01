# Appendix F — Traceability matrix

> Transcribed from the book appendix. See the full book for explanatory context.

From wish to proof

FEAT-001 → FDS import and validate → parser.load_events → AC-003 → T-003.

FEAT-002 → RULE-001 → detectors.detect_failure_bursts → AC-001/002 → T-001/T-002.

FEAT-003 → RULE-002 → detectors.detect_admin_review → AC-004 → T-004.

FEAT-004 → FDS report output → reports.make_report → AC-005 → T-005.

SCOPE-001 → local-only architecture → no networking in source → AC-006 → code review / T-006.

The arrows are not decoration. If a requirement has no test, ask why. If code has no requirement, ask who approved it.

Reader lab

Review the material above. Circle anything ambiguous. Identify at least one requirement ID and one way to prove it. Write your revision below.

_________________________________________________________________

_________________________________________________________________

_________________________________________________________________

_________________________________________________________________

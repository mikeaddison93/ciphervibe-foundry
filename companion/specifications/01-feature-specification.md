# Appendix A — Complete Feature Specification

> Transcribed from the book appendix. See the full book for explanatory context.

FS-v1.0 | CyberGuard Junior

Purpose: help an authorized analyst examine local fictional authentication events without running network actions.

FEAT-001 Import: user selects a UTF-8 JSONL file; malformed rows are reported by number and omitted.

FEAT-002 Burst detection: five or more failures for one account in an inclusive 600-second window produce an alert.

FEAT-003 Admin review: an administrator success following at least three failures for the same account within 600 seconds produces an alert.

FEAT-004 Reporting: export a JSON report with counts, stable alerts, and evidence IDs.

FEAT-005 Explanation: each alert has simple-language reason and next-step suggestion.

Non-goals: do not authenticate, block, scan, scrape, send events off-device, or perform remediation.

Reader lab

Review the material above. Circle anything ambiguous. Identify at least one requirement ID and one way to prove it. Write your revision below.

_________________________________________________________________

_________________________________________________________________

_________________________________________________________________

_________________________________________________________________

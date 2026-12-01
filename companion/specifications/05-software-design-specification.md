# Appendix E — Software Design Specification

> Transcribed from the book appendix. See the full book for explanatory context.

SDS-v1.0 | Components

cli.py: accept --input, --output, --threshold, --window; reject invalid configuration; display summary; use documented exit codes. Reject identical input/output paths to avoid overwriting evidence.

parser.py: read file using UTF-8; validate required typed fields; parse ISO 8601 timestamps; return events and row errors. Enforce a 10 MiB file limit, 16 KiB line limit, and unique event IDs; preserve per-row errors.

detectors.py: pure functions that accept normalized events, configuration and return deterministic alert dictionaries.

reports.py: build stable JSON with statistics and alerts; write only to path chosen by user.

models: event dict fields event_id, timestamp, account, action, outcome, source_ip, role.

Security controls: never invoke shell on log fields; no eval; no outbound requests; no embedded credentials.

Reader lab

Review the material above. Circle anything ambiguous. Identify at least one requirement ID and one way to prove it. Write your revision below.

_________________________________________________________________

_________________________________________________________________

_________________________________________________________________

_________________________________________________________________

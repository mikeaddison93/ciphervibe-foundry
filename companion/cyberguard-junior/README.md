# CyberGuard Junior — companion to CipherVibe Foundry

CyberGuard Junior is a local, deterministic, **defensive educational example**. It does not access accounts, scan networks, or perform automated remediation. The included events are fictional.

Requires Python 3.10+ and uses only the Python standard library.

```bash
python -m unittest discover -s tests -v
python -m cyberguard.cli --input sample_data/events.jsonl --output report.json
```

Expected sample result: 9 accepted events, 0 rejected rows, 2 alerts (one failure burst and one administrator review).

Specification trail: FEAT-001..005 → FDS main flow / RULE-001..004 → SDS parser/detectors/reports/cli → AC-001..006 → tests. This program illustrates safe offline analysis, **not** production-ready incident detection; additional privacy, operational security, scale and adversarial tests are required before real deployment.

## Review notes (2026-11-27)
This is a **teaching demonstration**, not production SIEM software. The updated edition limits a single input file to 10 MiB and each JSONL line to 16 KiB, rejects duplicate IDs, handles invalid UTF-8 as a row error, sorts detector inputs, and refuses an output path identical to the input. Output reports are atomically replaced.

Never run with untrusted sensitive logs unless your organization has separately approved retention, disclosure, access, and data-handling controls. For production work add a threat model, explicit privacy review, robust error budgets, quotas, persistent audit logging, permissions testing, code signing, dependency scanning, independent pen testing, and operational monitoring.

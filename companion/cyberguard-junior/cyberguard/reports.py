"""Output deterministic reports containing minimal necessary evidence."""
import json
import os
import tempfile
from pathlib import Path
from .detectors import detect_failure_bursts, detect_admin_review

def make_report(events, errors, threshold=5, window_seconds=600):
    alerts = detect_failure_bursts(events, threshold, window_seconds) + detect_admin_review(events, window_seconds)
    alerts.sort(key=lambda a: a['id'])
    return {'schema_version': '1.0', 'analyzed_events': len(events),
            'rejected_rows': len(errors), 'row_errors': errors, 'alerts': alerts}

def save_report(report, path):
    target = Path(path)
    # Write completely before replacing the target; avoid partially written reports.
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=target.parent,
                                         prefix='.cgj-', suffix='.tmp', delete=False) as out:
            tmp_path = Path(out.name)
            out.write(json.dumps(report, indent=2) + '\n')
        os.replace(tmp_path, target)
    finally:
        if tmp_path is not None and tmp_path.exists():
            tmp_path.unlink()

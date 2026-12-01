"""Parse untrusted, synthetic JSONL event data without executing it."""
import json
from datetime import datetime, timezone
from pathlib import Path

MAX_FILE_BYTES = 10 * 1024 * 1024  # educational safety limit
MAX_LINE_BYTES = 16 * 1024

REQUIRED = ('event_id', 'timestamp', 'account', 'action', 'outcome', 'source_ip', 'role')

def parse_record(data):
    if not isinstance(data, dict):
        raise ValueError('record must be an object')
    for field in REQUIRED:
        if not isinstance(data.get(field), str) or not data[field].strip() or len(data[field]) > 256:
            raise ValueError('missing/invalid field: ' + field)
    if data['action'] not in ('login', 'admin-login'):
        raise ValueError('unsupported action')
    if data['outcome'] not in ('success', 'failure'):
        raise ValueError('unsupported outcome')
    if data['role'] not in ('user', 'admin'):
        raise ValueError('unsupported role')
    try:
        ts = datetime.fromisoformat(data['timestamp'].replace('Z', '+00:00'))
    except ValueError as exc:
        raise ValueError('invalid timestamp') from exc
    if ts.tzinfo is None:
        raise ValueError('timestamp needs timezone')
    record = {key: data[key] for key in REQUIRED}
    record['_instant'] = ts.astimezone(timezone.utc)
    return record

def load_events(path):
    events, errors, ids = [], [], set()
    source = Path(path)
    if source.stat().st_size > MAX_FILE_BYTES:
        raise ValueError('input file exceeds 10 MiB teaching limit')
    with source.open('rb') as stream:
        for lineno, raw in enumerate(stream, 1):
            if not raw.strip():
                continue
            if len(raw) > MAX_LINE_BYTES:
                errors.append({'line': lineno, 'error': 'line exceeds 16 KiB limit'})
                continue
            try:
                line = raw.decode('utf-8')
                item = parse_record(json.loads(line))
                if item['event_id'] in ids:
                    raise ValueError('duplicate event_id')
                ids.add(item['event_id'])
                events.append(item)
            except (ValueError, UnicodeError) as exc:
                errors.append({'line': lineno, 'error': str(exc)})
    return sorted(events, key=lambda x: (x['_instant'], x['event_id'])), errors

"""Deterministic alert detectors. Never take action against an account."""
from collections import defaultdict

def detect_failure_bursts(events, threshold=5, window_seconds=600):
    if threshold < 2 or window_seconds < 1:
        raise ValueError('threshold must be >=2 and window_seconds >=1')
    grouped = defaultdict(list)
    for item in events:
        if item['action'] == 'login' and item['outcome'] == 'failure':
            grouped[item['account']].append(item)
    alerts = []
    for account in sorted(grouped):
        failures = sorted(grouped[account], key=lambda e: (e['_instant'], e['event_id']))
        for start in range(len(failures)):
            end = start + threshold - 1
            if end >= len(failures):
                break
            cluster = failures[start:end+1]
            span = (cluster[-1]['_instant'] - cluster[0]['_instant']).total_seconds()
            if span <= window_seconds:
                alerts.append({'id': f'burst:{account}:{cluster[0]["event_id"]}',
                               'kind': 'failure_burst', 'severity': 'medium',
                               'account': account, 'evidence_ids': [e['event_id'] for e in cluster],
                               'reason': f'{threshold} failed logins within {window_seconds} seconds',
                               'next_step': 'Ask an authorized analyst to review the evidence.'})
                break  # teaching edition: first qualifying cluster per account
    return alerts

def detect_admin_review(events, window_seconds=600):
    alerts = []
    by_account = defaultdict(list)
    for item in events:
        if item['action'] == 'admin-login' and item['role'] == 'admin':
            by_account[item['account']].append(item)
    for account in sorted(by_account):
        group = sorted(by_account[account], key=lambda e: (e['_instant'], e['event_id']))
        failures = []
        for item in group:
            if item['outcome'] == 'failure':
                failures.append(item)
            else:
                recent = [e for e in failures if 0 <= (item['_instant'] - e['_instant']).total_seconds() <= window_seconds]
                if len(recent) >= 3:
                    alerts.append({'id': f'admin:{account}:{item["event_id"]}',
                                   'kind': 'admin_review', 'severity': 'high', 'account': account,
                                   'evidence_ids': [x['event_id'] for x in recent[-3:]] + [item['event_id']],
                                   'reason': 'Admin login succeeded following three recent failures',
                                   'next_step': 'Verify this activity through approved incident procedures.'})
    return alerts

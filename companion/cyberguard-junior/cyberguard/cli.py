"""Command line for local defensive analysis."""
import argparse
from .parser import load_events
from .reports import make_report, save_report

def main(argv=None):
    parser = argparse.ArgumentParser(description='CyberGuard Junior — offline synthetic log analyzer')
    parser.add_argument('--input', required=True)
    parser.add_argument('--output', default='report.json')
    parser.add_argument('--threshold', type=int, default=5)
    parser.add_argument('--window', type=int, default=600)
    args = parser.parse_args(argv)
    if args.threshold < 2 or args.window < 1:
        parser.error('threshold must be >=2 and window must be >=1')
    if __import__('pathlib').Path(args.input).resolve() == __import__('pathlib').Path(args.output).resolve():
        parser.error('output must differ from input to prevent data loss')
    try:
        events, errors = load_events(args.input)
        report = make_report(events, errors, args.threshold, args.window)
        save_report(report, args.output)
    except (OSError, ValueError) as exc:
        parser.exit(2, 'File error: ' + str(exc) + '\n')
    print(f'Analyzed {len(events)} events; rejected {len(errors)} rows; found {len(report["alerts"])} alerts.')
    print('Report:', args.output)
    return 0

if __name__ == '__main__':
    raise SystemExit(main())

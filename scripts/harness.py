"""Build and audit the main manuscript. Never sync, re-baseline or publish."""
from pathlib import Path
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
PY = sys.executable
STEPS = [
    [PY, 'scripts/editions.py', 'verify'],
    [PY, 'scripts/sync_reading_times.py', '--check'],
    [PY, 'scripts/check_teaching.py'],
    [PY, 'scripts/check_evidence.py'],
    [PY, 'scripts/check_notices.py'],
    [PY, 'scripts/check_reading.py', '--complete', '--refresh-queues'],
    [PY, 'scripts/check_proofs.py'],
    [PY, 'scripts/check_preservation.py'],
    [PY, '-m', 'unittest', 'discover', '-s', 'scripts', '-p', 'test_*.py'],
    ['mdbook', 'build'],
    [PY, 'scripts/fix_book_urls.py'],
    [PY, 'scripts/validate_book.py', '--verbose'],
    [PY, 'scripts/check_candidate.py'],
    [PY, 'scripts/retained.py'],
    [PY, 'scripts/review_passages.py'],
    [PY, 'scripts/check_reconstruction.py'],
    [PY, 'scripts/practice.py'],
    # REVIEW.md links to the freshly generated worklists, comparison and sheets.
    [PY, 'scripts/check_review.py'],
    ['node', 'scripts/test_routes.mjs'],
    ['node', '--test', 'tests/test_language_nav.mjs'],
]


def preflight():
    # The baseline tool deliberately returns 1 without observations.
    result = subprocess.run([PY, 'scripts/check_m1.py'], cwd=ROOT,
                            capture_output=True, text=True)
    if result.returncode != 1:
        raise SystemExit(result.stderr or 'Unexpected M1 preflight status')
    report = json.loads(result.stdout)
    if (report.get('source_and_forms'), report.get('arithmetic'), report.get('reason')) != (
            'verified', 'PENDING', 'no observations supplied'):
        raise SystemExit('Unexpected M1 report')
    print('M1 source and forms verified', report['revision'])


def main():
    if len(sys.argv) != 1:
        raise SystemExit('Usage: python3 scripts/harness.py')
    preflight()
    for step in STEPS:
        print('>', *step, flush=True)
        result = subprocess.run(step, cwd=ROOT)
        if result.returncode:
            raise SystemExit(result.returncode)
    print('Offline checks PASS. Independent audit T346/T350 OPEN.')
    print('SC-030, T311 and T314 not evaluated. No release decision.')


if __name__ == '__main__':
    main()

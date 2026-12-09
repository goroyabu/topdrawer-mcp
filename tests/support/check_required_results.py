"""Reject missing, empty, failed, or skipped required pytest coverage."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET


def main(argv: list[str]) -> int:
    try:
        root = ET.parse(Path(argv[0])).getroot()
        cases = list(root.iter('testcase'))
        rejected = [case for case in cases if any(case.find(tag) is not None
                    for tag in ('skipped', 'failure', 'error'))]
        suite_errors = sum(int(suite.get('errors', '0')) for suite in root.iter('testsuite'))
        if not cases or rejected or suite_errors:
            raise ValueError(f'{len(cases)} cases, {len(rejected)} non-passing, {suite_errors} suite errors')
    except (OSError, ET.ParseError, ValueError, IndexError) as exc:
        print(f'Required verification incomplete: {exc}', file=sys.stderr)
        return 1
    print(f'Required verification: {len(cases)} passed, zero skipped')
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))

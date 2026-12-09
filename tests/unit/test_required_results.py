from pathlib import Path
import subprocess
import sys
import pytest

pytestmark = pytest.mark.unit
CHECK = Path(__file__).resolve().parents[1] / 'support/check_required_results.py'


@pytest.mark.parametrize('body,success', [
    ('<testsuites><testsuite><testcase name="ok"/></testsuite></testsuites>', True),
    ('<testsuite><testcase><skipped/></testcase></testsuite>', False),
    ('<testsuite><testcase><failure/></testcase></testsuite>', False),
    ('<testsuite><testcase><error/></testcase></testsuite>', False),
    ('<testsuite/>', False),
    ('broken', False),
])
def test_required_results_exit_status(tmp_path, body, success):
    result_file = tmp_path / 'results.xml'
    result_file.write_text(body)
    result = subprocess.run([sys.executable, str(CHECK), str(result_file)], capture_output=True, text=True)
    assert (result.returncode == 0) is success
    assert "Required verification" in result.stdout + result.stderr

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest

pytestmark = pytest.mark.unit


def test_optional_absence_skips_and_required_absence_fails():
    from tests.support.verification import unavailable
    with pytest.raises(pytest.skip.Exception):
        unavailable('missing dependency', required=False)
    with pytest.raises(pytest.fail.Exception):
        unavailable('missing dependency', required=True)


@pytest.mark.parametrize('mode', ['error', 'timeout', 'invalid-json', 'success'])
def test_inspector_execution_never_skips_after_start(mode, monkeypatch, tmp_path):
    from tests.support.verification import run_inspector
    def execute(command, **kwargs):
        assert '--no-sync' in command
        assert kwargs['timeout'] == 30
        if mode == 'error':
            raise subprocess.CalledProcessError(1, command, stderr='server failed')
        if mode == 'timeout':
            raise subprocess.TimeoutExpired(command, 30)
        return subprocess.CompletedProcess(command, 0, stdout='{}' if mode == 'success' else 'broken', stderr='')
    monkeypatch.setattr(subprocess, 'run', execute)
    if mode == 'success':
        assert run_inspector('/inspector', tmp_path, tmp_path / 'manual', '--method', 'tools/list') == {}
    else:
        with pytest.raises((pytest.fail.Exception, json.JSONDecodeError)):
            run_inspector('/inspector', tmp_path, tmp_path / 'manual')


@pytest.mark.parametrize('required', [False, True])
def test_explicit_invalid_inspector_is_always_failure(monkeypatch, required):
    from tests.support.verification import resolve_inspector
    monkeypatch.setenv('TOPDRAWER_TEST_INSPECTOR_BIN', '/missing/inspector')
    with pytest.raises(pytest.fail.Exception):
        resolve_inspector(required=required)


def test_missing_inspector_dependency_policy(monkeypatch):
    from tests.support.verification import resolve_inspector
    monkeypatch.delenv('TOPDRAWER_TEST_INSPECTOR_BIN', raising=False)
    monkeypatch.setattr('shutil.which', lambda name: None)
    with pytest.raises(pytest.skip.Exception):
        resolve_inspector(required=False)
    with pytest.raises(pytest.fail.Exception):
        resolve_inspector(required=True)


def test_render_explicit_paths_and_td_only(monkeypatch, tmp_path):
    from tests.support.verification import require_render
    binary = tmp_path / 'td'
    binary.write_text('#!/bin/sh\nexit 0\n')
    binary.chmod(0o755)
    monkeypatch.setenv('PATH', '')
    monkeypatch.setenv('TD_EXECUTABLE_PATH', str(binary))
    monkeypatch.delenv('GS_EXECUTABLE_PATH', raising=False)
    td, gs = require_render(required=True, needs_gs=False)
    assert td == binary.resolve() and gs is None
    with pytest.raises(pytest.skip.Exception):
        require_render(required=False)
    with pytest.raises(pytest.fail.Exception):
        require_render(required=True)
    monkeypatch.setenv('GS_EXECUTABLE_PATH', str(binary))
    assert require_render(required=True) == (binary.resolve(), binary.resolve())


@pytest.mark.parametrize('kind', ['missing', 'not-executable'])
def test_bad_render_override_fails_even_when_optional(kind, monkeypatch, tmp_path):
    from tests.support.verification import require_render
    binary = tmp_path / 'td'
    if kind == 'not-executable':
        binary.write_text('not executable')
    monkeypatch.setenv('TD_EXECUTABLE_PATH', str(binary))
    with pytest.raises(pytest.fail.Exception):
        require_render(required=False)


@pytest.mark.parametrize('tier', ['inspector', 'render'])
@pytest.mark.parametrize('required', [False, True])
def test_pytest_flags_control_missing_prerequisites(pytester, monkeypatch, tier, required):
    monkeypatch.setenv('PATH', '')
    for key in ('TOPDRAWER_TEST_INSPECTOR_BIN', 'TD_EXECUTABLE_PATH', 'GS_EXECUTABLE_PATH'):
        monkeypatch.delenv(key, raising=False)
    pytester.makeconftest((Path(__file__).resolve().parents[1] / 'conftest.py').read_text())
    pytester.makeini('[pytest]\nmarkers =\n    inspector: Inspector\n    render: rendering\n')
    pytester.makepyfile(f'import pytest\n@pytest.mark.{tier}\ndef test_required_coverage(): pass\n')
    args = [f'--require-{tier}'] if required else []
    result = pytester.runpytest(*args)
    result.assert_outcomes(errors=1 if required else 0, skipped=0 if required else 1)


@pytest.mark.parametrize('flag,invalid', [('--require-render', False), ('--require-inspector', False), ('', True)])
def test_combined_prerequisites_do_not_hide_required_or_invalid_configuration(pytester, monkeypatch, flag, invalid):
    monkeypatch.setenv('PATH', '')
    monkeypatch.delenv('TOPDRAWER_TEST_INSPECTOR_BIN', raising=False)
    monkeypatch.delenv('GS_EXECUTABLE_PATH', raising=False)
    monkeypatch.delenv('TD_EXECUTABLE_PATH', raising=False)
    if invalid:
        monkeypatch.setenv('TD_EXECUTABLE_PATH', '/definitely/missing/td')
    pytester.makeconftest((Path(__file__).resolve().parents[1] / 'conftest.py').read_text())
    pytester.makeini('[pytest]\nmarkers =\n    inspector: Inspector\n    render: rendering\n')
    pytester.makepyfile('import pytest\n@pytest.mark.inspector\n@pytest.mark.render\ndef test_drawing(): pass\n')
    result = pytester.runpytest(*([flag] if flag else []))
    result.assert_outcomes(errors=1)

"""Classify optional prerequisites separately from execution failures."""
from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import subprocess

import pytest

from topdrawer_mcp.render import resolve_gs_executable, resolve_td_executable


def unavailable(message: str, *, required: bool) -> None:
    if required:
        pytest.fail(message, pytrace=False)
    pytest.skip(message)


def resolve_inspector(*, required: bool) -> str:
    configured = os.environ.get('TOPDRAWER_TEST_INSPECTOR_BIN')
    if configured:
        candidate = Path(configured).expanduser()
        if not candidate.is_file() or not os.access(candidate, os.X_OK):
            pytest.fail(f'Invalid TOPDRAWER_TEST_INSPECTOR_BIN: {candidate}', pytrace=False)
        executable = str(candidate.resolve())
    else:
        executable = shutil.which('mcp-inspector')
    missing = [name for name in ('node', 'uv') if shutil.which(name) is None]
    if not executable:
        missing.append('mcp-inspector')
    if missing:
        unavailable('Inspector prerequisites missing: ' + ', '.join(missing), required=required)
    return executable


def require_render(*, required: bool, needs_gs: bool = True) -> tuple[Path, Path | None]:
    # Check all explicit overrides before optional absence can trigger a skip.
    resolvers = [('TD_EXECUTABLE_PATH', resolve_td_executable)]
    if needs_gs:
        resolvers.append(('GS_EXECUTABLE_PATH', resolve_gs_executable))
    for variable, resolve in resolvers:
        if os.environ.get(variable):
            try:
                resolve()
            except (FileNotFoundError, PermissionError) as exc:
                pytest.fail(str(exc), pytrace=False)
    try:
        return resolve_td_executable(), resolve_gs_executable() if needs_gs else None
    except (FileNotFoundError, PermissionError) as exc:
        unavailable(str(exc), required=required)


def run_inspector(executable: str, repo: Path, manual: Path, *args: str) -> dict:
    command = [executable, '--cli', '-e', f'TOPDRAWER_MANUAL_PATH={manual}',
               'uv', '--directory', str(repo), 'run', '--no-sync', 'topdrawer-mcp', *args]
    env = os.environ.copy()
    env.setdefault('NO_COLOR', '1')
    try:
        result = subprocess.run(command, check=True, capture_output=True, text=True,
                                timeout=30, cwd=repo, env=env)
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError) as exc:
        pytest.fail(f'Inspector execution failed: {exc}\nstdout: {getattr(exc, "stdout", None)}'
                    f'\nstderr: {getattr(exc, "stderr", None)}', pytrace=False)
    return json.loads(result.stdout)

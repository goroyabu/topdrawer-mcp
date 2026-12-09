from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

from topdrawer_mcp import server

pytest_plugins = ["pytester"]


@pytest.fixture(autouse=True)
def clear_manual_cache(monkeypatch: pytest.MonkeyPatch):
    """Keep manual path and cached readers isolated between tests."""
    monkeypatch.delenv("TOPDRAWER_MANUAL_PATH", raising=False)
    server._manual_for_path.cache_clear()
    yield
    server._manual_for_path.cache_clear()


@pytest.fixture
def write_manual(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> Callable[[str], Path]:
    """Write a temporary manual file and point the server at it."""

    def _write_manual(text: str):
        path = tmp_path / "manual.txt"
        path.write_text(text, encoding="utf-8")
        monkeypatch.setenv("TOPDRAWER_MANUAL_PATH", str(path))
        server._manual_for_path.cache_clear()
        return path

    return _write_manual


@pytest.fixture
def sample_manual(write_manual):
    return write_manual(
        "\n".join(
            [
                "Intro line",
                "BARGRAPH command",
                "Middle context",
                "bargraph lowercase match",
                "Final line",
            ]
        )
        + "\n"
    )


def pytest_addoption(parser):
    parser.addoption('--require-inspector', action='store_true', help='Fail when selected Inspector coverage is unavailable')
    parser.addoption('--require-render', action='store_true', help='Fail when selected real rendering coverage is unavailable')


@pytest.fixture(autouse=True)
def verification_prerequisites(request, monkeypatch):
    from tests.support.verification import require_render, resolve_inspector

    inspector = request.node.get_closest_marker('inspector')
    render = request.node.get_closest_marker('render')
    required = bool((inspector and request.config.getoption('--require-inspector'))
                    or (render and request.config.getoption('--require-render')))
    missing = []
    if inspector:
        try:
            binary = resolve_inspector(required=required)
            monkeypatch.setenv('TOPDRAWER_TEST_INSPECTOR_BIN', binary)
        except pytest.skip.Exception as exc:
            missing.append(str(exc))
    if render:
        try:
            require_render(required=required, needs_gs=render.kwargs.get('needs_gs', True))
        except pytest.skip.Exception as exc:
            missing.append(str(exc))
    # Inspect every explicit configuration before allowing an optional skip.
    if missing:
        pytest.skip('; '.join(missing))

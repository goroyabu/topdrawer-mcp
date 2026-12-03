from __future__ import annotations

import shutil
import struct
from pathlib import Path

import pytest

from topdrawer_mcp.render import generate_topdrawer_png, resolve_gs_executable, resolve_td_executable


pytestmark = pytest.mark.integration
SAMPLES = Path(__file__).resolve().parents[2] / "skills" / "topdrawer-plotting" / "assets" / "samples"


@pytest.mark.parametrize("name", ["error-bars", "join"])
@pytest.mark.parametrize("explicit_paths", [False, True])
def test_distributed_sample_renders_without_repository_siblings(
    name: str, explicit_paths: bool, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    try:
        td, gs = resolve_td_executable(), resolve_gs_executable()
    except FileNotFoundError as exc:
        pytest.skip(str(exc))
    if explicit_paths:
        monkeypatch.setenv("TD_EXECUTABLE_PATH", str(td))
        monkeypatch.setenv("GS_EXECUTABLE_PATH", str(gs))
        monkeypatch.setenv("PATH", "/usr/bin:/bin")

    # Copy just the distributed asset: a hidden dependency on repository files
    # would fail when a user installs the skill independently.
    source = tmp_path / f"{name}.top"
    shutil.copyfile(SAMPLES / source.name, source)
    original = source.read_bytes()
    output = tmp_path / f"{name}.png"

    result = generate_topdrawer_png(input_path=str(source), output_path=str(output))

    assert result["success"] is True
    png = output.read_bytes()
    assert png[:8] == b"\x89PNG\r\n\x1a\n"
    width, height = struct.unpack(">II", png[16:24])
    assert width > height > 100
    assert source.read_bytes() == original


def test_hiding_x_errors_and_overlaying_a_line_keeps_error_data(tmp_path: Path):
    try:
        resolve_td_executable()
        resolve_gs_executable()
    except FileNotFoundError as exc:
        pytest.skip(str(exc))
    original = (SAMPLES / "error-bars.top").read_text()
    revised = original.replace("PLOT\n", "JOIN 1\nPLOT BLUE SIZE=2.5 XERROR=OFF\n")
    source = tmp_path / "revised.top"
    source.write_text(revised)
    expected_rows = ["1 12 0.1 1.0", "2 19 0.1 2.0", "3 17 0.2 1.5", "4 28 0.1 2.0", "5 25 0.2 1.5"]

    result = generate_topdrawer_png(input_path=str(source), output_path=str(tmp_path / "revised.png"))

    assert result["success"] is True
    assert [line for line in source.read_text().splitlines() if line[:1].isdigit()] == expected_rows
    assert (SAMPLES / "error-bars.top").read_text() == original

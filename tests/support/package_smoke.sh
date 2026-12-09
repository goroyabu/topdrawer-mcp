#!/usr/bin/env bash
# Build/install outside the checkout; remove only this script's temporary files.
set -euo pipefail
smoke_dir=$(mktemp -d "${TMPDIR:-/tmp}/topdrawer-wheel-smoke.XXXXXX")
trap 'rm -rf "$smoke_dir"' EXIT
uv build --wheel --out-dir "$smoke_dir/wheels"
uv venv "$smoke_dir/venv"
uv pip install --python "$smoke_dir/venv/bin/python" "$smoke_dir"/wheels/*.whl
cd "$smoke_dir"
env -u PYTHONPATH "$smoke_dir/venv/bin/python" -I - <<'PY'
from importlib.metadata import distribution
from pathlib import Path
import sys
import topdrawer_mcp.server
import topdrawer_mcp.preprocess.cli

entries = {entry.name: entry.value for entry in distribution('topdrawer-mcp').entry_points
           if entry.group == 'console_scripts'}
assert entries['topdrawer-mcp'] == 'topdrawer_mcp.server:main'
assert entries['topdrawer-mcp-preprocess'] == 'topdrawer_mcp.preprocess.cli:main'
assert Path(topdrawer_mcp.server.__file__).is_relative_to(Path(sys.prefix))
for name in entries:
    assert (Path(sys.executable).parent / name).is_file()
print('Installed wheel imports and console-script entries: passed')
PY
env -u PYTHONPATH "$smoke_dir/venv/bin/topdrawer-mcp-preprocess" --help

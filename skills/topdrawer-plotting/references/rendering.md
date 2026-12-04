# Rendering A Topdrawer Plot

Read this when rendering a working script or diagnosing a rendering failure.
These contracts describe the currently available TD MCP generation tools. The
skill does not yet bundle a standalone local renderer. Without MCP, use an
available authorized local route or report that rendering remains unverified;
do not install dependencies or configure a server just to complete a render.

## Select Input And Output

For an existing working file, call `generate_topdrawer_png` with `input_path`.
For inline text, supply `script` and, if relative data files are involved,
`base_dir`. Provide exactly one non-empty input. With file input, relative data
references resolve from the input file's parent directory. With inline input,
they resolve from `base_dir`, or the server's working directory if omitted.
Paths are on the server's filesystem, which need not be the client's filesystem.

The tools read the original input and create a separate execution-time script;
they do not rewrite the original `.top` file. Keep the editable working script
and its input data in the user's workspace.

For a durable local result when the server shares the workspace, choose a known
generated `output_path`. Existing output files are rejected unless `overwrite`
is true; use that flag only for an output the user intends to replace. A script's
`FILE=` setting is not the tool's final-output destination. For PostScript output,
use `generate_topdrawer_postscript`; it needs TD but not Ghostscript. PNG needs
both TD and Ghostscript.

## Script Device Settings

The current generation tools support a single `SET DEVICE POSTSCRIPT` command
(`POSTSCR` is also accepted). They normalize that command in the execution copy
and replace script-authored `FILE`, `OUTPUT`, or `DDNAME` destinations with a
managed `FILE` path so they can capture the generated output.

For example, `SET DEVICE POSTSCRIPT ORIENTATION=3 FILE=old.ps` can be used for PNG
generation without modifying the original file. The execution copy retains the
orientation and uses a managed intermediate PostScript destination; `old.ps`
is not the requested final PNG path.

If no device command is present, the tool supplies PostScript output. It does
not impose `ORIENTATION=3`: the bundled samples explicitly select that value.
Do not infer a universal server orientation default from the sample setting.

Recognized settings such as `ORIENTATION=0..3`, `LANDSCAPE`/`PORTRAIT`, color,
width/height, `REVERSE`, and `SEQUENTIAL` are carried into the normalized command.
This is a narrow device handler, not full TD syntax validation.

Current tool restrictions include:

- More than one `SET DEVICE` command is rejected.
- Devices other than the supported PostScript device are rejected, including
  interactive display targets and `GPOSTSCRIPT`.
- Interactive, slave, multi-device (`ADD`/`UNIT`), `CHANNEL`, `IDENT`, `NUMBER`,
  `PERMANENT`, and unrecognized/device-specific options are rejected.

An unsupported device or mode can be legitimate TD syntax while unavailable
through these tools. Check the reported category and manual evidence instead
of claiming every rejected setting is invalid TD. Do not silently discard a
requested feature merely to obtain a successful render.

## PNG Controls

| Argument | Default | Meaning |
| --- | --- | --- |
| `dpi` | `160` | Raster resolution |
| `padding` | `12` points | Whitespace added around cropped content |
| `crop` | `true` | Crop to the detected PostScript bounding box |
| `background` | `white` | `white` or `transparent` |

With `crop=false`, the full page is rendered and `padding` is ignored. These
are generation settings, not permission to alter data or change plot semantics.

## Retrieve And Check The Current Result

The generation result returns `artifact_id` and an artifact manifest
`resource_uri`. Read the manifest, then its `output` resource to inspect the
image. Its `source` resource is the execution-time script, not the untouched
original. The `metadata` resource records execution details.

Bundles expire and can be removed under storage limits. Retrieve results needed
for the task rather than treating an artifact URI as a permanent archive.
The PNG metadata's `intermediate_postscript_path` points into a temporary
execution directory and is not a durable downloadable PostScript result. Request
PostScript explicitly if the user needs it. Do not copy execution-time temporary
paths into the user's working script.

Inspect the newly generated image for the requested elements and preserved
previous edits. Report what was actually verified; a successful call or an older
PNG on disk does not prove the current revision is visually correct.

## Diagnose Failures

Use `get_server_runtime_info` for missing `td`/`gs` and executable-path problems.
Distinguish input/path or device-policy failures from TD execution errors,
Ghostscript bounding-box/raster failures, and missing output artifacts. Resolve
an environmental prerequisite before rewriting valid plotting data. If a render
cannot be verified, report the saved script and the specific limitation.

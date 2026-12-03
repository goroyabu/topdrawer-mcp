# Sample Adaptation Notes

Read the section for the selected sample. Commands and examples here cover
ordinary adaptations; consult command guidance/manual text for other options.

## Error-Bar Scatter

Source: [error-bars.top](../assets/samples/error-bars.top).

The synthetic rows use `SET ORDER X Y DX DY`: time (min), measurement (mV),
horizontal symmetric half-width (min), vertical symmetric half-width (mV).
For example, `1 12 0.1 1.0` is centered at (1,12), with X endpoints 0.9/1.1
and Y endpoints 11/13. These are not full widths or statistical confidence levels.

Change numeric rows only to reflect supplied data. A different column order
requires the corresponding `SET ORDER`; changing labels does not convert units.

The starting script plots five unconnected points and both error directions.
Its titles are `Measurement`, `Time [min]`, and `Measurement [mV]`.

Common adaptations:

- Increase the point size with the plotting `SIZE` option; choose a color with
  the plotting color option. Read the current size first to make an actual
  increase. Color applied to a PLOT may affect error bars too unless a separate
  styling arrangement is used; preserve distinctions requested by the user.
- Hide horizontal errors with `PLOT XERROR=OFF`; keep all DX values and
  continue showing vertical errors. Retain any existing color/symbol/size options
  on that same PLOT command.
  A validated combined form is `PLOT BLUE SIZE=2.5 XERROR=OFF`.
- To connect points without losing their symbols/error bars, combine `JOIN 1`
  and the existing PLOT with its options over the same data. `JOIN 1` specifies
  straight segments; a bare JOIN can use a different interpolation mode.

`SET SYMBOL` before reading data establishes symbols on those points. Changing
the default after the data has already been read may not change their stored
symbols. When replacing an assigned symbol's shape, use
`PLOT NOSYMBOL SYMBOL=...` to override the per-point assignment; `SYMBOL=...`
alone only changes the fallback for points without an assigned symbol. Retain
color, size, and error-display options. For join data without assigned symbols,
ordinary `PLOT SYMBOL=...` is sufficient.

The bundled manual spells the error option `XERRORS`, but the installed legacy
TD used for validation rejects that spelling and accepts `XERROR`. The shorter
form above is the validated recipe. Check runtime errors and consult the
available manual when a build differs; do not report a stale PNG as a new render.

## Joined-Line Plot

Source: [join.top](../assets/samples/join.top).

Rows use `SET ORDER X Y`: time (s) and response (a.u.). The five pairs are
(0,1), (1,3), (2,9), (3,27), and (4,81). They are synthetic measurements,
not an instruction to calculate more points from an assumed formula.

`JOIN 1` connects adjacent points with straight segments. Initially the script
has no PLOT command, so it draws no point symbols or error bars. Titles are
`Response`, `Time [s]`, and `Response [a.u.]`.

Common adaptations:

- Add a PLOT of symbols over the same data to show measured positions, retaining
  `JOIN 1`. Use an explicit PLOT symbol if a late `SET SYMBOL` would not apply.
- `SET LIMITS` controls displayed ranges; it does not change the input data.
  Put range-setting commands before drawing axes, JOIN, or PLOT. For example,
  `SET LIMITS X 0 TO 5 Y 0 TO 100` fixes the requested ranges.
- Update the existing top title rather than leaving two overlapping titles.
  Keep unit-bearing axis labels when changing the main title.

Logarithmic scales and smooth interpolation have additional preconditions;
look them up rather than treating them as cosmetic substitutions.

## Output And State

Both samples explicitly use `SET DEVICE POSTSCRIPT ORIENTATION=3` for readable
landscape output and `SET FONT DUPLEX` for Latin labels. The MCP manages the
device output file. Do not copy internal temporary output paths into user scripts.

TD executes commands in order. A setting issued after a plot was drawn does
not retroactively redraw it. Rerun the complete revised script to verify changes.
Avoid adding `NEW PLOT` during ordinary refinements: it can reset settings and
discard the context the current script relies on.

If no renderer is available, review column interpretation and command order
but distinguish this review from execution or visual verification.

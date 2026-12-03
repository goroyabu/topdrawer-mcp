---
name: topdrawer-plotting
description: Create and refine Topdrawer (TD) plots by adapting bundled .top examples. Use for Topdrawer plotting requests, error-bar scatter plots, joined-line plots, or conversational edits to an existing .top script. Includes optional MCP command lookup and rendering. Requests explicitly using Matplotlib or another plotting system should use that system instead.
---

# Topdrawer Plotting

Produce an editable Topdrawer script and refine it as the conversation evolves.
The bundled examples are working starting points, not the limits of TD.

## Choose A Starting Point

| User's goal | Sample |
| --- | --- |
| Points with X/Y error bars | [error-bars.top](assets/samples/error-bars.top) |
| Straight segments joining X/Y points | [join.top](assets/samples/join.top) |

Read the chosen script and its section of [sample guidance](references/samples.md).
Resolve links relative to this skill directory, wherever it was installed.

## Create Or Refine

1. Identify the requested plot and the meaning, order, and units of its data
   columns. Ask if missing information changes the interpretation; otherwise
   use reasonable presentation defaults and carry out the requested edit.
2. For a new plot, adapt a copy of the nearest sample in the user's workspace.
   For a follow-up, read the **current working script** and change that version.
   Keep the maintained examples unchanged.
3. Preserve numeric data, column meanings, and earlier compatible requests.
   Hiding an element is a display change, not permission to delete its data.
   Match `SET ORDER` to the actual column order before reading numeric rows.
4. Check command details when needed. With an available TD MCP, use
   `lookup_command` for known commands, `reverse_lookup_commands` for a goal
   without a command name, and `search_manual` for missing details. Tool names
   may have a client-specific server prefix. Read the returned guidance and
   source evidence rather than guessing unsupported syntax.
5. Save the editable `.top` file and any required data. Apply authorized
   follow-up edits directly; a fully specified edit needs no extra approval.
6. Render when an authorized route is available, then inspect the new output
   for the requested elements and preserved earlier changes. A successful
   command or an existing PNG alone does not prove the current revision is right.
7. Report the file locations, what changed, and what was actually verified.
   Clearly identify any unverified rendering or environment failure.

## Optional Rendering

When the TD MCP is connected, prefer `generate_topdrawer_png` for the working
file. It returns an artifact manifest URI; follow its output resource to inspect
the image. A workspace `output_path` can also be supplied when local image
inspection is useful. Use `overwrite=true` only for a known generated output
being updated; do not overwrite an unrelated user file.

Use `get_server_runtime_info` to separate missing `td`/Ghostscript or path
configuration from a script error. Do not install dependencies or configure
MCP merely because a render is unavailable. Without MCP, continue supported
authoring from the bundled examples. Use another local renderer only if it is
available and authorized; otherwise report "script saved; rendering unverified."

## Keep The Scope Accurate

The MCP sample catalog returns metadata, not these script assets. Read the
bundled files directly. A request beyond these examples may be supported by TD:
consult available references and explain any unresolved gap.

The samples use English labels because legacy TD fonts may not render Japanese.
Preserve label meanings and units and disclose an English fallback. Do not
claim the tool rendered Japanese if the output contains transliterated labels.

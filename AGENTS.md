# Repository Agent Guidance

## Workflow

The source of truth for repository development workflow is:

`docs/development-workflow.md`

Use `CONTRIBUTING.md` for human-oriented contribution steps. Use this file for
repository-specific agent guidance, technical scope boundaries, and judgment
rules that affect implementation choices.

## Project Scope

This repository maintains a minimal MCP server for agent-facing plain-text
search over the Topdrawer manual and narrow runtime rendering of existing
Topdrawer input files.

Focus on simple manual search behavior, narrow render behavior, MCP stdio
compatibility, and a small maintainable Python package layout. Do not turn this
repository into a build/install wrapper for `td` itself.

The repository also maintains an optional distributable plotting skill under
`skills/topdrawer-plotting/`. Keep its samples and required references
self-contained and independently installable. Preserve the narrow MCP runtime
scope: skill authoring guidance must not silently expand server responsibilities.
Document the client/model surfaces actually validated; keep sample scripts under
one maintained source of truth and test those assets directly.

## Reference Data

The MCP server reads a single plain-text manual file by default:
`data/topdrawer.txt`.

Keep the current runtime contract simple: the server should search one
plain-text file or an explicitly configured replacement.

Use `docs/source-policy.md` for canonical manual source decisions, companion
source decisions, and generated data expectations. Small build-time
preprocessing additions are acceptable when they stay within the documented
source policy and an agreed issue scope. Do not add broad preprocessing,
structured indexing, command extraction, or source acquisition machinery
outside that scope.

## Documentation

- Keep README focused on repository purpose, manual text location, render
  prerequisites, setup, and the supported MCP tools.
- Update documentation when the manual text location, MCP tool surface, or
  supported setup flow changes.
- Keep examples consistent with the currently supported MCP surface.
- Check `docs/development-workflow.md` and this file for workflow-impacting
  changes.

## Packaging and Verification

- Keep the repository runnable from a clean environment using documented setup.
- Prefer lightweight reproducible local setup over undocumented assumptions.
- Use `pyproject.toml` for the Python package entrypoint.
- Keep generated artifacts out of version control unless intentionally tracked.
- Verify claims about passing behavior with actual command output before
  reporting success.

## GitHub Operations

- Treat GitHub MCP as read-only and use `gh` CLI for GitHub write operations.
- When creating or editing issue bodies, pull request bodies, or long comments,
  do not embed the full body directly in shell arguments.
- Write the intended Markdown content to a local temporary file first, then use
  the file-based `gh` option where available such as `--body-file`.
- If a `gh` subcommand does not accept a body file for the final action, post
  the long comment first from a temporary file and then run the final command
  separately.

## Planning and Records

- Use concrete GitHub issues and PRs for public scope, acceptance criteria,
  design decisions, implementation rationale, and verification context.
- A bounded Epic may group concrete children under the type/label/closure rules
  in `docs/development-workflow.md`; do not create an unbounded idea backlog.
- Superpowers specs, plans, reports, and scratch records stay local and
  uncommitted in ignored `docs/superpowers/`. Never require a local working note
  as a public review reference, and do not move generated plans into another
  tracked directory merely to publish them.
- Preserve local notes and backups when removing historical tracked files. Use
  commit-pinned GitHub links for historical context; check current code, tests,
  and merged PRs before interpreting an old design as current behavior.
- Put maintained developer/source policies in `docs/`. Put instructions and
  references needed by a plotting agent inside `skills/topdrawer-plotting/`,
  linked from its entrypoint and usable after independent installation.
- Scale planning to the change; do not mandate Superpowers or two planning
  files. Preserve explicit user review checkpoints without adding repeated
  approval gates for already-authorized routine actions.

## Change Guidelines

- Prefer narrow, reviewable changes over large undocumented rewrites.
- Do not silently broaden scope from simple plain-text search into unrelated
  assistant features unless repository policy is updated first.
- Preserve the distinction between:
  - manual data
  - MCP server behavior
  - downstream/editor configuration
- Follow this file for technical boundaries and `docs/development-workflow.md`
  for repository workflow policy.

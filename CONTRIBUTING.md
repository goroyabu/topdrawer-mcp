# Contributing to topdrawer-mcp

## Project Scope

This repository maintains a Topdrawer plotting skill and a narrow MCP server
for manual lookup and rendering. Keep the skill independently installable with
its samples and task references; installation and enablement are separate from
MCP configuration. The current skill supports sample-based authoring with an
optional MCP reference/render route. A bundled standalone local lookup/render
route is still planned work, not an available feature.

Keep contributions aligned with the implemented scope in [README.md](README.md)
and the [skill installation guide](docs/skill-installation.md).

Contributions should preserve these boundaries:

- keep manual search simple and maintainable
- keep render behavior narrow and runtime-focused
- keep the package layout small and understandable
- do not turn this repository into a build/install wrapper for `td`
- do not add broad preprocessing or indexing machinery outside the documented
  source-policy scope

## Before You Start

Before making changes, read:

- `docs/development-workflow.md` for the repository workflow source of truth
- `README.md` for the current runtime surface and setup flow
- `AGENTS.md` for repository-specific agent guidance and policy
- `docs/source-policy.md` for canonical manual source expectations

For suspected security vulnerabilities, follow [SECURITY.md](SECURITY.md) and use
the repository's private reporting channel. Do not include vulnerability details
in public Issues or PRs. Ordinary defects and feature requests use the public
Issue tracker.

### Choosing an Issue Type

Use **Bug** for an observed defect, **Feature** for a concrete capability
request, **Task** for bounded implementation/investigation/documentation work,
and **Epic** for an outcome requiring multiple child Issues. The matching form
sets the type; parent/dependency links and area labels are configured separately.
Blank issues remain available. See the [canonical type and tracking guidance](docs/development-workflow.md#issue-types-and-tracking-epics)
for the complete policy.

## Planning

Before substantive changes, define the purpose, scope, and observable completion
criteria. Record relevant investigation and design decisions in the related
GitHub issue or PR, with detail proportionate to the change. A small correction
can use its PR alone; separate specification and plan files are not mandatory.
See `docs/development-workflow.md` for the canonical policy.

Superpowers working specs, plans, and reports remain local and uncommitted in
ignored `docs/superpowers/`. Publish the context reviewers need in GitHub instead
of linking to a local-only file. Keep maintained current behavior and recurring
policies in normal documentation, and plotting-agent guidance inside the
independently installable skill.

## Development Workflow

1. Start from an up-to-date `main` and create a focused topic branch named
   `<type>/<short-kebab-summary>`, for example `docs/issue-69-development-workflow`.
   Including an Issue number is optional.
2. Implement one coherent change, verify it, and update relevant documentation.
3. Open a PR against `main` and confirm required checks pass.
4. Merge with a merge commit, preserving the PR boundary and individual commits.
5. Verify the remote merge, synchronize local `main`, and remove the merged local
   topic branch when no longer needed. Preserve local notes and unrelated work.

Do not commit or push normal changes directly to `main`, or squash/rebase PRs
into it. Remote head branches are deleted automatically; local synchronization
and cleanup are still necessary. An agent needs explicit authorization to merge
unless the user already authorized that PR's merge.

See the [canonical contribution flow](docs/development-workflow.md#contribution-flow)
for branch naming and cleanup details. Keep this guide a short practical entry
point rather than duplicating the full policy.

## Testing and Verification

Verify the relevant behavior before asking for review or merging. Follow the
[verification tiers and skip rules](docs/development-workflow.md#verification-tiers)
and use the [README test commands](README.md#test).

- run the tests that cover the changed area
- run broader verification when the change affects shared behavior
- keep the repository runnable from a clean environment using the documented
  setup
- update documentation when the runtime surface, manual path behavior, or setup
  flow changes

When a change affects rendering or packaging behavior, verify the documented
workflow still matches the actual commands and prerequisites.

## Commits

Use Conventional Commits for commit subjects.

Use the form:

```text
<type>(<optional-scope>): <summary>
```

Common commit types include:

- `feat`
- `fix`
- `docs`
- `refactor`
- `test`
- `build`
- `chore`

When a scope is useful, prefer repository-relevant scopes such as:

- `mcp`
- `index`
- `data`
- `docs`
- `release`
- `workflow`

If you add a commit body, explain why the change matters rather than listing
files.

Example:

```text
docs(workflow): add contributor guide

- Give human contributors a single entry point for day-to-day workflow
- Preserve AGENTS.md as repository-specific agent guidance
```

## Pull Requests

Before merging a pull request:

- confirm the relevant verification steps pass
- confirm any necessary documentation updates are included
- use the repository pull request template
- keep the title and labels useful for release notes
- use applicable area labels from the [canonical issue and label policy](docs/development-workflow.md#issue-types-and-tracking-epics)

Use a closing reference only when the PR completes the related Task, Bug, or Feature;
use a non-closing reference for partial fixes and parent Epics. Investigation,
duplicate, and not-planned closures follow the [issue closure policy](docs/development-workflow.md#issue-close-policy).

## Releases

Prepare version metadata and relevant documentation in a focused release PR.
After merge, confirm required CI passes on the resulting release commit before
tagging it and creating the GitHub Release. Use GitHub-generated release notes.

Follow the [canonical release flow](docs/development-workflow.md#release-flow)
for the complete sequence, including `pyproject.toml` / `uv.lock` consistency
and local cleanup. Component versioning and release-note categorization are
separate decisions; this guide does not define a new standalone distribution.

## References

- `docs/development-workflow.md`: workflow source of truth
- `README.md`: runtime behavior, setup, and MCP tool surface
- `SECURITY.md`: supported versions, private vulnerability reporting, and scope
- `AGENTS.md`: repository-specific agent guidance
- `docs/source-policy.md`: canonical manual-source decisions

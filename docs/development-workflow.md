# Development Workflow

## Source of Truth

This document is the source of truth for repository development workflow.

- `AGENTS.md` provides repository-specific agent guidance and points agents to
  this document for workflow policy.
- `CONTRIBUTING.md` provides human-oriented contribution steps and points
  contributors to this document for workflow policy.

When workflow rules change, update this file first.

## Issue Policy

Use GitHub issues for concrete tasks, bugs, and operational problems with a
bounded outcome. Record the public scope, acceptance criteria, design decisions,
and relevant investigation in the issue body or comments. Record implementation
choices, verification, and review context in the pull request.

Keep open-ended ideas out of the actionable backlog until a concrete task can
be defined. An existing issue or PR can retain historical discussion without
turning every candidate idea into required work. A small correction does not
need a separate issue when its PR provides sufficient context.

## Issue Types And Tracking Epics

Use `Epic` for a bounded outcome delivered through multiple child issues,
`Task` for independently reviewable work, and `Bug` for an observed defect.
The existing `Feature` type remains available for feature requests; a separate
Feature hierarchy level is not required. Set parent/sub-issue relationships
explicitly: assigning a type does not create a hierarchy.

An Epic is a tracking exception to the single-task scope above. It must have a
finite outcome, overall acceptance criteria, concrete child issues, and links
to relevant public issue/PR decisions. Keep it bounded rather than using it as
an open-ended roadmap or idea backlog. Close an Epic only after its required children
have completed and the overall acceptance criteria are satisfied. Close child
Tasks after their corresponding changes merge; do not use a child PR to close
the parent Epic prematurely.

Use labels for areas such as `skills`, `testing`, `data`, `docs`, and `mcp`.
Use the existing `docs` label for this convention rather than adding another
documentation label. Do not duplicate Epic/Task types as labels. Apply an area
label only when the issue includes work in that area; leave unrelated existing
labels and historical issues unchanged.

## Planning And Public Records

Define the purpose, scope, and observable completion criteria before implementing
substantive changes. Scale planning detail to the change: a focused issue or PR
may be sufficient; complex changes may need a fuller design and implementation
approach. Do not require two planning files or a particular planning tool for
every change. Typo, comment, link, and formatting corrections can be explained
in their PR without separate planning records.

Public decisions, rationale, and verification summaries belong in GitHub issues
and PRs. Maintained documentation describes current behavior and recurring
policies; it is not an archive of generated implementation plans.

Superpowers specifications, plans, evaluation reports, and other working notes
stay local and uncommitted under `docs/superpowers/`. That directory is ignored,
is not distributed, and must not be a required reference for users, reviewers,
or installed skills. Publish the necessary explanation on GitHub rather than
requiring access to a local note. Keep private or oversized raw evaluation traces
local; retain reviewable public summaries and maintained test inputs separately.

Previously published working records remain accessible in Git history. Use
commit-pinned links for historical references, clearly distinguished from
current contracts. Removing files from the tracked tree must preserve retained
local copies; do not rewrite published history or discard backups.

Approval of an approach covers routine execution within that scope; planning
phases do not introduce repeated approval gates. Respect explicit user review
checkpoints, including requests to stop before committing or creating a PR.

## Contribution Flow

For normal development work:

1. Start from `main`.
2. Create a focused topic branch.
3. Establish the scope and completion criteria with proportionate planning.
4. Record relevant decisions publicly and resolve material open questions before
   implementation.
5. Implement the change.
6. Run the relevant verification steps.
7. Update any required documentation.
8. Open a pull request and link the related issue when applicable.

Keep changes narrow and reviewable.

## Distributable Skills

Skills may be maintained alongside the MCP server under `skills/`. Their
installation and enablement remain separate from MCP configuration. Keep each
distributed skill self-contained, with one maintained source for sample assets.

For skill changes, verify both sample execution and real agent behavior when
applicable. Record the actual client, model, available tools, and limitations;
syntax validation or a successful render alone does not prove a skill works.
Use isolated evaluation workspaces without modifying the user's global setup.

## Release Flow

For repository releases such as `1.0.0`, use this sequence:

1. Confirm that the intended release scope is already complete on `main`.
2. Create a focused release branch from `main`.
3. Bump the package version in `pyproject.toml`.
4. Update `uv.lock` when the editable project entry records the package
   version, so the lockfile stays consistent with `pyproject.toml`.
5. Run the relevant verification for the release-preparation branch.
6. Open and merge a pull request containing the version bump and any release
   workflow documentation updates.
7. After the pull request is merged, create the release tag and GitHub Release
   from the merged `main` state.
8. Sync local branches and clean up the release branch after the release work
   is complete.

Keep release changes narrow. Do not mix unrelated feature work into the
release-preparation branch.

## Issue Close Policy

Issues close when the corresponding change is merged to `main`.

Before a change is ready to merge, all of the following must already be true:

- the implementation is complete for the intended fix
- the relevant verification has been run successfully
- the necessary documentation updates are included

## Documentation Check Requirements

For every change, check whether updates are needed in:

- this document
- `AGENTS.md`

Also check `README.md` when a change affects:

- runtime behavior
- setup instructions
- MCP tool surface

## Documentation Audiences And Change Intent

- `README.md` and `docs/skill-installation.md`: purpose, setup, and installation.
- `docs/development-workflow.md` and `docs/source-policy.md`: maintained developer
  workflow and reference-data authoring policies.
- `skills/topdrawer-plotting/SKILL.md` and its supporting references/assets:
  instructions and resources needed while plotting. Keep installed-skill links
  within the distributed skill; do not require the source checkout's `docs/`.
- GitHub issues/PRs: public scope, design decisions, implementation rationale,
  verification results, and review history.
- Local ignored working notes: optional planning and scratch evidence, never a
  substitute for public review context or maintained runtime guidance.
- Commit messages: implementation history, using Conventional Commits.

Keep each maintained explanation in one source and link to it. Human-readable
repository guides may link into the skill's references; do not maintain duplicate
copies of the same runtime instructions.

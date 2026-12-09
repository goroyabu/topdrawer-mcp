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
Use `Feature` for a concrete request for a new capability or improvement: state
the problem and desired behavior without requiring an implementation plan.
A proposal does not imply approval or an implementation commitment. Types do
not indicate priority or impose a fixed Epic/Feature/Task hierarchy.

Use the matching Bug, Feature, Task, or Epic form in the Issue chooser. Forms
set the Issue type and collect information proportionate to that kind of work;
blank issues remain available. Set parent/sub-issue relationships and blocking
dependencies explicitly. Body links do not create those relationships.
Area labels, priority, assignees, and Project membership are separate metadata;
forms do not assign them automatically. Use the private security contact in the
chooser for suspected vulnerabilities rather than a public form.

An Epic is a tracking exception to the single-task scope above. It must have a
finite outcome, overall acceptance criteria, and existing child Issues or a
concrete breakdown of planned child work, with links to relevant public
issue/PR decisions. Keep it bounded rather than using it as
an open-ended roadmap or idea backlog. Close an Epic only after its required
children have completed and the overall acceptance criteria are satisfied.
Apply the closure rules below to child Tasks; do not use a child PR to close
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

1. Start from an up-to-date `main`.
2. Create a focused topic branch.
3. Establish the scope and completion criteria with proportionate planning.
4. Record relevant decisions publicly and resolve material open questions before
   implementation.
5. Implement the change.
6. Run the relevant verification steps.
7. Update any required documentation.
8. Open a pull request against `main` and link the related issue when applicable.
9. Confirm relevant verification and required GitHub checks pass before merging.
10. Merge with a merge commit; do not squash or rebase PRs into `main`.
11. Verify the remote merge, synchronize local `main`, and delete the merged
    topic branch when it is no longer needed. Preserve unrelated branches,
    local working notes, and backups.

Keep changes narrow and reviewable. Do not commit or push normal development
changes directly to `main`. Merge commits preserve PR boundaries and individual
commits. Creating a PR does not authorize an agent to merge it; obtain explicit
user authorization unless already granted for that PR.

Name topic branches `<type>/<short-kebab-summary>`, using a descriptive type
such as `feat`, `fix`, `docs`, `test`, `chore`, `ci`, or `release`. An Issue number
is optional context after the type, for example
`docs/issue-69-development-workflow`; it does not replace the descriptive name.
This is a naming convention, not an additional CI gate.

GitHub automatically deletes merged head branches. Fetch/prune stale remote
references and remove only merged local topic branches that are no longer
needed; automatic remote deletion does not synchronize the local checkout.
Preserve retained files when switching or synchronizing branches.

## Distributable Skills

Skills may be maintained alongside the MCP server under `skills/`. Their
installation and enablement remain separate from MCP configuration. Keep each
distributed skill self-contained, with one maintained source for sample assets.

For skill changes, verify both sample execution and real agent behavior when
applicable. Record the actual client, model, available tools, and limitations;
syntax validation or a successful render alone does not prove a skill works.
Use isolated evaluation workspaces without modifying the user's global setup.

## Verification Tiers

The required GitHub check remains `Pytest`. PR and main CI prepare the locked
Python test environment and Inspector 0.21.2 before running the non-render
pytest selection. Required coverage includes unit/data checks, plotting skill
bundle integrity, evaluation-input structure, and non-render MCP integration.
The job also builds a wheel and checks its installation in a fresh temporary
environment outside the checkout. This smoke check covers imports and console
entries, not bundled manual data or rendering from an installed package.

Tests retain the `unit` and `integration` markers. `inspector` identifies tests
requiring the prepared MCP Inspector; `render` identifies actual drawing tests,
including those using Inspector. CI selects `not render`, uses
`--require-inspector`, and rejects any skipped selected test. Test counts may
change; the guarantee is the selected coverage, not a fixed number of tests.
The Actions summary reports bootstrap, test, required-coverage, and package
outcomes separately, with rendering and agent evaluation marked not run.

For ordinary local pytest runs, absent optional prerequisites may skip with a
reason. `--require-inspector` and `--require-render` make absence fail for selected
tests in their respective tiers. Invalid explicit executable overrides always
fail. Once a process is attempted, nonzero exits, timeouts, malformed responses,
and assertion failures are failures, including in optional local runs. Inspector
calls have a 30-second deadline after dependency preparation; tests do not
install Inspector or download dependencies during each call.

Actual TD/Ghostscript rendering remains a separate local verification tier.
Use the existing application executable resolution, including
`TD_EXECUTABLE_PATH` and `GS_EXECUTABLE_PATH`; PostScript-only cases need TD but
not Ghostscript. Prepare dependencies explicitly before requiring this tier.
Successful file generation does not by itself establish visual correctness.

Bundle validation checks required metadata and maintained Markdown local-file
links in a copied skill directory. It does not interpret instructions or prove
agent behavior. Evaluation-fixture checks validate input structure; they do
not execute conversations. Run authenticated Codex/Copilot evaluations
separately when applicable and record actual client/model/runtime evidence.
Do not infer these guarantees from a green CI check or run them automatically
in public CI. See README for executable local verification commands.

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
7. Verify the remote merge and confirm required CI succeeds on the resulting
   release commit on `main`.
8. Create the matching `vX.Y.Z` tag on that verified commit and create the GitHub
   Release from the tag, using GitHub-generated release notes. Do not tag an
   unverified newer commit merely because `main` advanced in the meantime.
9. Sync local branches and clean up the release branch after the release work
   is complete.

Keep release changes narrow. Do not mix unrelated feature work into the
release-preparation branch.

## Issue Close Policy

For implementation or documentation work, close a Task, Bug, or Feature when the change
completing its scope is merged to `main`. A partial fix should reference the
issue without a closing keyword. Before merge, the intended work, relevant
verification, and necessary documentation must be complete.

Not every issue requires a code or documentation PR:

- For duplicates, link the issue that tracks the work and explain the closure.
- For work that will not be pursued, record the decision and reason; do not
  describe it as an implemented fix.
- For investigation-only tasks, publish findings, conclusions, and unresolved
  limitations against the acceptance criteria. Close when those criteria are
  satisfied; required document/code changes still need their corresponding PR.
  Unresolved work within scope is not complete merely because investigation
  stopped or an owner decision is still pending.

Close an Epic only after all required child work and its overall acceptance
criteria are satisfied. A child PR can close its Task while referencing the Epic
without closing it.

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

# Security Policy

## Supported Versions

Security reports are evaluated against the `main` branch and the latest formal
release. Fixes are normally developed on `main` and included in a future release
when appropriate. Reports about older versions are welcome for assessing whether
the issue also affects the current code.

This project does not promise fixes for older releases, backports, or a specific
response or remediation time. Reports are reviewed as maintainer availability
permits.

## Reporting a Vulnerability

For a suspected security vulnerability, use GitHub's private vulnerability
reporting for this repository. Open the
[Security page](https://github.com/goroyabu/topdrawer-mcp/security), select
**Advisories**, then **Report a vulnerability**. Do not disclose suspected
vulnerability details through public Issues, discussions, or pull requests.

Include the following information when available:

- the affected version or commit; for an installed skill, its source revision
  if known;
- the relevant component, configuration, operating system, and dependency
  versions; include TD/Ghostscript or agent/client details only when relevant;
- reproduction steps and a minimal script, input, or other example;
- the observed and expected behavior;
- the potential impact; and
- any suggested mitigation or fix.

Use synthetic or minimized inputs where possible. Remove credentials, tokens,
and unrelated private data from scripts, configuration, logs, and attachments.

Maintainers may investigate the report, ask for more information, or explain why
it is not considered a security issue. Ordinary defects and feature requests
belong in the [public Issue tracker](https://github.com/goroyabu/topdrawer-mcp/issues).
When appropriate, maintainers coordinate fixes and disclosure with the reporter.
Submitting a report does not guarantee a Security Advisory or CVE assignment.

## Scope

Reports may concern repository-maintained behavior, including:

- the plotting skill's instructions, references, samples, and distributed assets;
- MCP manual/reference lookup, file handling, process execution, rendering, and
  generated-artifact handling;
- repository-maintained supporting scripts and package behavior; and
- CI and release workflows.

A skill's instructions do not create a sandbox or replace the agent host's
permissions. Describe a concrete issue in this repository's maintained content
or behavior rather than assuming arbitrary user-supplied TD scripts are safe.

TD, Ghostscript, agent clients/models, and other external dependencies are
maintained by their respective projects. Reports involving their interaction
with this repository are welcome for initial triage. If a concern originates
entirely upstream or in an external dependency, the reporter may be asked to
coordinate with that project. This repository cannot promise an upstream or
dependency fix or timetable.

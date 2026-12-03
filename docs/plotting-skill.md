# Topdrawer Plotting Skill

The optional `topdrawer-plotting` Agent Skill helps an agent adapt a runnable
example and refine the current `.top` script through conversation. It bundles
an error-bar scatter plot and a straight joined-line plot with focused guidance.
It does not install Topdrawer or change the MCP server's tool surface.

## Install The Skill Separately

Copy the **entire** directory, including `references/` and `assets/`. The plain
`skills/` directory in this repository is the distribution source, not a request
to automatically enable the skill for repository contributors.

For a Codex workspace:

```bash
mkdir -p /path/to/plot-workspace/.agents/skills
cp -R /path/to/topdrawer-mcp/skills/topdrawer-plotting /path/to/plot-workspace/.agents/skills/
```

For a GitHub Copilot CLI workspace:

```bash
mkdir -p /path/to/plot-workspace/.github/skills
cp -R /path/to/topdrawer-mcp/skills/topdrawer-plotting /path/to/plot-workspace/.github/skills/
```

Start a fresh session in that workspace and check its skill list. In Codex,
explicitly invoke `$topdrawer-plotting`; in Copilot CLI, use `/skills` to inspect
the discovered skill. Also try a normal request mentioning Topdrawer to check
automatic selection. Discovery depends on the client and version; see the
[evaluation summary](https://github.com/goroyabu/topdrawer-mcp/pull/66)
for the surfaces and models actually exercised.

Do not install both workspace and personal copies unless intended. An installed
copy does not automatically update when this repository changes; replace the
whole copied directory when updating.

## Independent Enablement

MCP configuration and skill discovery are separate:

- MCP only: use the tools directly, without installing this skill.
- Skill only: use bundled scripts and guidance; report rendering as unverified
  if no authorized renderer is available.
- Both: use MCP command/manual lookup and generation tools when needed.

For Codex, an individual local skill can be disabled without deleting it using
an entry in the user's Codex configuration:

```toml
[[skills.config]]
path = "/path/to/plot-workspace/.agents/skills/topdrawer-plotting/SKILL.md"
enabled = false
```

Restart Codex after changing that configuration. Remove the entry or enable it
again to restore discovery. For Copilot CLI, use `copilot skill disable
topdrawer-plotting` and `copilot skill enable topdrawer-plotting` (these persist
to the user's configuration). Alternatively, remove only the installed skill
directory. Do not delete a user's working `.top` files or plots.

An MCP server can be disabled independently through the client's MCP settings;
this does not remove the copied skill. The exact controls for plugin-provided
skills or servers can differ. No plugin is required by this distribution.

## Optional MCP And Rendering

Configure MCP separately from the skill. For Codex CLI, add an entry to its
configuration (replace all paths):

```toml
[mcp_servers.topdrawer]
command = "uv"
args = ["--directory", "/absolute/path/to/topdrawer-mcp", "run", "topdrawer-mcp"]
enabled = true

[mcp_servers.topdrawer.env]
UV_CACHE_DIR = "/absolute/path/to/writable/uv-cache"
TD_EXECUTABLE_PATH = "/absolute/path/to/td"
GS_EXECUTABLE_PATH = "/absolute/path/to/gs"
```

Set `enabled = false` to disable that server without removing the skill, and
restart the client. See [Codex MCP configuration](https://developers.openai.com/codex/mcp).

For Copilot CLI, save the following as a separate configuration file:

```json
{
  "mcpServers": {
    "topdrawer": {
      "type": "stdio",
      "command": "uv",
      "args": ["--directory", "/absolute/path/to/topdrawer-mcp", "run", "topdrawer-mcp"],
      "env": {
        "UV_CACHE_DIR": "/absolute/path/to/writable/uv-cache",
        "TD_EXECUTABLE_PATH": "/absolute/path/to/td",
        "GS_EXECUTABLE_PATH": "/absolute/path/to/gs"
      }
    }
  }
}
```

Pass it only when wanted using `copilot --additional-mcp-config @/absolute/path/to/mcp.json`.
Omit it for skill-only use; `--disable-mcp-server topdrawer` can disable an
otherwise configured server for that invocation. Existing configurations are
augmented by this flag, so also check `/mcp` for other active servers. See the
[Copilot CLI reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-programmatic-reference).

Use the [README](../README.md#render-prerequisites) for render prerequisites.
Configure an absolute repository location for the server. The server
must resolve `td` and, for PNG output, Ghostscript. Use explicit executable
overrides when the client has a different PATH, and call
`get_server_runtime_info` to diagnose missing prerequisites.

For a nested `uv` process in a restricted environment, pass `UV_CACHE_DIR` in
the MCP server's own environment, not just in the parent shell. A writable
cache directory is required. The evaluation uses a temporary cache and explicit
`TD_EXECUTABLE_PATH` / `GS_EXECUTABLE_PATH`; it does not change global settings.

The sample catalog tools currently return metadata only. The actual scripts
for this skill are its bundled assets, not `get_manual_sample` responses.

## Expected Outputs And Limits

Ask for a plot, supply the column meanings, and then request changes in the
same conversation. The agent should deliver an editable script, any required
data, and a rendered artifact when possible, with an accurate verification
statement. Samples use inline synthetic data, so no separate data file is needed.

The installed legacy TD build may not support Japanese text in labels. The
examples use English labels with units; the agent should disclose this fallback
when a Japanese label cannot be rendered. The default sample device is
PostScript with `ORIENTATION=3` for readable landscape PNG output. The MCP
render tools manage the output filename.

These two samples are starting points, not full command coverage. Broader chart
families, advanced interpolation, and other Copilot product surfaces are not
automatically validated by this skill's initial evaluation.

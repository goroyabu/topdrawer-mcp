# Installing the Topdrawer Plotting Skill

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

Use the [README](../README.md#render-prerequisites) for executable setup and
server configuration. In a restricted environment, set `UV_CACHE_DIR` in the MCP
server's own environment when its nested `uv` process needs a writable cache.
These settings are independent of installing or enabling the skill.

## Usage Guidance And Validation Scope

For plotting and editing, the installed skill's entrypoint routes the agent to
its bundled [sample guidance](../skills/topdrawer-plotting/references/samples.md)
and [rendering guidance](../skills/topdrawer-plotting/references/rendering.md).
Those references travel with the copied skill; runtime use does not require
this installation guide or the repository checkout.

The initial validation covered Codex CLI and GitHub Copilot CLI adapting the two
sample families. See the [public evaluation summary](https://github.com/goroyabu/topdrawer-mcp/pull/66)
for the actual clients, models, outcomes, and limitations. Broader chart families,
advanced interpolation, and other client surfaces are not automatically
validated. The standalone local reference/render route is future work in #63,
#64, and #65, not functionality supplied by this documentation change.

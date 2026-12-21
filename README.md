# memdrive plugins

Each plugin connects an AI app to the same personal drive. For sign-in help, example prompts, and file permissions, open the user guide for your app.

| Client | User guide | Package files | Marketplace catalog |
| --- | --- | --- | --- |
| ChatGPT and Codex | [Get started](openai/README.md) | [Manifest](openai/plugin.json) · [MCP](openai/mcp.json) | [Codex](.agents/plugins/marketplace.json) |
| Claude and Claude Code | [Get started](claude/README.md) | [Manifest](claude/.claude-plugin/plugin.json) · [MCP](claude/mcp.json) | [Claude Code](.claude-plugin/marketplace.json) |
| Grok Build | [Get started](grok/README.md) | [Manifest](grok/plugin.json) · [MCP](grok/mcp.json) | [Grok Build](.cursor-plugin/marketplace.json) |
| Perplexity Computer | [Get started](perplexity/README.md) | [Manifest](perplexity/plugin.json) · [MCP](perplexity/mcp.json) | [GitHub folder import](perplexity/README.md#connect-your-drive) |
| Google Antigravity | [Get started](antigravity/README.md) | [Manifest](antigravity/plugin.json) · [MCP](antigravity/mcp_config.json) | [GitHub folder install](antigravity/README.md#connect-your-drive) |

## Test a local package

Run the commands below from the folder containing this README. All packages point to the live service at `https://mcp.memdrive.app/mcp`. Use a test account and sample data. Check for an existing memdrive connection before adding another one.

### ChatGPT and Codex

For a local Codex test, register this folder as a marketplace and check that memdrive appears in the catalog.

```sh
codex plugin marketplace add "$PWD"
codex plugin list --marketplace memdrive-plugins --available
```

Open `/plugins`, install **memdrive** from **memdrive-plugins**, and sign in when prompted. To test the hosted server directly in ChatGPT, follow the [ChatGPT connection guide](https://memdrive.app/connect/chatgpt). A direct connection tests the server independently of the submission ZIP.

### Claude Code

For a single session, run `claude --plugin-dir "$PWD/claude"`. For a persistent local install, start Claude Code here and run `/plugin install memdrive --marketplace ./`. Choose one method. Open `/mcp` and select memdrive to authenticate.

Validate the package and catalog separately. The last command also checks directory submission requirements, including the README and license.

```sh
claude plugin validate --strict ./claude
claude plugin validate --strict ./.claude-plugin/marketplace.json
claude plugin validate --strict --profile directory ./claude
```

### Grok Build

If your workspace allows [local plugin imports](https://docs.grok.com/build/agents-window/plugins#test-plugins-locally), copy the contents of `grok/` into `~/.cursor/plugins/local/memdrive/`. Both JSON files should sit directly inside `memdrive/`. Restart the editor, open **Customize → MCPs**, and sign in to memdrive.

### Google Antigravity

From a clone of this repository, validate and install the local package with the Antigravity CLI.

```sh
agy plugin validate --strict ./antigravity
agy plugin install ./antigravity
```

### Verify the connection

Use the first prompt in the relevant user guide. Check that the app creates a new file and reads back the exact text in the same conversation. Start a fresh chat and use the follow-up prompt to find the file again. To check cross-app access, use another client connected to the same account.

## Package layout

OpenAI and Grok Build use Agent Plugins 1.0.0. Each client discovers `mcp.json` beside `plugin.json` at the package root. Both use Streamable HTTP. The marketplace catalogs stay at the root of this collection.

- **OpenAI** stores the listing, example prompts, and [light](openai/assets/icon.png) and [dark](openai/assets/icon-dark.png) icon paths under `extensions["com.openai"].interface` in the manifest.
- **Claude** uses `.claude-plugin/plugin.json` to reference [its icon](claude/assets/icon.png) and HTTP server configuration. Preserve hidden directories when copying the package or the catalogs. In macOS Finder, press **Command + Shift + .** to show them.
- **Grok Build** reads the [icon](grok/assets/icon.png) path from its marketplace catalog.
- **Perplexity Computer** imports `perplexity/` from GitHub and reads `mcp.json` beside `plugin.json`. The package includes the [memdrive icon](perplexity/assets/icon.png).
- **Google Antigravity** reads `mcp_config.json` beside its native `plugin.json`, which references the [memdrive icon](antigravity/assets/icon.png).

## MCP Registry metadata

[`server.json`](server.json) describes the hosted memdrive server for the [MCP Registry](https://modelcontextprotocol.io/registry/about). Validate the metadata with `mcp-publisher validate`. Before publishing, check that `version` matches the hosted server's `serverInfo.version`. Each plugin has its own version.

## License and trademarks

Functional Systems Corp. distributes the plugin configurations, documentation, and scripts in this collection under the [MIT License](LICENSE). The source code for the hosted memdrive service and web app is outside the scope of this license.

The license grants no trademark rights in the memdrive name or logo. For questions about brand use, contact [support@memdrive.app](mailto:support@memdrive.app).

## Sync the license and icons

The root [LICENSE](LICENSE), [standard icon](assets/icon.png), and [dark icon](assets/icon-dark.png) are the originals. Each package ships its own copy of the license and standard icon. OpenAI also ships the dark icon.

```sh
python3 scripts/sync-assets.py
python3 scripts/sync-assets.py --check
```

The first command updates missing or changed copies. The second checks every copy without writing and exits with an error if any differ.

## Build the OpenAI submission ZIP

The [OpenAI submission guide](https://developers.openai.com/plugins/deploy/submission) requires authentication settings on the remote server entry. The [Agent Plugins 1.0.0 MCP schema](https://agent-plugins.org/schemas/1.0.0/mcp.schema.json) excludes server-level extensions. Keep the local package portable and add those fields when building the ZIP.

Maintainers with the separate `memdrive-plugin-review/` folder beside this collection can run the following commands.

```sh
python3 scripts/sync-assets.py --check
python3 ../memdrive-plugin-review/build.py
```

The builder reads `openai.json` from that private folder. It adds OAuth settings for CIMD to `mcp.json` and review and publication details to `plugin.json`. The ZIP contains both JSON files, both icons, and `LICENSE`. The builder prints the archive path and leaves the local package unchanged.

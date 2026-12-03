# Connectors

PM OS connects to your tools in 3 ways. It tries them in this sequence.

| Tier | What | Who made it | Data leaves your machine? |
|---|---|---|---|
| 1 | Official remote MCP server | The vendor | Yes, to the vendor (OAuth sign-in) |
| 2 | Printing Press CLI | Community (see `printing-press.md`) | Yes, to the vendor API (your API key) |
| 3 | File exports in `<ws>/sources/` | You | No |

All modules work with Tier 3 only. Tier 1 and Tier 2 make the data fresh, so you do not export by hand.

## Read only by default

- Where the vendor gives a read-only address, `connect` uses it. Example: Linear `readonly_url`. Use `--allow-write-url` to use the full address.
- For all tools, the agent obeys `system/policies/approval.md`. It makes an outbox draft and waits for `approve <id>` before a write.

## How to add a connector

1. Find the vendor's own entry in the official MCP Registry:
   `https://registry.modelcontextprotocol.io/v0/servers?search=<vendor>`
2. Use the entry only if its name starts with the vendor's domain in reverse (for example `com.notion/...`) or the vendor's own GitHub organization (for example `io.github.miroapp/...`). The registry checks who owns these names.
3. Copy the `remotes` URL exactly. Do not change it.
4. Add a `[connectors.<key>]` block to `<ws>/overrides/connectors/registry.toml` (your copy) with `tier = 1` and `source = "MCP Registry: <entry name>"`.
5. Run `python3 scripts/pmos.py connect --list` to check it.

If you cannot find a vendor entry, do not use an address from a blog or a forum. Use Tier 2 or Tier 3.

## Agent config files that `connect` writes

| Agent | File | Sign in |
|---|---|---|
| Claude Code | `.mcp.json` in this folder | Start `claude` here, type `/mcp`, select the server, then sign in. |
| Cursor | `.cursor/mcp.json` in this folder | Open Cursor Settings, then MCP. Select "Connect" or "Login" for the server. |
| Codex | Prints `codex mcp add` commands | Run the commands, then `codex mcp login <name>`. |

Agent menus change often. If a step is different in your version, read the agent's MCP documentation.

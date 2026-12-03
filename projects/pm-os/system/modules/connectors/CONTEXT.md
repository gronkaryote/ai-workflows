# Module: connectors (PM 2.0 Tools)

**Job:** Connect, check or change the links to the user's tools. Tools in PM 2.0: Claude, Cursor, Codex, AI agents, MCP, evals and shared product context.

## Inputs

| Source | File | Scope | Why |
|---|---|---|---|
| Registry | `system/connectors/registry.toml` (or the override) | Full | Allowed addresses |
| Connector guide | `system/connectors/README.md` | Full | Tiers and sign-in steps |
| Printing Press guide | `system/connectors/printing-press.md` | Full | Tier 2 |
| Settings | `<ws>/config/settings.toml` | `connectors`, `agents`, `write` | Current state |

## Process

1. Run `python3 scripts/pmos.py connect --list`. Show the table to the user.
2. Ask what the user wants: add a connector, remove one, check one, or add a new tool to the registry.

### Add
3. Find the tool in the registry. If it is not there, follow "How to add a connector" in `system/connectors/README.md`. Do not guess an address.
4. Tell the user the tier, the address and the source.
5. When the user agrees, run `python3 scripts/pmos.py connect --agent <agent> --tools <keys> --write`.
6. Give the sign-in steps that the script prints.
7. After sign-in, do one read-only test call.
8. Run `python3 scripts/pmos.py connect --record <keys>`.

### Check
9. For each selected connector, do one read-only call. Report: works, needs sign-in, or fails (with the error).

### Remove
10. Tell the user which config file has the entry. Ask before you change the file.

**Checkpoint:** Before step 5 and step 10, wait for the user to agree.

## Audit

- [ ] Each address came from the registry.
- [ ] Each test call was read-only.
- [ ] No secret was written to a file.

## Outputs

| Artifact | Location |
|---|---|
| Agent MCP config | `.mcp.json`, `.cursor/mcp.json`, or printed Codex commands |
| Selected connectors | `<ws>/config/settings.toml`, `connectors.selected` |

# Update (trigger: `update`)

An update replaces the tool files. It never replaces your data.

## What changes and what does not

| Changes | Does not change |
|---|---|
| `system/`, `scripts/`, `demo/` | `workspace/` (all your data) |
| `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/` | `demo-workspace/` |
| `README.md`, `.gitignore` | `.pmos-mode`, `.mcp.json`, `.cursor/mcp.json` |
| | `<ws>/overrides/` (your customizations) |

New keys in the default settings are added to your `settings.toml`. Your values do not change.

## Steps for the agent

1. Ask the user how they got PM OS: **git clone**, or **copy or zip**.

### Git clone
2. Run `git status`. If a tool file has local changes, tell the user. Suggest that they move the change to `<ws>/overrides/` first (see `system/customize.md`).
3. Run `git pull`. Git does not touch `workspace/`, because `.gitignore` blocks it.
4. Run `python3 scripts/pmos.py update --data-only`. It adds new settings keys and runs migrations.
5. Go to step 9.

### Copy or zip
6. Ask the user to put the new version in a separate folder. It must not be inside this folder.
7. Run `python3 scripts/pmos.py update --from <new-folder> --dry-run`. Show the result.
8. When the user agrees, run the same command with no `--dry-run`. The script makes a backup of the old tool files in `.pmos-backups/`.

### Both
9. Run `python3 scripts/pmos.py validate`.
10. Read the lines that start with `CHECK:`. Each one is an override of a system file. Show the user the difference between the override and the new system file. Ask what to keep.
11. Read `system/CHANGELOG.md`. Tell the user what is new.
12. Run `python3 scripts/pmos.py status`.

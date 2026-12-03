# Customize (trigger: `customize`)

You can change PM OS without code. Put your changes in `<ws>/overrides/`. Updates never change that folder.

## What you can change

| To change | Copy this file | To this place | Then edit the copy |
|---|---|---|---|
| A module's steps | `system/modules/<m>/CONTEXT.md` | `<ws>/overrides/modules/<m>/CONTEXT.md` | Steps, inputs, checkpoints |
| An artifact format | `system/templates/<type>.md` | `<ws>/overrides/templates/<type>.md` | Sections. Keep the front matter keys. |
| A policy | `system/policies/<p>.md` | `<ws>/overrides/policies/<p>.md` | For example, your style rules |
| The connector list | Make a new file | `<ws>/overrides/connectors/registry.toml` | Add `[connectors.<key>]` blocks. See `system/connectors/README.md`. |
| Settings | Nothing to copy | `<ws>/config/settings.toml` | Cadence, stale days, modules, write mode |
| Product context | Nothing to copy | `<ws>/config/profile.md` | Goals, segments, voice examples |

## Make a new module

1. Make the folder `<ws>/overrides/modules/<new-module>/`.
2. Copy a module `CONTEXT.md` that is similar. Keep the sections: Inputs, Process, Checkpoint, Audit, Outputs.
3. Keep the file under 80 lines.
4. Tell the agent: `run <new-module>`.

## Turn a module off

Add its name to `modules.disabled` in `<ws>/config/settings.toml`. The status view shows it in gray.

## Steps for the agent

1. Ask what the user wants to change.
2. Find the row in the table above.
3. Copy the file to the override path. Do not edit the file in `system/`.
4. Make the change with the user.
5. Run `python3 scripts/pmos.py validate` and `python3 scripts/pmos.py status`.

# Migrations

A migration changes the data in a workspace when a new version needs a new format. Most updates need no migration.

## Rules

1. File name: `NNN_short-name.py`, for example `002_rename-brief-status.py`. Use the next number.
2. The file has one function: `migrate(ws)`. `ws` is the workspace folder (a `pathlib.Path`). The function returns a short message.
3. A migration must be safe to run on a workspace that already has the new format.
4. A migration must not delete user files. Rename or copy instead.
5. `update` runs each migration one time for each workspace. It records the name in `<ws>/config/.pmos-state.json`.

Version 0.1.0 has no migrations.

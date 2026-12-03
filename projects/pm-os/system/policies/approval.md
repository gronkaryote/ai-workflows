# Policy: Write Approval

PM OS reads from your tools. It does not write to your tools without your approval.

## What is a write

A write is any action that creates, changes, moves, comments on, sends or deletes data in a tool that is not `<ws>/`. Examples:
- Make or change a Jira, Linear or Asana issue.
- Edit a Notion or Confluence page.
- Post a Slack message or send an email.
- Change a Figma file or an Amplitude chart.

Reading, searching and listing are not writes.

## Before a write

1. Do not call the write tool.
2. Run `python3 scripts/pmos.py new outbox "<short title>"`.
3. In the new file, fill in:
   - `tool`: the tool name, for example `linear`.
   - `action`: the exact tool call or command you will use.
   - `payload`: the exact data you will send.
   - `reason`: why, with the artifact ID that gives the evidence.
4. Show the user the outbox item. Tell them: "Type `approve <id>` to send it, or `reject <id>`."
5. Stop. Wait for the user.

## Approve

When the user types `approve <id>`:
1. Read `<ws>/outbox/<id>*.md`. Make sure the status is `draft`.
2. Run `python3 scripts/pmos.py approve <id>`. This sets the status to `approved` and writes a line to `<ws>/logs/approvals.md`.
3. Do the write exactly as the payload says. Do not change it.
4. Set the status to `done` and add the result (link or ID) to the file.

If the user types `reject <id>`, run `python3 scripts/pmos.py reject <id>`.

## Rules

- One approval is for one outbox item. It is not for other items or for later items.
- If the payload must change, make a new outbox item. Ask again.
- A "yes" in chat without the ID is not an approval. Ask for `approve <id>`.
- The user can set `write_mode = "never"` in `<ws>/config/settings.toml`. Then do not make outbox items for tools. Give the user the text to paste instead.
- In demo mode, there are no external tools. Outbox items show what would happen. `approve` only logs the action.

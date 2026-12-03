# Setup (trigger: `setup`)

Setup has 3 stages. Do them in sequence. Stop at each checkpoint.

## Inputs

| Source | File | Why |
|---|---|---|
| Questions | `system/setup/interview.md` | The interview |
| Default settings | `system/defaults/settings.toml` | The settings format |
| Connector registry | `system/connectors/registry.toml` | Official connector addresses |
| Printing Press guide | `system/connectors/printing-press.md` | Fallback for tools with no official MCP |

## Stage 1: Interview

1. Run `python3 scripts/pmos.py mode real`. Setup is always for the real workspace.
2. If `workspace/config/settings.toml` exists, tell the user. Ask: "Update the current answers, or start again?" Do not delete files.
3. Show all questions in `system/setup/interview.md` in one message. Tell the user they can answer in any order and can skip a question.
4. Read the answers. If an answer that changes the result is missing or not clear, ask one short follow-up message with all your follow-up questions.

**Checkpoint 1:** Show a short summary of the answers. Ask the user to confirm or correct it.

## Stage 2: Set up the system

1. Run `python3 scripts/pmos.py init`. It makes the `workspace/` folders and copies the default settings. It does not overwrite files that exist.
2. Write the answers into `workspace/config/settings.toml`. Change only the keys the answers give.
3. Write `workspace/config/profile.md`. Use the headings in `system/templates/profile.md`. Use the user's words.
4. Write `workspace/config/private-terms.txt` with the terms from question P3. One term on each line.
5. If the user turned modules off, put their names in `modules.disabled` in `settings.toml`.
6. Run `python3 scripts/pmos.py status`.

**Checkpoint 2:** Tell the user what you made. Give the path of each file.

## Stage 3: Connect to tools

1. Run `python3 scripts/pmos.py connect --list`. It shows the registry.
2. Match each tool from question T1 to a registry key. For each tool, tell the user one of these:
   - **Tier 1 (official MCP):** the address and the source where it was verified.
   - **Tier 2 (Printing Press CLI, community-made):** the library name. Say that the vendor did not make it.
   - **Not listed:** say "No verified address in the registry." Tell the user to look in the vendor's documentation or in the official MCP Registry (registry.modelcontextprotocol.io). Do not guess an address.
3. Ask the user which tools to connect, and for which agent (from question A1).
4. When the user agrees, run `python3 scripts/pmos.py connect --agent <agent> --tools <key1,key2> --write`.
5. Tell the user how to sign in. The script prints the steps for each agent.
6. After sign-in, do one read-only test call for each tool. Example: list 1 project. Do not write.
7. Run `python3 scripts/pmos.py connect --record <key1,key2>`. This saves the selection in `settings.toml`.
8. If a tool has no connector, tell the user to put exports (CSV, Markdown or PDF) in `workspace/sources/<kind>/`. Modules read those files.

**Checkpoint 3:** Show the connector table: tool, tier, status (connected, export only, not listed).

## Audit (before you finish)

- [ ] `workspace/config/settings.toml` exists and has the answers.
- [ ] `workspace/config/profile.md` exists.
- [ ] No answer was written to a file outside `workspace/` (except MCP config files that `connect` made).
- [ ] No connector address came from outside `registry.toml`.
- [ ] You did not write to an external tool.
- [ ] `status` ran with no errors.

## End

Suggest a first step. For a new job, suggest `run new-role`. For a current job, suggest `run discovery`.

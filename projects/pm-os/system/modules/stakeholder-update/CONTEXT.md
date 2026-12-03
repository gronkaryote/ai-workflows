# Module: stakeholder-update

**Job:** Write an update for one audience from the facts in the workspace. Do not write facts that are not in the workspace.

## Inputs

| Source | File | Scope | Why |
|---|---|---|---|
| Audience | User message | executive, engineering or customer | Tone and depth |
| Status data | Output of `python3 scripts/pmos.py status --json` | Full | Facts |
| Artifacts | Artifacts changed since the last update | Front matter and summary | What changed |
| Last update | `<ws>/artifacts/update/` | Newest file | What you said before |
| Template | `system/templates/update.md` | The section for the audience | Format |
| Voice | `<ws>/config/profile.md` | Voice examples | User's voice |

## Process

1. Run `python3 scripts/pmos.py status --json`. Read the result.
2. Find what changed since the last update: decisions, experiment results, specs approved, risks.
3. Write the update with the template section for the audience:
   - **Executive:** 5 lines or less at the top. Goal progress, decisions needed, risks.
   - **Engineering:** scope changes, spec links, open questions, dependencies.
   - **Customer:** what is new, what it does for them, what comes next. No internal names.
4. Name the artifact ID for each fact.
5. Run `python3 scripts/pmos.py new update "<audience> update <date>"`. Put the text in it.

**Checkpoint:** Show the draft. Ask for changes.

6. If the user wants to send it with a tool (Slack, email), follow `system/policies/approval.md`. Do not send it before `approve <id>`.

## Audit

- [ ] Each fact has an artifact ID.
- [ ] The update has the "decisions needed" or "asks" section, or says "None".
- [ ] Style follows `system/policies/style.md`.

## Outputs

| Artifact | Location |
|---|---|
| Update | `<ws>/artifacts/update/UPD-*.md` |
| Outbox item (if sending) | `<ws>/outbox/OUT-*.md` |

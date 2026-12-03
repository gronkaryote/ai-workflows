# Module: orchestrate (PM 2.0 Execution)

**Job:** Give research, prototyping and analysis work to AI agents. The human owns the critical decisions and the production quality.

## Inputs

| Source | File | Scope | Why |
|---|---|---|---|
| Work | User message, or a `spec`, `insight` or `experiment` artifact | Full | What to do |
| Template | `system/templates/agent-brief.md` | Full | Brief format |
| Settings | `<ws>/config/settings.toml` | `agents` | Which agents the user has |
| Briefs | `<ws>/artifacts/agent-brief/` | Front matter | Open work |

## Process

1. Split the work into tasks. One task has one output. Examples: "Compare 3 competitors on feature X", "Build prototype v1", "Query churn by plan".
2. For each task, choose who does it:
   - **Agent** when the task is research, a draft, a prototype or an analysis, and a human checks the output.
   - **Human** when the task is a decision, a commitment to a customer, a production release, or a legal, security, pricing or people matter.
3. For each agent task, run `python3 scripts/pmos.py new agent-brief "<task>"`. Fill in: goal, context files, steps, output path, done criteria, and the human check.
4. Write the brief so that any agent (Claude Code, Cursor or Codex) can run it. Use paths, not chat history.
5. Show the plan as a table: task, owner (agent or human), brief ID, depends on.

**Checkpoint:** Ask the user to approve the plan. Do not start work before approval.

6. To run a brief, the user opens it in an agent and types: "Do the brief in `<path>`." Set the status to `running`.
7. When the output exists, set the status to `review`. Tell the user what to check.
8. When the user accepts the output, set the status to `done`. Record any decision with the `decisions` module.

## Audit

- [ ] No brief gives an agent a decision that the user owns.
- [ ] Each brief has an output path and a human check.
- [ ] No brief asks an agent to write to an external tool. Writes go through the outbox.

## Outputs

| Artifact | Location |
|---|---|
| Agent briefs | `<ws>/artifacts/agent-brief/BRF-*.md` |
| Plan table | In your reply, and in the first brief's "Plan" section |

## Next

`status` shows briefs in a board: queued, running, review, done.

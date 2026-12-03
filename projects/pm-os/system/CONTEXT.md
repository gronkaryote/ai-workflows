# Module Routing (Layer 1)

Find the module for the task. Then read only that module's `CONTEXT.md`.

## PM 2.0 modules (from the PM 1.0 vs. PM 2.0 comparison)

| Area | Module | Use it when the user wants to... | Main output |
|---|---|---|---|
| Discovery | `discovery` | find themes in calls, tickets, usage and research as new evidence arrives | Insight digest, `insight` artifacts |
| Customer Signals | `signals` | connect signals, insights, decisions and features in one place | `<ws>/artifacts/signal-map.md` |
| Prototyping | `prototype` | turn an idea into a working prototype and test it with users | `prototype` artifact and HTML file |
| Product Specifications | `living-spec` | write or refresh a spec that changes with the product | `spec` artifact |
| Execution | `orchestrate` | give research, prototype or analysis work to AI agents | `agent-brief` artifacts |
| Experimentation | `experiment` | test a hypothesis before engineering work | `experiment` artifact |
| Analytics | `analytics` | ask questions about product data, or look into an anomaly | `analysis` artifact |
| Tools | `connectors` | connect, check or change tools (MCP or CLI) | MCP config files |
| Core Skills | `skills-coach` | check and grow PM 2.0 skills | `skills` artifact |

## More modules

| Module | Use it when the user wants to... | Main output |
|---|---|---|
| `decisions` | record a decision, its evidence and its review date | `decision` artifact |
| `assumptions` | list risky beliefs and rank them | `assumption` artifacts |
| `evals` | make a test set and rubric for an AI feature | `eval` artifact |
| `stakeholder-update` | write an update for executives, engineering or customers | `update` artifact |
| `new-role` | start a new PM job: 30-60-90 plan and product map | `plan` artifact |
| `weekly-review` | see what changed, open risks and decisions that are due | `review` artifact |

## How modules connect

```
sources --> discovery --> insight --> assumptions --> experiment --> decisions
                |                          |                |            |
             signals <---------------------+----------------+------------+
                |
            living-spec --> prototype --> evals --> orchestrate (agent briefs)
                                                      |
analytics --> insight                       stakeholder-update, weekly-review
```

Each arrow is a file. A module reads the file that the module before it wrote. The user can edit any file between steps.

## Artifact types

| Type | ID prefix | Status values |
|---|---|---|
| insight | INS | new, validated, rejected, actioned |
| decision | DEC | proposed, decided, revisit |
| assumption | ASM | untested, testing, validated, invalidated |
| experiment | EXP | idea, designed, running, analyzing, done |
| spec | SPEC | draft, review, approved, stale |
| prototype | PRO | building, testing, iterating, handed-off |
| agent-brief | BRF | queued, running, review, done |
| analysis | ANL | open, validated, dismissed |
| eval | EVAL | draft, passing, failing |
| update | UPD | draft, sent |
| plan | PLAN | draft, active, done |
| review | REV | draft, final |
| skills | SKL | draft, final |
| outbox | OUT | draft, approved, done, rejected |

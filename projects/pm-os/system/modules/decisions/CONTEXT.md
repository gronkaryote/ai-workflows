# Module: decisions

**Job:** Record each important product decision: who decided, what evidence they used, what they did not choose, and when to look at it again. Humans own decisions. This module makes them visible.

## Inputs

| Source | File | Scope | Why |
|---|---|---|---|
| Template | `system/templates/decision.md` | Full | Format |
| Evidence | Artifacts the user names | Front matter and summary | Links |
| Settings | `<ws>/config/settings.toml` | `cadence.decision_review_days` | Review date |
| Decisions | `<ws>/artifacts/decision/` | Front matter | Due reviews |

## Process

### Record
1. Run `python3 scripts/pmos.py new decision "<decision>"`.
2. Fill in: context, options (2 or more), the choice, why, evidence links, risks, and the decider (a role, not a name).
3. Set `review_by` to today plus `decision_review_days`, or to the date the user gives.
4. Set the status to `proposed` until the decider confirms. Then set it to `decided`.

**Checkpoint:** Do not set `decided` for the user. Ask: "Is this decision final?"

### Review (when `review_by` is past)
5. `status` lists decisions that are due. For each one, read the linked evidence and any new evidence.
6. Ask: "Is the decision still correct?" Record the answer in the "Reviews" section.
7. If the user wants to change it, set the status to `revisit` and make a new decision that links to the old one.

## Audit

- [ ] Two or more options are listed.
- [ ] The decider is a role.
- [ ] Each evidence link points to an artifact that exists.
- [ ] `review_by` has a date.

## Outputs

| Artifact | Location |
|---|---|
| Decision | `<ws>/artifacts/decision/DEC-*.md` |

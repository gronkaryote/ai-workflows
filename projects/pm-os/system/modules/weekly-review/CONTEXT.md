# Module: weekly-review

**Job:** Once each week, show what changed, what is at risk, and what needs a decision. Use it on the `review_day` in settings.

## Inputs

| Source | File | Scope | Why |
|---|---|---|---|
| Status data | Output of `python3 scripts/pmos.py status --json` | Full | Facts |
| Last review | `<ws>/artifacts/review/` | Newest file | Compare |
| Plan | Active `plan` artifact (if one exists) | This week's items | Progress |
| Template | `system/templates/review.md` | Full | Format |

## Process

1. Run `python3 scripts/pmos.py status --json`.
2. Run `python3 scripts/pmos.py new review "Week <date>"`.
3. Fill in the sections from the status data:
   - **Changed:** artifacts made or changed in the last 7 days.
   - **Due:** decisions past `review_by`. Stale specs. Briefs in `review`. Outbox items in `draft`.
   - **Risks:** top 3 assumptions by risk that are `untested`.
   - **Signal gaps:** count from `signal-map.md`.
   - **Plan:** items from the active plan for this week.
4. Suggest the top 3 actions for next week. Each action names a module.

**Checkpoint:** Ask the user to choose the actions for next week.

## Audit

- [ ] Each item has an artifact ID.
- [ ] The "Due" section is complete (compare with `status`).

## Outputs

| Artifact | Location |
|---|---|
| Review | `<ws>/artifacts/review/REV-*.md` |

## Next

Suggest `run stakeholder-update` if an update is due.

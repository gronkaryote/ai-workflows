# Module: new-role

**Job:** Help a PM start a new job. Make a 30-60-90 day plan and a map of the product, people (by role) and data. Use it in each new PM role.

## Inputs

| Source | File | Scope | Why |
|---|---|---|---|
| Profile | `<ws>/config/profile.md` | Full | Role, product, goals |
| Template | `system/templates/plan.md` | Full | Plan format |
| Sources | `<ws>/sources/` | Any onboarding files | Product facts |
| Connectors | Selected connectors | Read only | Find docs, projects, dashboards |

## Process

1. Run `python3 scripts/pmos.py new plan "30-60-90 plan"`.
2. Make the product map. With connectors, search (read only) for: roadmap, top dashboards, recent specs, open projects, and support themes. List what you find with links. List what you did not find.
3. Make the stakeholder map by role. For each role: what they care about, and one question to ask them.
4. Write the plan:
   - **Days 1 to 30, Learn:** 10 or more customer conversations, stakeholder meetings, read the data. Set up PM OS (`discovery` on the first sources).
   - **Days 31 to 60, Contribute:** first insight digest, assumption map for the main goal, one low-risk experiment.
   - **Days 61 to 90, Lead:** first decision record with evidence, a living spec, a stakeholder update rhythm.
5. Write 3 to 5 measurable outcomes for day 90.
6. Write the "first questions" list: 10 questions to ask in the first 2 weeks.

**Checkpoint:** Ask the user to change the plan to fit what their manager expects.

7. Set the status to `active`. Each week, `weekly-review` checks the plan.

## Audit

- [ ] People are named by role only.
- [ ] Each day-90 outcome can be measured.
- [ ] Each found item has a link or a path.

## Outputs

| Artifact | Location |
|---|---|
| Plan | `<ws>/artifacts/plan/PLAN-*.md` |

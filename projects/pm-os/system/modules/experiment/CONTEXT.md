# Module: experiment (PM 2.0 Experimentation)

**Job:** Make hypotheses, test low-risk ideas, run evaluations and check assumptions before the team commits much engineering time.

## Inputs

| Source | File | Scope | Why |
|---|---|---|---|
| Assumption | `<ws>/artifacts/assumption/ASM-*.md` | The one to test | What to test |
| Template | `system/templates/experiment.md` | Full | Experiment format |
| Usage | `<ws>/sources/usage/` or analytics connector | Baseline metric | Before value |
| Profile | `<ws>/config/profile.md` | Metrics | Guardrail metrics |

## Process

### Design (status: `idea` to `designed`)
1. Run `python3 scripts/pmos.py new experiment "<name>"`. Link the assumption ID.
2. Write the hypothesis: "If we <change>, then <metric> will <move> by <amount>, because <reason>."
3. Choose the cheapest test that can prove the hypothesis wrong. Options, from cheapest: fake door, concierge test, prototype test, survey, A/B test, beta.
4. Write: primary metric, guardrail metrics, sample size or duration, and the decision rule ("Ship if X. Stop if Y.").
5. Write the cost: engineering days, risk to users.

**Checkpoint:** Show the design. Ask the user to approve it before it runs.

### Run and analyze (status: `running` to `analyzing`)
6. When results exist, read them from sources or the analytics connector.
7. Compare to the decision rule. Do not change the rule after you see the results.
8. Write the result: `win`, `loss` or `inconclusive`. Name the data source.
9. Update the linked assumption to `validated` or `invalidated`.

### Close (status: `done`)
10. Suggest a decision. Run the `decisions` module to record it.

## Audit

- [ ] The decision rule was written before the results.
- [ ] Each number names its source.
- [ ] Guardrail metrics are checked.
- [ ] The linked assumption is updated.

## Outputs

| Artifact | Location |
|---|---|
| Experiment | `<ws>/artifacts/experiment/EXP-*.md` |
| Updated assumption | `<ws>/artifacts/assumption/ASM-*.md` |

## Next

Suggest `run decisions`.

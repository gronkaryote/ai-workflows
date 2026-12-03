# Module: assumptions

**Job:** List the beliefs that a plan depends on. Rank them by risk. Send the riskiest ones to the `experiment` module.

## Inputs

| Source | File | Scope | Why |
|---|---|---|---|
| Plan or idea | User message, or a `spec` or `insight` artifact | Full | What the beliefs are about |
| Template | `system/templates/assumption.md` | Full | Format |
| Assumptions | `<ws>/artifacts/assumption/` | Front matter | Do not repeat one |

## Process

1. For the plan, list beliefs in 4 groups:
   - **Desirable:** customers want it.
   - **Viable:** it helps the business.
   - **Feasible:** the team can build it.
   - **Usable:** customers can use it.
2. For each belief, give 2 scores from 1 to 5:
   - `impact`: how bad it is for the plan if the belief is wrong.
   - `evidence`: how much evidence supports it now (5 = strong).
3. Risk = `impact` x (6 - `evidence`). A high number is a high risk.
4. Show the list sorted by risk.

**Checkpoint:** Ask the user to change the scores. Ask which beliefs to record.

5. For each belief to record, run `python3 scripts/pmos.py new assumption "<belief>"`. Fill in the scores and the link to the plan.
6. For the top 3 by risk, suggest `run experiment`.

## Audit

- [ ] Each belief can be proved wrong.
- [ ] Each `evidence` score names the evidence or says "None".

## Outputs

| Artifact | Location |
|---|---|
| Assumptions | `<ws>/artifacts/assumption/ASM-*.md` |

The status view shows a risk map (impact against evidence).

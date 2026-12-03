---
id: EXP-001
type: experiment
title: Rule-based swap approval beta with 12 clinics
status: running
method: beta
result: 
created: {{D-21}}
updated: {{D-5}}
links: [ASM-001, ASM-002]
---

# EXP-001: Rule-based swap approval beta with 12 clinics

## Hypothesis
If clinic managers can turn on rules for same-skill, same-hours swaps, then median swap approval time will drop from 19 hours to under 4 hours, because most swaps match the rule.

## Method
Beta behind a flag for 12 clinic accounts for 4 weeks. Cheaper than a full build: rules are set by our team (concierge), not by a settings screen.

## Metrics
| Kind | Metric | Baseline | Source |
|---|---|---|---|
| Primary | Median swap approval time (hours) | 19 | usage export |
| Primary | Share of swaps approved by a rule | 0% | beta log |
| Guardrail | Swaps reversed by a manager | 2% | beta log |

## Decision rule (write before results)
- Ship if: median approval time is under 4 hours and reversed swaps stay under 4%.
- Stop if: reversed swaps are over 6%.
- Else: change the rules and run 2 more weeks.

## Cost
4 engineering days for the flag and the log. Low risk: a manager can reverse any swap.

## Results
Running. Ends {{D+7}}.

---
id: EXP-004
type: experiment
title: Guided CSV import wizard for new restaurant accounts
status: designed
method: A/B test
result: 
created: {{D-9}}
updated: {{D-9}}
links: [ASM-005]
---

# EXP-004: Guided CSV import wizard for new restaurant accounts

## Hypothesis
If new accounts use a guided import that maps columns step by step, then median days to first published schedule will drop from 9 to 3.

## Method
A/B test on new restaurant accounts for 6 weeks.

## Decision rule (write before results)
- Ship if: median days to first schedule is 5 or fewer in the test group.
- Stop if: no change after 6 weeks.

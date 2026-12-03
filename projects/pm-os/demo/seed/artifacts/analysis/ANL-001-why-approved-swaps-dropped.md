---
id: ANL-001
type: analysis
title: Why did approved swaps drop in the last 10 days?
status: open
confidence: medium
created: {{D-3}}
updated: {{D-1}}
links: []
---

# ANL-001: Why did approved swaps drop in the last 10 days?

## Question
Metric: `swaps_approved` / `swaps_requested`. All segments. Last 90 days.

## Answer
The approval rate dropped from about 78% to about 41% after release 4.12. Swap requests did not drop.

## Method
`python3 scripts/pmos.py anomalies sources/usage/usage_daily.csv --metric swaps_approved`. Compare with `sources/releases/releases.md` and Android tickets in `sources/tickets/tickets.csv`.

## Validation checklist
- [x] Sample size is large enough for the claim.
- [x] Time range has no holiday or outage that explains the result.
- [ ] Segment mix did not change. (Not checked: the usage export has no segment column.)
- [ ] Tracking did not change in the time range. (Ask engineering.)
- [x] Other explanations are listed.

## Other explanations
- Tracking change in 4.12 (less likely: web approvals look normal in tickets).
- Fewer managers at work (less likely: requests did not drop).

## Confidence
Medium. Waits for the tracking check.

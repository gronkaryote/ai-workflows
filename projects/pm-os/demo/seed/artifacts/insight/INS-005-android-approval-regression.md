---
id: INS-005
type: insight
title: Android swap approval broke after release 4.12
status: new
segment: clinic
sources: 5
created: {{D-3}}
updated: {{D-3}}
links: [ANL-001]
---

# INS-005: Android swap approval broke after release 4.12

## Insight
Since release 4.12, managers cannot approve swaps on Android. Approved swaps dropped. This works against the goal for swap approval time.

## Evidence
| Source (file or record) | Segment | Quote or fact |
|---|---|---|
| sources/calls/call-08-A-1213.md | clinic | "Since the update, I cannot approve swaps on my Android phone." |
| sources/tickets/tickets.csv (subject "Approve button does nothing on Android") | clinic | New ticket group after 4.12 |
| sources/usage/usage_daily.csv | all | `swaps_approved` dropped after release 4.12. See ANL-001. |

---
id: SPEC-001
type: spec
title: Labor cost panel
status: approved
product_area: Scheduling (web)
created: {{D-46}}
updated: {{D-45}}
links: [DEC-001, INS-002]
---

# SPEC-001: Labor cost panel

## Problem
Restaurant managers see labor cost only after payroll (INS-002, DEC-001).

## Goal and metrics
Restaurant net revenue retention from 98% to 105%. 50% of restaurant managers use the panel weekly.

## Solution summary
A panel in the schedule screen. It shows planned labor cost, forecast sales and labor percent for each day.

## Not in scope
- Mobile view (see open questions).
- Payroll export changes.

## AI-ready instructions
Add a right-side panel to the schedule editor. Read wage rates from the staff record. Read forecast sales from the account setting `daily_sales_forecast`. Show 3 numbers for each day. Do not change the schedule data model.

## Acceptance checks
- [ ] Cost changes in under 1 second when a shift moves.
- [ ] Staff with no wage rate show a warning, not a zero.

## Open questions
- Mobile view? (Asked in sources/calls/call-06-A-1650.md.)
- Over-budget warning? (Asked in sources/calls/call-06-A-1650.md.)

## Change log
| Date | Change | Why |
|---|---|---|
| {{D-46}} | Spec made | DEC-001 |
| {{D-45}} | Approved | Review with engineering |

> Note for the demo: release 4.11 shipped the beta 24 days ago. This spec was not updated after that, so `status` shows it as stale.

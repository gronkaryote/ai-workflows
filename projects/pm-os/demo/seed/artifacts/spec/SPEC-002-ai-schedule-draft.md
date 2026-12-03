---
id: SPEC-002
type: spec
title: AI schedule draft
status: draft
product_area: Scheduling (web)
created: {{D-6}}
updated: {{D-2}}
links: [INS-003, EXP-003]
---

# SPEC-002: AI schedule draft

## Problem
Managers rebuild almost the same schedule each week (INS-003).

## Goal and metrics
Cut manager time on scheduling by 50%. Managers keep 70% or more of drafted shifts (EXP-003: 78%).

## Solution summary
A "Draft next week" button. The draft obeys staff limits. Each shift shows a short "why". The manager edits, then publishes. The system never publishes alone.

## Not in scope
- Auto-publish.
- Sales forecast changes.

## AI-ready instructions
Draft only. Input: last 4 weeks of schedules, staff availability, skills, hours limits. Output: a schedule in draft state with a `reason` for each shift. Never set state to published.

## Acceptance checks
- [ ] No drafted shift breaks an availability or hours limit.
- [ ] Each drafted shift has a reason.
- [ ] Eval EVAL-001 passes.

## Open questions
- How do managers tell the system about limits that are not in it today? (EXP-003 notes.)

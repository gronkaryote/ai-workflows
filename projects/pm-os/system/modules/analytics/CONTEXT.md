# Module: analytics (PM 2.0 Analytics)

**Job:** Let the PM ask questions about product data in plain language, look into anomalies with AI, and check each insight before a decision.

## Inputs

| Source | File | Scope | Why |
|---|---|---|---|
| Question | User message | Full | What to find out |
| Usage data | `<ws>/sources/usage/*.csv` or analytics connector (Amplitude, PostHog) | Columns the question needs | Data |
| Metric notes | `<ws>/config/metrics.md` (if it exists) | Definition of each metric | Correct meaning |
| Profile | `<ws>/config/profile.md` | North Star, supporting metrics | Focus |
| Template | `system/templates/analysis.md` | Full | Analysis format |

## Process

### Ask
1. Restate the question as a metric, a segment and a time range. If one is missing, ask.
2. Get the data. With a connector, use read-only queries. With files, read the CSV header first, then only the columns you need.
3. Answer with numbers and a short table. Show how you got each number (the query or the calculation).

### Look into an anomaly
4. Run `python3 scripts/pmos.py anomalies <csv> --metric <column>`. It finds days that are more than 3 standard deviations from the 14-day mean.
5. For each anomaly, check these causes in sequence: data problem (tracking, missing rows), release, segment change, season or calendar, outside event.
6. Use the other sources (tickets, releases, calls) for evidence. Name each source.

### Validate (before a decision uses the result)
7. Run the checklist in `system/templates/analysis.md` (sample size, time range, segment mix, tracking change, other explanations).
8. Run `python3 scripts/pmos.py new analysis "<question>"`. Write the answer, the method, the checks and the confidence (high, medium, low).

**Checkpoint:** Show the answer and the confidence. Ask: "Do you accept this result as evidence?" Set the status to `validated` or `dismissed`.

## Audit

- [ ] Each number can be calculated again from the named source.
- [ ] The analysis names one or more other explanations and why they are less likely.
- [ ] You did not use a connector to change data.

## Outputs

| Artifact | Location |
|---|---|
| Analysis | `<ws>/artifacts/analysis/ANL-*.md` |

## Next

If the result is a new finding, suggest `new insight` and link it. If it supports a choice, suggest `run decisions`.

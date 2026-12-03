# Module: discovery (PM 2.0 Discovery)

**Job:** Find themes in customer calls, support tickets, product usage and research. Do this each time new evidence arrives, not only every few weeks.

## Inputs

| Source | File | Scope | Why |
|---|---|---|---|
| Profile | `<ws>/config/profile.md` | Product, Segments, Goals | Focus on what matters |
| Calls | `<ws>/sources/calls/` or call connector | Files newer than `last_run` | Customer words |
| Tickets | `<ws>/sources/tickets/` or support connector | Rows newer than `last_run` | Pain points and volume |
| Usage | `<ws>/sources/usage/` or analytics connector | Last 30 days | What users do |
| Research | `<ws>/sources/research/` | New files | Surveys, studies |
| Insights | `<ws>/artifacts/insight/` | Front matter only | Do not repeat an insight |
| Template | `system/templates/insight.md` | Full | Insight format |

`last_run` is in `<ws>/logs/discovery.log`. If it does not exist, use all sources.

## Process

1. Read only the sources that are new since `last_run`.
2. Tag each piece of evidence with: segment, job to be done, pain, request, praise or churn risk.
3. Group the tags into themes. For each theme, count the sources and the segments.
4. Compare each theme with the existing insights. Mark it as **new**, **stronger** (more evidence) or **weaker**.
5. For each new or stronger theme with 3 or more sources, run `python3 scripts/pmos.py new insight "<theme>"`. Fill in the file. Quote the customer. Name each source file.
6. Write the digest (see Outputs).

**Checkpoint:** Show the top 5 themes with evidence counts. Ask: "Which themes do you want as insights? Do you want to merge or split any?" Then do step 5.

## Audit

- [ ] Each insight names 3 or more source files or records.
- [ ] Each quote is exact text from a source.
- [ ] No theme uses data that is not in the sources.
- [ ] Personal data (names, emails) of customers is not in the insight. Use the segment or account ID.

## Outputs

| Artifact | Location |
|---|---|
| Insight files | `<ws>/artifacts/insight/INS-*.md` |
| Digest | `<ws>/artifacts/digest/discovery-<date>.md` |
| Run log | Add a line to `<ws>/logs/discovery.log`: `last_run: <date>` |

## Next

Suggest `run assumptions` for new insights, or `run signals` to update the signal map.

# Module: signals (PM 2.0 Customer Signals)

**Job:** Keep one product intelligence system. It connects customer signals, insights, assumptions, experiments, decisions and specs. Any person can follow a feature back to the customer evidence.

## Inputs

| Source | File | Scope | Why |
|---|---|---|---|
| All artifacts | `<ws>/artifacts/` | Front matter (`id`, `type`, `status`, `links`) | The links |
| Signal map (made by script) | `<ws>/artifacts/signal-map.md` | Full | Current map |
| Profile | `<ws>/config/profile.md` | Goals | Find gaps against goals |

## Process

1. Run `python3 scripts/pmos.py map`. The script reads the `links` field of all artifacts. It writes `<ws>/artifacts/signal-map.md` with a trace table and a list of gaps.
2. Read the gaps list. Gap types:
   - **Orphan insight:** an insight with no assumption, experiment or decision.
   - **Unsupported decision:** a decision with no insight, analysis or experiment link.
   - **Unsupported spec:** a spec with no insight or decision link.
   - **Stale evidence:** an insight with all sources older than 180 days.
3. For each gap, suggest one action. Examples: "Link DEC-004 to INS-002", "Run `assumptions` for INS-007".
4. If the user agrees, add the link IDs to the `links` field of the artifacts. Run `map` again.
5. Write a short "Signal health" section at the end of `signal-map.md`. Do not edit the table the script made.

**Checkpoint:** Show the gaps and your suggested links. Ask the user to accept, change or reject each suggestion.

## Audit

- [ ] Each link you added points to an artifact that exists.
- [ ] You did not delete links that the user made.
- [ ] `map` ran with no errors after your changes.

## Outputs

| Artifact | Location |
|---|---|
| Signal map | `<ws>/artifacts/signal-map.md` |
| Changed `links` fields | In the artifacts |

## Next

The status view (`status`) shows the trace graph. Suggest `status`.

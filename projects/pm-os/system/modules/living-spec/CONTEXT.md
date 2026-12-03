# Module: living-spec (PM 2.0 Product Specifications)

**Job:** Keep specs that change with the product. A living spec has product context, AI-ready instructions, a link to the prototype, and acceptance checks. It shows when it is stale.

## Inputs

| Source | File | Scope | Why |
|---|---|---|---|
| Spec | `<ws>/artifacts/spec/SPEC-*.md` | The spec to write or refresh | Current text |
| Template | `system/templates/spec.md` | Full | Spec format |
| Evidence | Artifacts in the spec's `links` | Front matter and summary | Why we build it |
| Prototype | Linked `prototype` artifact | Handoff section | What we learned |
| Releases | `<ws>/sources/releases/` or code connector | Since spec `updated` date | What changed in the product |
| Settings | `<ws>/config/settings.toml` | `cadence.spec_stale_days` | Stale rule |

## Process

### New spec
1. Run `python3 scripts/pmos.py new spec "<feature>"`.
2. Fill in each section of the template. Keep it short. Link evidence by ID. Do not copy evidence text.
3. Write the "AI-ready instructions" section. An AI coding agent must be able to build from it: scope, data, states, edge cases, and what not to change.
4. Write acceptance checks as a checklist. Each check has one clear pass condition.

### Refresh (when status is `stale` or the user asks)
5. Read the releases and tickets since the `updated` date.
6. List each difference between the spec and the product.
7. Suggest an edit for each difference. Add a line to the "Change log" section.
8. Set `updated` to today. Set the status to `review`.

**Checkpoint:** Show the changes. Ask the user to accept or edit them. Only then set the status to `approved`.

## Audit

- [ ] Each "why" claim links to an artifact ID.
- [ ] Each acceptance check has one clear pass condition.
- [ ] The "Not in scope" section is filled in.
- [ ] The change log has a line for this edit.

## Outputs

| Artifact | Location |
|---|---|
| Spec | `<ws>/artifacts/spec/SPEC-*.md` |

The `status` command shows a spec as stale when `updated` is older than `spec_stale_days`.

## Next

Suggest `run orchestrate` to make agent briefs from the AI-ready instructions.

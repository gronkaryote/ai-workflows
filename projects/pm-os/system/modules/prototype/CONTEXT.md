# Module: prototype (PM 2.0 Prototyping)

**Job:** Turn an idea into a working prototype with AI. Test it with users. Change it before the engineering handoff.

## Inputs

| Source | File | Scope | Why |
|---|---|---|---|
| Idea | User message, or a `spec` or `insight` artifact | Full | What to build |
| Profile | `<ws>/config/profile.md` | Product, Segments | Context |
| Template | `system/templates/prototype.md` | Full | Test plan format |
| Design notes | `<ws>/config/design.md` (if it exists) | Full | Colors, fonts, components |
| Design connector | Figma, if connected | Read only | Existing screens |

## Process

### Stage A: Build
1. Run `python3 scripts/pmos.py new prototype "<name>"`.
2. Write the hypothesis: "We believe <segment> will <behavior> because <reason>."
3. Name the 1 to 3 tasks the user must do in the prototype.
4. Build a single-file HTML prototype in `<ws>/artifacts/prototype/<id>/index.html`. Use made-up data only. Use no external scripts except from a public CDN. It must open with a double-click.
5. If the user uses a prototyping tool (for example Cursor, v0 or Figma Make), write the prompt for that tool in the artifact.

**Checkpoint A:** Tell the user to open the file. Ask what to change before the test.

### Stage B: Test
6. Write the test script in the artifact: intro, tasks, questions, and what success looks like for each task.
7. After the tests, the user puts notes in `<ws>/artifacts/prototype/<id>/notes/`.
8. Read the notes. For each task, record: success count, problems, quotes.

### Stage C: Iterate or hand off
9. Suggest changes. Make a new version (`index-v2.html`). Keep the old version.
10. When the user says the prototype is ready, write the handoff section: what was tested, what was learned, open questions, and a link to the spec.

**Checkpoint C:** Ask: "Iterate again, or hand off?" Set the status to `iterating` or `handed-off`.

## Audit

- [ ] The prototype opens in a browser with no server.
- [ ] It uses no real customer data.
- [ ] Each test result names its notes file.
- [ ] The handoff says what is not tested.

## Outputs

| Artifact | Location |
|---|---|
| Prototype record | `<ws>/artifacts/prototype/PRO-*.md` |
| Prototype files | `<ws>/artifacts/prototype/<id>/` |

## Next

Suggest `run living-spec` to update the spec, or `run evals` if the feature uses AI.

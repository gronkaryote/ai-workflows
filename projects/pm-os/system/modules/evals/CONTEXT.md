# Module: evals

**Job:** Make a test set and a grading rubric for an AI feature. Use them before launch and after each prompt or model change.

## Inputs

| Source | File | Scope | Why |
|---|---|---|---|
| Feature spec | Linked `spec` artifact | Scope, AI-ready instructions, Acceptance checks | What good looks like |
| Template | `system/templates/eval.md` | Full | Format |
| Sources | `<ws>/sources/` | Examples of real user inputs (with personal data removed) | Real cases |

## Process

1. Run `python3 scripts/pmos.py new eval "<feature>"`. Link the spec.
2. Write 3 to 6 criteria. Each criterion has a pass condition that two people would grade the same. Example: "The summary names the customer's main request."
3. Write test cases in the table: input, expected behavior, criteria to check. Include:
   - Typical cases (60%)
   - Edge cases (25%): empty input, long input, other languages
   - Risk cases (15%): harmful requests, personal data, prompt injection
4. Write the grading method: human grade, code check, or LLM judge with the rubric.

**Checkpoint:** Ask the user to check the criteria and the cases.

5. When the user gives the outputs of the AI feature, grade each case. Record pass or fail and the reason.
6. Calculate the pass rate for each criterion. Set the status to `passing` if all criteria meet the target in the artifact. Else set `failing`.

## Audit

- [ ] Each test case has an expected behavior.
- [ ] There is one or more risk case.
- [ ] No test case has real personal data.

## Outputs

| Artifact | Location |
|---|---|
| Eval set and results | `<ws>/artifacts/eval/EVAL-*.md` |

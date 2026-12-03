# Demo Tour: Shiftwell

Shiftwell is a **made-up** B2B SaaS app for staff scheduling at clinics, restaurants and retail stores. All accounts, people, quotes and numbers are made up. You need no accounts and no connectors. The demo reads local files.

## Start

1. In your agent (Claude Code, Cursor or Codex), open the `pm-os` folder.
2. Type `demo`. The agent runs `python3 scripts/pmos.py demo`.
3. Open `demo-workspace/status.html` in a browser.

Dates in the demo are relative to today. The demo always looks current.

## What is in the demo

| Folder | What |
|---|---|
| `sources/calls/` | 8 call notes with customer quotes |
| `sources/tickets/tickets.csv` | About 60 support tickets |
| `sources/usage/usage_daily.csv` | 90 days of product metrics |
| `sources/research/survey-managers.csv` | A survey of 12 managers |
| `sources/releases/releases.md` | 4 release notes |
| `artifacts/` | Insights, assumptions, experiments, decisions, specs, a prototype, agent briefs, an analysis, an eval, a skills check and an update |
| `outbox/OUT-001` | A draft Linear issue that waits for approval |

## Story: one week as the Shiftwell PM

Do these steps in sequence. Each step shows one PM 2.0 area.

| Step | You type | What you see | PM 2.0 area |
|---|---|---|---|
| 1 | `status` | 6 items need you. A decision review is due. A spec is stale. | Visual status |
| 2 | `run analytics`, then ask "Why did approved swaps drop?" | The agent runs `anomalies`, finds the drop after release 4.12 and links Android tickets. | Analytics |
| 3 | `run discovery` | The agent reads new calls and tickets and suggests themes, for example the Android bug. | Discovery |
| 4 | `run signals` | The signal map shows INS-004 and INS-005 with no follow-up work. | Customer Signals |
| 5 | `approve OUT-001` | The approval goes to `logs/approvals.md`. No tool is called in demo mode. | Write approval |
| 6 | `run experiment` for EXP-003 | The agent compares the results to the decision rule that was written first. | Experimentation |
| 7 | `run decisions` for DEC-001 | The agent shows the evidence again and asks "Is the decision still correct?" | Human decisions |
| 8 | `run living-spec` for SPEC-001 | The agent finds what changed since release 4.11 and suggests edits. | Product Specifications |
| 9 | `run prototype` for PRO-001 | Open `artifacts/prototype/PRO-001/index.html`. The agent plans version 2. | Prototyping |
| 10 | `run orchestrate` | The agent splits work between agents and you, and writes briefs. | Execution |
| 11 | `run evals` for EVAL-001 | The agent adds test cases for the AI draft feature. | Evals |
| 12 | `run stakeholder-update` | An executive update with an artifact ID for each fact. | Updates |
| 13 | `run skills-coach` | Skill levels with evidence, and practice tasks. | Core Skills |
| 14 | `status` | The view shows your changes. | Visual status |

## Reset

Type `demo` again. The demo workspace starts fresh. To keep your demo changes, run `python3 scripts/pmos.py demo --keep`.

## Leave the demo

Type `real`. Then type `setup` to make your real workspace.

# PM OS

A folder-based operating system for product managers who work with AI agents. It does the PM 2.0 work: continuous discovery, shared customer signals, AI prototypes, living specs, agent orchestration, experiments and conversational analytics. The human keeps the decisions.

![PM OS status view in demo mode](docs/status-demo.png)

## The problem

In PM 1.0, a PM coordinates the people who build. Research happens every few weeks. Feedback is in many places. Specs go out of date after a few sprints. Ideas wait for a sprint before anyone learns from them. Data questions wait for an analyst.

AI tools can do much of this work now. But most PMs use them in one-off chats. Nothing connects the evidence, the decisions and the specs. Nothing keeps the human in control of writes and decisions. The work starts again from zero in each new job.

## What it does

PM OS gives a module for each PM 2.0 area, plus 6 more modules.

| PM 1.0 | PM 2.0 (PM OS module) | Output |
|---|---|---|
| Interviews and surveys, manual synthesis every few weeks | `discovery`: reads calls, tickets, usage and research as new evidence arrives | Insights with quotes and sources |
| Feedback in many docs and backlogs | `signals`: links signals, insights, assumptions, experiments, decisions and specs | Signal map and gap list |
| PRD, wait for design, wait for engineering | `prototype`: idea to working HTML prototype, test, iterate, hand off | Prototype and test results |
| Long PRDs that go out of date | `living-spec`: specs with AI-ready instructions that show when they are stale | Living spec |
| Coordinate handoffs and tickets | `orchestrate`: agent briefs for research, prototypes and analysis, with a human check | Agent briefs and a work board |
| Pitch, wait, ship, then learn | `experiment`: hypothesis, cheapest test, decision rule written before results | Experiment record |
| Dashboards and SQL requests | `analytics`: plain-language questions, anomaly checks, validation checklist | Validated analysis |
| Jira, Figma, Notion, Miro, Amplitude, Confluence | `connectors`: official MCP servers for Claude, Cursor and Codex | Agent MCP config |
| Prioritization and coordination | `skills-coach`: judgment, AI fluency, prototyping, orchestration, systems thinking | Skill levels with evidence |

**More modules:** `decisions` (decision log with review dates), `assumptions` (risk map), `evals` (test sets for AI features), `stakeholder-update` (updates with a source for each fact), `new-role` (30-60-90 plan for a new PM job), `weekly-review`.

**Main features:**
- **`setup`** interviews you, sets up your workspace, and connects your tools.
- **Visual status view** (`status.html`): what needs you, PM 2.0 coverage, experiment and agent boards, assumption risk map, signal trace, skills and connectors.
- **Demo mode** with Shiftwell, a made-up B2B SaaS product. All features work with no accounts.
- **Works with many agents:** Claude Code, Cursor, Codex and other agents that read `AGENTS.md`.
- **Safe updates:** updates replace the tool files only. Your data and your customizations stay.
- **Write approval:** PM OS reads your tools. It writes only after you type `approve <id>`, and it logs each approval.
- **Privacy check:** `check` finds emails, phone numbers, secrets, em dashes and your own private terms before you commit.

## What it does NOT do

- It does not make decisions. It records your decisions and the evidence.
- It does not write to your tools without `approve <id>`.
- It does not guess connector addresses. It uses only the registry, with a source for each address.
- It is not a hosted app. There is no server or database. It is files and one Python script.
- It does not replace your analytics, ticket or design tools. It reads from them.
- Module instructions are written for capable coding agents. Results depend on the agent and model you use.

## How to run it

**Needs:** Python 3.11 or newer (standard library only, nothing to install) and an AI coding agent (Claude Code, Cursor, Codex or similar).

### Try the demo (no accounts)

1. Get the folder: clone this repository, or copy `projects/pm-os/`.
2. Open the `pm-os` folder in your agent.
3. Type `demo`.
4. Open `demo-workspace/status.html` in a browser.
5. Follow `demo/TOUR.md`.

You can also run the script with no agent:

```
python3 scripts/pmos.py demo
python3 scripts/pmos.py anomalies sources/usage/usage_daily.csv --metric swaps_approved
python3 scripts/pmos.py approve OUT-001
python3 scripts/pmos.py status
```

### Use it for real

1. Type `real`, then `setup`.
2. Answer the interview (all questions in one message).
3. Approve the connectors you want. Sign in with each agent's MCP menu.
4. Type `status`, or `run new-role` if you start a new job.

### Commands (type these in your agent)

| Type | What happens |
|---|---|
| `setup` | Interview, set up, connect |
| `demo` / `real` | Switch between the demo workspace and your real workspace |
| `status` | Text summary and `status.html` |
| `run <module>` | Run a module (see `system/CONTEXT.md`) |
| `approve <id>` / `reject <id>` | Approve or reject one write in the outbox |
| `customize` | Change modules, templates or policies safely |
| `update` | Update the tool and keep your data |
| `help` | Show the commands and modules |

### How the folders work

```
pm-os/
  AGENTS.md            canonical instructions (Codex, Cursor and others read this)
  CLAUDE.md            points to AGENTS.md (Claude Code)
  .cursor/rules/       points to AGENTS.md (Cursor)
  system/              tool files: modules, templates, policies, connector registry
  scripts/pmos.py      status, demo, new, map, anomalies, connect, approve, update, check, validate
  demo/                Shiftwell seed data and tour
  workspace/           YOUR data (git ignores it)
  demo-workspace/      demo copy (git ignores it)
```

- **Customize:** copy a file from `system/` to `workspace/overrides/` and edit the copy. The agent uses your copy. Updates do not touch it. See `system/customize.md`.
- **Update:** `git pull`, then `python3 scripts/pmos.py update --data-only`. Or, for a copied folder: `python3 scripts/pmos.py update --from <new-folder>`. See `system/update.md`.

### Connectors

| Tier | Source | Tools |
|---|---|---|
| 1. Official MCP | The vendor's own entry in the official MCP Registry (namespace verified), or the vendor's own repository | Linear, Atlassian (Jira, Confluence), monday.com, Notion, Airtable, Figma, Miro, Canva, Amplitude, PostHog, Productboard, Fireflies.ai, GitHub |
| 2. Printing Press CLI | Community-made CLIs from the Printing Press library | Slack, Intercom, Help Scout, Gainsight, ClickUp, Zoom, Granola, Google Analytics |
| 3. File exports | You | Any tool: put CSV or Markdown files in `workspace/sources/` |

Addresses were checked on 2026-12-03. The source of each address is in `system/connectors/registry.toml`.

## Example

Made-up input (from the Shiftwell demo): 90 days of usage data, about 60 support tickets and 8 call notes.

```
$ python3 scripts/pmos.py anomalies sources/usage/usage_daily.csv --metric swaps_approved
usage_daily.csv: swaps_approved, 90 days, window 14, threshold |z| >= 3.0
  <date>: 204 (14-day mean 406.7, z = -4.4) DROP
```

The `analytics` module then links the drop to release 4.12 and a new group of Android tickets. It writes `ANL-001` with a validation checklist. The `discovery` module makes insight `INS-005`. The agent drafts a Linear issue in the outbox (`OUT-001`). Nothing goes to Linear until you type `approve OUT-001`.

Status summary:

```
PM OS status: Shiftwell (demo) (demo mode)
  Insights: 5   Decisions: 3   Experiments running: 1   Specs: 2   Briefs: 4
  Needs you: 6   Signal gaps: 2   Changed in 7 days: 21
   - DEC-001: Decision review was due <date>
   - DEC-003: Decision waits for the decider
   - SPEC-001: Spec is stale (not updated for 45 days)
   - BRF-002: Agent output waits for your check
   - OUT-001: Write to linear waits for `approve OUT-001`
   - EXP-003: Experiment results wait for a conclusion
```

## Why this design

I compared 4 approaches.

| Criterion | A. Pure ICM (numbered stage folders) | B. Coded app (web app, database, API clients) | C. Claude plugin or skills only | D. Hybrid: ICM contracts + AGENTS.md + one script (chosen) |
|---|---|---|---|---|
| Easy to customize | High (Markdown) | Low (code) | Medium | High (Markdown, TOML, overrides) |
| Works with Claude, Cursor and Codex | Partly (built around CLAUDE.md) | Yes, with glue code for each agent | No | Yes (AGENTS.md is canonical) |
| Update with no data loss | Weak (setup writes into the tool files) | Strong (migrations) | Weak | Strong (tool and data in separate folders) |
| Visual status | Yes (the agent makes an HTML file as a stage output) | Yes | No | Yes (the script makes it, with no tokens and the same result each time) |
| Demo with no accounts | Possible | Needs a server | Possible | Yes |
| Installs needed | None | Many | Claude only | Python 3.11 standard library |

**Why D:** It keeps the strong points of ICM: plain text, layered context, stage contracts, checkpoints, and an edit surface after each step. It adds 3 things that a PM tool for many jobs needs:
1. Your data is in `workspace/`. Tool files are in `system/`. Updates replace only `system/`.
2. `AGENTS.md` is the single source of instructions, so the tool works in many agents.
3. PM work is not one pipeline. PM OS uses many small modules. Each one is an ICM-style stage contract (Inputs, Process, Checkpoint, Audit, Outputs), and artifacts link to each other.

## Built with

- Markdown instruction files (ICM-style stage contracts, under 80 lines each)
- `AGENTS.md` for cross-agent instructions
- Python 3.11+ standard library (one script, no packages)
- MCP (Model Context Protocol) remote servers from the official MCP Registry
- Printing Press CLIs (optional, Tier 2)
- Writing style: ASD-STE100 Simplified Technical English (rules in `system/policies/style.md`)

## Credits

- **Interpretable Context Methodology (ICM)** by Jake Van Clief. Folder structure as agent architecture: layered context loading, stage contracts (Inputs, Process, Outputs), checkpoints, audits, "every output is an edit surface", and "configure the factory, not the product". Repository: https://github.com/RinDig/Interpreted-Context-Methdology (MIT License). Paper: "Model Workspace Protocol: Folder Structure as Agent Architecture", https://arxiv.org/abs/2603.16021. PM OS uses these ideas. It does not copy ICM code or files.
- **Printing Press** by Matt Van Horn and Trevin Chow. Tier 2 connectors use CLIs from its library. Generator: https://github.com/mvanhorn/cli-printing-press (MIT License). Library: https://github.com/mvanhorn/printing-press-library (Apache License 2.0). Site: https://printingpress.dev. PM OS does not include their code. It gives install commands.
- **Official MCP Registry** (https://registry.modelcontextprotocol.io): the source for Tier 1 connector addresses.
- **GitHub MCP Server** (https://github.com/github/github-mcp-server): the source for the GitHub address.
- **The PM 1.0 vs. PM 2.0 comparison** that this project is built around comes from a LinkedIn post. The 9 areas and their PM 2.0 descriptions come from that post.

## Status

Ready to use (version 0.1.0). Demo mode is tested. The script is tested. I did not test the module instructions in Cursor or Codex yet.

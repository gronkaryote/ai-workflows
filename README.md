# AI Workflows

Public projects by [@gronkaryote](https://github.com/gronkaryote): AI agents, automations, and tools that do real work. Each project lives in its own folder with its own README, setup steps, and credits.

## Projects

| Project | What it does | Built with | Status |
|---------|--------------|------------|--------|
| [Analytics & Reporting Triage Operator](projects/analytics-reporting-triage-operator/) | Classifies, routes and prioritizes inbound analytics and reporting requests. Returns a decision card with type, owner, readiness, priority, next action and escalation flag. Includes a setup interview, a backlog, and integrations for Power Automate, ServiceNow, Jira and Slack. | Claude, Markdown instruction files, Python, Power Automate | Ready to use |
| [PM OS](projects/pm-os/) | A folder-based operating system for PM 2.0 work with AI agents. Covers discovery, customer signals, prototyping, living specs, agent orchestration, experiments, analytics, tools and core skills, plus decisions, assumptions, evals, updates, new-role plans and weekly reviews. Includes `setup` (interview, set up, connect), a visual status view, a made-up demo product, write approval and safe updates. | Claude Code, Cursor, Codex, AGENTS.md, Python, MCP | Ready to use |

## Repository layout

```
ai-workflows/
├── README.md                  (this page)
├── LICENSE                    (MIT)
├── projects/                  (one folder per project)
└── templates/
    └── project-README.md      (README starting point for a new project)
```

## Add a new project

1. Create `projects/<project-name>/`.
2. Copy `templates/project-README.md` into it as `README.md` and fill it in.
3. Add a row to the Projects table above.

## Privacy

Projects here ship with blank templates or made-up examples. Do not commit real customer data, employer data, names, or credentials. Code reads secrets from environment variables only.

## License

[MIT](LICENSE), unless a project folder says otherwise. You may use, change and share this work. Keep the copyright notice.

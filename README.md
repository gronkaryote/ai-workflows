# AI Workflows

Public AI workflow projects by [@gronkaryote](https://github.com/gronkaryote). Each project is a folder that an AI agent reads to do one job well: plain text files for instructions, rules, examples and data, with a human check before any important decision.

You do not need to install anything. Open a project folder in Claude Code, Cursor, Codex, or a Claude project, and follow that project's README.

## Projects

| Project | What it does | Status |
|---------|--------------|--------|
| [Analytics & Reporting Triage Operator](projects/analytics-reporting-triage-operator/) | Classifies, routes and prioritizes inbound analytics and reporting requests. Returns a decision card with type, owner, readiness, priority, next action and escalation flag. Includes a setup interview, a backlog, and integrations for Power Automate, ServiceNow, Jira and Slack. | Ready to use |

## How the projects are built

Each project follows a folder-as-agent method:

- **Plain text is the interface.** Instructions, rules and data are Markdown files that people and agents can both read and edit.
- **One folder, one job.** Each file or stage has a single purpose, so you can change one part without breaking the rest.
- **A setup interview.** Each project asks about your team and tools, then writes its own configuration.
- **Humans decide.** The agent prepares and recommends. A person approves anything important.

This approach builds on the Interpretable Context Methodology (ICM) by Jake Van Clief and David McDermott. See [docs/method.md](docs/method.md) for credit, links, and how these projects apply it.

## Repository layout

```
ai-workflows/
├── README.md        (this page)
├── LICENSE          (MIT)
├── docs/
│   └── method.md    (the method behind the projects, with credit)
├── projects/        (one folder per project, each with its own README)
└── templates/
    └── project-template/   (starting point for a new project)
```

## Add a new project

Copy `templates/project-template/` into `projects/<project-name>/`, fill in its files, and add a row to the Projects table above.

## Privacy

Every project here ships with blank templates or made-up examples. Do not commit real customer data, employer data, names, or credentials. Integration code reads secrets from environment variables only.

## License

[MIT](LICENSE). You may use, change and share this work. Keep the copyright notice.

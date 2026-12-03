# Tier 2: Printing Press CLIs

[Printing Press](https://printingpress.dev) by Matt Van Horn and Trevin Chow makes agent-native CLIs for APIs. Its public library has ready-made CLIs for many PM tools. Each CLI comes with an agent skill.

PM OS uses a Printing Press CLI only when a tool has no Tier 1 (official MCP) entry, or when you choose it.

## Important

- The library CLIs are **community-made**. The vendor (for example Slack) did not make them.
- A CLI calls the vendor API with **your API key**. Put the key in an environment variable. Do not put it in a file in this project.
- Read the CLI's page in the library before you install it.
- The approval policy is the same: no write without `approve <id>`.

## Install

Requires Node.js.

1. Search the library: `npx -y @mvanhorn/printing-press-library search <tool>`
2. Install a CLI and its skill: `npx -y @mvanhorn/printing-press-library install <name>`
3. Read the CLI help: `<cli> --help`. Find which environment variable holds the API key.
4. Set the key in your shell profile, not in this project.
5. Test a read-only command, for example a list command.

The `printing_press` key in `registry.toml` gives the library name for each tool.

## Build your own

If no CLI exists for your tool, you can make one with the Printing Press generator. Follow the steps at https://printingpress.dev ("Build your own"). Put the result outside this project, or in `workspace/` if it holds private settings.

## Why CLIs work with all agents

Claude Code, Cursor and Codex can all run shell commands. A CLI works in all of them with no extra config. MCP servers need a config file for each agent.

## License

Printing Press generator: MIT License. Printing Press library: Apache License 2.0. See their GitHub repositories (`mvanhorn/cli-printing-press` and `mvanhorn/printing-press-library`).

# Policy: Privacy

## Where data goes

| Data | Folder | Committed to git? |
|---|---|---|
| The tool (instructions, templates, scripts) | `system/`, `scripts/`, root files | Yes |
| Made-up demo data | `demo/` | Yes |
| Your profile, settings, sources and artifacts | `workspace/` | No |
| Demo working copy | `demo-workspace/` | No |
| MCP config files you make with `connect` | `.mcp.json`, `.cursor/mcp.json` | No |

The `.gitignore` file in this project blocks `workspace/`, `demo-workspace/` and the MCP config files.

## Rules for the agent

1. Write personal data only in `workspace/`. Personal data includes names, emails, phone numbers, resumes, job search files, and customer or employer data.
2. Do not copy text from `workspace/` into `system/`, `demo/`, `README.md` or other committed files.
3. Do not put secrets (API keys, tokens, passwords) in any file. MCP servers in the registry use OAuth sign-in. CLI tools read keys from environment variables.
4. Before the user commits or shares this project, run `python3 scripts/pmos.py check`. It looks for emails, phone numbers, keys and the names in `workspace/config/private-terms.txt`.
5. When you send data to an external service, send only what the task needs.

## private-terms.txt

During setup, the user can list words that must never appear in committed files. Examples: their name, their employer, a customer name. One term on each line. The `check` command fails if a committed file contains a term.

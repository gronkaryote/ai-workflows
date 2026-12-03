# The Method Behind These Projects

## Credit

The projects in this repository apply **Interpretable Context Methodology (ICM)**, created by Jake Van Clief and David McDermott.

- Paper: *Interpretable Context Methodology: Folder Structure as Agent Architecture*, arXiv:2603.16021 (2026). https://arxiv.org/abs/2603.16021
- ICM is open source under the MIT license.

I did not create ICM. The projects here are my own applications of it.

## The idea in short

ICM replaces code-based agent orchestration with folder structure. Numbered folders are stages. Markdown files hold the prompts and context that tell one agent what to do at each step. A person reviews the output between stages.

ICM's design principles:

1. **One stage, one job.**
2. **Plain text as the interface** between stages, and between people and agents.
3. **Layered context:** a short map file, a router, and stage files that load only what each step needs.
4. **Every output is a file** that a person can open, check and edit.
5. **Configure the folder, not the code.** A setup interview fills in team-specific values.

## How the projects here use it

| ICM idea | Where you see it |
|----------|------------------|
| Map and router files | Each project's README and command list |
| Setup interview | A `setup` command that writes the project's configuration file |
| Rules and examples as files | `rules.md`, `examples.md`, and `reference/` folders |
| Human review | The agent recommends; a person approves decisions and anything sent to other people or tools |
| Plain text state | Backlogs and logs are Markdown tables, not a database |

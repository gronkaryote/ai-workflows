# Module: skills-coach (PM 2.0 Core Skills)

**Job:** Help the PM check and grow the PM 2.0 skills: product judgment, AI fluency, prototyping, agent orchestration and systems thinking.

## Inputs

| Source | File | Scope | Why |
|---|---|---|---|
| Rubric | `system/templates/skills.md` | Full | Skill levels |
| Artifacts | `<ws>/artifacts/` | Front matter, last 90 days | Evidence of practice |
| Last check | `<ws>/artifacts/skills/SKL-*.md` | Newest file | Compare to last time |

## Process

1. Run `python3 scripts/pmos.py new skills "Skills check <date>"`.
2. Count the evidence for each skill from the artifacts in the last 90 days:
   - **Product judgment:** decisions with linked evidence. Decisions reviewed on time.
   - **AI fluency:** agent briefs done. Evals made.
   - **Prototyping:** prototypes tested with users.
   - **Agent orchestration:** briefs with a human check. Briefs done with no rework.
   - **Systems thinking:** signal map gaps closed. Links between artifacts.
3. Ask the user 1 question for each skill. Use the rubric questions.
4. Give a level from 1 to 4 for each skill. Show the evidence for each level.
5. Choose the 1 skill with the most value to grow. Suggest 2 or 3 practice tasks. Each task uses a PM OS module. Example: "Run `prototype` for your next feature idea before you write the spec."

**Checkpoint:** Ask the user if the levels are correct. Change them if the user gives more evidence.

## Audit

- [ ] Each level names its evidence (artifact IDs or the user's answer).
- [ ] Each practice task is small enough for 1 week.

## Outputs

| Artifact | Location |
|---|---|
| Skills check | `<ws>/artifacts/skills/SKL-*.md` |

The status view shows the newest levels as a chart.

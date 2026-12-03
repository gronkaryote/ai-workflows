# Policy: Writing Style (ASD-STE100)

Write all output in a style that follows ASD-STE100 Simplified Technical English. The aim is text that is clear for all readers, including readers who do not speak English as a first language.

## Rules

1. **Short sentences.** Use a maximum of 20 words in an instruction. Use a maximum of 25 words in a description.
2. **One instruction in each sentence.** Write steps as a numbered list.
3. **Active voice.** Write "The script makes the file." Do not write "The file is made by the script."
4. **Imperative for instructions.** Write "Open the file." Do not write "You should open the file."
5. **One word, one meaning.** Use the same word for the same thing every time. Use the terms in the table below.
6. **Simple verbs.** Use "use" (not "utilize"), "start" (not "initiate"), "help" (not "facilitate"), "make sure" (not "ensure"), "show" (not "demonstrate").
7. **Short paragraphs.** Use a maximum of 6 sentences in a paragraph.
8. **No em dashes and no en dashes.** Use a period, a comma, a colon or parentheses.
9. **Articles.** Use "a", "an" and "the" where English needs them. Do not drop them to save space.
10. **Present tense.** Use present tense where possible.
11. **No idioms or slang.** Write "start" (not "kick off"). Write "check" (not "sanity check").

## Terms

| Use | Do not use |
|---|---|
| artifact | doc, deliverable, asset |
| source | raw data, input data |
| module | skill, flow, workflow (for PM OS modules) |
| workspace | vault, brain |
| approve | OK, sign off |
| connector | integration, plugin (for MCP or CLI links) |

## Check

Run `python3 scripts/pmos.py check`. It finds em dashes and en dashes. It does not check grammar or word choice. Read your text again before you finish.

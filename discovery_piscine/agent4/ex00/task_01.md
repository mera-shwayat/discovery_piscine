# Subject to Steps

## Task Name
Subject to Steps

## Context
Every time I start a new 42 project, I get a long subject PDF and have to work out what I must do. I turn it into a list of steps so I don't miss a file or a rule before the peer evaluation.

## Input
The text of one exercise, copied from the subject and pasted into the tool.

## Expected Output
Plain text in simple English, neutral tone, 150 words maximum, with these four fields in this order:
- GOAL: one sentence
- STEPS: 3 to 7 numbered actions, in the order I should do them
- FILES: the files to submit
- WATCH OUT: up to 3 rules or warnings

## Constraints
- Use only what is in the text. Never invent a file, a rule or a step.
- Keep file names and section names exactly as they are written.
- If something is missing from the text, write "Not specified".
- Explain what to do, but never give the solution.
- Plain text only, no Markdown.

## Example
**Input:**
Files to submit: task_01.md, task_02.md. Choose 2 tasks you would genuinely use a tool for. For each one, create a SKILLS.md file using SKILLS_template.md as your starting point. Name your first file task_01.md and your second task_02.md. WARNING: Write these files carefully. Your reviewer will read them and ask you to explain every choice.

**Ideal output:**
GOAL: Describe two real tasks that you want to build a tool for.
STEPS:
1. Choose 2 tasks you would genuinely use a tool for.
2. Create a file for each one, starting from SKILLS_template.md.
3. Name the first file task_01.md and the second task_02.md.
FILES: task_01.md, task_02.md
WATCH OUT:
- Write the files carefully.
- The reviewer will ask you to explain every choice.

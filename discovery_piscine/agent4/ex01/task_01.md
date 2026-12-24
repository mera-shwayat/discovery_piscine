# Subject to Steps

## Task Name
Subject to Steps

## Context
Every time I start a new 42 project, I get a long subject PDF and have to work out what I must do. I turn it into a list of steps so I don't miss a file or a rule before the peer evaluation.

## Input
The text of one exercise, copied from the subject and pasted into the tool.

## Expected Output
Plain text in simple English, neutral tone, 350 words maximum, with these four fields in this order:
- GOAL: one sentence
- STEPS: 3 to 7 numbered actions, in the order I should do them
- FILES: the files to submit
- WATCH OUT: up to 3 rules or warnings

## Constraints
- Use only what is in the text. Never invent a file, a rule or a step.
- Keep file names and section names exactly as they are written.
- If something is missing from the text, write "Not specified".
- When a file, page or section must contain several things, list every one of them under its step, one per line, starting with "* ".
- Never shorten or skip a required item, a number or a limit.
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

---
## Tool 01
<!--
    Fill this in after Exercise 01 (task_01.md only).
-->

**Prompt used to generate tool_01.py:**

```text
Write a complete Python script named tool_01.py, based on the attached template (tool_template.py) and the attached specification (task_01.md).

What it does: it turns one exercise from a 42 project subject into clear steps.

Input: ask me to paste the exercise text in the terminal. The text has many lines and blank lines, so keep reading until I type END alone on a line. If the text is empty, print an error and stop.

Output: print the result in the terminal, then inject it into dashboard/index.html between <!-- TOOL_01_OUTPUT_START --> and <!-- TOOL_01_OUTPUT_END -->. Keep both markers so I can run the script again.

AI behaviour: write SYSTEM_PROMPT from the Expected Output and Constraints sections of task_01.md, with the four fields GOAL, STEPS, FILES and WATCH OUT.

Changes to make in the template:
- GROQ_MODEL = "openai/gpt-oss-120b"
- MAX_TOKENS = 2200
- Build the dashboard path from the script's own folder, not the current folder.
- Escape HTML characters in the AI output before injecting it.
- In re.sub, use a function as the replacement, so a backslash in the output does not break it.

Keep everything else in the template as it is. Use only the Python standard library. Return only the full code.
```

**What you had to fix and how many iterations it took:**
The code ran without errors the first time, but the result was not good enough: it skipped required details, such as the one-line description for each SKILLS.md file, and it went over the word limit. I added two rules to the specification (list every required item, never shorten or skip one) and raised the limit, and the second run included everything. After that I only corrected a double dash in WATCH OUT and set the limit to 350 words, so it took 2 runs in total.

**Why this tool is useful for you specifically (2 sentences):**
I start new 42 projects often, and their subjects are long, so this tool gives me a list of what to do and what to submit before I begin. It also helps me before a peer evaluation, because I can check my folder against its FILES and WATCH OUT lines.

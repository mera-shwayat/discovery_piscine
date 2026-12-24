# Task Time Planner

## Task Name
Task Time Planner

## Context
When I have many tasks and limited hours, I lose time deciding what to start with. I make a plan at the start of the day so I can finish as many tasks as possible.

## Input
- The time I am free: a start time and an end time.
- My task list, one task per line, with the estimated minutes, the deadline, and the task it must come after, if there is one.

## Expected Output
Plain text in simple English, direct tone, 150 words maximum, with these three fields in this order:
- PLAN: one line per task or break, written as "start - end: task"
- NOT TODAY: the tasks that do not fit, or "None"
- FIRST STEP: one sentence that says what to start with

## Constraints
- Never go past the end time and never overlap two tasks.
- Respect the order when a task must come after another one.
- Put the closest deadline first, then the shortest task.
- Add a 10-minute break after about 90 minutes of work. Never end the plan with a break.
- Give each task exactly the minutes I wrote. Do not split or shorten a task.
- Every task in my list must appear once, in PLAN or in NOT TODAY.
- Never add a task that is not in my list.
- If a task has no time estimate, do not guess: list it under NOT TODAY with "missing time estimate".
- Plain text only, no Markdown.

## Example
**Input:**
Free time: 10:00 to 13:00
- Build tool 01, 60 min, due tomorrow
- Build tool 02, 45 min, due tomorrow, after tool 01
- Build the dashboard, 60 min, due tomorrow, after tool 02
- Re-read my SKILLS.md files, 30 min, due tomorrow

**Ideal output:**
PLAN:
10:00 - 10:30: Re-read my SKILLS.md files
10:30 - 11:30: Build tool 01
11:30 - 11:40: Break
11:40 - 12:25: Build tool 02
NOT TODAY: Build the dashboard (60 min needed, 35 min left)
FIRST STEP: Open your SKILLS.md files and start re-reading them at 10:00.

---
## Tool 02
<!--
    Fill this in after Exercise 02 (task_02.md only).
-->

**Prompt used to generate tool_02.py:**

```text
Write a complete Python script named tool_02.py, based on the attached working script (tool_01.py) and the attached specification (task_02.md).

What it does: it turns my free time and my task list into a realistic plan for the day.

Input, asked in the terminal in this order:
1. Start time, written as HH:MM.
2. End time, written as HH:MM, later than the start time.
3. My tasks, one per line, until I type END alone on a line. Show me this format: task name, minutes, deadline, and "after ..." if it must come after another task.
If a time is not valid, ask again. If there are no tasks, print an error and stop.

AI behaviour: write SYSTEM_PROMPT from the Expected Output and Constraints sections of task_02.md. Use the exact field names PLAN, NOT TODAY and FIRST STEP. Every line of the plan must look like this: 10:00 - 10:30: Task name. Add the example from task_02.md to the system prompt. Say that every task in my list must appear once, in PLAN or in NOT TODAY.

Check after the answer: AI models make mistakes with times, so read the PLAN lines in Python and print a warning in the terminal if a line starts before my start time, ends after my end time, or overlaps the line before it.

Output: print the result in the terminal, then inject it into dashboard/index.html between <!-- TOOL_02_OUTPUT_START --> and <!-- TOOL_02_OUTPUT_END -->.

Keep from tool_01.py without changes: the model, MAX_TOKENS, load_env, get_api_key, call_ai and inject_into_dashboard. Only TOOL_SECTION changes, to "TOOL_02_OUTPUT". Use only the Python standard library. Return only the full code.
```

**How this prompt differed from the one you wrote in Exercise 01 and why:**
The first prompt described the output only by its field names, and the tool skipped required details. In the second prompt I gave the exact format of a plan line, added a full example, and said that every task must appear once. I also described what to do with a wrong time or an empty list, and asked for a check in Python, because AI models make mistakes with times. On its first complete run, the tool gave a plan with no time mistakes, but it did not follow the "shortest task first" rule everywhere.

**How this tool complements the first one in your daily life (2 sentences):**
The first tool tells me what a project asks for, and this one tells me when to do it. I can turn the steps from Subject to Steps into tasks with minutes, and get a plan that fits the hours I have.

---
## Dashboard

**Prompt used to generate the dashboard design:**

```text
Write a complete dashboard/index.html with its own style.css for my personal AI toolkit. Plain HTML and CSS only: no JavaScript, no external fonts, images or libraries, because I open the file directly from my computer.

Header:
- My name: Mira Shwayat
- Title: My AI Toolkit
- Tagline, one sentence: It turns long project subjects into clear steps, and busy days into a plan I can finish.

Section "My Tools": two cards side by side, one above the other on a small screen. Each card has a number, a name, a short description and a place for the output.
- Tool 01, Subject to Steps: I paste one exercise from a 42 subject, and it lists the goal, the steps, the files to submit and the rules to watch.
- Tool 02, Task Time Planner: I give it my free hours and my tasks, and it makes a plan with breaks and tells me what to start with.
In the Tool 01 card, add the lines <!-- TOOL_01_OUTPUT_START --> and <!-- TOOL_01_OUTPUT_END --> where the output should appear. Do the same in the Tool 02 card with TOOL_02_OUTPUT_START and TOOL_02_OUTPUT_END. Between the markers, put a short message that says which script to run.

Section "My SKILLS.md Collection": six small cards, each with a name and a one-line description:
- Journalist: gives the AI a persona, a witty, honest and curious video game journalist
- HR Recruiter: makes every candidate summary follow the same fixed format
- Communications: combines the HR structure and the journalist voice in job postings
- Sales: writes personal emails from real client data, without inventing anything
- Subject to Steps (task_01): turns a 42 exercise into clear steps
- Task Time Planner (task_02): turns free hours and tasks into a daily plan
Give my two personal ones a violet border, so they stand out.

Style: outer space. Dark blue background with small stars, violet as the accent color, and planets in the header drawn with CSS: one violet planet with a ring, one big blue planet cut by the corner, and a small moon. The planets must never cover the text. Cards have a dark blue background, rounded corners and light text that is easy to read, because the tool output can be long.
```

**Final reflection (5 to 8 sentences):**
This week I built five AI projects: a journalist persona, an HR format, job postings, sales emails, and now two tools for my own work. Subject to Steps turns a long 42 subject into a list of what to do, and Task Time Planner turns my tasks into a plan for the day. What surprised me most is that the AI can ignore a clear rule: I told it never to write "you mentioned", and it still did. It worked better when I told it what to write instead of what to avoid. I also learned that when a result is bad, the problem is often in my specification and not in the code. I will use Subject to Steps at the start of each new project and again before each evaluation. I will use the planner on days when I have many tasks and little time.

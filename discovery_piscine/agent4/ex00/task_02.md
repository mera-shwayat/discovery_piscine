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
- Add a 10-minute break after about 90 minutes of work.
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

"""
tool_02.py - Task Time Planner
------------------------------
Turns your free time and your task list into a realistic plan.

Usage:
    python3 tool_02.py
    Enter a start time, an end time, then your tasks, then END.

The result is printed in the terminal and shown in dashboard/index.html.
"""

import html
import os
import re
import sys

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE    = 0.5
MAX_TOKENS     = 2200

SCRIPT_DIR       = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE = os.path.join(SCRIPT_DIR, "dashboard", "index.html")

# Name of the markers in the Tool 02 card of the dashboard.
TOOL_SECTION = "TOOL_02_OUTPUT"


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print("  Ask a member of the organisation for help.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)
    return key


# ============================================================
# Call the AI
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Inject output into dashboard (re-runnable: keeps markers)
# ============================================================

def inject_into_dashboard(content: str) -> None:
    start_tag = f"<!-- {TOOL_SECTION}_START -->"
    end_tag   = f"<!-- {TOOL_SECTION}_END -->"
    if not os.path.exists(HTML_OUTPUT_FILE):
        print()
        print(f"  [ERROR] '{HTML_OUTPUT_FILE}' not found.")
        print(f"  Make sure the dashboard/ folder is in the same folder as your tool script.")
        print()
        sys.exit(1)
    with open(HTML_OUTPUT_FILE, "r", encoding="utf-8") as f:
        page = f.read()
    if start_tag not in page or end_tag not in page:
        print()
        print(f"  [ERROR] Markers '{start_tag}' and '{end_tag}' not found in {HTML_OUTPUT_FILE}.")
        print(f"  Check that TOOL_SECTION matches the marker name in your dashboard card.")
        print()
        sys.exit(1)
    formatted = "\n".join(
        f"        <p>{html.escape(line.strip())}</p>" if line.strip() else ""
        for line in content.split("\n")
    ).strip()
    replacement = f"{start_tag}\n        {formatted}\n        {end_tag}"
    # A function as replacement, so a backslash in the output is kept as it is
    new_page = re.sub(
        rf"{re.escape(start_tag)}.*?{re.escape(end_tag)}",
        lambda match: replacement,
        page,
        flags=re.DOTALL,
    )
    with open(HTML_OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(new_page)
    print(f"  Output injected into '{HTML_OUTPUT_FILE}'.")


# ============================================================
# Prompts (from task_02.md)
# ============================================================

SYSTEM_PROMPT = """
You help a 42 student plan a day with many tasks and limited hours.
You turn the free time and the task list into a realistic plan.

Always answer with these three fields, in this order:
PLAN:
one line per task or break, written exactly like this: 10:00 - 10:30: Task name
NOT TODAY: the tasks that do not fit, with the reason, or "None"
FIRST STEP: one sentence that says what to start with

Rules:
- Never go past the end time and never overlap two tasks.
- Respect the order when a task must come after another one.
- Put the closest deadline first, then the shortest task.
- Add a 10-minute break after about 90 minutes of work. Never end the plan with a break.
- Give each task exactly the minutes written in the list. Do not split or shorten a task.
- Every task in the list must appear once, in PLAN or in NOT TODAY.
- Never add a task that is not in the list.
- If a task has no time estimate, do not guess: put it in NOT TODAY with "missing time estimate".
- Write in simple English with a direct tone, 150 words maximum.
- Write plain text only, no Markdown.

Example input:
Free time: 10:00 to 13:00
- Build tool 01, 60 min, due tomorrow
- Build tool 02, 45 min, due tomorrow, after tool 01
- Build the dashboard, 60 min, due tomorrow, after tool 02
- Re-read my SKILLS.md files, 30 min, due tomorrow

Example output:
PLAN:
10:00 - 10:30: Re-read my SKILLS.md files
10:30 - 11:30: Build tool 01
11:30 - 11:40: Break
11:40 - 12:25: Build tool 02
NOT TODAY: Build the dashboard (60 min needed, 35 min left)
FIRST STEP: Open your SKILLS.md files and start re-reading them at 10:00.
"""

USER_PROMPT_TEMPLATE = """
Free time: {start} to {end}
My tasks:
{tasks}

Make my plan.
"""


# ============================================================
# Get the free time and the tasks from the user
# ============================================================

def to_minutes(text: str) -> int:
    """Turn "HH:MM" into minutes since midnight. Return -1 if it is not valid."""
    match = re.fullmatch(r"([0-9]{1,2}):([0-9]{2})", text.strip())
    if not match:
        return -1
    hours, minutes = int(match.group(1)), int(match.group(2))
    if hours > 23 or minutes > 59:
        return -1
    return hours * 60 + minutes


def ask_time(question: str, after: int = -1) -> str:
    """Ask for a time until it is valid and later than `after`."""
    while True:
        answer = input(f"  {question}").strip()
        if to_minutes(answer) == -1:
            print("  Please write the time as HH:MM, for example 10:00.")
        elif to_minutes(answer) <= after:
            print("  The end time must be later than the start time.")
        else:
            return answer


def get_tasks() -> str:
    """Read one task per line until END is typed alone on a line."""
    print()
    print("  Type your tasks, one per line: name, minutes, deadline, after ... (if needed)")
    print("  Example: Build tool 02, 45 min, due tomorrow, after tool 01")
    print("  Then type END alone on a line and press Enter.")
    print()
    tasks = []
    while True:
        try:
            line = input().strip()
        except EOFError:
            break
        if line == "END":
            break
        if line:
            tasks.append("- " + line.lstrip("- "))
    return "\n".join(tasks)


# ============================================================
# Check the plan
# ============================================================

def check_plan(plan: str, start: str, end: str) -> None:
    """Print a warning if a plan line is outside the free time or overlaps."""
    previous_end = to_minutes(start)
    # The AI may write different kinds of dashes between the two times
    pattern = r"^\s*(\d{1,2}:\d{2})\s*[-\u2010-\u2015]\s*(\d{1,2}:\d{2})"
    slots = re.findall(pattern, plan, flags=re.MULTILINE)
    problems = []
    for slot_start, slot_end in slots:
        if to_minutes(slot_start) < previous_end:
            problems.append(f"{slot_start} - {slot_end} starts too early or overlaps the line before it")
        if to_minutes(slot_end) > to_minutes(end):
            problems.append(f"{slot_start} - {slot_end} ends after {end}")
        previous_end = to_minutes(slot_end)

    if not slots:
        print("  [WARNING] No plan lines found. Check the result.")
    for problem in problems:
        print(f"  [WARNING] {problem}.")
    if slots and not problems:
        print("  Plan checked: no overlap, and it fits your free time.")


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    print()
    start = ask_time("Start time (HH:MM): ")
    end = ask_time("End time (HH:MM): ", after=to_minutes(start))
    tasks = get_tasks()
    if not tasks:
        print()
        print("  [ERROR] No tasks received. Run the tool again and type your tasks.")
        print()
        sys.exit(1)

    user_prompt = (
        USER_PROMPT_TEMPLATE
        .replace("{start}", start)
        .replace("{end}", end)
        .replace("{tasks}", tasks)
    )
    result = call_ai(SYSTEM_PROMPT, user_prompt)
    print(result)
    print()
    check_plan(result, start, end)
    inject_into_dashboard(result)

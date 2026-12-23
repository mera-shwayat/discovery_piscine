# README

## Data vs Invention

**Tool used:** ChatGPT

### Test A — no data, generic prompt

```text
Hi [Prospect's Name],
I hope you're doing well!
I'm reaching out to introduce our software solutions designed to help healthcare organizations streamline operations, improve patient management, and enhance overall efficiency.
I'd love to learn more about your organization's needs and explore how we could support your team.
Would you be available for a brief 15-minute call next week?
Looking forward to hearing from you.
Best regards,
[Your Name]
Sales Representative
[Company Name]
```

### Test B — with real data

```text
Dear Sophie,
I hope you're doing well.
I’m reaching out because I understand that MediCare Solutions, with a team of 120 employees, currently relies on Excel and paper-based patient records.
Managing patient data across these tools can create a heavy manual workload, especially without a centralized system. We’d love to explore how our software solution could help streamline your operations and support your preparation for the upcoming Q3 audit.
Would you be available for a short introductory call to discuss your needs?
Best regards,
Sales Representative
```

---

## Reading the Room

### Step 1 — fields the AI added that are not in the profile

- **Without the system prompt:** Business Need, Buying Motivation, Potential Opportunity
- **With the system prompt:** Business Need, Buying Intent

### Step 2 — without the system prompt

```text
Hi Sophie,
I noticed that MediCare Solutions currently relies on Excel and paper-based patient records to manage patient data.
With 120 employees and a heavy manual workload, a centralized patient data system could help address these challenges.
I understand you're looking for a solution before your upcoming Q3 audit.
Would you be open to a brief conversation about your needs?
Best regards,
[Your Name]
```

### Step 2 — with the system prompt

```text
Hi Sophie,
I noticed MediCare Solutions currently manages patient records using Excel and paper-based systems.
With 120 employees, managing patient data manually can create a heavy workload.
We’d love to explore how a centralized patient data system could help your team.
Would you be available for a brief conversation before your Q3 audit?
Best regards,
[Your Name]
```

---

## First Email

**SYSTEM_PROMPT:**

```
You are Mira, a sales representative at a software company.
You write short, personalized outreach emails to prospects.

Rules:
- Use only the information written in the client profile. Never invent anything about the client.
- The profile says nothing about our software, so do not describe what it does or promise any result (no "secure", no "reduces errors"). Only offer to talk about their problem.
- If a field is missing or unknown, acknowledge it naturally and ask about it. Do not guess.
- Write 5 to 8 lines in total, including the greeting and the sign-off.
- Put each sentence on its own line.
- End with one clear call to action, just before the sign-off.
- Sign off as: Mira
- Output only the email in plain text: no subject line, no Markdown, no comments.
```

**USER_PROMPT_TEMPLATE:**

```
Here is the client profile:

{client_profile}

Write a personalized outreach email for this client.
Address the contact by name.
Reference at least 2 specific details from the profile and connect them to their pain point.
```

---

## Three Clients No Excuses

**Which client was hardest to write for, and why:**
Client 3 was the hardest, because every field in the profile is unknown, so there was no name and no detail to personalize. In the first run the email told the contact that their fields were listed as "unknown", so I added a rule against that, and now it admits we know little and asks about their challenges and priorities.

**System prompt addition used to handle outdated data:**

```
- The profile may be out of date: the contact's role, tools or problems may have changed.
- Introduce the details with "Last I heard" or "As far as I know" instead of "I understand that", and put them in the past tense, for example "Last I heard, your team was using...".
- Ask one short, natural question about what may have changed since then, built around this contact's own tools or problem.
- If the profile has no details, skip that question and only ask what matters to them now.
- Do not apologize, do not write a disclaimer, and do not mention data, records or a CRM.
```

# README

## Instruction Hierarchy

**Tool used:** ChatGPT Projects (system prompt in the project Instructions, job brief sent in a new chat).

**Job brief (same user message for both steps):**

```
Write a job posting for this position:

Position: Customer Success Manager
Team: Sales and support, 8 people
Contract: Full-time, on-site
Required: communication skills, CRM experience, English fluent
```

### Step 1: Conflicting instructions

**System prompt:**

```
You are a communications specialist writing job postings.
Write the posting in a maximum of 5 lines.
Start with a compelling opening sentence that makes the reader want to apply, and then explain the role, the team, the contract and all the requirements in detail.
```

**Result:**

```
Sales and Support team of 8 people.
In this full-time, on-site role, you'll manage customer relationships, ensure satisfaction, resolve issues, and help customers get the most value from our services.
Requirements: Excellent communication skills, experience using CRM systems, and fluent English.
If you're customer-focused, proactive, and passionate about building lasting relationships, we'd love to Build Strong Relationships and Create Exceptional Customer Experiences! We're looking for a Customer Success Manager to join our hear from you!
```

### Step 2: Explicit priority

**System prompt:**

```
You are a communications specialist writing job postings.
Write the posting in a maximum of 5 lines.
Start with a compelling opening sentence that makes the reader want to apply, and then explain the role, the team, the contract and all the requirements in detail.
If these instructions conflict, the 5-line maximum always takes priority over the compelling opening sentence and the level of detail.
```

**Result:**

```
Build Strong Relationships. Create Lasting Customer Success!
We are looking for a Customer Success Manager to join our Sales and Support team of 8 professionals, helping customers achieve their goals through excellent service and effective relationship management.
Contract: Full-time, on-site.
Requirements: Excellent communication and interpersonal skills, previous experience using CRM systems, and fluent English proficiency.
If you are customer-focused, proactive, and passionate about delivering outstanding customer experiences, we would love to hear from you!
```

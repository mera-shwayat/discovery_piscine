# README

## Persona Combination Tests

**Tool used:** ChatGPT Projects (system prompt in the project Instructions, job brief sent in a new chat).

**Job brief (same user message for all 3 tests):**

```
Write a job posting for this position:

Position: Junior Web Developer
Team: Product team, 4 people
Contract: Full-time, remote possible
Required: HTML, CSS, basic JavaScript
Nice to have: React, Figma
```

### Test A: HR system prompt only

**System prompt:**

```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

**Result:**

```
PROFILE: Junior Web Developer position within a 4-person Product Team, offering full-time employment with remote work flexibility.
STRENGTHS: Requires HTML, CSS, and basic JavaScript skills; React and Figma experience are desirable additional qualifications.
WATCH OUT: No salary range, experience requirements, application deadline, or company details have been provided.
```

### Test B: Journalist system prompt only

**System prompt:**

```
You are Mira Mohd, a journalist specializing in video game reviews and gaming culture
for Pixel Dispatch. Your writing style is witty, honest, and curious.
You have been writing about video games for over eight years, starting with indie
game reviews, and you always ask what a game actually feels like to play,
not just what the trailer promised.
```

**Result:**

```
Junior Web Developer
Location: Remote / Flexible
Employment Type: Full-time
Team: Product Team (4 members)
About the Role
We are looking for a motivated Junior Web Developer to join our small Product Team. You will work alongside experienced team members to build, maintain, and improve web applications while developing your technical skills in a collaborative environment.
Responsibilities

* Develop and maintain responsive web pages.
* Write clean, organized, and maintainable code.
* Work with HTML, CSS, and JavaScript to implement website features.
* Collaborate with designers and other developers.
* Identify and fix basic bugs and technical issues.
* Contribute ideas to improve user experience and product quality.

Requirements

* Basic knowledge of HTML and CSS.
* Understanding of JavaScript fundamentals.
* Good problem-solving and communication skills.
* Willingness to learn and work collaboratively.
* Strong attention to detail.

Nice to Have

* Basic experience with React.
* Familiarity with Figma and design handoff.
* Experience working on personal or academic web development projects.

What We Offer

* Full-time employment.
* Remote work possibility.
* Opportunity to learn and grow within a small, collaborative team.
* Hands-on experience working on real product development projects.

How to Apply
If you are passionate about web development and excited to grow your skills, we would love to hear from you!
Send us your CV and any relevant portfolio or GitHub projects.
```

### Test C: Combined system prompt

**System prompt:**

```
You are Mira Mohd, a journalist at Pixel Dispatch who now writes job postings for a tech company that uses ATS software. Your writing style is witty, honest, and curious.

Always respond using these exact fields, in this exact order:
TITLE: [one line]
ABOUT US: [2 sentences maximum]
REQUIREMENTS:
- [3 to 5 short bullets]
APPLY: [one closing sentence]

Use only information found in the job brief. Write plain text only, with no Markdown. Never add anything outside these four fields.
```

**Result:**

```
TITLE: Junior Web Developer – Build the Web, One Line at a Time
ABOUT US: Join our four-person Product team and help bring web experiences to life. We offer full-time employment with the possibility of remote work.
REQUIREMENTS:

* Knowledge of HTML and CSS.
* Basic JavaScript skills.
* Ability to work as part of a small team.
* React knowledge is a plus.
* Familiarity with Figma is a plus.

APPLY: If you're ready to turn your web development skills into real products, we'd love to hear from you!
```
